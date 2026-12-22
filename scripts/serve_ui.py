#!/usr/bin/env python3
"""Local HTTP companion server and REST API for speak-to-learn-prompt-skill."""

from __future__ import annotations

import argparse
import errno
from http import HTTPStatus
import ipaddress
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import socket
import sys
import threading
import time
from typing import Any
from urllib.parse import parse_qs, unquote, urlparse
import webbrowser

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import log_vocab  # noqa: E402

MAX_BODY_BYTES = 256 * 1024
DEFAULT_PORT = 8765
MAX_PORT_SCAN = 20
SSE_POLL_INTERVAL = 0.10
SSE_KEEPALIVE_SECONDS = 15.0

UI_CSP = (
    "default-src 'none'; "
    "script-src 'unsafe-inline'; "
    "style-src 'unsafe-inline'; "
    "img-src 'self' data: blob:; "
    "connect-src 'self'; "
    "font-src 'self' data:; "
    "frame-ancestors 'none'; "
    "base-uri 'none'; "
    "form-action 'none'"
)

EMBED_CSP = (
    "default-src 'none'; "
    "script-src 'unsafe-inline'; "
    "style-src 'unsafe-inline'; "
    "img-src 'self' data: blob:; "
    "connect-src 'self'; "
    "font-src 'self' data:; "
    "frame-ancestors 'self' app://obsidian.md capacitor://localhost http://127.0.0.1:* http://localhost:*; "
    "base-uri 'none'; "
    "form-action 'none'"
)

ALLOWED_VOCAB_PAYLOAD_KEYS: frozenset[str] = frozenset(
    {
        "term",
        "term_zh",
        "term_local",
        "lang",
        "category",
        "kind",
        "good_prompt",
        "spoken_phrase",
        "spoken",
        "plain_explanation",
        "explanation",
        "prompt_upgrade",
        "when_to_use",
        "demo_type",
        "demo_config",
        "tags",
        "context",
    }
)

ALLOWED_OBSIDIAN_NOTE_KEYS: frozenset[str] = ALLOWED_VOCAB_PAYLOAD_KEYS.union({"source", "pattern_ref", "id"})

ALLOWED_OBSIDIAN_PREFS_KEYS: frozenset[str] = frozenset(
    {"auto_sync", "vault_path", "folder", "include_starter_pack", "lang"}
)

ALLOWED_SESSION_PING_KEYS: frozenset[str] = frozenset(
    {"agent", "model", "mode", "voice_channel", "session_id", "source", "event", "skill_verified", "clear"}
)

_VOCAB_KEY_HINTS: dict[str, str] = {
    "promptUpgrade": "prompt_upgrade",
    "spokenPhrase": "spoken_phrase",
    "plainExplanation": "plain_explanation",
    "whenToUse": "when_to_use",
    "demoType": "demo_type",
    "demoConfig": "demo_config",
    "termLocal": "term_local",
    "termZh": "term_zh",
    "goodPrompt": "good_prompt",
}

ALLOWED_RECIPE_PAYLOAD_KEYS: frozenset[str] = frozenset(
    {
        "id",
        "term",
        "term_local",
        "term_zh",
        "lang",
        "domain",
        "category",
        "demo_type",
        "source",
        "pattern_ref",
        "tags",
        "spoken",
        "spoken_phrase",
        "prompt",
        "prompt_upgrade",
        "why_fails",
        "explanation",
        "plain_explanation",
        "why_it_matters",
        "when",
        "when_to_use",
        "i18n",
    }
)

_RECIPE_KEY_HINTS: dict[str, str] = {
    "promptUpgrade": "prompt",
    "spokenPhrase": "spoken",
    "whyFails": "why_fails",
    "plainExplanation": "why_fails",
    "whenToUse": "when",
    "demoType": "demo_type",
    "termLocal": "term_local",
    "termZh": "term_local",
    "patternRef": "pattern_ref",
}


def _stat_sig(path: Path | None) -> tuple[int, int] | None:
    """Return (st_mtime_ns, st_size) for a file, or None if missing/inaccessible."""
    if path is None:
        return None
    try:
        st = path.stat()
        return (st.st_mtime_ns, st.st_size)
    except OSError:
        return None


def _custom_recipes_path(paths: log_vocab.StoragePaths) -> Path:
    return paths.custom_recipes_path if paths.custom_recipes_path is not None else (paths.data_dir / "custom_recipes.json")


def _disk_sig(
    paths: log_vocab.StoragePaths,
) -> tuple[
    tuple[int, int] | None,
    tuple[int, int] | None,
    tuple[int, int] | None,
    tuple[int, int] | None,
]:
    return (
        _stat_sig(paths.json_path),
        _stat_sig(_custom_recipes_path(paths)),
        _stat_sig(log_vocab.session_file(paths)),
        _stat_sig(log_vocab.combos_file(paths)),
    )


class _PayloadTooLargeError(ValueError):
    """Raised when an HTTP request body exceeds MAX_BODY_BYTES."""


def _is_allowed_origin(origin: str | None, server_port: int, host_header: str | None = None) -> bool:
    """Permit same-origin loopback (127.0.0.1/localhost/::1) or matching literal-IP requests, and CLI clients."""
    if not origin:
        return True
    try:
        parsed = urlparse(origin)
        if parsed.scheme != "http":
            return False
        hostname = parsed.hostname
        if not hostname:
            return False
        origin_port = parsed.port if parsed.port is not None else 80
    except ValueError:
        # Malformed Origin (e.g. out-of-range port) must be rejected, never crash the handler.
        return False
    if origin_port != server_port:
        return False
    if hostname in {"127.0.0.1", "localhost", "::1"}:
        return True
    if not host_header or not _is_allowed_host(host_header):
        return False
    try:
        origin_ip = ipaddress.ip_address(hostname)
        host_hostname = urlparse(f"//{host_header.strip()}").hostname
        if not host_hostname:
            return False
        host_ip = ipaddress.ip_address(host_hostname)
    except ValueError:
        return False
    return origin_ip == host_ip


def _is_allowed_host(host: str | None) -> bool:
    """Block DNS-rebinding: accept only localhost names or literal IP Host headers.

    A rebinding attack needs an attacker-controlled *hostname* resolving to 127.0.0.1,
    so literal IPs (including LAN IPs when bound to 0.0.0.0) stay usable.
    """
    if not host:
        return True
    try:
        hostname = urlparse(f"//{host.strip()}").hostname
    except ValueError:
        return False
    if not hostname:
        return False
    if hostname == "localhost" or hostname.endswith(".localhost"):
        return True
    try:
        ipaddress.ip_address(hostname)
    except ValueError:
        return False
    return True


