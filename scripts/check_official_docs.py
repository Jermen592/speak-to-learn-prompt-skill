#!/usr/bin/env python3
"""Cloud-only / maintainer CLI for detecting updates to official AI prompting handbooks.

PRIVACY & ISOLATION NOTICE:
- This script is strictly for CI (GitHub Actions) and manual maintainer runs.
- It is NEVER imported or invoked by ``scripts/serve_ui.py``, ``scripts/log_vocab.py``,
  ``scripts/desktop_sprite.py``, or ``ui/index.html``. End-user machines make zero
  outbound network requests.
- Only hardcoded HTTPS URLs in ``ALLOWED_OFFICIAL_SOURCES`` (and HTTPS redirects to
  ``ALLOWED_REDIRECT_HOSTS``) are ever fetched. URLs stored in the manifest file are
  never trusted for fetching. No credentials, tokens, or cookies are sent or stored.

Exit codes:
- ``0``: Success with no drift detected (or ``--update-manifest`` / ``--list-sources``
  completed with zero source errors).
- ``1``: One or more sources failed to fetch, or a manifest / I/O error occurred.
- ``2``: ``--check`` mode detected content drift (new or changed baseline) with zero
  errors, or CLI usage error.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
import math
import os
from pathlib import Path
import re
import ssl
import sys
import tempfile
from typing import Any, Callable
import urllib.error
import urllib.parse
import urllib.request
import zlib

SCHEMA_VERSION = 1
DEFAULT_TIMEOUT_SEC = 15.0
MAX_TIMEOUT_SEC = 120.0
DEFAULT_MAX_BYTES = 2 * 1024 * 1024  # 2 MiB
MIN_MAX_BYTES = 1024
MAX_ALLOWED_BYTES = 10 * 1024 * 1024  # 10 MiB
MAX_REDIRECTS = 5
READ_CHUNK_BYTES = 65536
MAX_HEADER_VALUE_LEN = 256
MAX_TITLE_LEN = 200
MAX_ERROR_LEN = 300

USER_AGENT = "speak-to-learn-official-handbook-radar/1.0 (CI-only; no-telemetry)"

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST_PATH = REPO_ROOT / "references" / "official-radar-state.json"

MANIFEST_PURPOSE = (
    "CI-only baseline state for official AI prompting handbook drift detection. "
    "End-user machines never fetch these URLs."
)

ALLOWED_OFFICIAL_SOURCES: tuple[dict[str, str], ...] = (
    {
        "id": "antigravity-llms-index",
        "provider": "Google Antigravity",
        "label": "Antigravity Docs Index (llms.txt)",
        "url": "https://antigravity.google/llms.txt",
    },
    {
        "id": "antigravity-releases",
        "provider": "Google Antigravity",
        "label": "Antigravity Releases & Models Changelog",
        "url": "https://antigravity.google/api/releases.json",
    },
    {
        "id": "anthropic-prompt-engineering",
        "provider": "Anthropic",
        "label": "Claude Prompt Engineering Overview",
        "url": "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview",
    },
    {
        "id": "anthropic-xml-tags",
        "provider": "Anthropic",
        "label": "Claude Use XML Tags Guide",
        "url": "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/use-xml-tags",
    },
    {
        "id": "openai-prompt-engineering",
        "provider": "OpenAI",
        "label": "OpenAI Prompt Engineering Guide",
        "url": "https://platform.openai.com/docs/guides/prompt-engineering",
    },
    {
        "id": "gemini-prompting-strategies",
        "provider": "Google Gemini",
        "label": "Gemini API Prompt Design Strategies",
        "url": "https://ai.google.dev/gemini-api/docs/prompting-strategies",
    },
)

ALLOWED_SOURCES_BY_ID: dict[str, dict[str, str]] = {
    src["id"]: src for src in ALLOWED_OFFICIAL_SOURCES
}
ALLOWED_SOURCE_URLS: frozenset[str] = frozenset(
    src["url"] for src in ALLOWED_OFFICIAL_SOURCES
)
ALLOWED_REDIRECT_HOSTS: frozenset[str] = frozenset(
    {
        "antigravity.google",
        "docs.anthropic.com",
        "platform.claude.com",
        "docs.claude.com",
        "platform.openai.com",
        "developers.openai.com",
        "ai.google.dev",
    }
)

_CONTROL_CHAR_RE = re.compile(r"[\x00-\x1f\x7f]+")
_WHITESPACE_RE = re.compile(r"\s+")
_BLANK_LINES_RE = re.compile(r"\n{3,}")
_MD_H1_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)
_IGNORED_HTML_TAGS = frozenset({"script", "style", "noscript", "template", "svg"})
_BLOCK_HTML_TAGS = frozenset(
    {
        "address", "article", "aside", "blockquote", "br", "dd", "div", "dl", "dt",
        "figcaption", "figure", "footer", "h1", "h2", "h3", "h4", "h5", "h6",
        "header", "hr", "li", "main", "nav", "ol", "p", "pre", "section", "table",
        "td", "th", "tr", "ul",
    }
)


def now_utc_iso() -> str:
    """Return current UTC timestamp in ISO-8601 format without microseconds (Py 3.9+)."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sanitize_single_line(value: str | None, max_len: int) -> str | None:
    """Strip control characters, collapse whitespace, and cap length."""
    if value is None or not isinstance(value, str):
        return None
    cleaned = _CONTROL_CHAR_RE.sub(" ", value)
    cleaned = _WHITESPACE_RE.sub(" ", cleaned).strip()
    if not cleaned:
        return None
    if len(cleaned) > max_len:
        return cleaned[: max_len - 1].rstrip() + "…"
    return cleaned


