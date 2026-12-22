#!/usr/bin/env python3
"""Zero-dependency Python 3.9+ stdlib MCP App stdio server for Speak to Learn (V9.2).

Serves the offline native Antigravity MCP App UI (`ui://speak-to-learn/app.html`) for:
- Side Pane (`aux_pane`, "+" menu & auto-open beside conversation)
- Full-Page Sidebar (`global`)
- Inline chat rendering

Protocol:
- Model Context Protocol (MCP) JSON-RPC 2.0 over newline-delimited UTF-8 stdio.
- Exposes 2 model-facing tools (`open_speak_to_learn` + `log_prompt_term`) and app-only state/mutation
  tools (`_meta.ui.visibility = ["app"]`, completely hidden from the AI model for 0 extra tokens).
- Strictly offline, zero third-party pip packages, zero microphone/keystroke/network access.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import traceback
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import log_vocab  # noqa: E402

SERVER_NAME = "speak-to-learn-workbench"
SERVER_VERSION = "9.2.0"
APP_URI = "ui://speak-to-learn/app.html"
APP_MIME_TYPE = "text/html;profile=mcp-app"
DEFAULT_MCP_APP_HTML = REPO_ROOT / "ui" / "mcp_app.html"
MCP_UI_PREFS_FILENAME = "mcp_ui_prefs.json"

SUPPORTED_PROTOCOL_VERSIONS = (
    "2025-06-18",
    "2025-03-26",
    "2024-11-05",
)

VALID_VIEWS = ("coach", "composer", "dna", "atlas", "quiz", "vocab", "recipes", "obsidian")
VALID_LANGS = ("en", "zh-HK", "zh-CN", "ja", "ko", "es")
VALID_THEMES = ("auto", "storybook-day", "storybook-night", "storybook-minimal", "spatial", "swiss")
VALID_CADENCES = ("smart", "every", "quiet")


def _resolve_html_path(explicit: str | Path | None = None) -> Path:
    if explicit is not None and str(explicit).strip():
        return Path(explicit).expanduser()
    env_override = os.environ.get("SPEAK_TO_LEARN_MCP_APP_HTML", "").strip()
    if env_override:
        return Path(env_override).expanduser()
    return DEFAULT_MCP_APP_HTML


def _compute_state_rev(paths: log_vocab.StoragePaths, lang: str | None = None) -> str:
    """Fast stat()-only revision signature so idle 2.5s MCP polls skip JSON parsing & DNA recompute."""
    targets = (
        paths.json_path,
        log_vocab.combos_file(paths),
        log_vocab.custom_recipes_file(paths),
        log_vocab.session_file(paths),
        paths.data_dir / MCP_UI_PREFS_FILENAME,
        log_vocab.obsidian_prefs_file(paths),
    )
    parts: list[str] = [str(lang or "")]
    for p in targets:
        try:
            st = p.stat()
            parts.append(f"{st.st_mtime_ns}:{st.st_size}")
        except OSError:
            parts.append("0:0")
    return hashlib.sha1("|".join(parts).encode("utf-8")).hexdigest()[:16]


def _load_ui_prefs(paths: log_vocab.StoragePaths) -> dict[str, Any]:
    pref_file = paths.data_dir / MCP_UI_PREFS_FILENAME
    default_prefs = {"lang": "", "theme": "auto", "cadence": "smart"}
    if not pref_file.is_file():
        return default_prefs
    try:
        parsed = json.loads(pref_file.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return default_prefs
    if not isinstance(parsed, dict):
        return default_prefs
    lang = str(parsed.get("lang") or "").strip()
    theme = str(parsed.get("theme") or "auto").strip().lower()
    cadence = str(parsed.get("cadence") or "smart").strip().lower()
    if lang not in VALID_LANGS:
        lang = ""
    if theme not in VALID_THEMES:
        theme = "auto"
    if cadence not in VALID_CADENCES:
        cadence = "smart"
    return {"lang": lang, "theme": theme, "cadence": cadence}


def _save_ui_prefs(
    paths: log_vocab.StoragePaths,
    *,
    lang: str | None = None,
    theme: str | None = None,
    cadence: str | None = None,
) -> dict[str, Any]:
    current = _load_ui_prefs(paths)
    if lang is not None:
        clean_lang = str(lang).strip()
        if clean_lang in VALID_LANGS or clean_lang == "":
            current["lang"] = clean_lang
    if theme is not None:
        clean_theme = str(theme).strip().lower()
        if clean_theme in VALID_THEMES:
            current["theme"] = clean_theme
    if cadence is not None:
        clean_cadence = str(cadence).strip().lower()
        if clean_cadence in VALID_CADENCES:
            current["cadence"] = clean_cadence
    paths.data_dir.mkdir(parents=True, exist_ok=True)
    log_vocab.atomic_write_text(
        paths.data_dir / MCP_UI_PREFS_FILENAME,
        json.dumps(current, ensure_ascii=False, indent=2) + "\n",
    )
    return current


DOMAIN_I18N: dict[str, dict[str, dict[str, str]]] = {
    "Prompting": {
        "en": {"label": "Prompting", "short": "Prompting"},
        "zh-HK": {"label": "提示詞工程", "short": "提示詞"},
        "zh-CN": {"label": "提示词工程", "short": "提示词"},
        "ja": {"label": "プロンプト設計", "short": "プロンプト"},
        "ko": {"label": "프롬프트 설계", "short": "프롬프트"},
        "es": {"label": "Ingeniería de Prompts", "short": "Prompts"},
    },
    "AI Architecture": {
        "en": {"label": "AI Architecture", "short": "AI Arch"},
        "zh-HK": {"label": "AI 架構與記憶", "short": "AI 架構"},
        "zh-CN": {"label": "AI 架构与记忆", "short": "AI 架构"},
        "ja": {"label": "AI アーキテクチャ", "short": "AI 構造"},
        "ko": {"label": "AI 아키텍처", "short": "AI 구조"},
        "es": {"label": "Arquitectura IA", "short": "Arq. IA"},
    },
    "Agents & Tools": {
        "en": {"label": "Agents & Tools", "short": "Agents"},
        "zh-HK": {"label": "代理與工具安全", "short": "代理工具"},
        "zh-CN": {"label": "智能体与工具", "short": "智能体"},
        "ja": {"label": "エージェントとツール", "short": "エージェント"},
        "ko": {"label": "에이전트 & 도구", "short": "에이전트"},
        "es": {"label": "Agentes y Herramientas", "short": "Agentes"},
    },
    "UI / Visual": {
        "en": {"label": "UI / Visual", "short": "UI/Visual"},
        "zh-HK": {"label": "介面與視覺設計", "short": "介面視覺"},
        "zh-CN": {"label": "界面与视觉设计", "short": "界面视觉"},
        "ja": {"label": "UI・ビジュアル", "short": "UI/視覚"},
        "ko": {"label": "UI / 비주얼", "short": "UI/비주얼"},
        "es": {"label": "UI / Visual", "short": "UI/Visual"},
    },
    "Layout": {
        "en": {"label": "Layout", "short": "Layout"},
        "zh-HK": {"label": "版面與空間排版", "short": "版面排版"},
        "zh-CN": {"label": "页面与空间布局", "short": "页面布局"},
        "ja": {"label": "レイアウト設計", "short": "レイアウト"},
        "ko": {"label": "레이아웃 설계", "short": "레이아웃"},
        "es": {"label": "Maquetación", "short": "Diseño"},
    },
    "Motion & UX": {
        "en": {"label": "Motion & UX", "short": "Motion/UX"},
        "zh-HK": {"label": "動效與互動體驗", "short": "動效體驗"},
        "zh-CN": {"label": "动效与交互体验", "short": "动效交互"},
        "ja": {"label": "モーション・UX", "short": "動き/UX"},
        "ko": {"label": "모션 & UX", "short": "모션/UX"},
        "es": {"label": "Movimiento y UX", "short": "Motion/UX"},
    },
    "Engineering & Perf": {
        "en": {"label": "Engineering & Perf", "short": "Eng/Perf"},
        "zh-HK": {"label": "軟件工程與效能", "short": "工程效能"},
        "zh-CN": {"label": "软件工程与性能", "short": "工程性能"},
        "ja": {"label": "エンジニアリング・性能", "short": "開発/性能"},
        "ko": {"label": "엔지니어링 & 성능", "short": "개발/성능"},
        "es": {"label": "Ingeniería y Rendimiento", "short": "Ing./Rend."},
    },
}

_GENERAL_CATEGORY_I18N: dict[str, str] = {
    "en": "General",
    "zh-HK": "通用",
    "zh-CN": "通用",
    "ja": "全般",
    "ko": "일반",
    "es": "General",
}

_SPECIAL_VISUAL_ID_MAP: dict[str, str] = {
    "xml-isolation-prefill": "delimiter",
    "xml-tag-boundaries": "delimiter",
    "xml-tag-boundaries-delimiters": "delimiter",
    "delimiter-xml-tags": "delimiter",
    "delimiter": "delimiter",
    "delimiters": "delimiter",
    "positive-constraints-delimiters": "delimiter",
    "persistent-rules-progressive-disclosure": "progressive-disclosure",
    "progressive-disclosure": "progressive-disclosure",
    "self-verification-gate": "self-verification-gate",
    "minimal-diff": "minimal-diff",
    "minimal-diff-surgical-edit": "minimal-diff",
    "surgical-minimal-diff-no-truncation": "scope-guard",
    "blast-radius-scope-guard": "scope-guard",
    "anti-ai-slop": "anti-slop-style",
    "de-ai-ify-anti-slop-audit": "anti-slop-style",
    "screenshot-to-design-tokens-json": "design-tokens",
    "design-tokens": "design-tokens",
    "dark-mode": "design-tokens",
    "anti-sycophancy-red-team": "anti-sycophancy",
    "visual-hierarchy": "hierarchy",
    "layout-shift": "layout-shift",
    "cumulative-layout-shift": "layout-shift",
    "cumulative-layout-shift-cls": "layout-shift",
    "cls": "layout-shift",
    "split-pane": "split-pane",
    "above-the-fold": "above-the-fold",
    "hero-section": "above-the-fold",
    "card-layout": "card-layout",
    "optimistic-ui": "optimistic-ui",
    "responsive-grid": "responsive-grid",
    "virtual-scrolling": "virtual-list",
    "list-virtualization": "virtual-list",
    "lazy-loading": "virtual-list",
    "plan-first-inversion-of-control": "self-verification-gate",
    "voice-to-spec-socratic-discovery": "self-verification-gate",
    "autonomous-execution-multi-agent": "tool-calling",
    "modular-patterns-read-before-edit": "tool-calling",
    "prompt-chaining": "tool-calling",
    "ptcf-framework": "system-prompt",
    "persona-role-prompting": "system-prompt",
    "negative-constraint": "system-prompt",
    "meta-prompting": "system-prompt",
    "zero-shot-prompting": "few-shot-prompting",
    "idempotency": "idempotency",
    "streaming-sse": "streaming-sse",
    "rim-lighting": "rim-lighting",
    "golden-hour-rim-light": "golden-hour-rim-light",
    "shallow-depth-of-field": "shallow-depth-of-field",
    "bokeh": "shallow-depth-of-field",
    "chiaroscuro-lighting": "chiaroscuro-lighting",
    "rembrandt-lighting": "chiaroscuro-lighting",
    "rule-of-thirds": "rule-of-thirds",
    "biophilic-design": "biophilic-design",
    "cantilever": "cantilever",
    "brutalism": "brutalism",
    "fenestration-clerestory": "fenestration-clerestory",
    "clerestory-window": "fenestration-clerestory",
    "chamfer-vs-fillet": "chamfer-vs-fillet",
    "reverb-tail": "reverb-tail",
    "sidechain-compression": "sidechain-compression",
    "foley-sound-design": "foley-sound-design",
    "cel-shading": "cel-shading",
    "coyote-time": "coyote-time",
    "squash-and-stretch": "squash-and-stretch",
    "unit-economics": "unit-economics",
    "churn-rate": "churn-rate",
    "mvp-vertical-slice": "mvp-vertical-slice",
    "indemnification": "indemnification",
    "limitation-of-liability": "limitation-of-liability",
    "value-proposition": "value-proposition",
    "pas-copywriting": "pas-copywriting",
    "correlation-vs-causation": "correlation-vs-causation",
    "confounding-variable": "correlation-vs-causation",
    "effect-size": "effect-size",
    "systematic-review": "systematic-review",
    "progressive-overload": "progressive-overload",
    "zone-2-cardio": "zone-2-cardio",
    "rpe-rate-perceived-exertion": "rpe-rate-perceived-exertion",
    "pico": "pico",
    "permissive-vs-copyleft": "oss-license",
    "copyleft-vs-permissive": "oss-license",
    "oss-license": "oss-license",
    "high-pass-filter": "eq-curve",
    "eq-curve": "eq-curve",
    "hitstop-freeze-frame": "hitstop",
    "hitstop": "hitstop",
    "ab-testing-cro": "conversion-funnel",
    "conversion-funnel": "conversion-funnel",
}

_KNOWN_BUILTIN_VISUAL_IDS: frozenset[str] = (
    (log_vocab.SUPPORTED_DEMO_TYPES - {log_vocab.DEFAULT_DEMO_TYPE})
    | frozenset(_SPECIAL_VISUAL_ID_MAP.keys())
    | frozenset(_SPECIAL_VISUAL_ID_MAP.values())
) - {log_vocab.DEFAULT_DEMO_TYPE}

_SPRITE_ALIAS_MAP: dict[str, str] = {
    "delimiter-xml-tags": "xml-tag-boundaries-delimiters",
    "delimiters-xml-tags": "xml-tag-boundaries-delimiters",
    "xml-tags": "xml-tag-boundaries-delimiters",
    "xml-tag-boundaries": "xml-tag-boundaries-delimiters",
    "xml-delimiters": "xml-tag-boundaries-delimiters",
    "xml-boundaries": "xml-tag-boundaries-delimiters",
    "xml-isolation-prefill": "xml-tag-boundaries-delimiters",
    "xml-tag-boundaries-delimiters": "xml-tag-boundaries-delimiters",
    "delimiter": "xml-tag-boundaries-delimiters",
    "delimiters": "xml-tag-boundaries-delimiters",
    "blast-radius-scope-guard": "scope-guard",
    "surgical-minimal-diff-no-truncation": "scope-guard",
    "yagni": "scope-guard",
    "anti-ai-slop": "anti-slop-style",
    "anti-ai-slop-styles": "anti-slop-style",
    "de-ai-ify-anti-slop-audit": "anti-slop-style",
    "anti-sycophancy-red-team": "anti-sycophancy",
    "red-team-critique": "anti-sycophancy",
    "devils-advocate": "anti-sycophancy",
    "visual-hierarchy": "hierarchy",
    "masonry-grid": "masonry-vs-grid",
    "cumulative-layout-shift": "masonry-vs-grid",
    "layout-shift": "masonry-vs-grid",
    "cls": "masonry-vs-grid",
    "list-virtualization": "virtual-list",
    "virtual-list-windowing": "virtual-list",
    "virtual-scrolling": "virtual-list",
    "windowing": "virtual-list",
    "chaining": "prompt-chaining",
    "chain-prompting": "prompt-chaining",
    "meta-prompt": "meta-prompting",
    "negative-constraints": "negative-constraint",
    "negative-prompting": "negative-constraint",
    "zero-shot": "zero-shot-prompting",
    "persona-prompting": "persona-role-prompting",
    "role-prompting": "persona-role-prompting",
    "role-play-prompting": "persona-role-prompting",
    "dark-theme": "dark-mode",
    "color-scheme": "dark-mode",
    "design-token": "design-tokens",
    "css-tokens": "design-tokens",
    "css-variables": "design-tokens",
    "lazy-load": "lazy-loading",
    "deferred-loading": "lazy-loading",
    "streaming": "streaming-sse",
    "sse": "streaming-sse",
    "server-sent-events": "streaming-sse",
    "token-streaming": "streaming-sse",
    "plan-first": "plan-first-inversion-of-control",
    "inversion-of-control": "plan-first-inversion-of-control",
    "bottom-sheet": "modal-vs-drawer",
    "context-rot": "context-window",
}

def _load_starter_recipe_i18n() -> dict[str, dict[str, dict[str, str]]]:
    data_path = REPO_ROOT / "references" / "starter-recipes-i18n.json"
    if not data_path.is_file():
        return {}
    try:
        parsed = json.loads(data_path.read_text(encoding="utf-8-sig"))
        return parsed if isinstance(parsed, dict) else {}
    except (OSError, ValueError):
        return {}


STARTER_RECIPE_I18N: dict[str, dict[str, dict[str, str]]] = _load_starter_recipe_i18n()


def _get_sprite_known_i18n() -> dict[str, Any]:
    try:
        import desktop_sprite  # noqa: WPS433

        known = getattr(desktop_sprite, "SPRITE_KNOWN_I18N", None)
        return known if isinstance(known, dict) else {}
    except Exception:
        return {}


def _build_atlas_term_lookup(atlas: dict[str, Any] | None) -> dict[str, dict[str, Any]]:
    lookup: dict[str, dict[str, Any]] = {}
    if not isinstance(atlas, dict):
        return lookup
    for field in atlas.get("fields", []):
        if not isinstance(field, dict):
            continue
        for term_obj in field.get("terms", []):
            if not isinstance(term_obj, dict):
                continue
            tid = str(term_obj.get("id") or "").strip().lower()
            if tid:
                lookup[tid] = term_obj
            raw_term = str(term_obj.get("term") or "").strip()
            if raw_term:
                try:
                    tslug = log_vocab.slugify(raw_term)
                except ValueError:
                    tslug = ""
                if tslug and tslug not in lookup:
                    lookup[tslug] = term_obj
                if "(" in raw_term:
                    base = raw_term.split("(", 1)[0].strip()
                    if base:
                        try:
                            bslug = log_vocab.slugify(base)
                        except ValueError:
                            bslug = ""
                        if bslug and bslug not in lookup:
                            lookup[bslug] = term_obj
    return lookup


def _localize_category(raw_category: Any, lang: str, atlas: dict[str, Any] | None = None) -> str:
    norm_lang = lang if lang in VALID_LANGS else "en"
    cat = str(raw_category or "").strip()
    if not cat or cat.lower() in ("general", "通用", "全般", "일반"):
        return _GENERAL_CATEGORY_I18N[norm_lang]

    # 1. Direct or normalized match against 7 canonical domains
    norm_dom = log_vocab.normalize_recipe_domain(cat)
    if norm_dom in DOMAIN_I18N:
        return DOMAIN_I18N[norm_dom][norm_lang]["label"]

    # 2. Reverse match against any localized label/short in DOMAIN_I18N
    cat_low = cat.lower()
    for dom_key, per_lang in DOMAIN_I18N.items():
        for obj in per_lang.values():
            if cat_low in (obj["label"].lower(), obj["short"].lower()):
                return DOMAIN_I18N[dom_key][norm_lang]["label"]

    # 3. Match against 12 Field Atlas industry names across all 6 languages
    atlas_obj = atlas if isinstance(atlas, dict) else log_vocab.load_field_atlas()
    for field in atlas_obj.get("fields", []):
        if not isinstance(field, dict):
            continue
        fid = str(field.get("id") or "").strip().lower()
        fnames = field.get("name") if isinstance(field.get("name"), dict) else {}
        if cat_low == fid or any(cat_low == str(v).strip().lower() for v in fnames.values()):
            loc_fname = str(fnames.get(norm_lang) or fnames.get("en") or cat).strip()
            return loc_fname

    # 4. Heuristic canonical domain fallback if category string is in an incompatible script
    if not log_vocab._is_text_script_compatible_for_lang(cat, norm_lang):
        mapped = log_vocab._map_entry_to_canonical_domain({"category": cat})
        if mapped and mapped in DOMAIN_I18N:
            return DOMAIN_I18N[mapped][norm_lang]["label"]

    return cat


def _strip_duplicate_term_suffix(local: str, term: str) -> str:
    """Strip redundant trailing `(Term)` / `（Term）` (case-insensitive) from `local` when it repeats `term`."""
    if not isinstance(local, str):
        return ""
    clean_local = local.strip()
    if not clean_local:
        return ""
    clean_term = (term.strip() if isinstance(term, str) else "")
    if not clean_term:
        return clean_local

    def _norm_token(val: str) -> str:
        return re.sub(r"[\s\-_]+", " ", val).strip().lower()

    norm_term = _norm_token(clean_term)
    repeat_candidates: set[str] = {norm_term, re.sub(r"\s+", " ", clean_term).strip().lower()}

    # If `term` itself carries a trailing `(Acronym)` (e.g. `Chain-of-Thought (CoT)`), match base or acronym too
    if clean_term.endswith((")", "）")):
        depth = 0
        t_open = -1
        for idx in range(len(clean_term) - 1, -1, -1):
            ch = clean_term[idx]
            if ch in (")", "）"):
                depth += 1
            elif ch in ("(", "（"):
                depth -= 1
                if depth == 0:
                    t_open = idx
                    break
        if t_open > 0:
            t_base = _norm_token(clean_term[:t_open])
            t_abbr = _norm_token(clean_term[t_open + 1 : -1])
            if t_base:
                repeat_candidates.add(t_base)
            if t_abbr:
                repeat_candidates.add(t_abbr)

    # Also match multi-part compound segments split by `&` or `/` (e.g. `Plan-First` in `Plan-First & Inversion of Control`)
    for seg in re.split(r"\s*[&/]\s*", clean_term):
        norm_seg = _norm_token(seg)
        if len(norm_seg) >= 3:
            repeat_candidates.add(norm_seg)

    cur = clean_local
    for _ in range(2):
        if not cur.endswith((")", "）")):
            break
        depth = 0
        open_idx = -1
        for idx in range(len(cur) - 1, -1, -1):
            ch = cur[idx]
            if ch in (")", "）"):
                depth += 1
            elif ch in ("(", "（"):
                depth -= 1
                if depth == 0:
                    open_idx = idx
                    break
        if open_idx <= 0:
            break
        prefix = cur[:open_idx].rstrip()
        inner = cur[open_idx + 1 : -1].strip()
        if not prefix or not inner:
            break
        if _norm_token(inner) in repeat_candidates or re.sub(r"\s+", " ", inner).strip().lower() in repeat_candidates:
            cur = prefix
        else:
            break
    return cur


def _is_builtin_visual_id(
    visual_id: str,
    atlas_lookup: dict[str, dict[str, Any]] | None = None,
) -> bool:
    vid = str(visual_id or "").strip().lower()
    if not vid or vid == log_vocab.DEFAULT_DEMO_TYPE:
        return False
    if vid in _KNOWN_BUILTIN_VISUAL_IDS:
        return True
    if atlas_lookup:
        if vid in atlas_lookup:
            return True
        for t_obj in atlas_lookup.values():
            if str(t_obj.get("visual_id") or "").strip().lower() == vid:
                return True
    return False


def _resolve_visual_id(
    entry: dict[str, Any],
    atlas_lookup: dict[str, dict[str, Any]] | None = None,
) -> str:
    explicit_vid = str(entry.get("visual_id") or "").strip()
    if explicit_vid:
        return explicit_vid

    raw_id = str(entry.get("id") or "").strip().lower()
    raw_term = str(entry.get("term") or "").strip()
    term_slug = ""
    if raw_term:
        try:
            term_slug = log_vocab.slugify(raw_term)
        except ValueError:
            term_slug = ""
    demo_type = str(entry.get("demo_type") or "").strip().lower()

    if atlas_lookup:
        for cand in (raw_id, term_slug):
            if cand and cand in atlas_lookup:
                t_obj = atlas_lookup[cand]
                vid = str(t_obj.get("visual_id") or t_obj.get("id") or "").strip()
                if vid:
                    return vid

    for cand in (raw_id, term_slug):
        if cand and cand in _SPECIAL_VISUAL_ID_MAP:
            return _SPECIAL_VISUAL_ID_MAP[cand]

    if demo_type and demo_type != log_vocab.DEFAULT_DEMO_TYPE:
        return demo_type

    if raw_term:
        inferred_dt, _ = log_vocab.infer_demo_type(raw_term, None)
        if inferred_dt and inferred_dt != log_vocab.DEFAULT_DEMO_TYPE:
            return inferred_dt

    return demo_type or raw_id or term_slug or log_vocab.DEFAULT_DEMO_TYPE


def _localize_entry_for_lang(
    entry: dict[str, Any],
    lang: str,
    playbooks: dict[str, Any] | None = None,
    atlas: dict[str, Any] | None = None,
    custom_recipes: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Attach a 6-language `localized` view onto a shallow copy of `entry` without mutating raw fields."""
    effective_lang = lang if lang in VALID_LANGS else "en"
    pb_data = playbooks if isinstance(playbooks, dict) else log_vocab.load_obsidian_playbooks()
    atlas_data = atlas if isinstance(atlas, dict) else log_vocab.load_field_atlas()
    atlas_lookup = _build_atlas_term_lookup(atlas_data)

    raw_id = str(entry.get("id") or "").strip().lower()
    raw_term = str(entry.get("term") or entry.get("id") or "").strip()
    term_slug = ""
    if raw_term:
        try:
            term_slug = log_vocab.slugify(raw_term)
        except ValueError:
            term_slug = ""
    raw_demo = str(entry.get("demo_type") or "").strip().lower()

    raw_term_local = str(entry.get("term_local") or entry.get("term_zh") or "").strip()
    spoken_list = entry.get("spoken_phrases")
    raw_spoken = str(
        (spoken_list[-1] if isinstance(spoken_list, list) and spoken_list else "")
        or entry.get("spoken_phrase")
        or ""
    ).strip()
    raw_explanation = str(entry.get("plain_explanation") or "").strip()
    raw_prompt = str(entry.get("prompt_upgrade") or "").strip()
    raw_when = str(entry.get("when_to_use") or "").strip()
    raw_category = str(entry.get("category") or "Prompting").strip() or "Prompting"

    orig_lang = log_vocab._infer_entry_orig_lang(entry)
    category_local = _localize_category(raw_category, effective_lang, atlas_data)
    visual_id = _resolve_visual_id(entry, atlas_lookup)

    cat_local = ""
    cat_spoken = ""
    cat_explanation = ""
    cat_prompt = ""
    cat_when = ""

    # 1. Exact Starter Recipe 6-lang catalog (18 official & community recipes)
    for cand in (raw_id, term_slug):
        if cand and cand in STARTER_RECIPE_I18N:
            rec_pack = STARTER_RECIPE_I18N[cand].get(effective_lang) or {}
            if isinstance(rec_pack, dict):
                cat_local = "" if effective_lang == "en" else str(rec_pack.get("local") or "").strip()
                cat_spoken = str(rec_pack.get("spoken") or "").strip()
                cat_explanation = str(rec_pack.get("whyFails") or "").strip()
                cat_prompt = str(rec_pack.get("prompt") or "").strip()
                cat_when = str(rec_pack.get("when") or "").strip()
                break

    # 2. Field Atlas 36 gateway terms (12 industries x 6 languages)
    if not (cat_spoken or cat_prompt or cat_explanation):
        for cand in (raw_id, term_slug):
            if cand and cand in atlas_lookup:
                loc_t = log_vocab._localize_atlas_term(atlas_lookup[cand], effective_lang)
                cat_local = "" if effective_lang == "en" else str(loc_t.get("local") or "").strip()
                cat_spoken = str(loc_t.get("cue") or "").strip()
                cat_explanation = str(loc_t.get("why") or "").strip()
                cat_prompt = str(loc_t.get("prompt") or "").strip()
                break

    # 3. desktop_sprite.SPRITE_KNOWN_I18N (41 concepts x 6 languages)
    sprite_known = _get_sprite_known_i18n()
    if not (cat_spoken or cat_prompt or cat_explanation):
        sprite_keys: list[str] = []
        for cand in (raw_id, term_slug):
            if not cand:
                continue
            if cand in _SPRITE_ALIAS_MAP:
                sprite_keys.append(_SPRITE_ALIAS_MAP[cand])
            elif cand.startswith("structured-output"):
                sprite_keys.append("structured-output")
            sprite_keys.append(cand)
        for sk in sprite_keys:
            if sk and sk in sprite_known and isinstance(sprite_known[sk], dict):
                sp = sprite_known[sk].get(effective_lang)
                if isinstance(sp, dict):
                    cat_local = "" if effective_lang == "en" else str(sp.get("term_local") or "").strip()
                    cat_spoken = str(sp.get("spoken_phrase") or "").strip()
                    cat_explanation = str(sp.get("plain_explanation") or "").strip()
                    cat_prompt = str(sp.get("prompt_upgrade") or "").strip()
                    break

    # 4. Extra composer concepts (minimal-diff-surgical-edit, self-verification-gate)
    if not (cat_spoken or cat_prompt or cat_explanation):
        for cand in (raw_id, term_slug):
            mapped_extra = log_vocab._COMPOSER_CONCEPT_ALIASES.get(cand, cand)
            if mapped_extra and mapped_extra in log_vocab._COMPOSER_EXTRA_I18N:
                ep = log_vocab._COMPOSER_EXTRA_I18N[mapped_extra].get(effective_lang) or {}
                cat_local = "" if effective_lang == "en" else str(ep.get("local") or "").strip()
                cat_spoken = str(ep.get("cue") or "").strip()
                cat_explanation = str(ep.get("why") or "").strip()
                cat_prompt = str(ep.get("prompt") or "").strip()
                break

    # 5. obsidian-playbooks.json (31 specific concepts x 6 languages; also supplies when_to_use)
    concept_key, has_specific, entry_matches, pb_obj, _ = log_vocab._resolve_playbook_concept(
        entry,
        raw_demo or log_vocab.DEFAULT_DEMO_TYPE,
        raw_term,
        effective_lang,
        pb_data,
    )
    if has_specific and entry_matches and isinstance(pb_obj, dict):
        if not cat_local and effective_lang != "en":
            cat_local = str(pb_obj.get("local_term") or "").strip()
        if not cat_spoken:
            cat_spoken = str(pb_obj.get("spoken_example") or "").strip()
        if not cat_explanation:
            cat_explanation = str(pb_obj.get("tldr") or "").strip()
        if not cat_prompt:
            cat_prompt = str(pb_obj.get("voice_prompt") or "").strip()
        if not cat_when:
            cat_when = str(pb_obj.get("when_to_use") or "").strip()

    # 6. User custom recipes i18n fallback (when custom_recipes list is available)
    if custom_recipes and not (cat_spoken or cat_prompt or cat_explanation):
        try:
            import desktop_sprite  # noqa: WPS433

            cr_match = desktop_sprite._match_custom_recipe_i18n(
                [k for k in (raw_id, term_slug) if k],
                effective_lang,
                custom_recipes,
            )
            if isinstance(cr_match, dict):
                cat_local = "" if effective_lang == "en" else str(cr_match.get("term_local") or "").strip()
                cat_spoken = str(cr_match.get("spoken_phrase") or "").strip()
                cat_explanation = str(cr_match.get("plain_explanation") or "").strip()
                cat_prompt = str(cr_match.get("prompt_upgrade") or "").strip()
        except Exception:
            pass

    # 7. Secondary demo_type fallback ONLY on cross-language entries with no direct ID/slug match
    if (
        orig_lang
        and orig_lang != effective_lang
        and not (cat_spoken or cat_prompt or cat_explanation)
        and raw_demo
        and raw_demo != log_vocab.DEFAULT_DEMO_TYPE
    ):
        sk_demo = _SPRITE_ALIAS_MAP.get(raw_demo, raw_demo)
        if sk_demo in sprite_known and isinstance(sprite_known[sk_demo], dict):
            sp_demo = sprite_known[sk_demo].get(effective_lang)
            if isinstance(sp_demo, dict):
                cat_spoken = str(sp_demo.get("spoken_phrase") or "").strip()
                cat_explanation = str(sp_demo.get("plain_explanation") or "").strip()
                cat_prompt = str(sp_demo.get("prompt_upgrade") or "").strip()

    if cat_local and not log_vocab._is_term_local_valid_for_lang(cat_local, effective_lang, raw_term):
        cat_local = ""

    same_lang = (not orig_lang) or (orig_lang == effective_lang)
    native_script_lang = effective_lang in ("zh-HK", "zh-CN", "ja", "ko")

    if same_lang:
        if effective_lang == "en":
            loc_term_local = (
                raw_term_local
                if log_vocab._is_term_local_valid_for_lang(raw_term_local, "en", raw_term)
                else ""
            )
        else:
            loc_term_local = (
                raw_term_local
                if log_vocab._is_term_local_valid_for_lang(raw_term_local, effective_lang, raw_term)
                else cat_local
            )

        if raw_spoken:
            if native_script_lang and not log_vocab._has_cjk_kana_hangul_chars(raw_spoken) and cat_spoken:
                loc_spoken = cat_spoken
            else:
                loc_spoken = raw_spoken
        else:
            loc_spoken = cat_spoken

        if raw_explanation:
            if native_script_lang and not log_vocab._has_cjk_kana_hangul_chars(raw_explanation) and cat_explanation:
                loc_explanation = cat_explanation
            else:
                loc_explanation = raw_explanation
        else:
            loc_explanation = cat_explanation

        if raw_prompt:
            if native_script_lang and not log_vocab._has_cjk_kana_hangul_chars(raw_prompt) and cat_prompt:
                loc_prompt = cat_prompt
            else:
                loc_prompt = raw_prompt
        else:
            loc_prompt = cat_prompt

        if raw_when:
            if native_script_lang and not log_vocab._has_cjk_kana_hangul_chars(raw_when) and cat_when:
                loc_when = cat_when
            else:
                loc_when = raw_when
        else:
            loc_when = cat_when
    else:
        loc_term_local = "" if effective_lang == "en" else cat_local
        loc_spoken = cat_spoken or raw_spoken
        loc_explanation = cat_explanation or raw_explanation
        loc_prompt = cat_prompt or raw_prompt
        loc_when = cat_when or (
            raw_when if log_vocab._is_text_script_compatible_for_lang(raw_when, effective_lang) else ""
        )

    loc_term_local = _strip_duplicate_term_suffix(loc_term_local, raw_term)
    raw_term_local_dedup = _strip_duplicate_term_suffix(raw_term_local, raw_term)

    is_localized = bool(
        (raw_term_local_dedup and loc_term_local != raw_term_local_dedup)
        or (raw_spoken and loc_spoken != raw_spoken)
        or (raw_explanation and loc_explanation != raw_explanation)
        or (raw_prompt and loc_prompt != raw_prompt)
        or (raw_when and loc_when != raw_when)
        or (orig_lang and orig_lang != effective_lang and bool(cat_local or cat_spoken or cat_explanation or cat_prompt))
    )

    demo_cfg = entry.get("demo_config") if isinstance(entry.get("demo_config"), dict) else {}
    has_visual_spec = log_vocab._sanitize_visual_spec(demo_cfg.get("visual_spec")) is not None
    raw_steps = demo_cfg.get("steps")
    steps_count = (
        sum(
            1
            for item in raw_steps
            if (isinstance(item, str) and item.strip())
            or (isinstance(item, dict) and str(item.get("label") or item.get("text") or "").strip())
        )
        if isinstance(raw_steps, list)
        else 0
    )
    has_steps_visual = steps_count >= 2
    has_custom_visual = bool(has_visual_spec or has_steps_visual)
    if has_visual_spec:
        visual_source = "custom"
    elif _is_builtin_visual_id(visual_id, atlas_lookup):
        visual_source = "builtin"
    elif has_steps_visual:
        visual_source = "custom"
    else:
        visual_source = "fallback"

    out = dict(entry)
    out["localized"] = {
        "lang": effective_lang,
        "term_local": loc_term_local,
        "spoken_phrase": loc_spoken,
        "plain_explanation": loc_explanation,
        "prompt_upgrade": loc_prompt,
        "when_to_use": loc_when,
        "category_local": category_local,
        "visual_id": visual_id,
        "has_custom_visual": has_custom_visual,
        "visual_source": visual_source,
        "is_localized": is_localized,
        "orig_lang": orig_lang,
    }
    return out