class _CrossProcessStoreLock:
    """Thread-safe, reentrant context manager serializing store mutations across threads and processes."""

    def __init__(self, data_dir: Path) -> None:
        self._data_dir = data_dir
        self._local = threading.local()

    def __enter__(self) -> None:
        stack: list[Any] | None = getattr(self._local, "stack", None)
        if stack is None:
            stack = []
            self._local.stack = stack
        cm = log_vocab.storage_file_lock(self._data_dir)
        cm.__enter__()
        stack.append(cm)

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> bool:
        stack: list[Any] | None = getattr(self._local, "stack", None)
        if stack:
            cm = stack.pop()
            return bool(cm.__exit__(exc_type, exc, tb))
        return False


_VALID_UI_CADENCES: frozenset[str] = frozenset({"smart", "every", "quiet"})
_ALLOWED_UI_PREFS_KEYS: frozenset[str] = frozenset({"cadence", "lang", "theme"})


def _ui_prefs_path(paths: log_vocab.StoragePaths) -> Path:
    return paths.data_dir / "mcp_ui_prefs.json"


def _load_ui_prefs_file(paths: log_vocab.StoragePaths) -> dict[str, str]:
    default_prefs = {"lang": "", "theme": "auto", "cadence": "smart"}
    p = _ui_prefs_path(paths)
    if not p.is_file():
        return default_prefs
    try:
        parsed = json.loads(p.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return default_prefs
    if not isinstance(parsed, dict):
        return default_prefs
    cadence = str(parsed.get("cadence") or "smart").strip().lower()
    if cadence not in _VALID_UI_CADENCES:
        cadence = "smart"
    return {
        "lang": str(parsed.get("lang") or "").strip(),
        "theme": str(parsed.get("theme") or "auto").strip().lower() or "auto",
        "cadence": cadence,
    }


def _save_ui_prefs_file(paths: log_vocab.StoragePaths, updates: dict[str, Any]) -> dict[str, str]:
    current = _load_ui_prefs_file(paths)
    if "cadence" in updates and updates["cadence"] is not None:
        clean = str(updates["cadence"]).strip().lower()
        if clean not in _VALID_UI_CADENCES:
            raise ValueError(f"Invalid cadence {updates['cadence']!r}; expected 'smart', 'every', or 'quiet'.")
        current["cadence"] = clean
    if "lang" in updates and updates["lang"] is not None:
        current["lang"] = str(updates["lang"]).strip()
    if "theme" in updates and updates["theme"] is not None:
        current["theme"] = str(updates["theme"]).strip().lower() or "auto"
    log_vocab.atomic_write_text(_ui_prefs_path(paths), json.dumps(current, ensure_ascii=False, indent=2) + "\n")
    return current


class VocabHTTPServer(ThreadingHTTPServer):
    """Threaded HTTP server carrying resolved storage paths and serialization lock."""

    allow_reuse_address = True
    daemon_threads = True

    def __init__(
        self,
        server_address: tuple[str, int],
        handler_class: type[BaseHTTPRequestHandler],
        paths: log_vocab.StoragePaths,
        ui_path: Path,
        quiet: bool = False,
        obsidian_config: Path | None = None,
    ) -> None:
        host_str = str(server_address[0]).strip()
        if host_str.startswith("[") and host_str.endswith("]"):
            host_str = host_str[1:-1]
            server_address = (host_str, server_address[1])
        try:
            if ipaddress.ip_address(host_str).version == 6:
                self.address_family = socket.AF_INET6
        except ValueError:
            pass
        self.paths = paths
        self.ui_path = ui_path
        self.quiet = quiet
        self.obsidian_config = obsidian_config
        self.store_lock = _CrossProcessStoreLock(paths.data_dir)
        self.change_seq = 0
        self.change_cond = threading.Condition()
        self.shutdown_event = threading.Event()
        super().__init__(server_address, handler_class)

    def notify_change(self) -> int:
        """Increment change_seq and wake all active SSE stream threads immediately."""
        with self.change_cond:
            self.change_seq += 1
            seq = self.change_seq
            self.change_cond.notify_all()
        return seq

    def serve_forever(self, poll_interval: float = 0.05) -> None:
        """Run accept loop with fast 50ms selector poll so shutdown() finishes under 200ms."""
        super().serve_forever(poll_interval=poll_interval)

    def shutdown(self) -> None:
        """Signal SSE handlers to exit immediately before stopping the accept loop."""
        self.shutdown_event.set()
        self.notify_change()
        super().shutdown()


class VocabRequestHandler(BaseHTTPRequestHandler):
    """HTTP handler serving ui/index.html and /api/* JSON & Markdown endpoints."""

    server: VocabHTTPServer  # type: ignore[assignment]
    timeout = 30  # seconds; stops slow/stalled clients from pinning handler threads forever

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A003
        if not self.server.quiet:
            super().log_message(format, *args)

    def _send_bytes(
        self,
        status: int,
        body: bytes,
        content_type: str,
        extra_headers: dict[str, str] | None = None,
    ) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        if extra_headers:
            for key, value in extra_headers.items():
                self.send_header(key, value)
        self.end_headers()
        if body:
            self.wfile.write(body)

    def _send_json(self, status: int, payload: Any) -> None:
        body = (json.dumps(payload, ensure_ascii=False) + "\n").encode("utf-8")
        self._send_bytes(
            status,
            body,
            "application/json; charset=utf-8",
            extra_headers={"Cache-Control": "no-store"},
        )

    def _send_error_json(self, status: int, message: str) -> None:
        self._send_json(status, {"error": message})

    def _check_host(self) -> bool:
        if not _is_allowed_host(self.headers.get("Host")):
            self._send_error_json(HTTPStatus.FORBIDDEN, "Forbidden host.")
            return False
        return True

    def _check_origin(self) -> bool:
        if not self._check_host():
            return False
        origin = self.headers.get("Origin")
        server_port = int(self.server.server_address[1])
        if not _is_allowed_origin(origin, server_port, self.headers.get("Host")):
            self._send_error_json(HTTPStatus.FORBIDDEN, "Forbidden origin.")
            return False
        return True

    def _check_csrf_origin(self) -> bool:
        return self._check_origin()

    def _read_json_body(self, allow_empty: bool = False) -> dict[str, Any]:
        raw_len = self.headers.get("Content-Length")
        if raw_len is not None:
            try:
                content_length = int(raw_len)
            except ValueError as exc:
                raise ValueError("Invalid Content-Length header.") from exc
            if content_length < 0:
                raise ValueError("Invalid Content-Length header.")
            if content_length > MAX_BODY_BYTES:
                raise _PayloadTooLargeError("Request body exceeds maximum allowed size.")
            raw_bytes = self.rfile.read(content_length)
        elif self.headers.get("Transfer-Encoding"):
            raise ValueError("Chunked request bodies are not supported; send Content-Length.")
        else:
            # No Content-Length: treat as empty instead of blocking on rfile.read() until timeout.
            raw_bytes = b""

        if not raw_bytes.strip():
            if allow_empty:
                return {}
            raise ValueError("Request body must be a JSON object.")

        try:
            decoded = json.loads(raw_bytes.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError(f"Invalid JSON payload: {exc}") from exc

        if not isinstance(decoded, dict):
            raise ValueError("JSON payload must be an object.")
        return decoded

    def _extract_entry_id(self, path: str, prefix: str = "/api/vocab/") -> str | None:
        if not path.startswith(prefix):
            return None
        remainder = path[len(prefix) :]
        if not remainder or "/" in remainder:
            return None
        entry_id = unquote(remainder).strip()
        if not entry_id or "/" in entry_id or ".." in entry_id:
            return None
        return entry_id

    def do_GET(self) -> None:  # noqa: N802
        if not self._check_host():
            return
        parsed_url = urlparse(self.path)
        path = parsed_url.path

        if path in {"/", "/index.html"}:
            if not self.server.ui_path.exists():
                self._send_error_json(HTTPStatus.NOT_FOUND, "UI file not found.")
                return
            html_bytes = self.server.ui_path.read_text(encoding="utf-8").encode("utf-8")
            self._send_bytes(
                HTTPStatus.OK,
                html_bytes,
                "text/html; charset=utf-8",
                extra_headers={
                    "Cache-Control": "no-store",
                    "Content-Security-Policy": UI_CSP,
                    "X-Frame-Options": "DENY",
                    "Referrer-Policy": "no-referrer",
                },
            )
            return

        if path == "/embed":
            if not self.server.ui_path.exists():
                self._send_error_json(HTTPStatus.NOT_FOUND, "UI file not found.")
                return
            html_bytes = self.server.ui_path.read_text(encoding="utf-8").encode("utf-8")
            self._send_bytes(
                HTTPStatus.OK,
                html_bytes,
                "text/html; charset=utf-8",
                extra_headers={
                    "Cache-Control": "no-store",
                    "Content-Security-Policy": EMBED_CSP,
                    "Referrer-Policy": "no-referrer",
                },
            )
            return

        if path == "/favicon.ico":
            self.send_response(HTTPStatus.NO_CONTENT)
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            return

        if path.startswith("/api/") and not self._check_origin():
            return

        if path == "/api/health":
            try:
                with self.server.store_lock:
                    store = log_vocab.load_store(self.server.paths.json_path)
                self._send_json(
                    HTTPStatus.OK,
                    {
                        "ok": True,
                        "schema_version": log_vocab.SCHEMA_VERSION,
                        "entries": len(store.get("entries", [])),
                        "session_api": True,
                    },
                )
            except ValueError as exc:
                self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
            return

        if path == "/api/session":
            with self.server.store_lock:
                session = log_vocab.load_session_status(self.server.paths)
                doctor = log_vocab.run_connection_doctor(self.server.paths)
            self._send_json(HTTPStatus.OK, {"session": session, "doctor": doctor})
            return

        if path == "/api/vocab":
            try:
                recipes_path = _custom_recipes_path(self.server.paths)
                with self.server.store_lock:
                    store = log_vocab.load_store(self.server.paths.json_path)
                    custom_store = log_vocab.load_custom_recipes(recipes_path)
                    ui_prefs = _load_ui_prefs_file(self.server.paths)
                payload = dict(store)
                payload["custom_recipes"] = custom_store.get("recipes", [])
                payload["meta"] = {
                    "version": "4.0.0",
                    "json_path": str(self.server.paths.json_path),
                    "md_path": str(self.server.paths.md_path),
                    "custom_recipes_path": str(recipes_path),
                    "supported_demos": sorted(log_vocab.SUPPORTED_DEMO_TYPES),
                    "obsidian_api": True,
                    "obsidian_prefs_api": True,
                    "ui_prefs_api": True,
                    "cadence": ui_prefs["cadence"],
                    "custom_recipes_api": True,
                    "atlas_api": True,
                    "v9_bundle_a": True,
                    "sse": True,
                }
                self._send_json(HTTPStatus.OK, payload)
            except ValueError as exc:
                self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
            return

        if path == "/api/dna":
            try:
                with self.server.store_lock:
                    store = log_vocab.load_store(self.server.paths.json_path)
                self._send_json(HTTPStatus.OK, log_vocab.compute_prompt_dna(store.get("entries", [])))
            except ValueError as exc:
                self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
            return

        if path == "/api/combos":
            try:
                combos_path = log_vocab.combos_file(self.server.paths)
                with self.server.store_lock:
                    cstore = log_vocab.load_combos(combos_path)
                self._send_json(
                    HTTPStatus.OK,
                    {
                        "combos": cstore.get("combos", []),
                        "starter_combos": list(log_vocab.STARTER_SPELL_COMBOS),
                        "updated_at": cstore.get("updated_at"),
                    },
                )
            except (OSError, ValueError) as exc:
                self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
            return

        if path == "/api/atlas":
            params = parse_qs(parsed_url.query)
            q = params.get("q", [""])[0]
            group = params.get("group", ["all"])[0]
            lang = params.get("lang", ["en"])[0]
            atlas_payload = log_vocab.search_field_atlas(query=q, group=group, lang=lang)
            self._send_json(HTTPStatus.OK, atlas_payload)
            return

        if path == "/api/custom-recipes":
            try:
                recipes_path = _custom_recipes_path(self.server.paths)
                with self.server.store_lock:
                    custom_store = log_vocab.load_custom_recipes(recipes_path)
                self._send_json(HTTPStatus.OK, custom_store)
            except ValueError as exc:
                self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
            return

        if path == "/api/events":
            if not self._check_csrf_origin():
                return
            self._handle_sse_events()
            return

        if path == "/api/export/markdown":
            try:
                with self.server.store_lock:
                    store = log_vocab.load_store(self.server.paths.json_path)
                    markdown = log_vocab.render_glossary(store, self.server.paths.template_path)
                self._send_bytes(
                    HTTPStatus.OK,
                    markdown.encode("utf-8"),
                    "text/markdown; charset=utf-8",
                    extra_headers={
                        "Cache-Control": "no-store",
                        "Content-Disposition": 'attachment; filename="glossary.md"',
                    },
                )
            except ValueError as exc:
                self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
            return

        if path == "/api/obsidian/vaults":
            self._send_json(
                HTTPStatus.OK,
                {"vaults": log_vocab.discover_obsidian_vaults(self.server.obsidian_config)},
            )
            return

        if path == "/api/obsidian/prefs":
            if not self._client_is_loopback():
                self._send_error_json(HTTPStatus.FORBIDDEN, "Obsidian preferences are only available from this machine.")
                return
            with self.server.store_lock:
                prefs = log_vocab.load_obsidian_prefs(log_vocab.obsidian_prefs_file(self.server.paths))
            self._send_json(HTTPStatus.OK, prefs)
            return

        if path == "/api/ui-prefs":
            with self.server.store_lock:
                prefs = _load_ui_prefs_file(self.server.paths)
            self._send_json(HTTPStatus.OK, prefs)
            return

        self._send_error_json(HTTPStatus.NOT_FOUND, "Not found")

    def _handle_sse_events(self) -> None:
        """Stream Server-Sent Events whenever API mutations or external CLI disk writes occur."""
        with self.server.store_lock:
            with self.server.change_cond:
                last_api_seq = self.server.change_seq
            last_disk_sig = _disk_sig(self.server.paths)
        emit_seq = last_api_seq

        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Connection", "keep-alive")
        self.send_header("X-Accel-Buffering", "no")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()

        try:
            ready_frame = f"event: ready\ndata: {json.dumps({'seq': emit_seq, 'ok': True})}\n\n"
            self.wfile.write(ready_frame.encode("utf-8"))
            self.wfile.flush()
            last_write_mono = time.monotonic()

            while not self.server.shutdown_event.is_set():
                with self.server.change_cond:
                    if self.server.change_seq == last_api_seq and not self.server.shutdown_event.is_set():
                        self.server.change_cond.wait(timeout=SSE_POLL_INTERVAL)
                    cur_api_seq = self.server.change_seq

                if self.server.shutdown_event.is_set():
                    break

                changed: str | None = None
                if cur_api_seq != last_api_seq:
                    with self.server.store_lock:
                        with self.server.change_cond:
                            cur_api_seq = self.server.change_seq
                        last_disk_sig = _disk_sig(self.server.paths)
                    last_api_seq = cur_api_seq
                    emit_seq = max(emit_seq + 1, cur_api_seq)
                    changed = "api"
                else:
                    probe_sig = _disk_sig(self.server.paths)
                    if probe_sig != last_disk_sig:
                        with self.server.store_lock:
                            with self.server.change_cond:
                                cur_api_seq = self.server.change_seq
                            cur_disk_sig = _disk_sig(self.server.paths)
                        if cur_api_seq != last_api_seq:
                            last_api_seq = cur_api_seq
                            last_disk_sig = cur_disk_sig
                            emit_seq = max(emit_seq + 1, cur_api_seq)
                            changed = "api"
                        elif cur_disk_sig != last_disk_sig:
                            last_disk_sig = cur_disk_sig
                            emit_seq += 1
                            changed = "disk"

                if self.server.shutdown_event.is_set():
                    break

                if changed is not None:
                    update_payload = json.dumps({"seq": emit_seq, "changed": changed})
                    self.wfile.write(f"event: update\ndata: {update_payload}\n\n".encode("utf-8"))
                    self.wfile.flush()
                    last_write_mono = time.monotonic()
                elif time.monotonic() - last_write_mono >= SSE_KEEPALIVE_SECONDS:
                    self.wfile.write(b": keepalive\n\n")
                    self.wfile.flush()
                    last_write_mono = time.monotonic()
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, OSError):
            pass
        finally:
            self.close_connection = True

    def _handle_custom_recipe_post(self) -> None:
        try:
            payload = self._read_json_body(allow_empty=False)
        except _PayloadTooLargeError as exc:
            self._send_error_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, str(exc))
            return
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
            return

        unknown_recipe = sorted(set(payload.keys()) - ALLOWED_RECIPE_PAYLOAD_KEYS)
        if unknown_recipe:
            joined = ", ".join(repr(k) for k in unknown_recipe)
            msg = f"Unknown field(s) in custom recipe payload: {joined}."
            suggestions = [_RECIPE_KEY_HINTS[k] for k in unknown_recipe if k in _RECIPE_KEY_HINTS]
            if suggestions:
                msg += " Did you mean " + ", ".join(repr(s) for s in sorted(set(suggestions))) + "?"
            self._send_error_json(HTTPStatus.BAD_REQUEST, msg)
            return

        recipes_path = _custom_recipes_path(self.server.paths)
        try:
            with self.server.store_lock:
                try:
                    store = log_vocab.load_custom_recipes(recipes_path)
                except ValueError as exc:
                    self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
                    return
                recipe, action, _ = log_vocab.upsert_custom_recipe(store, payload)
                log_vocab.save_custom_recipes(recipes_path, store)
                updated_at = store["updated_at"]
                self.server.notify_change()
            status = HTTPStatus.CREATED if action == "created" else HTTPStatus.OK
            self._send_json(status, {"status": action, "recipe": recipe, "updated_at": updated_at})
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
        except OSError as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Storage write failed: {exc}")

    def _client_is_loopback(self) -> bool:
        try:
            return ipaddress.ip_address(str(self.client_address[0]).split("%", 1)[0]).is_loopback
        except ValueError:
            return False

    def _handle_obsidian_export(self) -> None:
        # Writes into arbitrary local folders: allow only same-machine clients, even when bound to 0.0.0.0.
        if not self._client_is_loopback():
            self._send_error_json(HTTPStatus.FORBIDDEN, "Obsidian export is only available from this machine.")
            return
        try:
            payload = self._read_json_body(allow_empty=True)
        except _PayloadTooLargeError as exc:
            self._send_error_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, str(exc))
            return
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
            return

        allowed_keys = {"vault_path", "folder", "entry_id", "include_starter_pack", "lang", "note", "subfolder"}
        unknown = sorted(set(payload.keys()) - allowed_keys)
        if unknown:
            joined = ", ".join(repr(k) for k in unknown)
            msg = f"Unknown field(s) in Obsidian export payload: {joined}."
            if set(unknown) & {"vault", "vault_dir", "vaultDir", "vaultPath", "path"}:
                msg += " Did you mean 'vault_path'?"
            self._send_error_json(HTTPStatus.BAD_REQUEST, msg)
            return

        vault_path = payload.get("vault_path")
        folder = payload.get("folder", log_vocab.DEFAULT_OBSIDIAN_FOLDER)
        entry_id = payload.get("entry_id")
        include_starter_pack = payload.get("include_starter_pack", False)
        lang = payload.get("lang")
        note = payload.get("note")
        subfolder = payload.get("subfolder", "")
        if vault_path is not None and not isinstance(vault_path, str):
            self._send_error_json(HTTPStatus.BAD_REQUEST, "'vault_path' must be a string.")
            return
        if folder is None:
            folder = log_vocab.DEFAULT_OBSIDIAN_FOLDER
        if not isinstance(folder, str):
            self._send_error_json(HTTPStatus.BAD_REQUEST, "'folder' must be a string.")
            return
        if entry_id is not None and not isinstance(entry_id, str):
            self._send_error_json(HTTPStatus.BAD_REQUEST, "'entry_id' must be a string.")
            return
        if not isinstance(include_starter_pack, bool):
            self._send_error_json(HTTPStatus.BAD_REQUEST, "'include_starter_pack' must be a boolean.")
            return
        if lang is not None:
            if not isinstance(lang, str):
                self._send_error_json(HTTPStatus.BAD_REQUEST, "'lang' must be a string.")
                return
            if lang.strip() and not log_vocab._is_recognized_coach_lang(lang):
                self._send_error_json(
                    HTTPStatus.BAD_REQUEST,
                    f"Unsupported language code {lang!r}; expected one of en, zh-HK, zh-CN, ja, ko, es.",
                )
                return
        if subfolder is None:
            subfolder = ""
        if not isinstance(subfolder, str):
            self._send_error_json(HTTPStatus.BAD_REQUEST, "'subfolder' must be a string.")
            return
        if subfolder.strip().strip("/\\") not in {"", log_vocab.OBSIDIAN_STARTER_SUBFOLDER}:
            self._send_error_json(HTTPStatus.BAD_REQUEST, f"Unsupported Obsidian export subfolder {subfolder!r}.")
            return
        if note is not None:
            if not isinstance(note, dict):
                self._send_error_json(HTTPStatus.BAD_REQUEST, "'note' must be a JSON object.")
                return
            if entry_id is not None and entry_id.strip():
                self._send_error_json(HTTPStatus.BAD_REQUEST, "Cannot specify both 'entry_id' and 'note'.")
                return
            unknown_note = sorted(set(note.keys()) - ALLOWED_OBSIDIAN_NOTE_KEYS)
            if unknown_note:
                joined_n = ", ".join(repr(k) for k in unknown_note)
                self._send_error_json(
                    HTTPStatus.BAD_REQUEST,
                    f"Unknown field(s) in Obsidian export 'note': {joined_n}.",
                )
                return
            for key, val in note.items():
                if val is None:
                    continue
                if key == "good_prompt":
                    if not isinstance(val, bool):
                        self._send_error_json(HTTPStatus.BAD_REQUEST, "'note.good_prompt' must be a boolean.")
                        return
                elif key == "tags":
                    try:
                        log_vocab._normalize_tags(val)
                    except ValueError as exc:
                        self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
                        return
                elif key == "demo_config":
                    try:
                        log_vocab._parse_demo_config(val)
                    except ValueError as exc:
                        self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
                        return
                elif not isinstance(val, str):
                    self._send_error_json(HTTPStatus.BAD_REQUEST, f"'note.{key}' must be a string.")
                    return
                elif key == "kind" and val.strip() and val.strip().lower() not in log_vocab.VALID_ENTRY_KINDS:
                    self._send_error_json(
                        HTTPStatus.BAD_REQUEST,
                        f"Invalid 'note.kind' {val!r}; expected 'upgrade' or 'good-prompt'.",
                    )
                    return

        if vault_path is None or not vault_path.strip():
            vaults = log_vocab.discover_obsidian_vaults(self.server.obsidian_config)
            if not vaults:
                self._send_error_json(
                    HTTPStatus.BAD_REQUEST,
                    "No Obsidian vault detected; provide 'vault_path' to your vault folder.",
                )
                return
            vault_path = str(vaults[0]["path"])

        try:
            with self.server.store_lock:
                try:
                    store = log_vocab.load_store(self.server.paths.json_path)
                except ValueError as exc:
                    self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
                    return
                embed_base = f"http://127.0.0.1:{int(self.server.server_address[1])}"
                summary = log_vocab.export_to_obsidian(
                    store,
                    Path(vault_path),
                    folder=folder,
                    entry_id=entry_id,
                    include_starter_pack=include_starter_pack,
                    embed_url_base=embed_base,
                    lang=lang,
                    note=note,
                    subfolder=subfolder,
                )
            self._send_json(HTTPStatus.OK, summary)
        except KeyError as exc:
            self._send_error_json(HTTPStatus.NOT_FOUND, str(exc.args[0]) if exc.args else "Entry not found.")
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
        except OSError as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Obsidian export failed: {exc}")

    def _handle_obsidian_prefs_post(self) -> None:
        if not self._client_is_loopback():
            self._send_error_json(HTTPStatus.FORBIDDEN, "Obsidian preferences are only available from this machine.")
            return
        try:
            payload = self._read_json_body(allow_empty=False)
        except _PayloadTooLargeError as exc:
            self._send_error_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, str(exc))
            return
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
            return

        unknown = sorted(set(payload.keys()) - ALLOWED_OBSIDIAN_PREFS_KEYS)
        if unknown:
            joined = ", ".join(repr(k) for k in unknown)
            self._send_error_json(HTTPStatus.BAD_REQUEST, f"Unknown field(s) in Obsidian preferences payload: {joined}.")
            return

        prefs_path = log_vocab.obsidian_prefs_file(self.server.paths)
        embed_base = f"http://127.0.0.1:{int(self.server.server_address[1])}"
        try:
            with self.server.store_lock:
                merged = dict(log_vocab.load_obsidian_prefs(prefs_path))
                merged.update(payload)
                saved = log_vocab.save_obsidian_prefs(prefs_path, merged)
                if saved.get("auto_sync") is True:
                    try:
                        store = log_vocab.load_store(self.server.paths.json_path)
                    except ValueError:
                        store = None
                    if store is not None:
                        log_vocab.maybe_auto_sync_obsidian(self.server.paths, store, embed_url_base=embed_base)
            self._send_json(HTTPStatus.OK, saved)
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
        except OSError as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Failed to save Obsidian preferences: {exc}")

    def _handle_session_ping_post(self) -> None:
        if not self._client_is_loopback():
            self._send_error_json(HTTPStatus.FORBIDDEN, "Session ping is only available from this machine.")
            return
        try:
            payload = self._read_json_body(allow_empty=True)
        except _PayloadTooLargeError as exc:
            self._send_error_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, str(exc))
            return
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
            return

        forbidden = sorted(set(payload.keys()) & log_vocab._FORBIDDEN_SESSION_RAW_KEYS)
        if forbidden:
            joined_f = ", ".join(repr(k) for k in forbidden)
            self._send_error_json(
                HTTPStatus.BAD_REQUEST,
                f"Privacy guard: raw prompt/audio/path field(s) forbidden in session ping: {joined_f}.",
            )
            return

        unknown = sorted(set(payload.keys()) - ALLOWED_SESSION_PING_KEYS)
        if unknown:
            joined = ", ".join(repr(k) for k in unknown)
            self._send_error_json(HTTPStatus.BAD_REQUEST, f"Unknown field(s) in session ping payload: {joined}.")
            return

        clear_val = payload.get("clear", False)
        if "clear" in payload and not isinstance(clear_val, bool):
            self._send_error_json(HTTPStatus.BAD_REQUEST, "'clear' must be a boolean.")
            return

        if clear_val is True:
            try:
                with self.server.store_lock:
                    log_vocab.clear_session_status(self.server.paths)
                    session = log_vocab.load_session_status(self.server.paths)
                    doctor = log_vocab.run_connection_doctor(self.server.paths)
                    self.server.notify_change()
                self._send_json(HTTPStatus.OK, {"session": session, "doctor": doctor})
            except OSError as exc:
                self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Failed to clear session status: {exc}")
            return

        for str_key in ("agent", "model", "mode", "voice_channel", "session_id", "source", "event"):
            if str_key in payload and payload[str_key] is not None and not isinstance(payload[str_key], str):
                self._send_error_json(HTTPStatus.BAD_REQUEST, f"'{str_key}' must be a string.")
                return

        if "skill_verified" in payload and payload["skill_verified"] is not None:
            if not isinstance(payload["skill_verified"], bool):
                self._send_error_json(HTTPStatus.BAD_REQUEST, "'skill_verified' must be a boolean.")
                return

        raw_mode = payload.get("mode")
        if raw_mode is not None and raw_mode.strip() and raw_mode.strip().lower() not in log_vocab.VALID_SESSION_MODES:
            self._send_error_json(HTTPStatus.BAD_REQUEST, "'mode' must be 'chat' or 'voice'.")
            return

        raw_agent = payload.get("agent")
        if "agent" in payload and (raw_agent is None or not raw_agent.strip()):
            self._send_error_json(HTTPStatus.BAD_REQUEST, "'agent' must be a non-empty string.")
            return
        agent = raw_agent.strip() if isinstance(raw_agent, str) and raw_agent.strip() else "Antigravity"

        try:
            with self.server.store_lock:
                session = log_vocab.write_session_heartbeat(
                    self.server.paths,
                    agent=agent,
                    model=str(payload.get("model") or ""),
                    mode=str(raw_mode or "chat"),
                    voice_channel=str(payload.get("voice_channel") or ""),
                    session_id=str(payload.get("session_id") or ""),
                    source=str(payload.get("source") or "api"),
                    event=str(payload.get("event") or "ping"),
                    skill_verified=True if payload.get("skill_verified") is None else bool(payload["skill_verified"]),
                )
                doctor = log_vocab.run_connection_doctor(self.server.paths)
                self.server.notify_change()
            self._send_json(HTTPStatus.OK, {"session": session, "doctor": doctor})
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
        except OSError as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Failed to write session heartbeat: {exc}")

    def _handle_combo_post(self) -> None:
        try:
            payload = self._read_json_body(allow_empty=False)
        except _PayloadTooLargeError as exc:
            self._send_error_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, str(exc))
            return
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
            return

        unknown = sorted(set(payload.keys()) - {"id", "name", "term_ids", "goal_template"})
        if unknown:
            joined = ", ".join(repr(k) for k in unknown)
            self._send_error_json(HTTPStatus.BAD_REQUEST, f"Unknown field(s) in combo payload: {joined}.")
            return

        combos_path = log_vocab.combos_file(self.server.paths)
        try:
            with self.server.store_lock:
                cstore = log_vocab.load_combos(combos_path)
                combo, action = log_vocab.upsert_combo(cstore, payload)
                log_vocab.save_combos(combos_path, cstore)
                updated_at = cstore["updated_at"]
                self.server.notify_change()
            status = HTTPStatus.CREATED if action == "created" else HTTPStatus.OK
            self._send_json(status, {"status": action, "combo": combo, "updated_at": updated_at})
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
        except OSError as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Storage write failed: {exc}")

    def _handle_compose_post(self) -> None:
        try:
            payload = self._read_json_body(allow_empty=False)
        except _PayloadTooLargeError as exc:
            self._send_error_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, str(exc))
            return
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
            return

        unknown = sorted(set(payload.keys()) - {"term_ids", "goal", "lang"})
        if unknown:
            joined = ", ".join(repr(k) for k in unknown)
            self._send_error_json(HTTPStatus.BAD_REQUEST, f"Unknown field(s) in compose payload: {joined}.")
            return

        raw_ids = payload.get("term_ids")
        if not isinstance(raw_ids, list) or any(not isinstance(item, str) for item in raw_ids):
            self._send_error_json(HTTPStatus.BAD_REQUEST, "'term_ids' must be a list of strings.")
            return
        raw_goal = payload.get("goal")
        if raw_goal is not None and not isinstance(raw_goal, str):
            self._send_error_json(HTTPStatus.BAD_REQUEST, "'goal' must be a string.")
            return
        raw_lang = payload.get("lang")
        if raw_lang is not None and not isinstance(raw_lang, str):
            self._send_error_json(HTTPStatus.BAD_REQUEST, "'lang' must be a string.")
            return
        goal = raw_goal or ""
        lang = raw_lang or "en"
        try:
            with self.server.store_lock:
                store = log_vocab.load_store(self.server.paths.json_path)
        except (OSError, ValueError) as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
            return
        try:
            composed = log_vocab.compose_spell_prompt(store.get("entries", []), list(raw_ids), goal, lang=lang)
            self._send_json(HTTPStatus.OK, composed)
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))

    def _handle_srs_review_post(self) -> None:
        try:
            payload = self._read_json_body(allow_empty=False)
        except _PayloadTooLargeError as exc:
            self._send_error_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, str(exc))
            return
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
            return

        unknown = sorted(set(payload.keys()) - {"id", "quality"})
        if unknown:
            joined = ", ".join(repr(k) for k in unknown)
            self._send_error_json(HTTPStatus.BAD_REQUEST, f"Unknown field(s) in SRS review payload: {joined}.")
            return

        raw_id = payload.get("id")
        if not isinstance(raw_id, str) or not raw_id.strip():
            self._send_error_json(HTTPStatus.BAD_REQUEST, "Missing required string field: 'id'.")
            return
        raw_quality = payload.get("quality")
        if not isinstance(raw_quality, str) or raw_quality.strip().lower() not in log_vocab.VALID_SRS_QUALITIES:
            self._send_error_json(
                HTTPStatus.BAD_REQUEST,
                f"Invalid SRS quality {raw_quality!r}; expected one of {log_vocab.VALID_SRS_QUALITIES}.",
            )
            return

        entry_id = raw_id.strip()
        quality = raw_quality.strip().lower()
        try:
            with self.server.store_lock:
                updated, store = log_vocab.review_entry_srs(self.server.paths, entry_id, quality)
                if updated is None:
                    self._send_error_json(HTTPStatus.NOT_FOUND, f"Vocabulary entry '{entry_id}' not found.")
                    return
                dna = log_vocab.compute_prompt_dna(store.get("entries", []))
                updated_at = store["updated_at"]
                self.server.notify_change()
            self._send_json(
                HTTPStatus.OK,
                {
                    "entry": updated,
                    "srs": updated.get("srs"),
                    "dna": dna,
                    "due_count": dna["due_count"],
                    "updated_at": updated_at,
                },
            )
        except (OSError, ValueError) as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Storage operation failed: {exc}")

    def _handle_ui_prefs_post(self) -> None:
        try:
            payload = self._read_json_body(allow_empty=False)
        except _PayloadTooLargeError as exc:
            self._send_error_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, str(exc))
            return
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
            return

        unknown = sorted(set(payload.keys()) - _ALLOWED_UI_PREFS_KEYS)
        if unknown:
            joined = ", ".join(repr(k) for k in unknown)
            self._send_error_json(HTTPStatus.BAD_REQUEST, f"Unknown field(s) in UI prefs payload: {joined}.")
            return
        try:
            with self.server.store_lock:
                saved = _save_ui_prefs_file(self.server.paths, payload)
                self.server.notify_change()
            self._send_json(HTTPStatus.OK, saved)
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
        except OSError as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Storage write failed: {exc}")

    def do_POST(self) -> None:  # noqa: N802
        if not self._check_csrf_origin():
            return
        path = urlparse(self.path).path
        if path == "/api/ui-prefs":
            self._handle_ui_prefs_post()
            return
        if path == "/api/obsidian/export":
            self._handle_obsidian_export()
            return
        if path == "/api/obsidian/prefs":
            self._handle_obsidian_prefs_post()
            return
        if path == "/api/session/ping":
            self._handle_session_ping_post()
            return
        if path == "/api/custom-recipes":
            self._handle_custom_recipe_post()
            return
        if path == "/api/combos":
            self._handle_combo_post()
            return
        if path == "/api/compose":
            self._handle_compose_post()
            return
        if path == "/api/srs/review":
            self._handle_srs_review_post()
            return
        if path != "/api/vocab":
            self._send_error_json(HTTPStatus.NOT_FOUND, "Not found")
            return

        try:
            payload = self._read_json_body(allow_empty=False)
        except _PayloadTooLargeError as exc:
            self._send_error_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, str(exc))
            return
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
            return

        unknown_vocab = sorted(set(payload.keys()) - ALLOWED_VOCAB_PAYLOAD_KEYS)
        if unknown_vocab:
            joined = ", ".join(repr(k) for k in unknown_vocab)
            msg = f"Unknown field(s) in vocabulary payload: {joined}."
            if "mastered" in unknown_vocab:
                msg += " Use PATCH /api/vocab/<id> to update 'mastered'."
            suggestions = [_VOCAB_KEY_HINTS[k] for k in unknown_vocab if k in _VOCAB_KEY_HINTS]
            if suggestions:
                msg += " Did you mean " + ", ".join(repr(s) for s in suggestions) + "?"
            self._send_error_json(HTTPStatus.BAD_REQUEST, msg)
            return

        if "kind" in payload and payload["kind"] is not None:
            if not isinstance(payload["kind"], str) or payload["kind"].strip().lower() not in log_vocab.VALID_ENTRY_KINDS:
                self._send_error_json(
                    HTTPStatus.BAD_REQUEST,
                    "'kind' must be 'upgrade' or 'good-prompt'.",
                )
                return
        if "good_prompt" in payload and payload["good_prompt"] is not None:
            if not isinstance(payload["good_prompt"], bool):
                self._send_error_json(HTTPStatus.BAD_REQUEST, "'good_prompt' must be a boolean.")
                return

        embed_base = f"http://127.0.0.1:{int(self.server.server_address[1])}"
        try:
            with self.server.store_lock:
                store = log_vocab.load_store(self.server.paths.json_path)
                entry, action, _ = log_vocab.upsert_entry(store, payload)
                log_vocab.sync_outputs(self.server.paths, store)
                updated_at = store["updated_at"]
                self.server.notify_change()
                log_vocab.maybe_auto_sync_obsidian(
                    self.server.paths, store, entry_id=entry["id"], embed_url_base=embed_base
                )
            status = HTTPStatus.CREATED if action == "created" else HTTPStatus.OK
            self._send_json(status, {"status": action, "entry": entry, "updated_at": updated_at})
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
        except OSError as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Storage write failed: {exc}")

    def do_PATCH(self) -> None:  # noqa: N802
        if not self._check_csrf_origin():
            return
        path = urlparse(self.path).path
        entry_id = self._extract_entry_id(path)
        if entry_id is None:
            self._send_error_json(HTTPStatus.NOT_FOUND, "Not found")
            return

        try:
            payload = self._read_json_body(allow_empty=True)
        except _PayloadTooLargeError as exc:
            self._send_error_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, str(exc))
            return
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, str(exc))
            return

        mastered: bool | None = None
        unknown_patch = sorted(set(payload.keys()) - {"mastered"})
        if unknown_patch:
            joined = ", ".join(repr(k) for k in unknown_patch)
            self._send_error_json(
                HTTPStatus.BAD_REQUEST,
                f"Unknown field(s) in PATCH payload: {joined}. Allowed field: 'mastered'.",
            )
            return
        if "mastered" in payload:
            if not isinstance(payload["mastered"], bool):
                self._send_error_json(HTTPStatus.BAD_REQUEST, "'mastered' must be a boolean.")
                return
            mastered = payload["mastered"]

        embed_base = f"http://127.0.0.1:{int(self.server.server_address[1])}"
        try:
            with self.server.store_lock:
                store = log_vocab.load_store(self.server.paths.json_path)
                entry = log_vocab.set_mastered(store, entry_id, mastered)
                log_vocab.sync_outputs(self.server.paths, store)
                updated_at = store["updated_at"]
                self.server.notify_change()
                log_vocab.maybe_auto_sync_obsidian(
                    self.server.paths, store, entry_id=entry["id"], embed_url_base=embed_base
                )
            self._send_json(HTTPStatus.OK, {"entry": entry, "updated_at": updated_at})
        except KeyError as exc:
            self._send_error_json(HTTPStatus.NOT_FOUND, str(exc))
        except ValueError as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
        except OSError as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Storage write failed: {exc}")

    def do_DELETE(self) -> None:  # noqa: N802
        if not self._check_csrf_origin():
            return
        path = urlparse(self.path).path
        if path == "/api/combos" or path.startswith("/api/combos/"):
            combo_id = self._extract_entry_id(path, prefix="/api/combos/")
            if combo_id is None:
                self._send_error_json(HTTPStatus.NOT_FOUND, "Not found")
                return
            combos_path = log_vocab.combos_file(self.server.paths)
            try:
                with self.server.store_lock:
                    cstore = log_vocab.load_combos(combos_path)
                    removed = log_vocab.delete_combo(cstore, combo_id)
                    if not removed:
                        self._send_error_json(HTTPStatus.NOT_FOUND, f"Combo '{combo_id}' not found.")
                        return
                    log_vocab.save_combos(combos_path, cstore)
                    updated_at = cstore["updated_at"]
                    self.server.notify_change()
                self._send_json(HTTPStatus.OK, {"deleted": True, "id": combo_id, "updated_at": updated_at})
            except ValueError as exc:
                self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
            except OSError as exc:
                self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Storage write failed: {exc}")
            return

        if path == "/api/custom-recipes" or path.startswith("/api/custom-recipes/"):
            recipe_id = self._extract_entry_id(path, prefix="/api/custom-recipes/")
            if recipe_id is None:
                self._send_error_json(HTTPStatus.NOT_FOUND, "Not found")
                return
            recipes_path = _custom_recipes_path(self.server.paths)
            try:
                with self.server.store_lock:
                    store = log_vocab.load_custom_recipes(recipes_path)
                    removed = log_vocab.delete_custom_recipe(store, recipe_id)
                    if not removed:
                        self._send_error_json(HTTPStatus.NOT_FOUND, f"Custom recipe '{recipe_id}' not found.")
                        return
                    log_vocab.save_custom_recipes(recipes_path, store)
                    updated_at = store["updated_at"]
                    self.server.notify_change()
                self._send_json(
                    HTTPStatus.OK,
                    {"deleted": True, "id": recipe_id, "updated_at": updated_at},
                )
            except ValueError as exc:
                self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
            except OSError as exc:
                self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Storage write failed: {exc}")
            return

        entry_id = self._extract_entry_id(path)
        if entry_id is None:
            self._send_error_json(HTTPStatus.NOT_FOUND, "Not found")
            return

        embed_base = f"http://127.0.0.1:{int(self.server.server_address[1])}"
        try:
            with self.server.store_lock:
                store = log_vocab.load_store(self.server.paths.json_path)
                removed = log_vocab.delete_entry(store, entry_id)
                if not removed:
                    self._send_error_json(HTTPStatus.NOT_FOUND, f"Vocabulary entry '{entry_id}' not found.")
                    return
                log_vocab.sync_outputs(self.server.paths, store)
                updated_at = store["updated_at"]
                self.server.notify_change()
                log_vocab.maybe_auto_sync_obsidian(self.server.paths, store, embed_url_base=embed_base)
            self._send_json(
                HTTPStatus.OK,
                {"deleted": True, "id": entry_id, "updated_at": updated_at},
            )
        except ValueError as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, str(exc))
        except OSError as exc:
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, f"Storage write failed: {exc}")


