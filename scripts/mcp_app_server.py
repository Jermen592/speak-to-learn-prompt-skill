#!/usr/bin/env python3
"""Zero-dependency Python 3.9+ stdlib MCP App stdio server for Speak to Learn (V9.0).

Serves the offline native Antigravity MCP App UI (`ui://speak-to-learn/app.html`) for:
- Side Pane (`aux_pane`, "+" menu & auto-open beside conversation)
- Full-Page Sidebar (`global`)
- Inline chat rendering

Protocol:
- Model Context Protocol (MCP) JSON-RPC 2.0 over newline-delimited UTF-8 stdio.
- Exposes 1 model-facing entrypoint tool (`open_speak_to_learn`) and app-only state/mutation
  tools (`_meta.ui.visibility = ["app"]`, completely hidden from the AI model for 0 extra tokens).
- Strictly offline, zero third-party pip packages, zero microphone/keystroke/network access.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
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
SERVER_VERSION = "9.0.0"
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


def _resolve_html_path(explicit: str | Path | None = None) -> Path:
    if explicit is not None and str(explicit).strip():
        return Path(explicit).expanduser()
    env_override = os.environ.get("SPEAK_TO_LEARN_MCP_APP_HTML", "").strip()
    if env_override:
        return Path(env_override).expanduser()
    return DEFAULT_MCP_APP_HTML


def _load_ui_prefs(paths: log_vocab.StoragePaths) -> dict[str, Any]:
    pref_file = paths.data_dir / MCP_UI_PREFS_FILENAME
    default_prefs = {"lang": "", "theme": "auto"}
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
    if lang not in VALID_LANGS:
        lang = ""
    if theme not in VALID_THEMES:
        theme = "auto"
    return {"lang": lang, "theme": theme}


def _save_ui_prefs(paths: log_vocab.StoragePaths, *, lang: str | None = None, theme: str | None = None) -> dict[str, Any]:
    current = _load_ui_prefs(paths)
    if lang is not None:
        clean_lang = str(lang).strip()
        if clean_lang in VALID_LANGS or clean_lang == "":
            current["lang"] = clean_lang
    if theme is not None:
        clean_theme = str(theme).strip().lower()
        if clean_theme in VALID_THEMES:
            current["theme"] = clean_theme
    paths.data_dir.mkdir(parents=True, exist_ok=True)
    log_vocab.atomic_write_text(
        paths.data_dir / MCP_UI_PREFS_FILENAME,
        json.dumps(current, ensure_ascii=False, indent=2) + "\n",
    )
    return current


def _starter_recipes_payload(lang: str) -> list[dict[str, Any]]:
    norm_lang = lang if lang in VALID_LANGS else "en"
    playbooks = log_vocab.load_obsidian_playbooks()
    items: list[dict[str, Any]] = []
    for raw in log_vocab.STARTER_PROMPT_RECIPES:
        rec = dict(raw)
        cid = str(rec.get("id") or "")
        demo_type = str(rec.get("demo_type") or "before-after")
        term = str(rec.get("term") or "")
        _, has_pb, _, pb, _ = log_vocab._resolve_playbook_concept(rec, demo_type, term, norm_lang, playbooks)
        term_local = log_vocab._playbook_concept_local_term(cid, norm_lang, playbooks) if cid else ""
        spoken = str((pb.get("spoken") if has_pb else "") or rec.get("spoken_phrase") or "")
        prompt = str((pb.get("voice_1liner") if has_pb else "") or rec.get("prompt_upgrade") or "")
        explanation = str((pb.get("tldr") if has_pb else "") or rec.get("why_it_matters") or "")
        items.append(
            {
                "id": cid,
                "term": term,
                "term_local": term_local,
                "source": str(rec.get("source") or "Official"),
                "pattern_ref": str(rec.get("pattern_ref") or ""),
                "category": str(rec.get("domain") or "Prompting"),
                "demo_type": demo_type,
                "spoken_phrase": spoken,
                "plain_explanation": explanation,
                "prompt_upgrade": prompt,
                "when_to_use": str(rec.get("when_to_use") or ""),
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
    effective_lang = (
        lang if (isinstance(lang, str) and lang in VALID_LANGS) else (ui_prefs["lang"] or "en")
    )
    try:
        store = log_vocab.load_store(paths.json_path)
    except ValueError:
        store = log_vocab.empty_store()

    entries = store.get("entries") if isinstance(store.get("entries"), list) else []
    # Sort newest first by last_seen for immediate coaching relevance
    sorted_entries = sorted(
        entries,
        key=lambda item: str(item.get("last_seen") or item.get("first_seen") or ""),
        reverse=True,
    )
    mastered_count = sum(1 for e in sorted_entries if bool(e.get("mastered")))
    wins_count = sum(1 for e in sorted_entries if str(e.get("kind") or "") == "good-prompt")
    pinned_count = sum(1 for e in sorted_entries if bool(e.get("pinned")))
    xp = mastered_count * 40 + len(sorted_entries) * 20 + wins_count * 30
    level = max(1, (xp // 100) + 1)

    session = log_vocab.load_session_status(paths)
    recipes_file = log_vocab.custom_recipes_file(paths)
    custom_store = log_vocab.load_custom_recipes(recipes_file)
    custom_recipes = custom_store.get("recipes") if isinstance(custom_store.get("recipes"), list) else []

    dna = log_vocab.compute_prompt_dna(sorted_entries)
    due_ids = [str(e.get("id")) for e in log_vocab.get_due_entries(sorted_entries) if e.get("id")]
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
        "ui_prefs": ui_prefs,
        "stats": {
            "total": len(sorted_entries),
            "mastered": mastered_count,
            "unmastered": max(0, len(sorted_entries) - mastered_count),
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
        "entries": sorted_entries,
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
            "name": "app_get_state",
            "title": "Get Speak to Learn state",
            "description": "App-only: read latest local vocab, live session status, recipes, and Obsidian vaults.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "lang": {"type": "string"},
                    "include_recipes": {"type": "boolean"},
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
            "title": "Save UI language and theme preferences",
            "description": "App-only: persist UI language and theme selection server-side.",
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

    if name == "app_get_state":
        lang_arg = args.get("lang")
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else None
        include_recipes = args.get("include_recipes", True) is not False
        state = _build_full_state(paths, lang=lang, include_recipes=include_recipes)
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
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else "en"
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
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else "en"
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
        state["saved_entry"] = entry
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
        saved = _save_ui_prefs(
            paths,
            lang=str(lang_raw) if isinstance(lang_raw, str) else None,
            theme=str(theme_raw) if isinstance(theme_raw, str) else None,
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
        state["entry"] = updated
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
        lang = str(lang_arg).strip() if isinstance(lang_arg, str) and lang_arg.strip() in VALID_LANGS else "en"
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