def validate_allowed_url(url: str, *, allow_redirect_host: bool = False) -> str:
    """Strictly validate that ``url`` is HTTPS, credential-free, and allowlisted."""
    if not isinstance(url, str) or not url.strip():
        raise ValueError("URL must be a non-empty string.")
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme.lower() != "https":
        raise ValueError(f"Blocked non-HTTPS URL scheme: {parsed.scheme!r}")
    if parsed.username is not None or parsed.password is not None:
        raise ValueError("Blocked URL containing embedded credentials.")
    hostname = (parsed.hostname or "").lower()
    if not hostname:
        raise ValueError("Blocked URL missing hostname.")
    if allow_redirect_host:
        if hostname not in ALLOWED_REDIRECT_HOSTS:
            raise ValueError(f"Blocked redirect to non-allowlisted host: {hostname!r}")
    else:
        if url not in ALLOWED_SOURCE_URLS:
            raise ValueError(f"Blocked non-allowlisted source URL: {url!r}")
        if hostname not in ALLOWED_REDIRECT_HOSTS:
            raise ValueError(f"Blocked non-allowlisted host: {hostname!r}")
    return url


class _AllowlistedRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Redirect handler that only follows HTTPS redirects to allowlisted official hosts."""

    max_redirections = MAX_REDIRECTS

    def redirect_request(
        self,
        req: urllib.request.Request,
        fp: Any,
        code: int,
        msg: str,
        headers: Any,
        newurl: str,
    ) -> urllib.request.Request | None:
        resolved = urllib.parse.urljoin(req.full_url, newurl)
        validate_allowed_url(resolved, allow_redirect_host=True)
        return super().redirect_request(req, fp, code, msg, headers, resolved)


def build_https_opener() -> urllib.request.OpenerDirector:
    """Build an opener that supports HTTPS only (no file://, http://, or ftp://)."""
    opener = urllib.request.OpenerDirector()
    ssl_ctx = ssl.create_default_context()
    opener.add_handler(urllib.request.HTTPSHandler(context=ssl_ctx))
    opener.add_handler(_AllowlistedRedirectHandler())
    opener.add_handler(urllib.request.HTTPErrorProcessor())
    opener.add_handler(urllib.request.HTTPDefaultErrorHandler())
    return opener


class _HTMLTextExtractor(HTMLParser):
    """Extract normalized visible text and the first ``<title>`` from HTML."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self._in_title = False
        self._title_parts: list[str] = []
        self._text_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        lower = tag.lower()
        if lower in _IGNORED_HTML_TAGS:
            self._skip_depth += 1
        elif lower == "title" and self._skip_depth == 0:
            self._in_title = True
        elif lower in _BLOCK_HTML_TAGS and self._skip_depth == 0:
            self._text_parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        lower = tag.lower()
        if lower in _IGNORED_HTML_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1
        elif lower == "title":
            self._in_title = False
        elif lower in _BLOCK_HTML_TAGS and self._skip_depth == 0:
            self._text_parts.append("\n")

    def handle_data(self, data: str) -> None:
        if self._skip_depth > 0:
            return
        if self._in_title:
            self._title_parts.append(data)
        self._text_parts.append(data)

    @property
    def title(self) -> str | None:
        return sanitize_single_line("".join(self._title_parts), MAX_TITLE_LEN)

    @property
    def text(self) -> str:
        raw = "".join(self._text_parts).replace("\r\n", "\n").replace("\r", "\n")
        lines = [_WHITESPACE_RE.sub(" ", line).strip() for line in raw.split("\n")]
        non_empty = [line for line in lines if line]
        return "\n".join(non_empty)


def _decode_bytes(raw: bytes, content_type: str) -> str:
    match = re.search(r"charset=([A-Za-z0-9._-]+)", content_type, flags=re.IGNORECASE)
    charset = match.group(1) if match else "utf-8"
    try:
        return raw.decode(charset, errors="replace")
    except LookupError:
        return raw.decode("utf-8", errors="replace")


def normalize_content(
    raw: bytes,
    content_type: str,
    fallback_title: str,
) -> tuple[str, str]:
    """Return ``(normalized_text, title)`` for HTML, JSON, Markdown, or plain text."""
    media_type = content_type.split(";", 1)[0].strip().lower()
    decoded = _decode_bytes(raw, content_type)
    stripped_head = decoded.lstrip()[:64].lower()

    if media_type in ("application/json", "text/json") or media_type.endswith("+json"):
        try:
            parsed = json.loads(decoded)
        except ValueError:
            parsed = None
        if parsed is not None:
            normalized = json.dumps(parsed, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
            title = None
            if isinstance(parsed, dict):
                for key in ("title", "name"):
                    if isinstance(parsed.get(key), str):
                        title = sanitize_single_line(parsed[key], MAX_TITLE_LEN)
                        if title:
                            break
            return normalized, title or sanitize_single_line(fallback_title, MAX_TITLE_LEN) or fallback_title

    if (
        media_type in ("text/html", "application/xhtml+xml")
        or stripped_head.startswith("<!doctype html")
        or stripped_head.startswith("<html")
    ):
        parser = _HTMLTextExtractor()
        parser.feed(decoded)
        parser.close()
        return parser.text, parser.title or sanitize_single_line(fallback_title, MAX_TITLE_LEN) or fallback_title

    text = decoded.replace("\r\n", "\n").replace("\r", "\n")
    lines = [line.rstrip() for line in text.split("\n")]
    normalized = _BLANK_LINES_RE.sub("\n\n", "\n".join(lines)).strip()
    h1_match = _MD_H1_RE.search(normalized)
    title = sanitize_single_line(h1_match.group(1), MAX_TITLE_LEN) if h1_match else None
    return normalized, title or sanitize_single_line(fallback_title, MAX_TITLE_LEN) or fallback_title


def _read_bounded(stream: Any, max_bytes: int) -> bytes:
    """Read up to ``max_bytes`` from a response stream; raise ``ValueError`` if exceeded."""
    chunks: list[bytes] = []
    total = 0
    while True:
        remaining = (max_bytes + 1) - total
        chunk = stream.read(min(READ_CHUNK_BYTES, remaining))
        if not chunk:
            break
        chunks.append(chunk)
        total += len(chunk)
        if total > max_bytes:
            raise ValueError(f"Response exceeded size limit ({max_bytes} bytes).")
    return b"".join(chunks)


def _maybe_decompress(raw: bytes, content_encoding: str, max_bytes: int) -> bytes:
    encoding = content_encoding.strip().lower()
    if not encoding or encoding == "identity":
        return raw
    if encoding == "gzip":
        decompressor = zlib.decompressobj(16 + zlib.MAX_WBITS)
        out = decompressor.decompress(raw, max_bytes + 1)
        if decompressor.unconsumed_tail or len(out) > max_bytes:
            raise ValueError(f"Decompressed gzip response exceeded size limit ({max_bytes} bytes).")
        tail = decompressor.flush(max_bytes + 1 - len(out))
        out += tail
        if len(out) > max_bytes:
            raise ValueError(f"Decompressed gzip response exceeded size limit ({max_bytes} bytes).")
        return out
    raise ValueError(f"Unsupported Content-Encoding: {encoding!r}")


def _header_get(headers: Any, name: str) -> str | None:
    if headers is None:
        return None
    val = headers.get(name)
    if val is None:
        return None
    return str(val)


def fetch_source(
    source: dict[str, str],
    *,
    previous: dict[str, Any] | None = None,
    timeout: float = DEFAULT_TIMEOUT_SEC,
    max_bytes: int = DEFAULT_MAX_BYTES,
    opener: Any | None = None,
) -> dict[str, Any]:
    """Fetch a single allowlisted official source with bounded timeout and body size."""
    url = validate_allowed_url(source["url"], allow_redirect_host=False)
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/markdown, text/plain, text/html, application/json;q=0.9",
        "Accept-Encoding": "gzip",
    }
    if isinstance(previous, dict):
        prev_etag = sanitize_single_line(previous.get("etag"), MAX_HEADER_VALUE_LEN)
        prev_lm = sanitize_single_line(previous.get("last_modified"), MAX_HEADER_VALUE_LEN)
        if prev_etag and previous.get("sha256"):
            headers["If-None-Match"] = prev_etag
        if prev_lm and previous.get("sha256"):
            headers["If-Modified-Since"] = prev_lm

    req = urllib.request.Request(url, headers=headers, method="GET")
    active_opener = opener if opener is not None else build_https_opener()

    try:
        with active_opener.open(req, timeout=timeout) as resp:
            status_code = int(getattr(resp, "status", None) or resp.getcode() or 200)
            resp_headers = getattr(resp, "headers", None)
            etag = sanitize_single_line(_header_get(resp_headers, "ETag"), MAX_HEADER_VALUE_LEN)
            last_modified = sanitize_single_line(
                _header_get(resp_headers, "Last-Modified"), MAX_HEADER_VALUE_LEN
            )
            content_type = _header_get(resp_headers, "Content-Type") or "text/plain; charset=utf-8"
            content_encoding = _header_get(resp_headers, "Content-Encoding") or ""
            if status_code == 304:
                return {
                    "ok": True,
                    "not_modified": True,
                    "http_status": 304,
                    "etag": etag or (previous.get("etag") if isinstance(previous, dict) else None),
                    "last_modified": last_modified
                    or (previous.get("last_modified") if isinstance(previous, dict) else None),
                }
            raw = _read_bounded(resp, max_bytes)
            raw = _maybe_decompress(raw, content_encoding, max_bytes)
    except urllib.error.HTTPError as exc:
        if exc.code == 304:
            resp_headers = getattr(exc, "headers", None)
            etag = sanitize_single_line(_header_get(resp_headers, "ETag"), MAX_HEADER_VALUE_LEN)
            last_modified = sanitize_single_line(
                _header_get(resp_headers, "Last-Modified"), MAX_HEADER_VALUE_LEN
            )
            return {
                "ok": True,
                "not_modified": True,
                "http_status": 304,
                "etag": etag or (previous.get("etag") if isinstance(previous, dict) else None),
                "last_modified": last_modified
                or (previous.get("last_modified") if isinstance(previous, dict) else None),
            }
        reason = sanitize_single_line(str(exc.reason), MAX_ERROR_LEN) or "HTTP error"
        return {
            "ok": False,
            "http_status": int(exc.code),
            "error": f"HTTP {exc.code}: {reason}",
        }
    except urllib.error.URLError as exc:
        reason = sanitize_single_line(str(exc.reason), MAX_ERROR_LEN) or "Network error"
        return {"ok": False, "http_status": None, "error": f"URLError: {reason}"}
    except (OSError, ValueError, zlib.error) as exc:
        reason = sanitize_single_line(str(exc), MAX_ERROR_LEN) or exc.__class__.__name__
        return {"ok": False, "http_status": None, "error": f"{exc.__class__.__name__}: {reason}"}

    normalized_text, title = normalize_content(raw, content_type, source["label"])
    encoded = normalized_text.encode("utf-8")
    digest = hashlib.sha256(encoded).hexdigest()
    return {
        "ok": True,
        "not_modified": False,
        "http_status": status_code,
        "etag": etag,
        "last_modified": last_modified,
        "sha256": digest,
        "title": title,
        "content_length": len(encoded),
    }


def empty_source_state(source: dict[str, str]) -> dict[str, Any]:
    """Return a clean baseline manifest record for a single source."""
    return {
        "provider": source["provider"],
        "label": source["label"],
        "url": source["url"],
        "etag": None,
        "last_modified": None,
        "sha256": None,
        "title": None,
        "content_length": None,
        "last_http_status": None,
        "last_checked_at": None,
        "last_changed_at": None,
    }


def empty_manifest() -> dict[str, Any]:
    """Return a clean schema v1 manifest covering all allowlisted official sources."""
    return {
        "schema_version": SCHEMA_VERSION,
        "purpose": MANIFEST_PURPOSE,
        "last_checked_at": None,
        "sources": {src["id"]: empty_source_state(src) for src in ALLOWED_OFFICIAL_SOURCES},
    }


def load_manifest(path: Path) -> dict[str, Any]:
    """Load and validate the radar manifest, returning a clean baseline if missing."""
    if not path.exists():
        return empty_manifest()
    try:
        raw = path.read_text(encoding="utf-8-sig")
    except OSError as exc:
        raise ValueError(f"Could not read manifest {path}: {exc}") from exc
    try:
        data = json.loads(raw)
    except ValueError as exc:
        raise ValueError(f"Invalid JSON in manifest {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("Manifest root must be a JSON object.")
    if data.get("schema_version") != SCHEMA_VERSION:
        raise ValueError(
            f"Unsupported manifest schema_version: {data.get('schema_version')!r} (expected {SCHEMA_VERSION})."
        )
    raw_sources = data.get("sources")
    if not isinstance(raw_sources, dict):
        raise ValueError("Manifest 'sources' must be a JSON object.")

    manifest = empty_manifest()
    last_checked = data.get("last_checked_at")
    if isinstance(last_checked, str) or last_checked is None:
        manifest["last_checked_at"] = last_checked

    # Only carry over baseline metadata for hardcoded allowlisted sources.
    # Always overwrite provider/label/url from ALLOWED_OFFICIAL_SOURCES so a
    # tampered manifest cannot redirect fetches.
    for src in ALLOWED_OFFICIAL_SOURCES:
        sid = src["id"]
        prev = raw_sources.get(sid)
        if not isinstance(prev, dict):
            continue
        rec = manifest["sources"][sid]
        for key in ("etag", "last_modified", "sha256", "title", "last_checked_at", "last_changed_at"):
            val = prev.get(key)
            if isinstance(val, str) or val is None:
                rec[key] = val
        for key in ("content_length", "last_http_status"):
            val = prev.get(key)
            if isinstance(val, int) and not isinstance(val, bool):
                rec[key] = val
    return manifest


def save_manifest_atomic(path: Path, manifest: dict[str, Any]) -> None:
    """Atomically write the manifest as UTF-8 JSON (no BOM) with trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, path)
    except Exception:
        try:
            tmp_path.unlink()
        except OSError:
            pass
        raise