def create_server(
    host: str,
    port: int,
    paths: log_vocab.StoragePaths,
    ui_path: Path | None = None,
    quiet: bool = False,
    obsidian_config: Path | None = None,
) -> VocabHTTPServer:
    """Create and bind a VocabHTTPServer instance."""
    resolved_ui = ui_path if ui_path is not None else Path(__file__).resolve().parent.parent / "ui" / "index.html"
    return VocabHTTPServer(
        (host, port),
        VocabRequestHandler,
        paths=paths,
        ui_path=resolved_ui,
        quiet=quiet,
        obsidian_config=obsidian_config,
    )


def _bind_with_fallback(
    host: str,
    port: int,
    paths: log_vocab.StoragePaths,
    ui_path: Path | None = None,
    quiet: bool = False,
    strict_port: bool = False,
    obsidian_config: Path | None = None,
) -> VocabHTTPServer:
    if port == 0 or strict_port:
        return create_server(host, port, paths, ui_path=ui_path, quiet=quiet, obsidian_config=obsidian_config)

    in_use_errnos = {
        errno.EADDRINUSE,
        getattr(errno, "WSAEADDRINUSE", 10048),
        getattr(errno, "WSAEACCES", 10013),
    }
    last_exc: OSError | None = None
    for offset in range(MAX_PORT_SCAN):
        candidate = port + offset
        try:
            server = create_server(
                host,
                candidate,
                paths,
                ui_path=ui_path,
                quiet=quiet,
                obsidian_config=obsidian_config,
            )
            if offset > 0 and not quiet:
                print(f"Port {port} busy; switched to http://{host}:{candidate}/", file=sys.stderr)
            return server
        except OSError as exc:
            if exc.errno in in_use_errnos:
                last_exc = exc
                continue
            raise
    assert last_exc is not None
    raise last_exc