def _starter_recipes_payload(lang: str) -> list[dict[str, Any]]:
    norm_lang = lang if lang in VALID_LANGS else "en"
    playbooks = log_vocab.load_obsidian_playbooks()
    atlas = log_vocab.load_field_atlas()
    atlas_lookup = _build_atlas_term_lookup(atlas)
    items: list[dict[str, Any]] = []
    for raw in log_vocab.STARTER_PROMPT_RECIPES:
        rec = dict(raw)
        cid = str(rec.get("id") or "")
        demo_type = str(rec.get("demo_type") or "before-after")
        term = str(rec.get("term") or "")
        category = str(rec.get("domain") or "Prompting")

        rec_i18n = (STARTER_RECIPE_I18N.get(cid) or {}).get(norm_lang) or {}
        _, has_pb, matches_pb, pb, _ = log_vocab._resolve_playbook_concept(rec, demo_type, term, norm_lang, playbooks)

        if rec_i18n:
            raw_loc = "" if norm_lang == "en" else str(rec_i18n.get("local") or "").strip()
            term_local = (
                raw_loc if log_vocab._is_term_local_valid_for_lang(raw_loc, norm_lang, term) else ""
            )
            spoken = str(rec_i18n.get("spoken") or rec.get("spoken_phrase") or "")
            prompt = str(rec_i18n.get("prompt") or rec.get("prompt_upgrade") or "")
            explanation = str(rec_i18n.get("whyFails") or rec.get("why_it_matters") or "")
            when_to_use = str(rec_i18n.get("when") or rec.get("when_to_use") or "")
        else:
            term_local = (
                ""
                if norm_lang == "en"
                else (str(pb.get("local_term") or "").strip() if (has_pb and matches_pb) else "")
            )
            spoken = str((pb.get("spoken_example") if (has_pb and matches_pb) else "") or rec.get("spoken_phrase") or "")
            prompt = str((pb.get("voice_prompt") if (has_pb and matches_pb) else "") or rec.get("prompt_upgrade") or "")
            explanation = str((pb.get("tldr") if (has_pb and matches_pb) else "") or rec.get("why_it_matters") or "")
            when_to_use = str((pb.get("when_to_use") if (has_pb and matches_pb) else "") or rec.get("when_to_use") or "")

        term_local = _strip_duplicate_term_suffix(term_local, term)
        visual_id = _resolve_visual_id({"id": cid, "term": term, "demo_type": demo_type}, atlas_lookup)
        items.append(
            {
                "id": cid,
                "term": term,
                "term_local": term_local,
                "source": str(rec.get("source") or "Official"),
                "pattern_ref": str(rec.get("pattern_ref") or ""),
                "category": category,
                "category_local": _localize_category(category, norm_lang, atlas),
                "demo_type": demo_type,
                "visual_id": visual_id,
                "spoken_phrase": spoken,
                "plain_explanation": explanation,
                "prompt_upgrade": prompt,
                "when_to_use": when_to_use,
            }
        )
    return items