def render_report_markdown(summary: dict[str, Any]) -> str:
    """Render a clean, secret-free Markdown report suitable for PR bodies and CI summaries."""
    lines = [
        "# Official AI Prompting Handbook Radar Report",
        "",
        f"- **Checked at (UTC):** `{summary['checked_at']}`",
        f"- **Mode:** `{summary['mode']}`",
        f"- **Sources checked:** `{summary['counts']['total']}` "
        f"(changed: `{summary['counts']['changed']}`, "
        f"initialized: `{summary['counts']['initialized']}`, "
        f"unchanged: `{summary['counts']['unchanged']}`, "
        f"errors: `{summary['counts']['errors']}`)",
        f"- **Manifest updated:** `{'yes' if summary['manifest_updated'] else 'no'}`",
        "",
        "> **Privacy note:** This check runs only in GitHub Actions CI or on-demand by a "
        "maintainer. End-user machines stay 100% offline.",
        "",
        "## Source Status",
        "",
        "| Status | Provider | Source | HTTP | Previous SHA-256 | Current SHA-256 | Notes |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]

    status_badges = {
        "changed": "CHANGED",
        "initialized": "INITIALIZED",
        "unchanged": "unchanged",
        "error": "ERROR",
    }

    for item in summary["results"]:
        badge = status_badges.get(item["status"], item["status"])
        prev_sha = f"`{item['previous_sha256'][:12]}`" if item.get("previous_sha256") else "—"
        curr_sha = f"`{item['sha256'][:12]}`" if item.get("sha256") else "—"
        http_str = str(item["http_status"]) if item.get("http_status") is not None else "—"
        label = item["label"].replace("|", "\\|")
        provider = item["provider"].replace("|", "\\|")
        note_parts: list[str] = []
        if item.get("title") and item["title"] != item["label"]:
            note_parts.append(item["title"])
        if item.get("error"):
            note_parts.append(item["error"])
        elif item["status"] == "changed":
            note_parts.append("Content digest changed; review upstream handbook.")
        elif item["status"] == "initialized":
            note_parts.append("Initial baseline recorded.")
        note = "; ".join(note_parts).replace("|", "\\|") or "—"
        lines.append(
            f"| {badge} | {provider} | [{label}]({item['url']}) | {http_str} | "
            f"{prev_sha} | {curr_sha} | {note} |"
        )

    drift_items = [r for r in summary["results"] if r["status"] in ("changed", "initialized")]
    if drift_items:
        lines.extend(
            [
                "",
                "## Maintainer Review Checklist",
                "",
                "- [ ] Inspect changed upstream sections and note any new prompting rules, slash commands, or model guidance.",
                "- [ ] Sync relevant updates into `references/human-to-pro-prompts.md` and `references/domain-jargon.md`.",
                "- [ ] Run `python -B -m unittest discover -s tests -v` before merging.",
            ]
        )

    error_items = [r for r in summary["results"] if r["status"] == "error"]
    if error_items:
        lines.extend(
            [
                "",
                "## Transient Fetch Errors",
                "",
                "Known-good baseline digests for errored sources were preserved without overwriting:",
                "",
            ]
        )
        for item in error_items:
            lines.append(f"- **{item['id']}**: {item.get('error', 'Unknown error')}")

    lines.append("")
    return "\n".join(lines)


FetcherFn = Callable[..., dict[str, Any]]


def run_radar(
    manifest_path: Path,
    *,
    update_manifest: bool = False,
    source_ids: list[str] | None = None,
    timeout: float = DEFAULT_TIMEOUT_SEC,
    max_bytes: int = DEFAULT_MAX_BYTES,
    checked_at: str | None = None,
    fetcher: FetcherFn | None = None,
) -> dict[str, Any]:
    """Check selected allowlisted official sources against ``manifest_path``."""
    timestamp = checked_at or now_utc_iso()
    manifest = load_manifest(manifest_path)

    if source_ids:
        selected: list[dict[str, str]] = []
        seen: set[str] = set()
        for sid in source_ids:
            if sid not in ALLOWED_SOURCES_BY_ID:
                raise ValueError(f"Unknown source ID: {sid!r}")
            if sid not in seen:
                seen.add(sid)
                selected.append(ALLOWED_SOURCES_BY_ID[sid])
    else:
        selected = list(ALLOWED_OFFICIAL_SOURCES)

    active_fetcher = fetcher if fetcher is not None else fetch_source
    opener = None if fetcher is not None else build_https_opener()

    results: list[dict[str, Any]] = []
    changed_any = False

    for src in selected:
        sid = src["id"]
        prev = manifest["sources"].get(sid, empty_source_state(src))
        prev_sha = prev.get("sha256")
        if fetcher is not None:
            resp = active_fetcher(src, previous=prev, timeout=timeout, max_bytes=max_bytes)
        else:
            resp = active_fetcher(
                src, previous=prev, timeout=timeout, max_bytes=max_bytes, opener=opener
            )

        if not resp.get("ok"):
            results.append(
                {
                    "id": sid,
                    "provider": src["provider"],
                    "label": src["label"],
                    "url": src["url"],
                    "status": "error",
                    "http_status": resp.get("http_status"),
                    "previous_sha256": prev_sha,
                    "sha256": prev_sha,
                    "title": prev.get("title"),
                    "error": resp.get("error", "Unknown error"),
                }
            )
            continue

        if resp.get("not_modified") and prev_sha:
            results.append(
                {
                    "id": sid,
                    "provider": src["provider"],
                    "label": src["label"],
                    "url": src["url"],
                    "status": "unchanged",
                    "http_status": resp.get("http_status", 304),
                    "previous_sha256": prev_sha,
                    "sha256": prev_sha,
                    "title": prev.get("title"),
                    "etag": resp.get("etag") or prev.get("etag"),
                    "last_modified": resp.get("last_modified") or prev.get("last_modified"),
                    "content_length": prev.get("content_length"),
                }
            )
            continue

        new_sha = resp.get("sha256")
        if not isinstance(new_sha, str) or not new_sha:
            results.append(
                {
                    "id": sid,
                    "provider": src["provider"],
                    "label": src["label"],
                    "url": src["url"],
                    "status": "error",
                    "http_status": resp.get("http_status"),
                    "previous_sha256": prev_sha,
                    "sha256": prev_sha,
                    "title": prev.get("title"),
                    "error": "Fetcher returned no SHA-256 digest.",
                }
            )
            continue

        if prev_sha is None:
            status = "initialized"
            changed_any = True
        elif new_sha != prev_sha:
            status = "changed"
            changed_any = True
        else:
            status = "unchanged"

        results.append(
            {
                "id": sid,
                "provider": src["provider"],
                "label": src["label"],
                "url": src["url"],
                "status": status,
                "http_status": resp.get("http_status"),
                "previous_sha256": prev_sha,
                "sha256": new_sha,
                "title": resp.get("title"),
                "etag": resp.get("etag"),
                "last_modified": resp.get("last_modified"),
                "content_length": resp.get("content_length"),
            }
        )

        if status in ("initialized", "changed"):
            manifest["sources"][sid] = {
                "provider": src["provider"],
                "label": src["label"],
                "url": src["url"],
                "etag": resp.get("etag"),
                "last_modified": resp.get("last_modified"),
                "sha256": new_sha,
                "title": resp.get("title"),
                "content_length": resp.get("content_length"),
                "last_http_status": resp.get("http_status"),
                "last_checked_at": timestamp,
                "last_changed_at": timestamp,
            }

    manifest_updated = False
    if update_manifest and (changed_any or not manifest_path.exists()):
        if changed_any:
            manifest["last_checked_at"] = timestamp
        save_manifest_atomic(manifest_path, manifest)
        manifest_updated = True

    counts = {
        "total": len(results),
        "changed": sum(1 for r in results if r["status"] == "changed"),
        "initialized": sum(1 for r in results if r["status"] == "initialized"),
        "unchanged": sum(1 for r in results if r["status"] == "unchanged"),
        "errors": sum(1 for r in results if r["status"] == "error"),
    }
    return {
        "schema_version": SCHEMA_VERSION,
        "checked_at": timestamp,
        "mode": "update-manifest" if update_manifest else "check",
        "manifest_path": str(manifest_path),
        "manifest_updated": manifest_updated,
        "counts": counts,
        "results": results,
    }


def _positive_finite_timeout(value: str) -> float:
    try:
        num = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"Invalid timeout: {value!r}") from exc
    if not math.isfinite(num) or num <= 0.0 or num > MAX_TIMEOUT_SEC:
        raise argparse.ArgumentTypeError(
            f"Timeout must be finite and in (0, {MAX_TIMEOUT_SEC}]."
        )
    return num