def _format_server_urls(bound_host: Any, bound_port: int) -> tuple[str, str]:
    """Return (display_url, browser_open_url) handling 0.0.0.0 and IPv6 addresses cleanly."""
    host_str = str(bound_host).strip()
    display_host = f"[{host_str}]" if (":" in host_str and not host_str.startswith("[")) else host_str
    if host_str == "0.0.0.0":
        open_host = "127.0.0.1"
    elif host_str in {"::", "::1"}:
        open_host = "[::1]"
    elif ":" in host_str and not host_str.startswith("["):
        open_host = f"[{host_str}]"
    else:
        open_host = host_str
    return f"http://{display_host}:{bound_port}/", f"http://{open_host}:{bound_port}/"


def build_parser() -> argparse.ArgumentParser:
    """Build CLI argument parser for the companion dashboard server."""
    parser = argparse.ArgumentParser(
        prog="serve_ui.py",
        description="Serve the Speak-to-Learn visual companion dashboard and API.",
        allow_abbrev=False,
    )
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help=f"Bind port (default: {DEFAULT_PORT})")
    parser.add_argument("--strict-port", action="store_true", help="Fail instead of scanning consecutive ports")
    parser.add_argument("--open", action="store_true", dest="open_browser", help="Open dashboard in default browser")
    parser.add_argument("--quiet", action="store_true", help="Suppress request logs")
    parser.add_argument("--data-dir", default=None, help="Directory for vocab.json and glossary.md")
    parser.add_argument("--json-path", default=None, help="Explicit path to vocab.json")
    parser.add_argument("--md-path", default=None, help="Explicit path to glossary.md")
    parser.add_argument("--recipes-path", default=None, help="Explicit path to custom_recipes.json")
    parser.add_argument("--template", default=None, help="Explicit path to glossary Markdown template")
    parser.add_argument("--obsidian-config", default=None, help="Explicit path to Obsidian's obsidian.json")
    return parser