def _build_full_state(
    paths: log_vocab.StoragePaths,
    *,
    lang: str | None = None,
    view: str | None = None,
    term_id: str | None = None,
    include_recipes: bool = True,
) -> dict[str, Any]:
    ui_prefs = _load_ui_prefs(paths)
    if isinstance(lang, str) and lang in VALID_LANGS:
        effective_lang = lang
        lang_source = "arg"
    elif ui_prefs.get("lang") in VALID_LANGS and ui_prefs.get("lang"):
        effective_lang = str(ui_prefs["lang"])
        lang_source = "prefs"
    else:
        effective_lang = "en"
        lang_source = "default"

    try:
        store = log_vocab.load_store(paths.json_path)
    except ValueError:
        store = log_vocab.empty_store()

    entries = store.get("entries") if isinstance(store.get("entries"), list) else []
    # Sort newest first by last_seen for immediate coaching relevance
    sorted_raw_entries = sorted(
        entries,
        key=lambda item: str(item.get("last_seen") or item.get("first_seen") or ""),
        reverse=True,
    )

    session = log_vocab.load_session_status(paths)
    recipes_file = log_vocab.custom_recipes_file(paths)
    custom_store = log_vocab.load_custom_recipes(recipes_file)
    custom_recipes = custom_store.get("recipes") if isinstance(custom_store.get("recipes"), list) else []

    playbooks = log_vocab.load_obsidian_playbooks()
    atlas = log_vocab.load_field_atlas()
    localized_entries = [
        _localize_entry_for_lang(e, effective_lang, playbooks, atlas, custom_recipes)
        for e in sorted_raw_entries
        if isinstance(e, dict)
    ]
    localized_by_id = {str(e.get("id") or ""): e for e in localized_entries if e.get("id")}

    mastered_count = sum(1 for e in localized_entries if bool(e.get("mastered")))
    wins_count = sum(1 for e in localized_entries if str(e.get("kind") or "") == "good-prompt")
    pinned_count = sum(1 for e in localized_entries if bool(e.get("pinned")))
    xp = mastered_count * 40 + len(localized_entries) * 20 + wins_count * 30
    level = max(1, (xp // 100) + 1)

    raw_dna = log_vocab.compute_prompt_dna(sorted_raw_entries)
    dna_domains: list[dict[str, Any]] = []
    for d in raw_dna.get("domains", []):
        if not isinstance(d, dict):
            continue
        dom_name = str(d.get("domain") or "")
        dom_pack = (DOMAIN_I18N.get(dom_name) or {}).get(effective_lang) or {"label": dom_name, "short": dom_name}
        d_copy = dict(d)
        d_copy["domain_local"] = dom_pack["label"]
        d_copy["short_label"] = dom_pack["short"]
        dna_domains.append(d_copy)

    dna_blind_spots: list[dict[str, Any]] = []
    for spot in raw_dna.get("blind_spots", []):
        if not isinstance(spot, dict):
            continue
        s_copy = dict(spot)
        sid = str(s_copy.get("id") or "")
        loc_entry = localized_by_id.get(sid)
        loc_meta = loc_entry.get("localized") if isinstance(loc_entry, dict) else None
        spot_term = str(s_copy.get("term") or "")
        if isinstance(loc_meta, dict):
            s_copy["term_local"] = _strip_duplicate_term_suffix(str(loc_meta.get("term_local") or ""), spot_term)
            s_copy["category_local"] = str(loc_meta.get("category_local") or _localize_category(s_copy.get("category"), effective_lang, atlas))
            s_copy["visual_id"] = str(loc_meta.get("visual_id") or "")
        else:
            raw_spot_local = (
                str(s_copy.get("term_local") or "")
                if log_vocab._is_term_local_valid_for_lang(s_copy.get("term_local"), effective_lang, spot_term)
                else ""
            )
            s_copy["term_local"] = _strip_duplicate_term_suffix(raw_spot_local, spot_term)
            s_copy["category_local"] = _localize_category(s_copy.get("category"), effective_lang, atlas)
        dna_blind_spots.append(s_copy)

    weakest_raw = list(raw_dna.get("weakest_domains") or [])
    weakest_local = [
        ((DOMAIN_I18N.get(str(w)) or {}).get(effective_lang) or {"label": str(w)})["label"]
        for w in weakest_raw
    ]
    dna = dict(raw_dna)
    dna["domains"] = dna_domains
    dna["blind_spots"] = dna_blind_spots
    dna["weakest_domains_local"] = weakest_local

    due_ids = [str(e.get("id")) for e in log_vocab.get_due_entries(sorted_raw_entries) if e.get("id")]
    combos_store = log_vocab.load_combos(log_vocab.combos_file(paths))
    combos = combos_store.get("combos") if isinstance(combos_store.get("combos"), list) else []

    try:
        vaults = log_vocab.discover_obsidian_vaults()
    except Exception:
        vaults = []
    obs_prefs = log_vocab.load_obsidian_prefs(log_vocab.obsidian_prefs_file(paths))

    payload: dict[str, Any] = {
        "version": SERVER_VERSION,
        "view": view if (isinstance(view, str) and view in VALID_VIEWS) else "coach",
        "focus_term_id": str(term_id or "").strip(),
        "lang": effective_lang,
        "lang_source": lang_source,
        "ui_prefs": ui_prefs,
        "domain_i18n": DOMAIN_I18N,
        "stats": {
            "total": len(localized_entries),
            "mastered": mastered_count,
            "unmastered": max(0, len(localized_entries) - mastered_count),
            "wins": wins_count,
            "pinned": pinned_count,
            "xp": xp,
            "level": level,
            "due_count": dna["due_count"],
            "gold_foil": dna["gold_foil_count"],
            "custom_recipes": len(custom_recipes),
        },
        "dna": dna,
        "due_ids": due_ids,
        "combos": combos,
        "starter_combos": list(log_vocab.STARTER_SPELL_COMBOS),
        "entries": localized_entries,
        "session": session,
        "custom_recipes": custom_recipes,
        "obsidian_vaults": vaults,
        "obsidian_prefs": obs_prefs,
        "data_dir": str(paths.data_dir),
    }
    if include_recipes:
        payload["starter_recipes"] = _starter_recipes_payload(effective_lang)
    return payload


def _tool_definitions() -> list[dict[str, Any]]:
    open_meta = {
        "ui": {"resourceUri": APP_URI},
        "com.google.antigravity/ui": {
            "entrypoints": [
                {"type": "aux_pane", "title": "Speak to Learn", "hideFloatingComposer": True},
                {"type": "global", "title": "Speak to Learn"},
            ]
        },
    }
    app_only_meta = {"ui": {"visibility": ["app"]}}

    return [
        {
            "name": "open_speak_to_learn",
            "title": "Speak to Learn",
            "description": (
                "Open or update the native Speak to Learn side-pane workbench showing live prompt upgrades, "
                "5-second Active Recall flip quiz, interactive mini demos, 18+ official prompt recipes, "
                "and 1-click Obsidian sync."
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "view": {
                        "type": "string",
                        "enum": list(VALID_VIEWS),
                        "description": "Optional initial tab ('coach', 'composer', 'dna', 'atlas', 'quiz', 'vocab', 'recipes', 'obsidian').",
                    },
                    "term_id": {
                        "type": "string",
                        "description": "Optional vocabulary entry ID to focus in the workbench.",
                    },
                    "lang": {
                        "type": "string",
                        "enum": list(VALID_LANGS),
                        "description": "Optional UI language override.",
                    },
                },
                "additionalProperties": False,
            },
            "_meta": open_meta,
        },
        {
            "name": "log_prompt_term",
            "title": "Log prompt term or win",
            "description": (
                "Log 1 upgraded technical term or Good Prompt Win directly into local ~/.speak-to-learn/vocab.json "
                "without shell quoting or cross-workspace script path issues. Supports native JSON demo_config with "
                "declarative visual_spec (ui-card, layout-grid, flow-diagram, slider-lab, metric-compare) so brand-new "
                "concepts immediately render custom interactive UI previews in the side-pane."
            ),
            "inputSchema": {
                "type": "object",
                "properties": {
                    "term": {"type": "string", "description": "Canonical English technical term (e.g. 'Debounce', 'Neubrutalism')."},
                    "term_local": {"type": "string", "description": "Optional localized term name matching lang."},
                    "lang": {"type": "string", "enum": list(VALID_LANGS), "description": "User's active language code."},
                    "category": {"type": "string", "description": "One of the 7 canonical domains."},
                    "spoken_phrase": {"type": "string", "description": "User's everyday phrasing (zero secrets/PII)."},
                    "plain_explanation": {"type": "string", "description": "Concise explanation in user's language."},
                    "prompt_upgrade": {"type": "string", "description": "1-line copy-paste pro prompt in user's natural language."},
                    "when_to_use": {"type": "string", "description": "Short guidance on when to apply the pattern."},
                    "demo_type": {"type": "string", "description": "One of the 31 canonical demo_type IDs (or 'before-after')."},
                    "demo_config": {"type": "object", "description": "Optional structured demo config including declarative visual_spec."},
                    "tags": {"type": "array", "items": {"type": "string"}},
                    "good_prompt": {"type": "boolean", "description": "Set true for strong canonical prompt wins."},
                    "agent": {"type": "string"},
                    "model": {"type": "string"},
                    "mode": {"type": "string", "enum": ["chat", "voice"]},
                },
                "required": ["term", "spoken_phrase", "plain_explanation"],
                "additionalProperties": False,
            },
        },
        {
            "name": "app_get_state",
            "title": "Get Speak to Learn state",
            "description": "App-only: read latest local vocab, live session status, recipes, and Obsidian vaults.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "lang": {"type": "string"},
                    "include_recipes": {"type": "boolean"},
                    "since_rev": {"type": "string"},
                },
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_toggle_mastered",
            "title": "Toggle entry mastered state",
            "description": "App-only: toggle or set the mastered flag on a logged vocabulary entry.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "mastered": {"type": "boolean"},
                    "lang": {"type": "string"},
                },
                "required": ["id"],
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_delete_entry",
            "title": "Delete vocabulary entry",
            "description": "App-only: delete a logged vocabulary entry by ID.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "lang": {"type": "string"},
                },
                "required": ["id"],
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_save_recipe",
            "title": "Save custom prompt recipe",
            "description": "App-only: add or update a local custom prompt recipe.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "term": {"type": "string"},
                    "spoken": {"type": "string"},
                    "prompt": {"type": "string"},
                    "domain": {"type": "string"},
                    "explanation": {"type": "string"},
                    "lang": {"type": "string"},
                },
                "required": ["term", "spoken", "prompt"],
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_delete_recipe",
            "title": "Delete custom prompt recipe",
            "description": "App-only: delete a local custom prompt recipe by ID.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "lang": {"type": "string"},
                },
                "required": ["id"],
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_export_obsidian",
            "title": "Export notes to local Obsidian vault",
            "description": "App-only: export V5.1 active-recall notes + MOC/Canvas/Base into a local Obsidian vault.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "vault_path": {"type": "string"},
                    "folder": {"type": "string"},
                    "id": {"type": "string"},
                    "lang": {"type": "string"},
                    "include_starter_pack": {"type": "boolean"},
                },
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_save_obsidian_prefs",
            "title": "Save local Obsidian auto-sync preferences",
            "description": "App-only: update opt-in local Obsidian auto-sync preferences.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "auto_sync": {"type": "boolean"},
                    "vault_path": {"type": "string"},
                    "folder": {"type": "string"},
                    "include_starter_pack": {"type": "boolean"},
                    "lang": {"type": "string"},
                },
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_save_ui_prefs",
            "title": "Save UI language, theme, and cadence preferences",
            "description": "App-only: persist UI language, theme, and coaching cadence selection server-side.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "lang": {"type": "string"},
                    "theme": {"type": "string"},
                    "cadence": {"type": "string", "enum": list(VALID_CADENCES)},
                },
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_search_atlas",
            "title": "Search Field Atlas directory",
            "description": "App-only: filter the 12-industry Field Atlas and cross-match domain-jargon.md rows.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "group": {"type": "string"},
                    "lang": {"type": "string"},
                },
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_toggle_pinned",
            "title": "Toggle entry pinned state",
            "description": "App-only: toggle or set the pinned flag on a logged vocabulary entry.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "pinned": {"type": "boolean"},
                    "lang": {"type": "string"},
                },
                "required": ["id"],
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_log_atlas_term",
            "title": "Log discovered Atlas term",
            "description": "App-only: upsert a discovered Field Atlas term straight into vocab.json.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "term": {"type": "string"},
                    "term_local": {"type": "string"},
                    "spoken_phrase": {"type": "string"},
                    "prompt_upgrade": {"type": "string"},
                    "plain_explanation": {"type": "string"},
                    "category": {"type": "string"},
                    "lang": {"type": "string"},
                },
                "required": ["term"],
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_review_srs",
            "title": "Submit SM-2/FSRS spaced-repetition review",
            "description": "App-only: grade a logged vocabulary entry ('again', 'good', or 'easy') and schedule its next due date.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "quality": {"type": "string", "enum": list(log_vocab.VALID_SRS_QUALITIES)},
                    "lang": {"type": "string"},
                },
                "required": ["id", "quality"],
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_compose_spell",
            "title": "Compose multi-term power prompt",
            "description": "App-only: compile selected Grimoire/Recipe/Atlas term IDs and a goal into a composite power prompt.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "term_ids": {"type": "array", "items": {"type": "string"}},
                    "goal": {"type": "string"},
                    "lang": {"type": "string"},
                },
                "required": ["term_ids", "goal"],
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_save_combo",
            "title": "Save custom spell combo",
            "description": "App-only: create or update a reusable Spell Composer combo in combos.json.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "name": {"type": "string"},
                    "term_ids": {"type": "array", "items": {"type": "string"}},
                    "goal_template": {"type": "string"},
                    "lang": {"type": "string"},
                },
                "required": ["name", "term_ids"],
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_delete_combo",
            "title": "Delete custom spell combo",
            "description": "App-only: delete a saved Spell Composer combo by ID.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "lang": {"type": "string"},
                },
                "required": ["id"],
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
        {
            "name": "app_launch_desktop_sprite",
            "title": "Launch optional 3D Desktop Sprite",
            "description": "App-only: launch the optional V6.0 floating 3D Desktop Sprite on demand.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "lang": {"type": "string"},
                    "theme": {"type": "string"},
                },
                "additionalProperties": False,
            },
            "_meta": app_only_meta,
        },
    ]