def _bounded_max_bytes(value: str) -> int:
    try:
        num = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"Invalid max-bytes: {value!r}") from exc
    if num < MIN_MAX_BYTES or num > MAX_ALLOWED_BYTES:
        raise argparse.ArgumentTypeError(
            f"max-bytes must be between {MIN_MAX_BYTES} and {MAX_ALLOWED_BYTES}."
        )
    return num


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser with ``allow_abbrev=False``."""
    parser = argparse.ArgumentParser(
        prog="check_official_docs.py",
        description=(
            "CI-only / maintainer radar for checking official AI prompting handbooks "
            "(Google Antigravity, Anthropic, OpenAI, Google Gemini). Never run on "
            "end-user machines."
        ),
        allow_abbrev=False,
    )
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "--check",
        action="store_true",
        help="Check sources against the manifest without writing changes (exit 0=clean, 2=drift, 1=error).",
    )
    mode_group.add_argument(
        "--update-manifest",
        action="store_true",
        help="Atomically update the manifest when source digests change or initialize (exit 0=ok, 1=error).",
    )
    mode_group.add_argument(
        "--list-sources",
        action="store_true",
        help="Print hardcoded allowlisted official sources and exit 0 (no network requests).",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=DEFAULT_MANIFEST_PATH,
        help=f"Path to radar state JSON manifest (default: {DEFAULT_MANIFEST_PATH.name}).",
    )
    parser.add_argument(
        "--report-md",
        type=Path,
        default=None,
        help="Optional output path for a Markdown summary report.",
    )
    parser.add_argument(
        "--source",
        action="append",
        dest="sources",
        default=None,
        help="Check only specific allowlisted source ID(s); may be repeated.",
    )
    parser.add_argument(
        "--timeout",
        type=_positive_finite_timeout,
        default=DEFAULT_TIMEOUT_SEC,
        help=f"Per-request timeout in seconds (default: {DEFAULT_TIMEOUT_SEC}, max: {MAX_TIMEOUT_SEC}).",
    )
    parser.add_argument(
        "--max-bytes",
        type=_bounded_max_bytes,
        default=DEFAULT_MAX_BYTES,
        help=f"Maximum response size in bytes per source (default: {DEFAULT_MAX_BYTES}).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print structured JSON summary to stdout.",
    )
    return parser


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconf = getattr(stream, "reconfigure", None)
        if callable(reconf):
            try:
                reconf(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def main(argv: list[str] | None = None, *, fetcher: FetcherFn | None = None) -> int:
    """CLI entrypoint."""
    _configure_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_sources:
        if args.json:
            print(json.dumps(list(ALLOWED_OFFICIAL_SOURCES), indent=2, ensure_ascii=False))
        else:
            for src in ALLOWED_OFFICIAL_SOURCES:
                print(f"{src['id']}\t{src['provider']}\t{src['url']}")
        return 0

    try:
        summary = run_radar(
            args.manifest,
            update_manifest=bool(args.update_manifest),
            source_ids=args.sources,
            timeout=args.timeout,
            max_bytes=args.max_bytes,
            fetcher=fetcher,
        )
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.report_md is not None:
        try:
            report_text = render_report_markdown(summary)
            args.report_md.parent.mkdir(parents=True, exist_ok=True)
            args.report_md.write_text(report_text, encoding="utf-8", newline="\n")
        except OSError as exc:
            print(f"Error: could not write report {args.report_md}: {exc}", file=sys.stderr)
            return 1

    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        c = summary["counts"]
        print(
            f"Official Handbook Radar ({summary['mode']}): "
            f"total={c['total']} changed={c['changed']} initialized={c['initialized']} "
            f"unchanged={c['unchanged']} errors={c['errors']} "
            f"manifest_updated={summary['manifest_updated']}"
        )
        for item in summary["results"]:
            detail = item.get("error") or (item.get("sha256") or "")[:12] or "—"
            print(f"  [{item['status'].upper():11s}] {item['id']} ({detail})")

    counts = summary["counts"]
    if counts["errors"] > 0:
        return 1
    if not args.update_manifest and (counts["changed"] > 0 or counts["initialized"] > 0):
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