def main(argv: list[str] | None = None) -> int:
    log_vocab._configure_utf8_streams()
    parser = build_parser()
    args = parser.parse_args(argv)
    paths = log_vocab.resolve_paths(
        data_dir=args.data_dir,
        json_path=args.json_path,
        md_path=args.md_path,
        template_path=args.template,
        custom_recipes_path=args.recipes_path,
    )
    obs_cfg = Path(args.obsidian_config).expanduser() if args.obsidian_config else None

    server = _bind_with_fallback(
        host=args.host,
        port=args.port,
        paths=paths,
        quiet=args.quiet,
        strict_port=args.strict_port,
        obsidian_config=obs_cfg,
    )
    bound_host, bound_port = server.server_address[:2]
    url, open_url = _format_server_urls(bound_host, int(bound_port))

    if not args.quiet:
        print(f"Speak-to-Learn Companion UI running at {url}")
        print(f"JSON store : {paths.json_path}")
        print(f"Markdown   : {paths.md_path}")
        print("Press Ctrl+C to stop.")

    if args.open_browser:
        timer = threading.Timer(0.25, webbrowser.open, args=(open_url,))
        timer.daemon = True
        timer.start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        if not args.quiet:
            print("\nShutting down Speak-to-Learn UI server.")
    finally:
        server.shutdown()
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