def _resource_definitions() -> list[dict[str, Any]]:
    return [
        {
            "uri": APP_URI,
            "name": "Speak to Learn Workbench",
            "description": "Offline single-file native Antigravity MCP App UI for Speak to Learn (V9.0).",
            "mimeType": APP_MIME_TYPE,
            "_meta": {
                "ui": {
                    "prefersBorder": False,
                }
            },
        }
    ]


def _tool_result(text: str, structured: dict[str, Any], *, is_error: bool = False) -> dict[str, Any]:
    res: dict[str, Any] = {
        "content": [{"type": "text", "text": text}],
        "structuredContent": structured,
    }
    if is_error:
        res["isError"] = True
    return res


def handle_tool_call(
    name: str,
    arguments: dict[str, Any] | None,
    *,
    paths: log_vocab.StoragePaths,
) -> dict[str, Any]:
    args = arguments if isinstance(arguments, dict) else {}

    if name == "open_speak_to_learn":
        view = str(args.get("view") or "coach").strip()
        term_id = str(args.get("term_id") or "").strip()
        lang_arg = args.get("lang")
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else None
        # Keep trajectory CallToolResult compact (under 1 MiB) while delivering instant first paint
        state = _build_full_state(paths, lang=lang, view=view, term_id=term_id, include_recipes=False)
        stats = state["stats"]
        summary = (
            f"Speak to Learn Workbench opened ({state['view']} view): "
            f"{stats['total']} logged terms ({stats['mastered']} mastered, {stats['wins']} wins)."
        )
        return _tool_result(summary, state)

    if name == "log_prompt_term":
        term = str(args.get("term") or "").strip()
        spoken_phrase = str(args.get("spoken_phrase") or "").strip()
        plain_explanation = str(args.get("plain_explanation") or "").strip()
        if not term or not spoken_phrase or not plain_explanation:
            return _tool_result(
                "term, spoken_phrase, and plain_explanation are required.",
                {"ok": False, "error": "missing_required_fields"},
                is_error=True,
            )
        lang_raw = str(args.get("lang") or "").strip()
        effective_lang = lang_raw if lang_raw in VALID_LANGS else (_load_ui_prefs(paths).get("lang") or "en")
        raw_tags = args.get("tags")
        tags = [str(t).strip() for t in raw_tags if isinstance(t, str) and t.strip()] if isinstance(raw_tags, list) else []
        demo_cfg = args.get("demo_config") if isinstance(args.get("demo_config"), dict) else {}
        good_prompt = bool(args.get("good_prompt"))
        payload: dict[str, Any] = {
            "term": term,
            "term_local": str(args.get("term_local") or "").strip(),
            "lang": effective_lang,
            "category": str(args.get("category") or "Prompting").strip() or "Prompting",
            "spoken_phrase": spoken_phrase,
            "plain_explanation": plain_explanation,
            "prompt_upgrade": str(args.get("prompt_upgrade") or "").strip(),
            "when_to_use": str(args.get("when_to_use") or "").strip(),
            "demo_type": str(args.get("demo_type") or "").strip() or None,
            "demo_config": demo_cfg,
            "tags": tags,
            "kind": "good-prompt" if good_prompt else "upgrade",
        }
        if effective_lang in {"zh-HK", "zh-CN"} and payload["term_local"]:
            payload["term_zh"] = payload["term_local"]
        with log_vocab.storage_file_lock(paths.data_dir):
            store = log_vocab.load_store(paths.json_path)
            try:
                entry, action, _ = log_vocab.upsert_entry(store, payload)
            except ValueError as exc:
                return _tool_result(str(exc), {"ok": False, "error": "invalid_entry"}, is_error=True)
            log_vocab.sync_outputs(paths, store)
        agent_name = str(args.get("agent") or "").strip()
        model_name = str(args.get("model") or "").strip()
        mode_name = str(args.get("mode") or "").strip().lower()
        if agent_name or model_name or mode_name in {"chat", "voice"}:
            try:
                log_vocab.write_session_heartbeat(
                    paths,
                    agent=agent_name or "Antigravity",
                    model=model_name,
                    mode=mode_name if mode_name in {"chat", "voice"} else "chat",
                    source="mcp",
                    event="vocab_log",
                    skill_verified=True,
                )
            except Exception:
                pass
        ui_prefs = _load_ui_prefs(paths)
        return _tool_result(
            f"Logged {entry['id']} ({action}; cadence={ui_prefs.get('cadence', 'smart')}).",
            {
                "ok": True,
                "action": action,
                "id": entry["id"],
                "term": entry["term"],
                "demo_type": entry.get("demo_type"),
                "has_visual_spec": isinstance((entry.get("demo_config") or {}).get("visual_spec"), dict),
                "cadence": ui_prefs.get("cadence", "smart"),
            },
        )

    if name == "app_get_state":
        lang_arg = args.get("lang")
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else None
        include_recipes = args.get("include_recipes", True) is not False
        since_rev = str(args.get("since_rev") or "").strip()
        rev = _compute_state_rev(paths, lang)
        if since_rev and not include_recipes and since_rev == rev:
            return _tool_result("Unchanged.", {"unchanged": True, "rev": rev})
        state = _build_full_state(paths, lang=lang, include_recipes=include_recipes)
        state["rev"] = rev
        return _tool_result("State refreshed.", state)

    if name == "app_toggle_mastered":
        entry_id = str(args.get("id") or "").strip()
        if not entry_id:
            return _tool_result("Missing entry id.", {"ok": False, "error": "Missing entry id"}, is_error=True)
        mastered_arg = args.get("mastered") if isinstance(args.get("mastered"), bool) else None
        try:
            target = log_vocab.toggle_mastered(paths, entry_id, mastered_arg)
        except KeyError:
            return _tool_result(f"Entry not found: {entry_id}", {"ok": False, "error": "not_found"}, is_error=True)
        lang_arg = args.get("lang")
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else None
        state = _build_full_state(paths, lang=lang, include_recipes=False)
        state["updated_id"] = entry_id
        state["mastered"] = target["mastered"]
        return _tool_result(f"Updated mastered={target['mastered']} for {entry_id}.", state)

    if name == "app_toggle_pinned":
        entry_id = str(args.get("id") or "").strip()
        if not entry_id:
            return _tool_result("Missing entry id.", {"ok": False, "error": "Missing entry id"}, is_error=True)
        pinned_arg = args.get("pinned") if isinstance(args.get("pinned"), bool) else None
        try:
            target = log_vocab.toggle_pinned(paths, entry_id, pinned_arg)
        except KeyError:
            return _tool_result(f"Entry not found: {entry_id}", {"ok": False, "error": "not_found"}, is_error=True)
        lang_arg = args.get("lang")
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else None
        state = _build_full_state(paths, lang=lang, include_recipes=False)
        state["updated_id"] = entry_id
        state["pinned"] = bool(target.get("pinned"))
        return _tool_result(f"Updated pinned={state['pinned']} for {entry_id}.", state)

    if name == "app_search_atlas":
        query = str(args.get("query") or "")
        group = str(args.get("group") or "all")
        lang_arg = args.get("lang")
        lang = (
            str(lang_arg).strip()
            if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS
            else (_load_ui_prefs(paths).get("lang") or "en")
        )
        result = log_vocab.search_field_atlas(query=query, group=group, lang=lang)
        payload = {"ok": True, **result}
        return _tool_result(
            f"Found {result['matched_fields']}/{result['total_fields']} fields and {len(result['jargon_matches'])} jargon matches.",
            payload,
        )

    if name == "app_log_atlas_term":
        term = str(args.get("term") or "").strip()
        if not term:
            return _tool_result("Missing term.", {"ok": False, "error": "missing_term"}, is_error=True)
        term_local = str(args.get("term_local") or "").strip()
        spoken_phrase = str(args.get("spoken_phrase") or term).strip()
        prompt_upgrade = str(args.get("prompt_upgrade") or "").strip()
        plain_explanation = str(args.get("plain_explanation") or f"Canonical term: {term}.").strip()
        category = str(args.get("category") or "Prompting").strip() or "Prompting"
        lang_arg = args.get("lang")
        lang = (
            str(lang_arg).strip()
            if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS
            else (_load_ui_prefs(paths).get("lang") or "en")
        )
        store = log_vocab.load_store(paths.json_path)
        try:
            entry, action, _ = log_vocab.upsert_entry(
                store,
                {
                    "term": term,
                    "term_local": term_local,
                    "spoken_phrase": spoken_phrase,
                    "prompt_upgrade": prompt_upgrade,
                    "plain_explanation": plain_explanation,
                    "category": category,
                    "lang": lang,
                    "tags": ["atlas"],
                },
            )
        except ValueError as exc:
            return _tool_result(str(exc), {"ok": False, "error": "invalid_entry"}, is_error=True)
        log_vocab.sync_outputs(paths, store)
        state = _build_full_state(paths, lang=lang, include_recipes=False)
        state["saved_entry"] = next((e for e in state["entries"] if e.get("id") == entry["id"]), entry)
        state["action"] = action
        return _tool_result(f"Atlas term {action}: {entry['id']}", state)

    if name == "app_delete_entry":
        entry_id = str(args.get("id") or "").strip()
        if not entry_id:
            return _tool_result("Missing entry id.", {"ok": False, "error": "Missing entry id"}, is_error=True)
        store = log_vocab.load_store(paths.json_path)
        entries = store.get("entries", [])
        remaining = [e for e in entries if e.get("id") != entry_id]
        if len(remaining) == len(entries):
            return _tool_result(f"Entry not found: {entry_id}", {"ok": False, "error": "not_found"}, is_error=True)
        store["entries"] = remaining
        log_vocab.sync_outputs(paths, store)
        lang_arg = args.get("lang")
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else None
        state = _build_full_state(paths, lang=lang, include_recipes=False)
        state["deleted_id"] = entry_id
        return _tool_result(f"Deleted entry {entry_id}.", state)

    if name == "app_save_recipe":
        term = str(args.get("term") or "").strip()
        spoken = str(args.get("spoken") or "").strip()
        prompt = str(args.get("prompt") or "").strip()
        if not term or not spoken or not prompt:
            return _tool_result(
                "term, spoken, and prompt are required.",
                {"ok": False, "error": "missing_fields"},
                is_error=True,
            )
        recipes_file = log_vocab.custom_recipes_file(paths)
        rstore = log_vocab.load_custom_recipes(recipes_file)
        try:
            rec, action, _ = log_vocab.upsert_custom_recipe(
                rstore,
                {
                    "id": str(args.get("id") or "").strip() or None,
                    "term": term,
                    "spoken_phrase": spoken,
                    "prompt_upgrade": prompt,
                    "domain": str(args.get("domain") or "Prompting").strip() or "Prompting",
                    "why_it_matters": str(args.get("explanation") or "").strip(),
                },
            )
        except ValueError as exc:
            return _tool_result(str(exc), {"ok": False, "error": "invalid_recipe"}, is_error=True)
        log_vocab.save_custom_recipes(recipes_file, rstore)
        lang_arg = args.get("lang")
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else None
        state = _build_full_state(paths, lang=lang, include_recipes=False)
        state["saved_recipe"] = rec
        state["action"] = action
        return _tool_result(f"Recipe {action}: {rec['id']}", state)

    if name == "app_delete_recipe":
        rec_id = str(args.get("id") or "").strip()
        if not rec_id:
            return _tool_result("Missing recipe id.", {"ok": False, "error": "missing_id"}, is_error=True)
        recipes_file = log_vocab.custom_recipes_file(paths)
        rstore = log_vocab.load_custom_recipes(recipes_file)
        deleted = log_vocab.delete_custom_recipe(rstore, rec_id)
        if not deleted:
            return _tool_result(f"Recipe not found: {rec_id}", {"ok": False, "error": "not_found"}, is_error=True)
        log_vocab.save_custom_recipes(recipes_file, rstore)
        lang_arg = args.get("lang")
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else None
        state = _build_full_state(paths, lang=lang, include_recipes=False)
        state["deleted_recipe_id"] = rec_id
        return _tool_result(f"Deleted recipe {rec_id}.", state)

    if name == "app_export_obsidian":
        vault_path_raw = str(args.get("vault_path") or "").strip()
        vault_dir: Path | None = None
        if vault_path_raw:
            vault_dir = Path(vault_path_raw).expanduser()
        else:
            prefs = log_vocab.load_obsidian_prefs(log_vocab.obsidian_prefs_file(paths))
            if prefs.get("vault_path"):
                vault_dir = Path(str(prefs["vault_path"])).expanduser()
            else:
                vaults = log_vocab.discover_obsidian_vaults()
                if vaults:
                    vault_dir = Path(str(vaults[0]["path"])).expanduser()
        if vault_dir is None or not vault_dir.is_dir():
            return _tool_result(
                "No valid local Obsidian vault found. Specify a vault folder path first.",
                {"ok": False, "error": "no_vault"},
                is_error=True,
            )
        folder = str(args.get("folder") or log_vocab.DEFAULT_OBSIDIAN_FOLDER).strip() or log_vocab.DEFAULT_OBSIDIAN_FOLDER
        lang_arg = str(args.get("lang") or "en").strip()
        if lang_arg not in VALID_LANGS:
            lang_arg = "en"
        entry_id = str(args.get("id") or "").strip() or None
        include_starter = bool(args.get("include_starter_pack", False))
        store = log_vocab.load_store(paths.json_path)
        try:
            summary = log_vocab.export_to_obsidian(
                store,
                vault_dir,
                folder=folder,
                entry_id=entry_id,
                include_starter_pack=include_starter,
                lang=lang_arg,
            )
        except KeyError as exc:
            return _tool_result(str(exc), {"ok": False, "error": "not_found"}, is_error=True)
        except ValueError as exc:
            return _tool_result(str(exc), {"ok": False, "error": "invalid_export_args"}, is_error=True)
        return _tool_result(
            f"Exported {summary.get('exported_notes', 0)} note(s) to {vault_dir / folder}.",
            {"ok": True, "export": summary},
        )

    if name == "app_save_obsidian_prefs":
        prefs_file = log_vocab.obsidian_prefs_file(paths)
        current = log_vocab.load_obsidian_prefs(prefs_file)
        auto_sync = args.get("auto_sync") if isinstance(args.get("auto_sync"), bool) else bool(current.get("auto_sync"))
        vault_path = str(args.get("vault_path") if args.get("vault_path") is not None else current.get("vault_path", "")).strip()
        folder = str(args.get("folder") if args.get("folder") is not None else current.get("folder", log_vocab.DEFAULT_OBSIDIAN_FOLDER)).strip()
        include_starter = (
            bool(args["include_starter_pack"])
            if isinstance(args.get("include_starter_pack"), bool)
            else bool(current.get("include_starter_pack", True))
        )
        lang_raw = str(args.get("lang") if args.get("lang") is not None else current.get("lang", "")).strip()
        if lang_raw and lang_raw not in VALID_LANGS:
            lang_raw = ""
        saved = log_vocab.save_obsidian_prefs(
            prefs_file,
            {
                "auto_sync": auto_sync,
                "vault_path": vault_path,
                "folder": folder or log_vocab.DEFAULT_OBSIDIAN_FOLDER,
                "include_starter_pack": include_starter,
                "lang": lang_raw,
            },
        )
        return _tool_result("Saved local Obsidian sync preferences.", {"ok": True, "obsidian_prefs": saved})

    if name == "app_save_ui_prefs":
        lang_raw = args.get("lang")
        theme_raw = args.get("theme")
        cadence_raw = args.get("cadence")
        saved = _save_ui_prefs(
            paths,
            lang=str(lang_raw) if isinstance(lang_raw, str) else None,
            theme=str(theme_raw) if isinstance(theme_raw, str) else None,
            cadence=str(cadence_raw) if isinstance(cadence_raw, str) else None,
        )
        return _tool_result("Saved UI preferences.", {"ok": True, "ui_prefs": saved})

    if name == "app_review_srs":
        entry_id = str(args.get("id") or "").strip()
        quality = str(args.get("quality") or "").strip().lower()
        if not entry_id:
            return _tool_result("Missing entry id.", {"ok": False, "error": "missing_id"}, is_error=True)
        try:
            updated, _ = log_vocab.review_entry_srs(paths, entry_id, quality)
        except ValueError as exc:
            return _tool_result(str(exc), {"ok": False, "error": "invalid_quality"}, is_error=True)
        if updated is None:
            return _tool_result(f"Entry not found: {entry_id}", {"ok": False, "error": "not_found"}, is_error=True)
        lang_arg = args.get("lang")
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else None
        state = _build_full_state(paths, lang=lang, include_recipes=False)
        state["updated_id"] = entry_id
        state["entry"] = next((e for e in state["entries"] if e.get("id") == entry_id), updated)
        state["srs"] = updated.get("srs")
        state["gold_foil"] = bool((updated.get("srs") or {}).get("gold_foil"))
        return _tool_result(f"Reviewed {entry_id} ({quality}).", state)

    if name == "app_compose_spell":
        raw_ids = args.get("term_ids")
        if not isinstance(raw_ids, list) or any(not isinstance(x, str) for x in raw_ids):
            return _tool_result(
                "term_ids must be a list of strings.",
                {"ok": False, "error": "invalid_term_ids"},
                is_error=True,
            )
        goal = str(args.get("goal") or "").strip()
        lang_arg = args.get("lang")
        lang = (
            str(lang_arg).strip()
            if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS
            else (_load_ui_prefs(paths).get("lang") or "en")
        )
        try:
            store = log_vocab.load_store(paths.json_path)
            entries = store.get("entries", [])
        except ValueError:
            entries = []
        composed = log_vocab.compose_spell_prompt(entries, list(raw_ids), goal, lang=lang)
        return _tool_result(f"Composed power prompt with {len(composed['terms'])} term(s).", {"ok": True, **composed})

    if name == "app_save_combo":
        combos_path = log_vocab.combos_file(paths)
        cstore = log_vocab.load_combos(combos_path)
        try:
            combo, action = log_vocab.upsert_combo(
                cstore,
                {
                    "id": args.get("id") or "",
                    "name": args.get("name") or "",
                    "term_ids": args.get("term_ids"),
                    "goal_template": args.get("goal_template") or "",
                },
            )
        except ValueError as exc:
            return _tool_result(str(exc), {"ok": False, "error": "invalid_combo"}, is_error=True)
        log_vocab.save_combos(combos_path, cstore)
        lang_arg = args.get("lang")
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else None
        state = _build_full_state(paths, lang=lang, include_recipes=False)
        state["saved_combo"] = combo
        state["action"] = action
        return _tool_result(f"Combo {action}: {combo['id']}", state)

    if name == "app_delete_combo":
        combo_id = str(args.get("id") or "").strip()
        if not combo_id:
            return _tool_result("Missing combo id.", {"ok": False, "error": "missing_id"}, is_error=True)
        combos_path = log_vocab.combos_file(paths)
        cstore = log_vocab.load_combos(combos_path)
        if not log_vocab.delete_combo(cstore, combo_id):
            return _tool_result(f"Combo not found: {combo_id}", {"ok": False, "error": "not_found"}, is_error=True)
        log_vocab.save_combos(combos_path, cstore)
        lang_arg = args.get("lang")
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else None
        state = _build_full_state(paths, lang=lang, include_recipes=False)
        state["deleted_combo_id"] = combo_id
        return _tool_result(f"Deleted combo {combo_id}.", state)

    if name == "app_launch_desktop_sprite":
        sprite_script = SCRIPT_DIR / "desktop_sprite.py"
        if not sprite_script.is_file():
            return _tool_result("desktop_sprite.py not found.", {"ok": False, "error": "missing_script"}, is_error=True)
        cmd = [sys.executable, "-B", str(sprite_script)]
        lang_raw = str(args.get("lang") or "").strip()
        if lang_raw in VALID_LANGS:
            cmd.extend(["--lang", lang_raw])
        theme_raw = str(args.get("theme") or "").strip().lower()
        if theme_raw == "storybook-minimal":
            theme_raw = "storybook-day"
        if theme_raw in ("storybook-day", "storybook-night", "spatial", "swiss"):
            cmd.extend(["--theme", theme_raw])
        popen_kwargs: dict[str, Any] = {
            "stdin": subprocess.DEVNULL,
            "stdout": subprocess.DEVNULL,
            "stderr": subprocess.DEVNULL,
            "close_fds": True,
        }
        if os.name == "nt":
            popen_kwargs["creationflags"] = (
                getattr(subprocess, "CREATE_NO_WINDOW", 0)
                | getattr(subprocess, "DETACHED_PROCESS", 0)
                | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
            )
        else:
            popen_kwargs["start_new_session"] = True
        subprocess.Popen(cmd, **popen_kwargs)
        return _tool_result("Launched 3D Desktop Sprite.", {"ok": True, "launched": True})

    return _tool_result(f"Unknown tool: {name}", {"ok": False, "error": "unknown_tool"}, is_error=True)


