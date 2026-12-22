#!/usr/bin/env python3
"""Opt-in metadata-only lifecycle hook for Speak-to-Learn agent & voice handshake.

Privacy Iron Rule:
- NEVER captures or persists microphone audio, keystrokes, screen data, workspace paths,
  transcript paths, or raw user prompt text (`lastUserInput` / `prompt`).
- Inspects ONLY boolean `<talker_agent_context>` presence to detect Voice Mode vs Chat Mode,
  records sanitized host/model/mode/turn metadata in `session.json`, and fails open (`{}`)
  on any malformed input or I/O error.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import log_vocab  # noqa: E402

HOOKS_TEMPLATE_PATH = SCRIPT_DIR.parent / "templates" / "antigravity-hooks.json"

_FALLBACK_HOOKS_TEMPLATE: dict[str, Any] = {
    "speak-to-learn-handshake": {
        "SessionStart": [
            {
                "type": "command",
                "command": 'python -B "<PATH_TO_SKILL>/scripts/agent_hook.py"',
                "timeout": 5,
            }
        ],
        "PreInvocation": [
            {
                "type": "command",
                "command": 'python -B "<PATH_TO_SKILL>/scripts/agent_hook.py"',
                "timeout": 5,
            }
        ],
        "Stop": [
            {
                "type": "command",
                "command": 'python -B "<PATH_TO_SKILL>/scripts/agent_hook.py"',
                "timeout": 5,
            }
        ],
    }
}


def build_parser() -> argparse.ArgumentParser:
    """Build CLI parser for opt-in lifecycle hook invocation."""
    parser = argparse.ArgumentParser(
        prog="agent_hook.py",
        description="Opt-in metadata-only lifecycle hook for speak-to-learn-prompt-skill.",
        allow_abbrev=False,
    )
    parser.add_argument("--agent", default=None, help="Override host agent name (e.g. Antigravity, Claude Code)")
    parser.add_argument("--model", default=None, help="Override model name")
    parser.add_argument("--mode", choices=["chat", "voice"], default=None, help="Override mode ('chat' or 'voice')")
    parser.add_argument("--data-dir", default=None, help="Override data directory for session.json")
    parser.add_argument(
        "--print-antigravity-hooks",
        action="store_true",
        help="Print opt-in templates/antigravity-hooks.json template and exit 0",
    )
    return parser


def _load_hooks_template_text() -> str:
    try:
        if HOOKS_TEMPLATE_PATH.is_file():
            raw = HOOKS_TEMPLATE_PATH.read_text(encoding="utf-8-sig").strip()
            if raw:
                parsed = json.loads(raw)
                if isinstance(parsed, dict):
                    return json.dumps(parsed, ensure_ascii=False, indent=2)
    except (OSError, ValueError):
        pass
    return json.dumps(_FALLBACK_HOOKS_TEMPLATE, ensure_ascii=False, indent=2)


def _safe_int(value: Any, default: int = 0) -> int:
    if isinstance(value, bool):
        return default
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _detect_voice_mode(explicit_mode: str | None, payload: dict[str, Any]) -> tuple[str, str]:
    """Detect ('voice' | 'chat', voice_channel) using ONLY boolean tag presence, discarding raw text."""
    if explicit_mode == "voice":
        return "voice", "cli-override"
    raw_last = payload.get("lastUserInput")
    has_talker_tag = isinstance(raw_last, str) and ("<talker_agent_context>" in raw_last)
    if has_talker_tag:
        return "voice", "talker"
    if explicit_mode == "chat":
        return "chat", ""
    return "chat", ""


def _read_active_cadence(paths: log_vocab.StoragePaths | None) -> str:
    if paths is None:
        return "smart"
    pref_file = paths.data_dir / "mcp_ui_prefs.json"
    if not pref_file.is_file():
        return "smart"
    try:
        parsed_prefs = json.loads(pref_file.read_text(encoding="utf-8-sig"))
        cadence = str((parsed_prefs if isinstance(parsed_prefs, dict) else {}).get("cadence") or "smart").strip().lower()
        if cadence in {"smart", "every", "quiet"}:
            return cadence
    except Exception:
        pass
    return "smart"


def _cadence_directive(cadence: str) -> str:
    if cadence == "quiet":
        return "Coaching cadence: quiet (log silently via log_prompt_term; omit inline coaching box unless user asks)."
    if cadence == "every":
        return "Coaching cadence: every (append concise coaching note on every substantive turn)."
    return "Coaching cadence: smart (skip inline box during repetitive routine debug turns; coach genuinely new concepts)."


def _build_session_start_system_message(
    status: dict[str, Any],
    paths: log_vocab.StoragePaths | None = None,
    *,
    cadence: str | None = None,
) -> str:
    host = status.get("agent") or "Antigravity"
    raw_model = status.get("model") or ""
    clean_model = status.get("display_model") or log_vocab.format_model_display_name(raw_model) or raw_model
    display = status.get("display_agent") or (f"{host} · {clean_model}" if clean_model else host)
    mode = status.get("mode") or "chat"
    model_flag = f' --model "{clean_model}"' if clean_model else ""
    msg = (
        f"[Speak-to-Learn Connected] Active host: {display} (mode: {mode}). "
        f'When logging terms with log_vocab.py add/batch, pass --agent "{host}"{model_flag} --mode {mode} '
        "(or voice when <talker_agent_context> is active). When the user asks which agent/model they are "
        "speaking to or on the first Voice Mode coaching turn, state your host + model identity clearly."
    )
    active_cadence = cadence if cadence in {"smart", "every", "quiet"} else _read_active_cadence(paths)
    if paths is not None and ((paths.data_dir / "mcp_ui_prefs.json").is_file() or cadence is not None):
        msg += " " + _cadence_directive(active_cadence)
    if paths is not None and paths.json_path.is_file():
        try:
            store = log_vocab.load_store(paths.json_path)
            dna = log_vocab.compute_prompt_dna(store.get("entries", []))
            spots = dna.get("blind_spots") if isinstance(dna.get("blind_spots"), list) else []
            if spots:
                # Privacy guard: emit ONLY canonical term IDs and English term names (never spoken_phrase/PII).
                labels = [
                    f"{s['id']} ({s['term']})" if s.get("term") else str(s["id"])
                    for s in spots[:3]
                    if s.get("id")
                ]
                if labels:
                    msg += (
                        " Active review focus (due/unmastered IDs): "
                        + ", ".join(labels)
                        + ". Reinforce naturally if relevant."
                    )
        except Exception:
            pass
    return msg


def handle_hook_payload(
    payload: dict[str, Any],
    paths: log_vocab.StoragePaths,
    *,
    agent_override: str | None = None,
    model_override: str | None = None,
    mode_override: str | None = None,
) -> dict[str, Any]:
    """Process one hook event dict and return a strict JSON response object (never raises)."""
    agy_event = payload.get("hookEventName")
    claude_event = payload.get("hook_event_name")

    is_antigravity = isinstance(agy_event, str) and bool(agy_event.strip())
    is_claude = (not is_antigravity) and isinstance(claude_event, str) and bool(claude_event.strip())
    if not is_antigravity and not is_claude:
        return {}

    event_name = str(agy_event if is_antigravity else claude_event).strip()

    # Fast-path debounce: Antigravity PreInvocation fires on every tool-loop model call (0, 1, 2...).
    if is_antigravity and event_name == "PreInvocation":
        if _safe_int(payload.get("invocationNum"), 0) > 0:
            return {}

    supported_agy = {"SessionStart", "PreInvocation", "Stop"}
    supported_claude = {"SessionStart", "UserPromptSubmit", "Stop"}
    if is_antigravity and event_name not in supported_agy:
        return {}
    if is_claude and event_name not in supported_claude:
        return {}

    default_host = "Antigravity" if is_antigravity else "Claude Code"
    agent = str(agent_override).strip() if (agent_override is not None and str(agent_override).strip()) else default_host

    raw_model = (
        model_override
        if (model_override is not None and str(model_override).strip())
        else (payload.get("modelName") if is_antigravity else payload.get("model"))
    )
    model = str(raw_model).strip() if isinstance(raw_model, str) else ""

    raw_sid = payload.get("conversationId") if is_antigravity else payload.get("session_id")
    session_id = str(raw_sid).strip() if isinstance(raw_sid, str) else ""

    existing = log_vocab.load_session_status(paths)
    active_cadence = _read_active_cadence(paths)
    prev_injected_cadence = str(existing.get("last_injected_cadence") or "").strip().lower()
    cadence_changed_mid_session = (
        is_antigravity
        and event_name == "PreInvocation"
        and (paths.data_dir / "mcp_ui_prefs.json").is_file()
        and bool(prev_injected_cadence)
        and active_cadence != prev_injected_cadence
    )

    mode, voice_channel = _detect_voice_mode(mode_override, payload)
    # Preserve voice mode within the same live session when Stop fires without lastUserInput tag
    if event_name == "Stop" and mode == "chat" and mode_override is None:
        norm_sid = log_vocab._normalize_session_id(session_id)
        if (
            existing.get("state") in {"live", "idle"}
            and existing.get("agent") == agent
            and (not norm_sid or existing.get("session_id") == norm_sid)
            and existing.get("mode") == "voice"
        ):
            mode = "voice"
            voice_channel = str(existing.get("voice_channel") or "")

    injected_cadence_to_store: str | None = None
    if is_antigravity and (event_name == "SessionStart" or cadence_changed_mid_session):
        injected_cadence_to_store = active_cadence

    status = log_vocab.write_session_heartbeat(
        paths,
        agent=agent,
        model=model,
        mode=mode,
        voice_channel=voice_channel,
        session_id=session_id,
        source="hook",
        event=event_name,
        skill_verified=True,
        last_injected_cadence=injected_cadence_to_store,
    )

    if is_antigravity and event_name == "SessionStart":
        return {
            "injectSteps": [
                {
                    "systemMessage": {
                        "systemMessage": _build_session_start_system_message(status, paths=paths, cadence=active_cadence),
                    }
                }
            ]
        }
    if cadence_changed_mid_session:
        return {
            "injectSteps": [
                {
                    "systemMessage": {
                        "systemMessage": f"[Speak-to-Learn Cadence Updated] {_cadence_directive(active_cadence)}",
                    }
                }
            ]
        }
    return {}


def main(argv: list[str] | None = None) -> int:
    log_vocab._configure_utf8_streams()
    try:
        parser = build_parser()
        args = parser.parse_args(argv)
    except SystemExit as exc:
        code = exc.code if isinstance(exc.code, int) else 0
        if code == 0:
            return 0
        print("{}")
        return 0

    if args.print_antigravity_hooks:
        print(_load_hooks_template_text())
        return 0

    try:
        raw_stdin = sys.stdin.read()
        if not raw_stdin or not raw_stdin.strip():
            print("{}")
            return 0
        parsed = json.loads(raw_stdin.lstrip("\ufeff"))
        if not isinstance(parsed, dict):
            print("{}")
            return 0
        paths = log_vocab.resolve_paths(data_dir=args.data_dir)
        result = handle_hook_payload(
            parsed,
            paths,
            agent_override=args.agent,
            model_override=args.model,
            mode_override=args.mode,
        )
        print(json.dumps(result, ensure_ascii=False))
    except Exception:
        # Fail-open guarantee: never block or crash the host agent loop.
        print("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