class McpAppServer:
    """Minimal, spec-compliant JSON-RPC 2.0 MCP server over stdio."""

    def __init__(self, *, paths: log_vocab.StoragePaths, html_path: Path) -> None:
        self.paths = paths
        self.html_path = html_path

    def handle_message(self, msg: Any) -> dict[str, Any] | None:
        if not isinstance(msg, dict):
            return self._error(None, -32600, "Invalid Request: message must be a JSON object")

        has_id = "id" in msg
        msg_id = msg.get("id")
        method = msg.get("method")

        if not isinstance(method, str) or not method.strip():
            if not has_id:
                return None
            return self._error(msg_id, -32600, "Invalid Request: missing method")

        # Notifications omit "id" and require no JSON-RPC reply
        if not has_id or msg_id is None:
            return None

        raw_params = msg.get("params")
        if raw_params is not None and not isinstance(raw_params, dict):
            return self._error(msg_id, -32602, "Invalid params: expected an object")
        params = raw_params if isinstance(raw_params, dict) else {}

        try:
            if method == "initialize":
                req_ver = str(params.get("protocolVersion") or "").strip()
                chosen_ver = req_ver if req_ver in SUPPORTED_PROTOCOL_VERSIONS else SUPPORTED_PROTOCOL_VERSIONS[0]
                return self._ok(
                    msg_id,
                    {
                        "protocolVersion": chosen_ver,
                        "capabilities": {
                            "tools": {"listChanged": False},
                            "resources": {"subscribe": False, "listChanged": False},
                        },
                        "serverInfo": {
                            "name": SERVER_NAME,
                            "version": SERVER_VERSION,
                        },
                    },
                )

            if method == "ping":
                return self._ok(msg_id, {})

            if method == "tools/list":
                return self._ok(msg_id, {"tools": _tool_definitions()})

            if method == "tools/call":
                tool_name = params.get("name")
                if not isinstance(tool_name, str) or not tool_name.strip():
                    return self._error(msg_id, -32602, "Invalid params: 'name' must be a non-empty string")
                tool_args = params.get("arguments")
                if tool_args is not None and not isinstance(tool_args, dict):
                    return self._error(msg_id, -32602, "Invalid params: 'arguments' must be an object")
                result = handle_tool_call(tool_name.strip(), tool_args, paths=self.paths)
                return self._ok(msg_id, result)

            if method == "resources/list":
                return self._ok(msg_id, {"resources": _resource_definitions()})

            if method == "resources/templates/list":
                return self._ok(msg_id, {"resourceTemplates": []})

            if method == "resources/read":
                uri = str(params.get("uri") or "").strip()
                if uri != APP_URI:
                    return self._error(msg_id, -32002, f"Resource not found: {uri}")
                if not self.html_path.is_file():
                    return self._error(msg_id, -32603, f"MCP App HTML missing: {self.html_path}")
                html_text = self.html_path.read_text(encoding="utf-8")
                return self._ok(
                    msg_id,
                    {
                        "contents": [
                            {
                                "uri": APP_URI,
                                "mimeType": APP_MIME_TYPE,
                                "text": html_text,
                                "_meta": {
                                    "ui": {
                                        "prefersBorder": False,
                                    }
                                },
                            }
                        ]
                    },
                )

            if method == "prompts/list":
                return self._ok(msg_id, {"prompts": []})

            return self._error(msg_id, -32601, f"Method not found: {method}")
        except Exception as exc:
            sys.stderr.write(f"[speak-to-learn-mcp] Error in {method}: {exc}\n{traceback.format_exc()}\n")
            sys.stderr.flush()
            return self._error(msg_id, -32603, f"Internal error: {exc}")

    @staticmethod
    def _ok(msg_id: Any, result: dict[str, Any]) -> dict[str, Any]:
        return {"jsonrpc": "2.0", "id": msg_id, "result": result}

    @staticmethod
    def _error(msg_id: Any, code: int, message: str) -> dict[str, Any]:
        return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": code, "message": message}}

    def serve_stdio(self) -> int:
        # Use binary/UTF-8 unbuffered line I/O so Windows CRLF never corrupts JSON framing
        stdin_buf = sys.stdin.buffer
        stdout_buf = sys.stdout.buffer
        while True:
            raw_line = stdin_buf.readline()
            if not raw_line:
                break
            line = raw_line.decode("utf-8", errors="replace").strip()
            if not line:
                continue
            try:
                msg = json.loads(line)
            except ValueError as exc:
                err = self._error(None, -32700, f"Parse error: {exc}")
                stdout_buf.write((json.dumps(err, ensure_ascii=False) + "\n").encode("utf-8"))
                stdout_buf.flush()
                continue
            if not isinstance(msg, dict):
                err = self._error(None, -32600, "Invalid Request: message must be a JSON object")
                stdout_buf.write((json.dumps(err, ensure_ascii=False) + "\n").encode("utf-8"))
                stdout_buf.flush()
                continue
            resp = self.handle_message(msg)
            if resp is not None:
                stdout_buf.write((json.dumps(resp, ensure_ascii=False) + "\n").encode("utf-8"))
                stdout_buf.flush()
        return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mcp_app_server.py",
        description="Zero-dependency MCP App stdio server for Speak to Learn (V9.0).",
        allow_abbrev=False,
    )
    parser.add_argument("--data-dir", default=None, help="Override ~/.speak-to-learn data directory")
    parser.add_argument("--app-html", default=None, help="Override path to ui/mcp_app.html")
    parser.add_argument("--self-check", action="store_true", help="Print server metadata & exit 0")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    paths = log_vocab.resolve_paths(data_dir=args.data_dir)
    html_path = _resolve_html_path(args.app_html)
    if args.self_check:
        info = {
            "ok": html_path.is_file(),
            "server": SERVER_NAME,
            "version": SERVER_VERSION,
            "app_uri": APP_URI,
            "html_path": str(html_path),
            "html_bytes": html_path.stat().st_size if html_path.is_file() else 0,
            "tools": [t["name"] for t in _tool_definitions()],
        }
        sys.stdout.buffer.write((json.dumps(info, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
        sys.stdout.buffer.flush()
        return 0 if info["ok"] else 1
    server = McpAppServer(paths=paths, html_path=html_path)
    return server.serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
