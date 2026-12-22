#!/usr/bin/env python3
"""Zero-dependency floating Desktop Sprite companion for speak-to-learn-prompt-skill.

Runs an always-on-top, draggable, transparent floating mascot on Windows (and
clean frameless tool window on macOS/Linux) using only Python 3 stdlib
(`tkinter` + optional pure-stdlib `ctypes` Notification Area tray icon on
Windows). Renders 38 bundled sculptural 3D transparent `.png` mascots (plus
custom `.png`/`.gif` sprites, zero emoji stickers), a modern rounded
speech-bubble Prompt Coach card, 1-click Pause/Watch (`0` disk polling when
paused), auto-hide timer with hover/pin pause, Windows Hide-to-System-Tray, and
explicit local-only privacy guarantees (zero hooks, zero mic, zero network, zero
OS startup persistence).
"""

from __future__ import annotations

import argparse
import atexit
import ctypes
from ctypes import wintypes
from datetime import datetime
import json
import locale
import math
import os
from pathlib import Path
import queue
import random
import re
import struct
import subprocess
import sys
import threading
import time
import urllib.parse
import webbrowser
import zlib
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
ASSETS_SPRITES_DIR = SCRIPT_DIR.parent / "assets" / "sprites"
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import log_vocab  # noqa: E402

CHROMA_KEY = "#010203"
SPRITE_CANVAS_SIZE = 136
BUBBLE_WIDTH = 412
BUBBLE_MIN_HEIGHT = 240
DEFAULT_AUTO_HIDE_SEC = 25.0
CUSTOM_SPRITE_EXTS = {".png", ".gif"}
DEFAULT_WEB_URL = "http://127.0.0.1:8765/"
WPF_COMPANION_SCRIPT = SCRIPT_DIR / "desktop_companion_wpf.ps1"

BUILTIN_SPRITES: tuple[dict[str, str], ...] = (
    {"id": "woodlog", "code": "G", "name": "WoodLog Meme", "name_zh": "G · 抽象木頭波鞋怪"},
    {"id": "potato", "code": "H", "name": "MS-Paint Potato", "name_zh": "H · 靈魂手繪核突薯仔"},
    {"id": "bananafish", "code": "I", "name": "Banana-Fish", "name_zh": "I · 香蕉魚波鞋怪"},
    {"id": "paperclip", "code": "J", "name": "Cursed Paperclip", "name_zh": "J · 崩壞爆走萬字夾"},
    {"id": "clayfrog", "code": "K", "name": "Clay Frog-Goblin", "name_zh": "K · 怪誕黏土長手青蛙"},
    {"id": "toast", "code": "L", "name": "Grumpy Toast", "name_zh": "L · 暴躁雞腳多士怪"},
    {"id": "shrimp", "code": "M", "name": "Buff Shrimp", "name_zh": "M · 肌肉大蝦著靴怪"},
    {"id": "duck", "code": "N", "name": "Cursed Shades Duck", "name_zh": "N · 黑超歪嘴鴨"},
    {"id": "cactus", "code": "O", "name": "Panicked Cactus", "name_zh": "O · 尖叫爆眼仙人掌"},
    {"id": "crttv", "code": "P", "name": "Melting CRT 404", "name_zh": "P · 融化古早電視頭"},
    {"id": "moai", "code": "U", "name": "Headphone Moai", "name_zh": "U · 戴耳機黑面石像"},
    {"id": "router", "code": "AA", "name": "Nervous Wi-Fi Router", "name_zh": "AA · 焦慮長腳路由器"},
    {"id": "dumpling", "code": "Q", "name": "Sleepy Dumpling", "name_zh": "Q · 厭世死魚眼小籠包"},
    {"id": "conekick", "code": "R", "name": "Three-Eye Cone", "name_zh": "R · 三眼波鞋雪糕筒"},
    {"id": "rooster", "code": "S", "name": "Tie Rooster", "name_zh": "S · 打呔尖叫公雞"},
    {"id": "eyeocto", "code": "T", "name": "Sticky-Note Octo", "name_zh": "T · 大眼便利貼章魚"},
    {"id": "escpigeon", "code": "V", "name": "ESC Key Pigeon", "name_zh": "V · 企 ESC 鍵白鴿"},
    {"id": "cheese", "code": "W", "name": "Melting Cheese", "name_zh": "W · 融化驚恐芝士磚"},
    {"id": "muggremlin", "code": "X", "name": "Coffee Mug Gremlin", "name_zh": "X · 咖啡杯哥布林"},
    {"id": "sockpuppet", "code": "Y", "name": "Yarn Sock Puppet", "name_zh": "Y · 毛線頭襪子木偶"},
    {"id": "pigeonshark", "code": "Z", "name": "Flip-Flop Pigeonshark", "name_zh": "Z · 人字拖鯊魚尾鴿"},
    {"id": "onionknight", "code": "AB", "name": "Saucepan Onion Knight", "name_zh": "AB · 煲蓋鉛筆洋蔥騎士"},
    {"id": "croissantcrab", "code": "AC", "name": "Croissant Crab", "name_zh": "AC · 牛角包蟹怪"},
    {"id": "avocadobuff", "code": "AD", "name": "Swole Avocado", "name_zh": "AD · 爆肌黑超牛油果"},
    {"id": "keyboardfrog", "code": "AE", "name": "Ctrl+Z Frog", "name_zh": "AE · Ctrl+Z 機械鍵青蛙"},
    {"id": "toiletghost", "code": "AF", "name": "Panicked TP Roll", "name_zh": "AF · 暴走紙巾捲"},
    {"id": "floppyknight", "code": "AG", "name": "Floppy Knight", "name_zh": "AG · 磁碟騎士"},
    {"id": "noodleocto", "code": "AH", "name": "Cup-Noodle Octo", "name_zh": "AH · 觸手杯麵怪"},
    {"id": "broccolibrain", "code": "AI", "name": "Lab Broccoli", "name_zh": "AI · 實驗袍西蘭花"},
    {"id": "plungerbot", "code": "AJ", "name": "Plunger Bot", "name_zh": "AJ · 火箭靴通渠機"},
    {"id": "bobacat", "code": "AK", "name": "Boba Buddy", "name_zh": "AK · 珍珠奶茶怪"},
    {"id": "eggplantwizard", "code": "AL", "name": "Eggplant Wizard", "name_zh": "AL · 鼠標魔杖茄子"},
    {"id": "rubberduckymech", "code": "AM", "name": "PC-Mech Duck", "name_zh": "AM · 復古機甲暴躁鴨"},
    {"id": "capybaracube", "code": "AN", "name": "Chill Capybara", "name_zh": "AN · 頂柑水豚君"},
    {"id": "batteryzombie", "code": "AO", "name": "1% Battery Zombie", "name_zh": "AO · 1% 電咖啡電池"},
    {"id": "matchaslime", "code": "AP", "name": "Matcha Jelly Cube", "name_zh": "AP · 耳機抹茶啫喱"},
    {"id": "shrimprocket", "code": "AQ", "name": "Jetpack Tempura", "name_zh": "AQ · 噴射天婦羅蝦"},
    {"id": "staplerdino", "code": "AR", "name": "Stapler T-Rex", "name_zh": "AR · 釘書機暴龍"},
)
BUILTIN_SPRITE_IDS: frozenset[str] = frozenset(item["id"] for item in BUILTIN_SPRITES)

# 4-state Pixel Scholar Cat companion stored under assets/sprites/pixelcat/{idle,think,eureka,sleep}.png.
# Kept separate from BUILTIN_SPRITES so len(BUILTIN_SPRITES) remains strictly 38 for backwards compatibility.
PIXEL_SPRITES_DIR = ASSETS_SPRITES_DIR / "pixelcat"
PIXEL_COMPANION_STATES: tuple[str, ...] = ("idle", "think", "eureka", "sleep")
PIXEL_COMPANION_SPRITES: tuple[dict[str, Any], ...] = (
    {
        "id": "pixelcat",
        "code": "CAT",
        "name": "Pixel Scholar Cat",
        "name_zh": "KuroCat \u00b7 \u50cf\u7d20\u5b78\u8005\u9ed1\u8c93",
        "kind": "pixel",
        "states": {
            state: str(PIXEL_SPRITES_DIR / f"{state}.png")
            for state in PIXEL_COMPANION_STATES
        },
    },
)
PIXEL_COMPANION_IDS: frozenset[str] = frozenset(item["id"] for item in PIXEL_COMPANION_SPRITES)
SPRITE_SIZES: dict[str, int] = {"s": 84, "m": 116, "l": 148}


def normalize_sprite_size(raw_size: Any) -> str:
    """Normalize companion size token to `s`, `m`, or `l`."""
    if isinstance(raw_size, str):
        cand = raw_size.strip().lower()
        if cand in SPRITE_SIZES:
            return cand
    return "m"


# Emoji stickers were retired in V4.1 in favor of 38 sculptural 3D PNG mascots.
EMOJI_SPRITES: tuple[dict[str, str], ...] = ()
EMOJI_GLYPH_MAP: dict[str, str] = {}

BUBBLE_THEMES: dict[str, dict[str, str]] = {
    "spatial": {
        "label": "Spatial Liquid Glass",
        "bg": "#0A0F1C",
        "card": "#0F1724",
        "border": "#2B3C54",
        "card_border": "#2DD4BF",
        "shadow": "#050912",
        "header_bg": "#0F1724",
        "header_fg": "#5EEAD4",
        "accent": "#2DD4BF",
        "pill_bg": "#1B2638",
        "pill_fg": "#CBD5E1",
        "pill_hover": "#27354C",
        "ink": "#F8FAFC",
        "muted": "#94A3B8",
        "spoken_bg": "#162234",
        "spoken_fg": "#E2E8F0",
        "code_bg": "#070C15",
        "code_fg": "#F1F5F9",
        "code_border": "#223146",
        "btn_primary_bg": "#F8FAFC",
        "btn_primary_hover": "#FFFFFF",
        "btn_primary_fg": "#09090B",
        "btn_obs_bg": "#1B2638",
        "btn_obs_hover": "#27354C",
        "btn_obs_fg": "#F8FAFC",
        "btn_sec_bg": "#1B2638",
        "btn_sec_hover": "#27354C",
        "btn_sec_fg": "#F8FAFC",
        "ok_fg": "#5EEAD4",
        "err_fg": "#FCA5A5",
        "warn_fg": "#FCD34D",
    },
    "swiss": {
        "label": "Swiss Monochrome Lab",
        "bg": "#F6F7F9",
        "card": "#FFFFFF",
        "border": "#D8DCE3",
        "card_border": "#D8DCE3",
        "shadow": "#D0D5DF",
        "header_bg": "#FFFFFF",
        "header_fg": "#09090B",
        "accent": "#0052FF",
        "pill_bg": "#F1F4F8",
        "pill_fg": "#475569",
        "pill_hover": "#E4E9F2",
        "ink": "#09090B",
        "muted": "#525866",
        "spoken_bg": "#F8FAFC",
        "spoken_fg": "#334155",
        "code_bg": "#F3F5F8",
        "code_fg": "#09090B",
        "code_border": "#E2E5EB",
        "btn_primary_bg": "#0052FF",
        "btn_primary_hover": "#0041CC",
        "btn_primary_fg": "#FFFFFF",
        "btn_obs_bg": "#FFFFFF",
        "btn_obs_hover": "#F1F4F8",
        "btn_obs_fg": "#09090B",
        "btn_sec_bg": "#FFFFFF",
        "btn_sec_hover": "#F1F4F8",
        "btn_sec_fg": "#09090B",
        "ok_fg": "#047857",
        "err_fg": "#B91C1C",
        "warn_fg": "#B45309",
    },
    "storybook-day": {
        "label": "Storybook Parchment (Day)",
        "bg": "#EFE5CF",
        "card": "#FBF5E6",
        "border": "#C9B38C",
        "card_border": "#8F6A3E",
        "shadow": "#3E2B18",
        "header_bg": "#F4E9D2",
        "header_fg": "#8A4B08",
        "accent": "#B45309",
        "pill_bg": "#EDE0C4",
        "pill_fg": "#4A3520",
        "pill_hover": "#E2D1AC",
        "ink": "#2A1E14",
        "muted": "#6B533B",
        "spoken_bg": "#F3E9D4",
        "spoken_fg": "#3E2C1C",
        "code_bg": "#EFE3C8",
        "code_fg": "#24180F",
        "code_border": "#D1BC95",
        "btn_primary_bg": "#9A4A11",
        "btn_primary_hover": "#7F3B0B",
        "btn_primary_fg": "#FFFBF2",
        "btn_obs_bg": "#F3E9D4",
        "btn_obs_hover": "#E6D6B5",
        "btn_obs_fg": "#2A1E14",
        "btn_sec_bg": "#F3E9D4",
        "btn_sec_hover": "#E6D6B5",
        "btn_sec_fg": "#2A1E14",
        "ok_fg": "#166534",
        "err_fg": "#991B1B",
        "warn_fg": "#B45309",
    },
    "storybook-night": {
        "label": "Storybook Library (Night)",
        "bg": "#111522",
        "card": "#1A2033",
        "border": "#3A334D",
        "card_border": "#B88E46",
        "shadow": "#070910",
        "header_bg": "#1E253B",
        "header_fg": "#F6C86E",
        "accent": "#F0B44C",
        "pill_bg": "#272F49",
        "pill_fg": "#E6DEC8",
        "pill_hover": "#343F60",
        "ink": "#F6EFE0",
        "muted": "#AEA593",
        "spoken_bg": "#222942",
        "spoken_fg": "#E8DFCB",
        "code_bg": "#121626",
        "code_fg": "#F7EEDB",
        "code_border": "#38415E",
        "btn_primary_bg": "#E8A93E",
        "btn_primary_hover": "#F4BC59",
        "btn_primary_fg": "#1A140B",
        "btn_obs_bg": "#272F49",
        "btn_obs_hover": "#343F60",
        "btn_obs_fg": "#F6EFE0",
        "btn_sec_bg": "#272F49",
        "btn_sec_hover": "#343F60",
        "btn_sec_fg": "#F6EFE0",
        "ok_fg": "#6EE7B7",
        "err_fg": "#FCA5A5",
        "warn_fg": "#FCD34D",
    },
}

LEGACY_THEME_MAP: dict[str, str] = {
    "studio": "swiss",
    "light": "swiss",
    "dark": "spatial",
    "win95": "spatial",
}


def normalize_theme(raw_theme: Any) -> str:
    """Normalize bubble theme IDs across `spatial`, `swiss`, `storybook-day`, and `storybook-night`."""
    if not isinstance(raw_theme, str):
        return "spatial"
    cand = raw_theme.strip().lower()
    if cand in BUBBLE_THEMES:
        return cand
    if cand in LEGACY_THEME_MAP:
        return LEGACY_THEME_MAP[cand]
    return "spatial"

def _load_sprite_i18n_bundle() -> dict[str, Any]:
    bundle_path = Path(__file__).resolve().parent.parent / "references" / "sprite-i18n.json"
    if not bundle_path.is_file():
        return {}
    try:
        parsed = json.loads(bundle_path.read_text(encoding="utf-8-sig"))
        return parsed if isinstance(parsed, dict) else {}
    except (OSError, ValueError):
        return {}


_SPRITE_I18N_BUNDLE = _load_sprite_i18n_bundle()
SPRITE_I18N: dict[str, dict[str, str]] = _SPRITE_I18N_BUNDLE.get("SPRITE_I18N") or {}
SPRITE_KNOWN_I18N: dict[str, dict[str, dict[str, str]]] = _SPRITE_I18N_BUNDLE.get("SPRITE_KNOWN_I18N") or {}
SPRITE_PROMPT_UPGRADES: dict[str, dict[str, str]] = _SPRITE_I18N_BUNDLE.get("SPRITE_PROMPT_UPGRADES") or {}

for _concept_id, _lang_prompts in SPRITE_PROMPT_UPGRADES.items():
    _concept_pack = SPRITE_KNOWN_I18N.get(_concept_id)
    if not _concept_pack:
        continue
    for _lang_code, _prompt_text in _lang_prompts.items():
        if _lang_code in _concept_pack:
            _concept_pack[_lang_code]["prompt_upgrade"] = _prompt_text

NATIVE_SCRIPT_PROMPT_LANGS = frozenset({"zh-HK", "zh-CN", "ja", "ko"})


def _is_ascii_english_prompt(text: Any) -> bool:
    """True when `text` has Latin letters and zero CJK/kana/hangul (i.e. a legacy English-only prompt)."""
    raw = str(text or "")
    if not any(("a" <= ch <= "z") or ("A" <= ch <= "Z") for ch in raw):
        return False
    for ch in raw:
        code = ord(ch)
        if 0x3040 <= code <= 0x30FF or 0x3400 <= code <= 0x9FFF or 0xAC00 <= code <= 0xD7AF:
            return False
    return True


DEFAULT_PREFS: dict[str, Any] = {
    "sprite": "woodlog",
    "theme": "spatial",
    "lang": "en",
    "topmost": True,
    "paused": False,
    "x": None,
    "y": None,
    "size": "m",
    "click_through": False,
    "edge_peek": False,
}


def strip_leading_status_dot(text: Any) -> str:
    """Strip leading status circle emojis so native dot widgets never double-render dots."""
    raw = str(text or "").strip()
    while raw[:1] in {"🟢", "🟡", "⚪", "🔴", "●"}:
        raw = raw[1:].lstrip()
    return raw


def prevent_orphan_cjk_wrap(text: Any) -> str:
    """Bind short 1-2 char CJK lead words before ASCII terms with NBSP to avoid single-char orphan lines."""
    raw = str(text or "")
    if not raw or " " not in raw:
        return raw
    cjk_start = r"(?m)^([\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]{1,2}) (?=[A-Za-z0-9`/<{\[])"
    out = re.sub(cjk_start, "\\1\u00A0", raw)
    # Also handle short CJK verb connectors like `用 `, `將 `, `以 `, `請 `, `把 `, `加 ` right after punctuation/newline
    out = re.sub(
        r"([\n。；：，,]|^)(用|將|将|以|請|请|把|加|對|对|從|从) (?=[A-Za-z0-9`/<{\[])",
        "\\1\\2\u00A0",
        out,
    )
    return out


def is_legacy_emoji_sprite(sprite_id: Any) -> bool:
    """Return True when `sprite_id` refers to a retired `emoji:*` sticker."""
    return isinstance(sprite_id, str) and sprite_id.strip().lower().startswith("emoji:")


def normalize_sprite_id(
    sprite_id: Any,
    custom_sprites: list[dict[str, str]] | None = None,
) -> str:
    """Normalize any sprite identifier, migrating retired `emoji:*` IDs cleanly to `woodlog`."""
    if not isinstance(sprite_id, str):
        return DEFAULT_PREFS["sprite"]
    candidate = sprite_id.strip()
    if not candidate or is_legacy_emoji_sprite(candidate):
        return DEFAULT_PREFS["sprite"]
    if candidate in BUILTIN_SPRITE_IDS or candidate in PIXEL_COMPANION_IDS:
        return candidate
    if candidate.startswith("custom:"):
        if custom_sprites is None:
            return candidate
        allowed = {item.get("id", "") for item in custom_sprites}
        return candidate if candidate in allowed else DEFAULT_PREFS["sprite"]
    return DEFAULT_PREFS["sprite"]


def _normalize_lang_code(lang_code: Any) -> str:
    raw = str(lang_code or "").strip()
    if not raw:
        return ""
    head = raw.split(".", 1)[0].split("@", 1)[0].strip()
    low = head.lower().replace("_", "-")
    if not low or low in ("c", "posix"):
        return ""
    if low.startswith(("en", "english")):
        return "en"
    if (
        low in ("zh-hk", "zh-tw", "zh-hant", "yue", "yue-hk")
        or low.startswith(("zh-hk-", "zh-tw-", "zh-hant-", "yue-"))
        or (
            ("chinese" in low or low.startswith("zh"))
            and any(tok in low for tok in ("traditional", "taiwan", "hong kong", "macao"))
        )
    ):
        return "zh-HK"
    if (
        low in ("zh-cn", "zh-sg", "zh-hans", "zh")
        or low.startswith(("zh-cn-", "zh-sg-", "zh-hans-"))
        or "chinese" in low
    ):
        return "zh-CN"
    if low.startswith(("ja", "jp", "japanese")):
        return "ja"
    if low.startswith(("ko", "korean")):
        return "ko"
    if low.startswith(("es", "spanish")):
        return "es"
    return raw if raw in SPRITE_I18N else ""


def detect_system_lang() -> str:
    """Detect the OS UI language (`zh-HK`, `zh-CN`, `ja`, `ko`, `es`, or `en` fallback)."""
    if sys.platform == "win32":
        try:
            kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
            kernel32.GetUserDefaultUILanguage.argtypes = []
            kernel32.GetUserDefaultUILanguage.restype = ctypes.c_ushort
            lcid = int(kernel32.GetUserDefaultUILanguage())
            if lcid in (0x0C04, 0x1404, 0x0404):
                return "zh-HK"
            if lcid in (0x0804, 0x1004):
                return "zh-CN"
            if lcid == 0x0411:
                return "ja"
            if lcid == 0x0412:
                return "ko"
            if (lcid & 0x3FF) == 0x0A:
                return "es"
            if (lcid & 0x3FF) == 0x09:
                # Honor explicit POSIX override (e.g. Git Bash) if set, otherwise stay English.
                for env_key in ("LC_ALL", "LC_MESSAGES", "LANG"):
                    env_lang = _normalize_lang_code(os.environ.get(env_key))
                    if env_lang in SPRITE_I18N:
                        return env_lang
                return "en"
        except Exception:
            pass

    for env_key in ("LC_ALL", "LC_MESSAGES", "LANG"):
        raw_env = os.environ.get(env_key)
        if not raw_env:
            continue
        norm_env = _normalize_lang_code(raw_env)
        if norm_env in SPRITE_I18N:
            return norm_env
        if raw_env.strip().split(".", 1)[0].split("@", 1)[0].lower() in ("c", "posix"):
            return "en"

    try:
        loc_lang, _loc_enc = locale.getlocale()
        norm_loc = _normalize_lang_code(loc_lang)
        if norm_loc in SPRITE_I18N:
            return norm_loc
    except Exception:
        pass
    return "en"


def load_custom_recipes_list(custom_recipes_path: Path) -> list[dict[str, Any]]:
    """Safely load user custom recipes from `<data_dir>/custom_recipes.json` (`{\"recipes\": [...]}`)."""
    try:
        if not custom_recipes_path.is_file():
            return []
        payload = json.loads(custom_recipes_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, UnicodeError):
        return []
    if not isinstance(payload, dict):
        return []
    raw_recipes = payload.get("recipes")
    if not isinstance(raw_recipes, list):
        return []
    return [item for item in raw_recipes if isinstance(item, dict)]


def _has_native_script(text: Any) -> bool:
    for ch in str(text or ""):
        code = ord(ch)
        if 0x3040 <= code <= 0x30FF or 0x3400 <= code <= 0x9FFF or 0xAC00 <= code <= 0xD7AF:
            return True
    return False


def _match_custom_recipe_i18n(
    entry_keys: list[str],
    norm_target: str,
    custom_recipes: list[dict[str, Any]] | None,
) -> dict[str, str] | None:
    """Resolve localized fields from user-added custom recipes by `id` or `term` slug."""
    if not custom_recipes or not entry_keys:
        return None
    key_set = {k for k in entry_keys if k}
    if not key_set:
        return None
    for recipe in custom_recipes:
        if not isinstance(recipe, dict):
            continue
        rid = str(recipe.get("id") or "").strip().lower()
        rslug = log_vocab.slugify(str(recipe.get("term") or ""))
        if not ((rid and rid in key_set) or (rslug and rslug in key_set)):
            continue

        i18n_map = recipe.get("i18n")
        rec_loc: dict[str, Any] | None = None
        if isinstance(i18n_map, dict):
            cand = i18n_map.get(norm_target)
            if isinstance(cand, dict):
                rec_loc = cand
            else:
                for k, v in i18n_map.items():
                    if _normalize_lang_code(k) == norm_target and isinstance(v, dict):
                        rec_loc = v
                        break
        if rec_loc is not None:
            term_local = str(rec_loc.get("local") or rec_loc.get("term_local") or "").strip()
            spoken = str(rec_loc.get("spoken") or rec_loc.get("spoken_phrase") or "").strip()
            expl = str(
                rec_loc.get("whyFails")
                or rec_loc.get("why_fails")
                or rec_loc.get("explanation")
                or rec_loc.get("plain_explanation")
                or ""
            ).strip()
            prompt = str(rec_loc.get("prompt") or rec_loc.get("prompt_upgrade") or "").strip()
            if term_local or spoken or expl or prompt:
                return {
                    "term_local": term_local,
                    "spoken_phrase": spoken,
                    "plain_explanation": expl,
                    "prompt_upgrade": prompt,
                }

        top_lang = _normalize_lang_code(recipe.get("lang"))
        top_local = str(recipe.get("term_local") or "").strip()
        top_spoken = str(recipe.get("spoken") or recipe.get("spoken_phrase") or "").strip()
        top_expl = str(recipe.get("why_fails") or recipe.get("explanation") or recipe.get("plain_explanation") or "").strip()
        top_prompt = str(recipe.get("prompt_upgrade") or recipe.get("prompt") or "").strip()
        if top_lang == norm_target or (
            not top_lang
            and (
                norm_target not in NATIVE_SCRIPT_PROMPT_LANGS
                or any(_has_native_script(s) for s in (top_prompt, top_spoken, top_expl, top_local))
            )
        ):
            if top_local or top_spoken or top_expl or top_prompt:
                return {
                    "term_local": top_local,
                    "spoken_phrase": top_spoken,
                    "plain_explanation": top_expl,
                    "prompt_upgrade": top_prompt,
                }
    return None


def localize_sprite_entry(
    entry: dict[str, Any],
    target_lang: str,
    custom_recipes: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Return a display copy of `entry` localized for `target_lang` when a known mapping exists."""
    norm_target = _normalize_lang_code(target_lang) or "en"
    entry_lang = _normalize_lang_code(entry.get("lang"))
    prompt_only = False
    if entry_lang == norm_target:
        # Same language: only upgrade a legacy English-only prompt for native-script languages.
        if norm_target not in NATIVE_SCRIPT_PROMPT_LANGS or not _is_ascii_english_prompt(entry.get("prompt_upgrade")):
            return entry
        prompt_only = True

    id_low = str(entry.get("id") or "").strip().lower()
    term_slug = log_vocab.slugify(str(entry.get("term") or ""))
    demo_low = str(entry.get("demo_type") or "").strip().lower()

    alias_map = {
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
        "doom-loop": "doom-loop-breaker-handoff",
        "tooltip-vs-popover": "command-palette",
    }
    keys: list[str] = []
    for raw_k in (id_low, term_slug):
        if not raw_k:
            continue
        if raw_k in alias_map:
            keys.append(alias_map[raw_k])
        elif raw_k.startswith("structured-output"):
            keys.append("structured-output")
        keys.append(raw_k)
    if demo_low and demo_low != "before-after":
        keys.append(alias_map.get(demo_low, demo_low))

    matched: dict[str, str] | None = None
    for k in keys:
        if k and k in SPRITE_KNOWN_I18N:
            matched = SPRITE_KNOWN_I18N[k].get(norm_target)
            if matched:
                break
    if not matched and custom_recipes:
        matched = _match_custom_recipe_i18n(
            [k for k in (id_low, term_slug) if k] + keys,
            norm_target,
            custom_recipes,
        )
    if not matched:
        return entry

    localized_prompt = str(matched.get("prompt_upgrade") or "").strip()
    if prompt_only:
        if not localized_prompt:
            return entry
        if norm_target in NATIVE_SCRIPT_PROMPT_LANGS and _is_ascii_english_prompt(localized_prompt):
            return entry
        if localized_prompt == str(entry.get("prompt_upgrade") or "").strip():
            return entry
        localized = dict(entry)
        localized["prompt_upgrade"] = localized_prompt
        localized["_localized_from"] = "en-prompt"
        return localized

    localized = dict(entry)
    if matched.get("term_local"):
        localized["term_local"] = matched["term_local"]
    if matched.get("spoken_phrase"):
        localized["spoken_phrase"] = matched["spoken_phrase"]
    if matched.get("plain_explanation"):
        localized["plain_explanation"] = matched["plain_explanation"]
    if localized_prompt:
        localized["prompt_upgrade"] = localized_prompt
    localized["_localized_from"] = entry_lang or "source"
    return localized


def load_sprite_prefs(data_dir: Path) -> dict[str, Any]:
    """Load persisted sprite preferences from `<data_dir>/sprite_prefs.json`."""
    prefs = dict(DEFAULT_PREFS)
    detected_lang = detect_system_lang()
    prefs["lang"] = detected_lang
    prefs_path = data_dir / "sprite_prefs.json"
    if not prefs_path.exists():
        return prefs
    try:
        raw = json.loads(prefs_path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError):
        return prefs
    if not isinstance(raw, dict):
        return prefs
    for key in ("sprite", "theme"):
        val = raw.get(key)
        if isinstance(val, str) and val.strip():
            prefs[key] = val.strip()
    raw_lang = raw.get("lang")
    norm_lang = _normalize_lang_code(raw_lang) if isinstance(raw_lang, str) and raw_lang.strip() else ""
    prefs["lang"] = norm_lang if norm_lang in SPRITE_I18N else detected_lang
    prefs["sprite"] = normalize_sprite_id(prefs["sprite"])
    for bkey in ("topmost", "paused", "click_through", "edge_peek"):
        if isinstance(raw.get(bkey), bool):
            prefs[bkey] = raw[bkey]
    for coord in ("x", "y"):
        val = raw.get(coord)
        if isinstance(val, int) and not isinstance(val, bool):
            prefs[coord] = val
    prefs["size"] = normalize_sprite_size(raw.get("size"))
    prefs["theme"] = normalize_theme(prefs.get("theme"))
    return prefs


def save_sprite_prefs(data_dir: Path, prefs: dict[str, Any]) -> None:
    """Persist sprite preferences atomically."""
    prefs_path = data_dir / "sprite_prefs.json"
    raw_lang = prefs.get("lang")
    norm_lang = _normalize_lang_code(raw_lang) if isinstance(raw_lang, str) and raw_lang.strip() else ""
    clean = {
        "sprite": normalize_sprite_id(prefs.get("sprite")),
        "theme": normalize_theme(prefs.get("theme")),
        "lang": norm_lang if norm_lang in SPRITE_I18N else detect_system_lang(),
        "topmost": bool(prefs.get("topmost", True)),
        "paused": bool(prefs.get("paused", False)),
        "x": prefs.get("x") if isinstance(prefs.get("x"), int) and not isinstance(prefs.get("x"), bool) else None,
        "y": prefs.get("y") if isinstance(prefs.get("y"), int) and not isinstance(prefs.get("y"), bool) else None,
        "size": normalize_sprite_size(prefs.get("size")),
        "click_through": bool(prefs.get("click_through", False)),
        "edge_peek": bool(prefs.get("edge_peek", False)),
    }
    log_vocab.atomic_write_text(prefs_path, json.dumps(clean, ensure_ascii=False, indent=2) + "\n")


def discover_bundled_sprites(sprites_dir: Path | None = None) -> list[dict[str, str]]:
    """Return sorted list of bundled 3D/shaded `.png` sprites from `assets/sprites/`."""
    target = sprites_dir if sprites_dir is not None else ASSETS_SPRITES_DIR
    if not target.is_dir():
        return []
    found: list[dict[str, str]] = []
    for path in sorted(target.iterdir(), key=lambda p: p.name.lower()):
        if path.is_file() and path.suffix.lower() == ".png":
            found.append(
                {
                    "id": path.stem,
                    "name": path.stem,
                    "filename": path.name,
                    "path": str(path.resolve()),
                }
            )
    return found


def discover_custom_sprites(sprites_dir: Path) -> list[dict[str, str]]:
    """Return sorted list of custom `.png`/`.gif` sprites in `<data_dir>/sprites/`."""
    if not sprites_dir.is_dir():
        return []
    found: list[dict[str, str]] = []
    for path in sorted(sprites_dir.iterdir(), key=lambda p: p.name.lower()):
        if path.is_file() and path.suffix.lower() in CUSTOM_SPRITE_EXTS:
            found.append(
                {
                    "id": f"custom:{path.name}",
                    "name": path.stem,
                    "filename": path.name,
                    "path": str(path.resolve()),
                }
            )
    return found


def pick_random_sprite_id(
    current_id: str,
    custom_sprites: list[dict[str, str]] | None = None,
    rng: random.Random | None = None,
) -> str:
    """Pick a random sprite ID different from `current_id` across 38 built-ins and custom files."""
    pool = [item["id"] for item in BUILTIN_SPRITES]
    if custom_sprites:
        pool.extend(item["id"] for item in custom_sprites if item.get("id"))
    candidates = [sid for sid in pool if sid != current_id] or pool
    chooser = rng if rng is not None else random
    return chooser.choice(candidates)


def build_obsidian_uri(
    entry: dict[str, Any],
    folder: str = "Speak-to-Learn",
    vault_name: str = "",
    *,
    lang: str | None = None,
) -> str:
    """Build a zero-config `obsidian://new` URI for one learned vocabulary entry."""
    safe_folder = str(log_vocab.validate_obsidian_folder(folder)).replace("\\", "/")
    safe_name = log_vocab.sanitize_obsidian_filename(str(entry.get("term") or "Prompt Note"))
    note_md = log_vocab.render_obsidian_note(entry, lang=lang)
    params: list[tuple[str, str]] = [
        ("file", f"{safe_folder}/{safe_name}"),
        ("content", note_md),
    ]
    if vault_name.strip():
        params.insert(0, ("vault", vault_name.strip()))
    query = urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    return f"obsidian://new?{query}"


def _enable_windows_dpi_awareness() -> int:
    """Enable per-monitor DPI awareness on Windows before creating any Tk window."""
    if sys.platform != "win32":
        return 0
    try:
        user32 = ctypes.windll.user32  # type: ignore[attr-defined]
        user32.SetProcessDpiAwarenessContext.argtypes = [ctypes.c_void_p]
        user32.SetProcessDpiAwarenessContext.restype = wintypes.BOOL
        if user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4)):
            return 2
    except Exception:
        pass
    try:
        shcore = ctypes.windll.shcore  # type: ignore[attr-defined]
        shcore.SetProcessDpiAwareness.argtypes = [ctypes.c_int]
        shcore.SetProcessDpiAwareness.restype = ctypes.c_long
        if shcore.SetProcessDpiAwareness(2) == 0:
            return 2
    except Exception:
        pass
    try:
        user32 = ctypes.windll.user32  # type: ignore[attr-defined]
        user32.SetProcessDPIAware.argtypes = []
        user32.SetProcessDPIAware.restype = wintypes.BOOL
        if user32.SetProcessDPIAware():
            return 1
    except Exception:
        pass
    return 0


def _get_virtual_screen_bounds(screen_w: int, screen_h: int) -> tuple[int, int, int, int]:
    """Return `(min_x, min_y, max_x, max_y)` spanning the desktop across all monitors."""
    fallback_w = max(1, int(screen_w))
    fallback_h = max(1, int(screen_h))
    if sys.platform == "win32":
        try:
            user32 = ctypes.windll.user32  # type: ignore[attr-defined]
            user32.GetSystemMetrics.argtypes = [ctypes.c_int]
            user32.GetSystemMetrics.restype = ctypes.c_int
            vx = int(user32.GetSystemMetrics(76))
            vy = int(user32.GetSystemMetrics(77))
            vw = int(user32.GetSystemMetrics(78))
            vh = int(user32.GetSystemMetrics(79))
            if vw > 0 and vh > 0:
                return vx, vy, vx + vw, vy + vh
        except Exception:
            pass
    return 0, 0, fallback_w, fallback_h


def _measure_pill_width(
    text: str,
    pad_x: int = 10,
    font_obj: Any = None,
    min_width: int = 58,
) -> int:
    """Measure a pill button pixel width via `tkfont.Font.measure` with clean heuristic fallback."""
    measured: int | None = None
    if font_obj is not None:
        try:
            measured = int(math.ceil(float(font_obj.measure(text))))
        except Exception:
            measured = None
    if measured is None:
        measured = sum(11 if ord(ch) > 127 else 6 for ch in str(text))
    return max(min_width, measured + pad_x * 2)


def _truncate_utf16_tip(tip: str, max_units: int = 127) -> str:
    """Truncate tooltip text to at most `max_units` UTF-16 code units without splitting surrogates."""
    if max_units <= 0 or not tip:
        return ""
    out: list[str] = []
    units = 0
    for ch in str(tip):
        ch_units = 2 if ord(ch) > 0xFFFF else 1
        if units + ch_units > max_units:
            break
        out.append(ch)
        units += ch_units
    return "".join(out)


def compute_bubble_position(
    sprite_x: int,
    sprite_y: int,
    sprite_size: int,
    bubble_w: int,
    bubble_h: int,
    screen_w: int,
    screen_h: int,
    gap: int = 10,
    min_x: int = 0,
    min_y: int = 0,
) -> tuple[int, int]:
    """Place the speech bubble beside the sprite while staying inside screen bounds."""
    margin = 12
    left_edge = min_x + margin
    right_edge = max(left_edge, screen_w - bubble_w - margin)
    if sprite_x - gap - bubble_w >= left_edge:
        bx = sprite_x - gap - bubble_w
    elif sprite_x + sprite_size + gap + bubble_w <= screen_w - margin:
        bx = sprite_x + sprite_size + gap
    else:
        bx = max(left_edge, min(right_edge, sprite_x - bubble_w // 2))

    top_edge = min_y + margin
    bottom_edge = max(top_edge, screen_h - bubble_h - 48)
    by = sprite_y + sprite_size - bubble_h
    by = max(top_edge, min(bottom_edge, by))
    return bx, by


def build_rounded_bubble_points(
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    radius: float = 18.0,
    pointer_side: str = "right",
    pointer_y: float | None = None,
    tail_len: float = 10.0,
    tail_half_h: float = 8.0,
    steps: int = 7,
) -> list[float]:
    """Generate polygon vertices for a smooth rounded speech-bubble with an optional pointer tail."""
    max_r = max(2.0, min((x1 - x0) / 2.5, (y1 - y0) / 2.5))
    r = min(radius, max_r)
    pts: list[float] = []

    def add_arc(cx: float, cy: float, start_deg: float, end_deg: float) -> None:
        for i in range(steps + 1):
            ang = math.radians(start_deg + (end_deg - start_deg) * (i / steps))
            pts.extend((cx + math.cos(ang) * r, cy + math.sin(ang) * r))

    py = (y0 + y1) * 0.65 if pointer_y is None else pointer_y
    py = max(y0 + r + tail_half_h + 6.0, min(y1 - r - tail_half_h - 6.0, py))

    add_arc(x0 + r, y0 + r, 180.0, 270.0)
    add_arc(x1 - r, y0 + r, 270.0, 360.0)

    if pointer_side == "right" and tail_len > 0:
        pts.extend((x1, py - tail_half_h, x1 + tail_len, py, x1, py + tail_half_h))

    add_arc(x1 - r, y1 - r, 0.0, 90.0)
    add_arc(x0 + r, y1 - r, 90.0, 180.0)

    if pointer_side == "left" and tail_len > 0:
        pts.extend((x0, py + tail_half_h, x0 - tail_len, py, x0, py - tail_half_h))

    return pts


_SESSION_STATE_COLORS: dict[str, str] = {
    "live": "#22C55E",
    "idle": "#F59E0B",
    "offline": "#94A3B8",
}


def _format_agent_session_summary(status: dict[str, Any] | None, lang: str = "en") -> dict[str, Any]:
    """Format a session status dict (or summary) into localized badge and menu strings."""
    norm_lang = _normalize_lang_code(lang) or "en"
    pack = SPRITE_I18N.get(norm_lang, SPRITE_I18N["en"])
    en = SPRITE_I18N["en"]
    t = lambda key: pack.get(key, en.get(key, key))

    info = status if isinstance(status, dict) else {}
    raw_state = str(info.get("state") or "offline").strip().lower()
    state = raw_state if raw_state in _SESSION_STATE_COLORS else "offline"
    mode = "voice" if str(info.get("mode") or "").strip().lower() == "voice" else "chat"
    fmt_model = getattr(log_vocab, "format_model_display_name", lambda x: str(x or "").strip())
    agent_part = str(info.get("agent") or "").strip()
    model_part = str(info.get("display_model") or info.get("model") or "").strip()
    clean_model = fmt_model(model_part) if model_part else ""
    if agent_part and clean_model:
        display_agent = f"{agent_part} · {clean_model}"
    else:
        raw_da = str(info.get("display_agent") or agent_part or "").strip()
        if " · " in raw_da:
            da_head, da_tail = raw_da.split(" · ", 1)
            clean_tail = fmt_model(da_tail)
            display_agent = f"{da_head} · {clean_tail}" if clean_tail else da_head
        else:
            display_agent = raw_da

    if state == "live" and display_agent:
        connected = True
        color = _SESSION_STATE_COLORS["live"]
        badge_key = "agent_live_voice" if mode == "voice" else "agent_live_chat"
        badge_text = t(badge_key).format(agent=display_agent)
    elif state == "idle" and display_agent:
        connected = False
        color = _SESSION_STATE_COLORS["idle"]
        badge_text = t("agent_idle").format(agent=display_agent)
    else:
        state = "offline"
        connected = False
        color = _SESSION_STATE_COLORS["offline"]
        badge_text = t("agent_offline")

    badge_text_clean = strip_leading_status_dot(badge_text)
    menu_text = f"{t('menu_agent_prefix')}{badge_text}"
    raw_turns = info.get("turn_count", 0)
    turn_count = (
        max(0, int(raw_turns))
        if isinstance(raw_turns, (int, float)) and not isinstance(raw_turns, bool)
        else 0
    )
    raw_age = info.get("age_seconds")
    age_seconds = (
        int(raw_age)
        if isinstance(raw_age, int) and not isinstance(raw_age, bool)
        else None
    )
    return {
        "state": state,
        "connected": connected,
        "mode": mode,
        "display_agent": display_agent,
        "badge_text": badge_text,
        "badge_text_clean": badge_text_clean,
        "color": color,
        "menu_text": menu_text,
        "turn_count": turn_count,
        "age_seconds": age_seconds,
    }


def read_agent_session_summary(
    data_dir: Path | str,
    lang: str = "en",
    *,
    now: datetime | None = None,
) -> dict[str, Any]:
    """Read `<data_dir>/session.json` metadata safely and return a localized status summary."""
    paths = log_vocab.resolve_paths(data_dir=data_dir)
    status = log_vocab.load_session_status(paths, now=now)
    return _format_agent_session_summary(status, lang)


def build_tray_menu_spec(
    lang: str,
    visible: bool,
    paused: bool,
    session_status: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Return a structured Windows System Tray context-menu specification."""
    pack = SPRITE_I18N.get(lang, SPRITE_I18N["zh-HK"])
    en = SPRITE_I18N["en"]
    t = lambda key: pack.get(key, en.get(key, key))
    items: list[dict[str, Any]] = [
        {"cmd": "toggle_visible", "label": t("menu_hide_tray") if visible else t("menu_show_sprite"), "enabled": True},
        {"cmd": "toggle_bubble", "label": t("menu_toggle"), "enabled": True},
        {"cmd": "random_sprite", "label": t("random_btn"), "enabled": True},
        {"cmd": "toggle_pause", "label": t("menu_resume") if paused else t("menu_pause"), "enabled": True},
        {"separator": True},
        {"cmd": "open_web", "label": t("menu_web"), "enabled": True},
        {"cmd": None, "label": t("privacy_menu"), "enabled": False},
        {"separator": True},
        {"cmd": "quit", "label": t("menu_quit"), "enabled": True},
    ]
    if session_status is not None:
        summary = _format_agent_session_summary(session_status, lang)
        items = [
            {"cmd": None, "label": summary["menu_text"], "enabled": False},
            {"separator": True},
        ] + items
    return items


def _downsample_png_to_32x32(png_bytes: bytes) -> bytes | None:
    """Convert a 128x128 RGBA PNG into a crisp 32x32 RGBA PNG using pure stdlib (`struct` + `zlib`)."""
    if len(png_bytes) < 24 or png_bytes[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    pos = 8
    idat_parts: list[bytes] = []
    width = height = bit_depth = color_type = 0
    while pos + 8 <= len(png_bytes):
        ln = struct.unpack(">I", png_bytes[pos : pos + 4])[0]
        ct = png_bytes[pos + 4 : pos + 8]
        chunk = png_bytes[pos + 8 : pos + 8 + ln]
        if len(chunk) != ln:
            return None
        if ct == b"IHDR" and ln >= 10:
            width, height, bit_depth, color_type = struct.unpack(">IIBB", chunk[:10])
        elif ct == b"IDAT":
            idat_parts.append(chunk)
        elif ct == b"IEND":
            break
        pos += 12 + ln

    if width != 128 or height != 128 or bit_depth != 8 or color_type != 6 or not idat_parts:
        return None
    try:
        raw = zlib.decompress(b"".join(idat_parts))
    except zlib.error:
        return None
    stride = 1 + width * 4
    if len(raw) < stride * height:
        return None

    rows: list[bytearray] = []
    prev = bytearray(width * 4)
    for y in range(height):
        flt = raw[y * stride]
        cur = bytearray(raw[y * stride + 1 : (y + 1) * stride])
        if flt == 1:
            for i in range(4, len(cur)):
                cur[i] = (cur[i] + cur[i - 4]) & 0xFF
        elif flt == 2:
            for i in range(len(cur)):
                cur[i] = (cur[i] + prev[i]) & 0xFF
        elif flt == 3:
            for i in range(len(cur)):
                a = cur[i - 4] if i >= 4 else 0
                cur[i] = (cur[i] + ((a + prev[i]) >> 1)) & 0xFF
        elif flt == 4:
            for i in range(len(cur)):
                a = cur[i - 4] if i >= 4 else 0
                b = prev[i]
                c = prev[i - 4] if i >= 4 else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                cur[i] = (cur[i] + pr) & 0xFF
        rows.append(cur)
        prev = cur

    out_raw = bytearray()
    for ty in range(32):
        out_raw.append(0)
        for tx in range(32):
            sr = sg = sb = sa = 0
            for dy in range(4):
                row = rows[ty * 4 + dy]
                for dx in range(4):
                    idx = (tx * 4 + dx) * 4
                    alpha = row[idx + 3]
                    if alpha:
                        sr += row[idx] * alpha
                        sg += row[idx + 1] * alpha
                        sb += row[idx + 2] * alpha
                        sa += alpha
            if sa > 0:
                out_raw.extend((sr // sa, sg // sa, sb // sa, min(255, sa // 16)))
            else:
                out_raw.extend((0, 0, 0, 0))

    def make_chunk(ctype: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + ctype + data + struct.pack(">I", zlib.crc32(ctype + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", 32, 32, 8, 6, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + make_chunk(b"IHDR", ihdr)
        + make_chunk(b"IDAT", zlib.compress(bytes(out_raw), 6))
        + make_chunk(b"IEND", b"")
    )


class _WinTrayIcon:
    """Pure-stdlib Windows Notification Area tray icon (`Shell_NotifyIconW` only, zero hooks)."""

    WM_TRAYICON = 0x8001
    WM_CLOSE = 0x0010
    WM_DESTROY = 0x0002
    WM_LBUTTONUP = 0x0202
    WM_RBUTTONUP = 0x0205
    WM_CONTEXTMENU = 0x007B
    WM_APP_UPDATE_ICON = 0x8002
    NIM_ADD = 0x00000000
    NIM_MODIFY = 0x00000001
    NIM_DELETE = 0x00000002
    NIF_MESSAGE = 0x00000001
    NIF_ICON = 0x00000002
    NIF_TIP = 0x00000004
    MF_STRING = 0x00000000
    MF_GRAYED = 0x00000001
    MF_SEPARATOR = 0x00000800
    TPM_RIGHTBUTTON = 0x0002
    TPM_NONOTIFY = 0x0080
    TPM_RETURNCMD = 0x0100
    _cls_lock = threading.Lock()
    _cls_seq = 0

    def __init__(
        self,
        cmd_queue: "queue.Queue[str]",
        get_state: Any,
        initial_sprite_id: str = "woodlog",
    ) -> None:
        self.cmd_queue = cmd_queue
        self.get_state = get_state
        self.initial_sprite_id = initial_sprite_id
        self.started = False
        self.hwnd: Any = None
        self.hicon: Any = None
        self.hinst: Any = None
        with _WinTrayIcon._cls_lock:
            _WinTrayIcon._cls_seq += 1
            cls_seq = _WinTrayIcon._cls_seq
        self.cls_name = f"SpeakToLearnTray_{os.getpid()}_{cls_seq}"
        self._ready = threading.Event()
        self._stopped = False
        self._thread: threading.Thread | None = None
        self._wndproc_ref: Any = None
        self._wc_ref: Any = None
        self._pending_sprite_id: str | None = None
        self._init_win32_types()

    def _init_win32_types(self) -> None:
        self._user32 = ctypes.windll.user32  # type: ignore[attr-defined]
        self._shell32 = ctypes.windll.shell32  # type: ignore[attr-defined]
        self._kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]

        LRESULT = ctypes.c_ssize_t
        WPARAM = ctypes.c_size_t
        LPARAM = ctypes.c_ssize_t
        HWND = ctypes.c_void_p
        HICON = ctypes.c_void_p
        HCURSOR = ctypes.c_void_p
        HBRUSH = ctypes.c_void_p
        HMENU = ctypes.c_void_p
        HINSTANCE = ctypes.c_void_p
        self._HWND = HWND
        self._HICON = HICON
        self._WNDPROC = ctypes.WINFUNCTYPE(LRESULT, HWND, wintypes.UINT, WPARAM, LPARAM)

        class WNDCLASSEXW(ctypes.Structure):
            _fields_ = [
                ("cbSize", wintypes.UINT),
                ("style", wintypes.UINT),
                ("lpfnWndProc", self._WNDPROC),
                ("cbClsExtra", ctypes.c_int),
                ("cbWndExtra", ctypes.c_int),
                ("hInstance", HINSTANCE),
                ("hIcon", HICON),
                ("hCursor", HCURSOR),
                ("hbrBackground", HBRUSH),
                ("lpszMenuName", wintypes.LPCWSTR),
                ("lpszClassName", wintypes.LPCWSTR),
                ("hIconSm", HICON),
            ]

        class GUID(ctypes.Structure):
            _fields_ = [
                ("Data1", wintypes.DWORD),
                ("Data2", wintypes.WORD),
                ("Data3", wintypes.WORD),
                ("Data4", ctypes.c_ubyte * 8),
            ]

        class NOTIFYICONDATAW(ctypes.Structure):
            _fields_ = [
                ("cbSize", wintypes.DWORD),
                ("hWnd", HWND),
                ("uID", wintypes.UINT),
                ("uFlags", wintypes.UINT),
                ("uCallbackMessage", wintypes.UINT),
                ("hIcon", HICON),
                ("szTip", wintypes.WCHAR * 128),
                ("dwState", wintypes.DWORD),
                ("dwStateMask", wintypes.DWORD),
                ("szInfo", wintypes.WCHAR * 256),
                ("uTimeoutOrVersion", wintypes.UINT),
                ("szInfoTitle", wintypes.WCHAR * 64),
                ("dwInfoFlags", wintypes.DWORD),
                ("guidItem", GUID),
                ("hBalloonIcon", HICON),
            ]

        self._WNDCLASSEXW = WNDCLASSEXW
        self._NOTIFYICONDATAW = NOTIFYICONDATAW

        self._kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
        self._kernel32.GetModuleHandleW.restype = HINSTANCE
        self._user32.DefWindowProcW.argtypes = [HWND, wintypes.UINT, WPARAM, LPARAM]
        self._user32.DefWindowProcW.restype = LRESULT
        self._user32.RegisterClassExW.argtypes = [ctypes.POINTER(WNDCLASSEXW)]
        self._user32.RegisterClassExW.restype = wintypes.ATOM
        self._user32.UnregisterClassW.argtypes = [wintypes.LPCWSTR, HINSTANCE]
        self._user32.UnregisterClassW.restype = wintypes.BOOL
        self._user32.CreateWindowExW.argtypes = [
            wintypes.DWORD, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.DWORD,
            ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
            HWND, HMENU, HINSTANCE, ctypes.c_void_p,
        ]
        self._user32.CreateWindowExW.restype = HWND
        self._user32.DestroyWindow.argtypes = [HWND]
        self._user32.DestroyWindow.restype = wintypes.BOOL
        self._user32.PostMessageW.argtypes = [HWND, wintypes.UINT, WPARAM, LPARAM]
        self._user32.PostMessageW.restype = wintypes.BOOL
        self._user32.GetMessageW.argtypes = [ctypes.POINTER(wintypes.MSG), HWND, wintypes.UINT, wintypes.UINT]
        self._user32.GetMessageW.restype = wintypes.BOOL
        self._user32.TranslateMessage.argtypes = [ctypes.POINTER(wintypes.MSG)]
        self._user32.TranslateMessage.restype = wintypes.BOOL
        self._user32.DispatchMessageW.argtypes = [ctypes.POINTER(wintypes.MSG)]
        self._user32.DispatchMessageW.restype = LRESULT
        self._user32.PostQuitMessage.argtypes = [ctypes.c_int]
        self._user32.PostQuitMessage.restype = None
        self._user32.LoadIconW.argtypes = [HINSTANCE, ctypes.c_void_p]
        self._user32.LoadIconW.restype = HICON
        self._user32.CreateIconFromResourceEx.argtypes = [
            ctypes.c_void_p, wintypes.DWORD, wintypes.BOOL, wintypes.DWORD,
            ctypes.c_int, ctypes.c_int, wintypes.UINT,
        ]
        self._user32.CreateIconFromResourceEx.restype = HICON
        self._user32.DestroyIcon.argtypes = [HICON]
        self._user32.DestroyIcon.restype = wintypes.BOOL
        self._user32.CreatePopupMenu.argtypes = []
        self._user32.CreatePopupMenu.restype = HMENU
        self._user32.AppendMenuW.argtypes = [HMENU, wintypes.UINT, ctypes.c_size_t, wintypes.LPCWSTR]
        self._user32.AppendMenuW.restype = wintypes.BOOL
        self._user32.TrackPopupMenu.argtypes = [
            HMENU, wintypes.UINT, ctypes.c_int, ctypes.c_int,
            ctypes.c_int, HWND, ctypes.c_void_p,
        ]
        self._user32.TrackPopupMenu.restype = wintypes.BOOL
        self._user32.DestroyMenu.argtypes = [HMENU]
        self._user32.DestroyMenu.restype = wintypes.BOOL
        self._user32.SetForegroundWindow.argtypes = [HWND]
        self._user32.SetForegroundWindow.restype = wintypes.BOOL
        self._user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
        self._user32.GetCursorPos.restype = wintypes.BOOL
        self._shell32.Shell_NotifyIconW.argtypes = [wintypes.DWORD, ctypes.POINTER(NOTIFYICONDATAW)]
        self._shell32.Shell_NotifyIconW.restype = wintypes.BOOL

    def _load_hicon_for_sprite(self, sprite_id: str) -> tuple[Any, bool]:
        """Load 32x32 HICON from bundled 3D PNG; returns `(hicon, should_destroy)`."""
        candidates = [ASSETS_SPRITES_DIR / f"{sprite_id}.png", ASSETS_SPRITES_DIR / "woodlog.png"]
        for path in candidates:
            if not path.is_file():
                continue
            try:
                png32 = _downsample_png_to_32x32(path.read_bytes())
                if png32:
                    buf = (ctypes.c_ubyte * len(png32)).from_buffer_copy(png32)
                    hicon = self._user32.CreateIconFromResourceEx(buf, len(png32), True, 0x00030000, 32, 32, 0)
                    if hicon:
                        return hicon, True
            except OSError:
                continue
        return self._user32.LoadIconW(None, ctypes.c_void_p(32512)), False

    def _make_nid(self, hicon: Any = None, tip: str = "Speak-to-Learn Sprite") -> Any:
        nid = self._NOTIFYICONDATAW()
        nid.cbSize = ctypes.sizeof(self._NOTIFYICONDATAW)
        nid.hWnd = self.hwnd
        nid.uID = 1
        nid.uFlags = self.NIF_MESSAGE | self.NIF_ICON | self.NIF_TIP
        nid.uCallbackMessage = self.WM_TRAYICON
        nid.hIcon = hicon or self.hicon
        nid.szTip = _truncate_utf16_tip(tip, 127)
        return nid

    def _show_context_menu(self) -> None:
        if not self.hwnd:
            return
        state_info = self.get_state()
        if len(state_info) >= 4:
            lang, visible, paused, session_status = state_info[:4]
        else:
            lang, visible, paused = state_info[:3]
            session_status = None
        spec = build_tray_menu_spec(lang, visible, paused, session_status=session_status)
        hmenu = self._user32.CreatePopupMenu()
        if not hmenu:
            return
        cmd_map: dict[int, str] = {}
        try:
            for idx, item in enumerate(spec, start=1):
                if item.get("separator"):
                    self._user32.AppendMenuW(hmenu, self.MF_SEPARATOR, 0, None)
                    continue
                flags = self.MF_STRING if item.get("enabled", True) else (self.MF_STRING | self.MF_GRAYED)
                if item.get("cmd"):
                    cmd_map[idx] = str(item["cmd"])
                self._user32.AppendMenuW(hmenu, flags, idx, str(item.get("label", "")))
            pt = wintypes.POINT()
            self._user32.GetCursorPos(ctypes.byref(pt))
            self._user32.SetForegroundWindow(self.hwnd)
            chosen = self._user32.TrackPopupMenu(
                hmenu,
                self.TPM_RIGHTBUTTON | self.TPM_NONOTIFY | self.TPM_RETURNCMD,
                pt.x,
                pt.y,
                0,
                self.hwnd,
                None,
            )
            self._user32.PostMessageW(self.hwnd, 0, 0, 0)
            if chosen and int(chosen) in cmd_map:
                self.cmd_queue.put(cmd_map[int(chosen)])
        finally:
            self._user32.DestroyMenu(hmenu)

    def _cleanup_resources(self, own_icon: bool, registered_cls: bool) -> None:
        if self.hwnd:
            try:
                self._user32.DestroyWindow(self.hwnd)
            except Exception:
                pass
            self.hwnd = None
        if self.hicon and own_icon:
            try:
                self._user32.DestroyIcon(self.hicon)
            except Exception:
                pass
        self.hicon = None
        if registered_cls and self.hinst:
            try:
                self._user32.UnregisterClassW(self.cls_name, self.hinst)
            except Exception:
                pass

    def _run_loop(self) -> None:
        own_icon = False
        registered_cls = False
        try:
            self.hinst = self._kernel32.GetModuleHandleW(None)

            def wndproc(hwnd: Any, msg: int, wparam: int, lparam: int) -> int:
                if msg == self.WM_TRAYICON:
                    ev = lparam & 0xFFFF
                    if ev == self.WM_LBUTTONUP:
                        self.cmd_queue.put("toggle_visible")
                        return 0
                    if ev in (self.WM_RBUTTONUP, self.WM_CONTEXTMENU):
                        self._show_context_menu()
                        return 0
                elif msg == self.WM_APP_UPDATE_ICON:
                    nonlocal own_icon
                    sid = self._pending_sprite_id or "woodlog"
                    new_icon, new_own = self._load_hicon_for_sprite(sid)
                    if new_icon:
                        old_icon, old_own = self.hicon, own_icon
                        self.hicon = new_icon
                        own_icon = new_own
                        nid = self._make_nid(new_icon)
                        self._shell32.Shell_NotifyIconW(self.NIM_MODIFY, ctypes.byref(nid))
                        if old_icon and old_own:
                            self._user32.DestroyIcon(old_icon)
                        return 0
                elif msg == self.WM_CLOSE:
                    self._user32.DestroyWindow(hwnd)
                    self.hwnd = None
                    return 0
                elif msg == self.WM_DESTROY:
                    nid = self._make_nid()
                    self._shell32.Shell_NotifyIconW(self.NIM_DELETE, ctypes.byref(nid))
                    self._user32.PostQuitMessage(0)
                    return 0
                return self._user32.DefWindowProcW(hwnd, msg, wparam, lparam)

            self._wndproc_ref = self._WNDPROC(wndproc)
            wc = self._WNDCLASSEXW()
            wc.cbSize = ctypes.sizeof(self._WNDCLASSEXW)
            wc.lpfnWndProc = self._wndproc_ref
            wc.hInstance = self.hinst
            wc.lpszClassName = self.cls_name
            self._wc_ref = wc
            if not self._user32.RegisterClassExW(ctypes.byref(wc)):
                return
            registered_cls = True
            self.hwnd = self._user32.CreateWindowExW(
                0, self.cls_name, "Speak-to-Learn Tray", 0, 0, 0, 0, 0, None, None, self.hinst, None
            )
            if not self.hwnd:
                return
            self.hicon, own_icon = self._load_hicon_for_sprite(self.initial_sprite_id)
            nid = self._make_nid(self.hicon)
            if not self._shell32.Shell_NotifyIconW(self.NIM_ADD, ctypes.byref(nid)):
                return
            self.started = True
        finally:
            if not self.started:
                self._cleanup_resources(own_icon, registered_cls)
                own_icon = False
                registered_cls = False
            self._ready.set()

        if not self.started:
            return
        msg = wintypes.MSG()
        while self._user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
            self._user32.TranslateMessage(ctypes.byref(msg))
            self._user32.DispatchMessageW(ctypes.byref(msg))

        self._cleanup_resources(own_icon, registered_cls)

    def start(self) -> bool:
        self._thread = threading.Thread(target=self._run_loop, name="stl-win-tray", daemon=True)
        self._thread.start()
        self._ready.wait(timeout=2.5)
        if self.started:
            atexit.register(self.stop)
        return self.started

    def update_sprite(self, sprite_id: str) -> None:
        if self.started and self.hwnd and not self._stopped:
            self._pending_sprite_id = normalize_sprite_id(sprite_id)
            self._user32.PostMessageW(self.hwnd, self.WM_APP_UPDATE_ICON, 0, 0)

    def stop(self) -> None:
        if self._stopped:
            return
        self._stopped = True
        if self.started and self.hwnd:
            try:
                self._user32.PostMessageW(self.hwnd, self.WM_CLOSE, 0, 0)
            except Exception:
                pass
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=1.2)


def _open_folder_in_os(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    if sys.platform == "win32":
        os.startfile(str(folder))  # type: ignore[attr-defined]
    elif sys.platform == "darwin":
        subprocess.Popen(["open", str(folder)])
    else:
        subprocess.Popen(["xdg-open", str(folder)])


def _is_win_entry(entry: dict[str, Any] | None) -> bool:
    """Return True when `entry` is a dual-mode `good-prompt` win card."""
    return bool(entry and str(entry.get("kind") or "").strip().lower() == "good-prompt")


def _export_to_obsidian_with_lang(
    store: dict[str, Any],
    vault_path: Path,
    *,
    lang: str | None = None,
    **kwargs: Any,
) -> dict[str, Any]:
    """Call `log_vocab.export_to_obsidian`, passing `lang` when supported."""
    try:
        return log_vocab.export_to_obsidian(store, vault_path, lang=lang, **kwargs)
    except TypeError as exc:
        if "unexpected keyword argument 'lang'" in str(exc):
            return log_vocab.export_to_obsidian(store, vault_path, **kwargs)
        raise


_LEADING_UI_GLYPH_RE = re.compile(
    r"^[\u2300-\u27BF\U0001F300-\U0001FAFF\u25A0-\u25FF\u2022\u2190-\u21FF\u2B00-\u2BFF\uFE0F\u200D\s]+"
)


def _strip_leading_ui_emoji(text: Any) -> str:
    """Strip leading monochrome/emoji glyphs so native icon fonts render cleanly without clipping."""
    raw = str(text or "").strip()
    cleaned = _LEADING_UI_GLYPH_RE.sub("", raw).strip()
    return cleaned or raw


def _tk_glyph(kind: str) -> str:
    """Return crisp BMP-only control glyphs for the Tkinter fallback window."""
    glyphs = {
        "spark": "\u2726",
        "bubble": "\u25C8",
        "pin": "\u25C8",
        "pause": "\u275A\u275A",
        "play": "\u25B6",
        "prev": "\u2039",
        "next": "\u203A",
        "hide": "\u2304",
        "close": "\u00D7",
        "dice": "\u2756",
        "shield": "\u2022",
        "globe": "\u2295",
        "copy": "\u274F",
        "import": "\u2193",
        "sync": "\u21BB",
    }
    return glyphs.get(kind, "\u2022")


def _apply_win11_dwm_style(target: Any, *, dark: bool = True, corner: int = 2) -> None:
    """Apply Windows 11 DWM dark-mode and rounded-corner hints safely (no-op elsewhere)."""
    if sys.platform != "win32" or target is None:
        return
    try:
        hwnd_val = int(target.winfo_id()) if hasattr(target, "winfo_id") else int(target)
        if not hwnd_val:
            return
        user32 = ctypes.windll.user32
        dwmapi = ctypes.windll.dwmapi
        parent = user32.GetParent(hwnd_val)
        top_hwnd = int(parent) if parent else hwnd_val
        dark_flag = ctypes.c_int(1 if dark else 0)
        for attr in (20, 19):
            dwmapi.DwmSetWindowAttribute(
                ctypes.c_void_p(top_hwnd),
                ctypes.c_uint(attr),
                ctypes.byref(dark_flag),
                ctypes.sizeof(dark_flag),
            )
        corner_pref = ctypes.c_int(int(corner))
        dwmapi.DwmSetWindowAttribute(
            ctypes.c_void_p(top_hwnd),
            ctypes.c_uint(33),
            ctypes.byref(corner_pref),
            ctypes.sizeof(corner_pref),
        )
    except Exception:
        pass


def _resolve_sprite_image_path(
    sprite_id: str,
    data_dir: Path,
    custom_list: list[dict[str, Any]] | None = None,
    *,
    mood: str = "idle",
) -> Path:
    """Resolve active mascot image path across pixelcat states, custom sprites, and bundled 3D PNGs."""
    sprites_dir = data_dir / "sprites"
    resolved_customs = discover_custom_sprites(sprites_dir) if custom_list is None else custom_list
    norm = normalize_sprite_id(sprite_id, resolved_customs)
    if norm in PIXEL_COMPANION_IDS:
        safe_mood = mood if mood in PIXEL_COMPANION_STATES else "idle"
        cand = PIXEL_SPRITES_DIR / f"{safe_mood}.png"
        if cand.is_file():
            return cand
        fallback = PIXEL_SPRITES_DIR / "idle.png"
        if fallback.is_file():
            return fallback
        norm = "woodlog"
    if norm.startswith("custom:"):
        cand = sprites_dir / norm[len("custom:") :]
        if cand.is_file():
            return cand
        norm = "woodlog"
    bundled = ASSETS_SPRITES_DIR / f"{norm}.png"
    if bundled.is_file():
        return bundled
    return ASSETS_SPRITES_DIR / "woodlog.png"


def _compute_companion_mood(
    *,
    paused: bool,
    session_summary: dict[str, Any] | None,
    eureka_active: bool,
    idle_sec: float = 0.0,
) -> str:
    """Compute local-only companion mood (`idle` | `think` | `eureka` | `sleep`)."""
    if paused or idle_sec >= 180.0:
        return "sleep"
    if eureka_active:
        return "eureka"
    if isinstance(session_summary, dict) and str(session_summary.get("state") or "") == "live":
        return "think"
    return "idle"


def _build_field_discovery_prompt_safe(field_or_cue: str, lang: str = "en") -> str:
    """Build localized AI field-discovery prompt using log_vocab with a clean fallback."""
    builder = getattr(log_vocab, "build_field_discovery_prompt", None)
    if callable(builder):
        try:
            return str(builder(field_or_cue, lang=lang))
        except Exception:
            pass
    topic = str(field_or_cue or "this field").strip() or "this field"
    return (
        f"Map \"{topic}\" into 6 high-leverage canonical pro terms "
        "(everyday spoken cue, exact English term, plain explanation, upgraded prompt), "
        "list 2 authoritative free glossaries, and log the top terms to Speak to Learn."
    )


def _build_atlas_quick_fields(lang: str) -> list[dict[str, str]]:
    """Return 6 localized quick industry buttons + 1-click AI field-mapper prompts."""
    t = SPRITE_I18N.get(lang, SPRITE_I18N["en"])
    specs = (
        ("prompting", "atlas_field_prompting", "Prompt Engineering"),
        ("uiux", "atlas_field_uiux", "UI / Visual & Layout Design"),
        ("engineering", "atlas_field_engineering", "Software Engineering & Performance"),
        ("photo", "atlas_field_photo", "Photography, Film & AI Image"),
        ("business", "atlas_field_business", "Business, Finance & Product"),
        ("research", "atlas_field_research", "Academic Research & Data Science"),
    )
    items: list[dict[str, str]] = []
    for fid, label_key, topic in specs:
        items.append(
            {
                "id": fid,
                "label": str(t[label_key]),
                "topic": topic,
                "prompt": _build_field_discovery_prompt_safe(topic, lang=lang),
            }
        )
    return items


def _localized_sprite_label(item: dict[str, Any], lang: str) -> str:
    """Return display label for a built-in or custom mascot in the active UI language."""
    if item.get("filename"):
        return f"{item.get('name') or item.get('id')} ({item['filename']})"
    if lang in {"zh-HK", "zh-CN"} and item.get("name_zh"):
        return str(item["name_zh"])
    return str(item.get("name") or item.get("label") or item.get("id") or "")


def _resolve_obsidian_target(
    paths: log_vocab.StoragePaths,
    vault_override: str | None = None,
) -> tuple[Path | None, str, bool]:
    """Resolve configured or discovered Obsidian vault directory, folder, and starter flag."""
    obs_prefs = log_vocab.load_obsidian_prefs(log_vocab.obsidian_prefs_file(paths))
    folder = str(obs_prefs.get("folder") or log_vocab.DEFAULT_OBSIDIAN_FOLDER)
    include_starter = bool(obs_prefs.get("include_starter_pack", False))
    candidates: list[str] = []
    if vault_override and str(vault_override).strip():
        candidates.append(str(vault_override).strip())
    if obs_prefs.get("vault_path"):
        candidates.append(str(obs_prefs["vault_path"]))
    for vault_info in log_vocab.discover_obsidian_vaults():
        vpath = str(vault_info.get("path") or "").strip()
        if vpath:
            candidates.append(vpath)
    for cand in candidates:
        try:
            p = Path(cand).expanduser()
            if p.is_dir():
                return (p.resolve(), folder, include_starter)
        except OSError:
            continue
    return (None, folder, include_starter)


def _run_obsidian_single(
    entry: dict[str, Any],
    paths: log_vocab.StoragePaths,
    lang: str,
    *,
    embed_url_base: str = log_vocab.DEFAULT_OBSIDIAN_EMBED_BASE,
    vault_override: str | None = None,
) -> tuple[str, str]:
    """Export one vocabulary entry to the local Obsidian vault, falling back to obsidian:// URI."""
    vault_dir, folder, include_starter = _resolve_obsidian_target(paths, vault_override)
    if vault_dir is not None:
        try:
            store = log_vocab.load_store(paths.json_path)
            entry_id = str(entry.get("id") or "").strip()
            in_store = any(
                isinstance(e, dict) and str(e.get("id") or "").strip() == entry_id
                for e in store.get("entries", [])
            )
            if in_store and entry_id:
                _export_to_obsidian_with_lang(
                    store,
                    vault_dir,
                    folder=folder,
                    entry_id=entry_id,
                    include_starter_pack=include_starter,
                    embed_url_base=embed_url_base,
                    lang=lang,
                )
            else:
                _export_to_obsidian_with_lang(
                    store,
                    vault_dir,
                    folder=folder,
                    include_starter_pack=include_starter,
                    embed_url_base=embed_url_base,
                    lang=lang,
                    note=entry,
                )
            return ("obs_ok", "ok")
        except (ValueError, KeyError, OSError):
            pass
    try:
        uri = build_obsidian_uri(entry, lang=lang)
        webbrowser.open(uri)
        return ("obs_uri", "ok")
    except Exception as exc:
        return (f"Obsidian: {exc}", "error")


def _run_obsidian_all(
    paths: log_vocab.StoragePaths,
    lang: str,
    *,
    embed_url_base: str = log_vocab.DEFAULT_OBSIDIAN_EMBED_BASE,
    vault_override: str | None = None,
) -> tuple[str, str]:
    """Export all logged vocabulary terms and the 18 prompt starter recipes into Obsidian."""
    vault_dir, folder, _ = _resolve_obsidian_target(paths, vault_override)
    if vault_dir is None:
        return ("Obsidian vault not found", "warn")
    try:
        store = log_vocab.load_store(paths.json_path)
        _export_to_obsidian_with_lang(
            store,
            vault_dir,
            folder=folder,
            include_starter_pack=True,
            embed_url_base=embed_url_base,
            lang=lang,
        )
        return ("obs_all_ok", "ok")
    except Exception as exc:
        return (f"Obsidian: {exc}", "error")


def _default_win32_sprite_xy() -> tuple[int, int]:
    """Return sensible bottom-right screen coordinates for initial mascot placement."""
    try:
        user32 = ctypes.windll.user32
        sw = int(user32.GetSystemMetrics(0)) or 1920
        sh = int(user32.GetSystemMetrics(1)) or 1080
        return (max(24, sw - 184), max(24, sh - 224))
    except Exception:
        return (1600, 820)


def _wpf_languages_list() -> list[dict[str, str]]:
    return [
        {"code": "zh-HK", "label": "\u5ee3\u6771\u8a71 (\u7e41\u9ad4)"},
        {"code": "zh-CN", "label": "\u7b80\u4f53\u4e2d\u6587"},
        {"code": "en", "label": "English"},
        {"code": "ja", "label": "\u65e5\u672c\u8a9e"},
        {"code": "ko", "label": "\ud55c\uad6d\uc5b4"},
        {"code": "es", "label": "Espa\u00f1ol"},
    ]


def _build_wpf_state_payload(
    *,
    prefs: dict[str, Any],
    paths: log_vocab.StoragePaths,
    entries: list[dict[str, Any]],
    entry_idx: int,
    visible: bool,
    bubble_open: bool,
    bubble_pinned: bool,
    show_orig: bool,
    remain_sec: int | None,
    copied_flash: bool,
    status_message: str,
    status_kind: str,
    session_summary: dict[str, Any],
    custom_list: list[dict[str, Any]] | None = None,
    custom_recipes: list[dict[str, Any]] | None = None,
    quote_expanded: bool = False,
    companion_mood: str | None = None,
    eureka_seq: int = 0,
    pet_seq: int = 0,
    clipboard_text: str = "",
    clipboard_seq: int = 0,
    quiz_seq: int = 0,
) -> dict[str, Any]:
    lang = _normalize_lang_code(prefs.get("lang"))
    theme_id = normalize_theme(prefs.get("theme"))
    t = SPRITE_I18N.get(lang, SPRITE_I18N["en"])
    paused = bool(prefs.get("paused", False))
    topmost = bool(prefs.get("topmost", True))
    size_id = normalize_sprite_size(prefs.get("size"))
    click_through = bool(prefs.get("click_through", False))
    edge_peek = bool(prefs.get("edge_peek", False))
    resolved_customs = custom_list if custom_list is not None else []
    sprite_id = normalize_sprite_id(prefs.get("sprite"), resolved_customs)
    mood = (
        companion_mood
        if companion_mood in PIXEL_COMPANION_STATES
        else _compute_companion_mood(paused=paused, session_summary=session_summary, eureka_active=False)
    )
    sprite_path = _resolve_sprite_image_path(sprite_id, paths.data_dir, custom_list=resolved_customs, mood=mood)
    sprite_state_paths: dict[str, str] = {}
    if sprite_id in PIXEL_COMPANION_IDS:
        for st_name in PIXEL_COMPANION_STATES:
            st_path = PIXEL_SPRITES_DIR / f"{st_name}.png"
            if st_path.is_file():
                sprite_state_paths[st_name] = str(st_path)

    raw_entry = entries[entry_idx] if (0 <= entry_idx < len(entries)) else None
    entry_id = str(raw_entry.get("id") or "") if raw_entry is not None else ""
    entry_mastered = bool(raw_entry.get("mastered", False)) if raw_entry is not None else False
    mastered_count = sum(1 for item in entries if isinstance(item, dict) and bool(item.get("mastered", False)))
    due_count = 0
    entry_is_due = False
    entry_gold_foil = False
    try:
        due_list = log_vocab.get_due_entries([item for item in entries if isinstance(item, dict)])
        due_count = len(due_list)
        if raw_entry is not None:
            entry_is_due = bool(log_vocab.is_entry_due(raw_entry))
            raw_srs = raw_entry.get("srs")
            entry_gold_foil = bool(isinstance(raw_srs, dict) and raw_srs.get("gold_foil", False))
    except Exception:
        due_count = 0
        entry_is_due = False
        entry_gold_foil = bool(
            raw_entry is not None
            and isinstance(raw_entry.get("srs"), dict)
            and raw_entry["srs"].get("gold_foil", False)
        )
    is_win = _is_win_entry(raw_entry)
    loc_candidate = localize_sprite_entry(raw_entry, lang, custom_recipes) if raw_entry is not None else None
    has_loc = bool(raw_entry is not None and loc_candidate is not raw_entry)
    display_entry = raw_entry if (raw_entry is None or show_orig) else loc_candidate

    entry_title = ""
    spoken_text = ""
    upgrade_label = _strip_leading_ui_emoji(t["win_upgrade_label"] if is_win else t["upgrade_label"])
    prompt_raw = ""
    prompt_text = ""
    if display_entry is not None:
        term = str(display_entry.get("term") or display_entry.get("id") or "").strip()
        term_local = str(display_entry.get("term_local") or "").strip()
        entry_title = f"{term} \u00b7 {term_local}" if (term and term_local and term_local.lower() != term.lower()) else (term or term_local)
        phrase = str(display_entry.get("spoken_phrase") or "").strip()
        if phrase:
            is_long = len(phrase) > 72
            shown_phrase = phrase if (quote_expanded or not is_long) else (phrase[:70].rstrip() + "\u2026")
            sp_lbl = str(t["win_spoken_label"] if is_win else t["spoken_label"]).strip()
            spoken_text = f"{sp_lbl}\uff1a\u300c{shown_phrase}\u300d" if lang in {"zh-HK", "zh-CN", "ja"} else f"{sp_lbl}: \"{shown_phrase}\""
        prompt_raw = str(display_entry.get("prompt_upgrade") or display_entry.get("plain_explanation") or "").strip()
        prompt_text = prevent_orphan_cjk_wrap(prompt_raw)

    if paused:
        timer_text = _strip_leading_ui_emoji(t["paused_pill"])
    elif bubble_pinned:
        timer_text = _strip_leading_ui_emoji(t["pinned_pill"])
    elif remain_sec is not None and remain_sec > 0:
        timer_text = _strip_leading_ui_emoji(t["auto_hide_fmt"].format(sec=remain_sec))
    else:
        timer_text = _strip_leading_ui_emoji(t["watching_pill"])

    def_x, def_y = _default_win32_sprite_xy()
    sx = int(prefs["x"]) if isinstance(prefs.get("x"), (int, float)) and int(prefs["x"]) >= 0 else def_x
    sy = int(prefs["y"]) if isinstance(prefs.get("y"), (int, float)) and int(prefs["y"]) >= 0 else def_y

    # Expose 4-state Pixel Scholar Cat at top of sprite list alongside 38 3D mascots + custom sprites.
    all_sprites = [
        {"id": item["id"], "label": _localized_sprite_label(item, lang), "kind": "pixel"}
        for item in PIXEL_COMPANION_SPRITES
    ] + [
        {"id": item["id"], "label": _localized_sprite_label(item, lang), "kind": "3d"}
        for item in (list(BUILTIN_SPRITES) + list(resolved_customs))
    ]
    badge_clean = strip_leading_status_dot(
        session_summary.get("badge_text_clean") or session_summary.get("badge_text") or ""
    )

    return {
        "type": "state",
        "theme": theme_id,
        "lang": lang,
        "topmost": topmost,
        "paused": paused,
        "size": size_id,
        "size_px": int(SPRITE_SIZES[size_id]),
        "click_through": click_through,
        "edge_peek": edge_peek,
        "visible": bool(visible),
        "bubble_open": bool(bubble_open),
        "bubble_pinned": bool(bubble_pinned),
        "x": sx,
        "y": sy,
        "sprite_id": sprite_id,
        "sprite_path": str(sprite_path),
        "sprite_state_paths": sprite_state_paths,
        "companion_mood": mood,
        "eureka_seq": int(eureka_seq),
        "pet_seq": int(pet_seq),
        "clipboard_text": str(clipboard_text or ""),
        "clipboard_seq": int(clipboard_seq),
        "is_win": is_win,
        "header_text": _strip_leading_ui_emoji(t["win_header"] if is_win else t["header"]),
        "entry_id": entry_id,
        "entry_mastered": entry_mastered,
        "mastered_count": mastered_count,
        "due_count": due_count,
        "entry_is_due": entry_is_due,
        "entry_gold_foil": entry_gold_foil,
        "due_label": str(t["due_badge_fmt"]).format(n=due_count) if due_count > 0 else "",
        "quiz_seq": int(quiz_seq),
        "srs": {
            "again_label": str(t["srs_again"]),
            "good_label": str(t["srs_good"]),
            "easy_label": str(t["srs_easy"]),
            "gold_badge": str(t["gold_foil_badge"]),
        },
        "entry_number": (entry_idx + 1) if entries else 0,
        "total_entries": len(entries),
        "has_entry": display_entry is not None,
        "entry_title": entry_title,
        "spoken_text": spoken_text,
        "has_loc": has_loc,
        "toggle_orig_label": str(t["show_orig"] if not show_orig else t["show_loc"]),
        "upgrade_label": upgrade_label,
        "prompt_raw": prompt_raw,
        "prompt_text": prompt_text,
        "copy_label": str(t["copied"] if copied_flash else _strip_leading_ui_emoji(t["copy"])),
        "obsidian_label": _strip_leading_ui_emoji(t["obsidian"]),
        "web_label": _strip_leading_ui_emoji(t["web"]),
        "mastered_label": str(t["mastered_done"] if entry_mastered else t["mastered_btn"]),
        "sync_all_label": _strip_leading_ui_emoji(t["sync_all_btn"]),
        "empty_title": str(t["empty_title"]),
        "empty_body": str(t["empty_body"]),
        "status_message": str(status_message or ""),
        "status_kind": str(status_kind or "ok"),
        "timer_text": timer_text,
        "privacy_text": _strip_leading_ui_emoji(t["privacy_badge"]),
        "shield_tooltip": str(t["shield_tooltip"]),
        "click_through_hint": str(t["menu_click_through_hint"]),
        "mode_labels": {
            "coach": str(t["mode_coach"]),
            "quiz": str(t["mode_quiz"]),
            "compass": str(t["mode_compass"]),
        },
        "quiz": {
            "reveal_label": str(t["quiz_reveal"]),
            "got_it_label": str(t["quiz_got_it"]),
            "prompt_hint": str(t["quiz_prompt_hint"]),
            "recall_q": str(t["quiz_recall_q"]),
        },
        "compass": {
            "title": str(t["compass_title"]),
            "hint": str(t["compass_hint"]),
        },
        "atlas_quick_fields": _build_atlas_quick_fields(lang),
        "session": {
            "state": str(session_summary.get("state") or "offline"),
            "color": str(session_summary.get("color") or "#94A3B8"),
            "badge_text_clean": badge_clean,
        },
        "sprites": all_sprites,
        "languages": _wpf_languages_list(),
        "menu": {
            "tab_look": str(t["tab_look"]),
            "tab_learn": str(t["tab_learn"]),
            "tab_system": str(t["tab_system"]),
            "toggle": _strip_leading_ui_emoji(t["menu_toggle"]),
            "random": _strip_leading_ui_emoji(t["random_btn"]),
            "pause": _strip_leading_ui_emoji(t["menu_resume"] if paused else t["menu_pause"]),
            "sprites": _strip_leading_ui_emoji(t["menu_sprite"]),
            "theme": _strip_leading_ui_emoji(t["menu_theme"]),
            "theme_storybook_day": str(t["theme_storybook_day"]),
            "theme_storybook_night": str(t["theme_storybook_night"]),
            "theme_spatial": str(t["theme_spatial"]),
            "theme_swiss": str(t["theme_swiss"]),
            "size_label": str(t["size_label"]),
            "size_s": str(t["size_s"]),
            "size_m": str(t["size_m"]),
            "size_l": str(t["size_l"]),
            "mode_quiz": str(t["mode_quiz"]),
            "mode_compass": str(t["mode_compass"]),
            "review_due": str(t["menu_review_due"]).format(n=due_count),
            "click_through": str(t["menu_click_through"]),
            "edge_peek": str(t["menu_edge_peek"]),
            "lang": _strip_leading_ui_emoji(t["menu_lang"]),
            "topmost": _strip_leading_ui_emoji(t["menu_topmost"]),
            "sync_all": _strip_leading_ui_emoji(t["menu_sync_all"]),
            "web": _strip_leading_ui_emoji(t["menu_web"]),
            "open_sprites": _strip_leading_ui_emoji(t["menu_open_sprites"]),
            "hide_tray": _strip_leading_ui_emoji(t["menu_hide_tray"]),
            "show_sprite": _strip_leading_ui_emoji(t["menu_show_sprite"]),
            "privacy": _strip_leading_ui_emoji(t["privacy_menu"]),
            "quit": _strip_leading_ui_emoji(t["menu_quit"]),
        },
    }


def _run_wpf_app(args: argparse.Namespace, paths: log_vocab.StoragePaths) -> int:
    """Launch Windows native WPF transparent companion; fall back to Tk if WPF startup fails."""
    if sys.platform != "win32" or not WPF_COMPANION_SCRIPT.is_file():
        if getattr(args, "engine", "auto") == "wpf":
            print("Error: Windows WPF companion script is unavailable on this platform.", file=sys.stderr)
            return 1
        return _run_tk_app(args, paths)

    _enable_windows_dpi_awareness()
    sprites_dir = paths.data_dir / "sprites"
    custom_recipes_path = log_vocab.custom_recipes_file(paths)
    session_path = log_vocab.session_file(paths)
    custom_list = discover_custom_sprites(sprites_dir)
    custom_recipes = load_custom_recipes_list(custom_recipes_path)
    prefs = load_sprite_prefs(paths.data_dir)
    if args.sprite:
        prefs["sprite"] = normalize_sprite_id(args.sprite, custom_list)
    if args.theme:
        prefs["theme"] = normalize_theme(args.theme)
    if getattr(args, "lang", None):
        prefs["lang"] = _normalize_lang_code(args.lang)
    if args.start_paused:
        prefs["paused"] = True
    def_x, def_y = _default_win32_sprite_xy()
    if not isinstance(prefs.get("x"), (int, float)) or int(prefs["x"]) < 0:
        prefs["x"] = def_x
    if not isinstance(prefs.get("y"), (int, float)) or int(prefs["y"]) < 0:
        prefs["y"] = def_y
    save_sprite_prefs(paths.data_dir, prefs)

    cmd = [
        "powershell",
        "-NoProfile",
        "-ExecutionPolicy",
        "Bypass",
        "-STA",
        "-File",
        str(WPF_COMPANION_SCRIPT),
    ]
    creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    try:
        proc = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            bufsize=1,
            creationflags=creationflags,
        )
    except OSError:
        if getattr(args, "engine", "auto") == "wpf":
            print("Error: failed to launch powershell.exe for WPF companion.", file=sys.stderr)
            return 1
        return _run_tk_app(args, paths)

    out_queue: queue.Queue[dict[str, Any] | None] = queue.Queue()

    def _read_stdout() -> None:
        assert proc.stdout is not None
        try:
            for line in proc.stdout:
                raw = line.strip()
                if not raw:
                    continue
                try:
                    msg = json.loads(raw)
                except ValueError:
                    continue
                if isinstance(msg, dict):
                    out_queue.put(msg)
        finally:
            out_queue.put(None)

    reader = threading.Thread(target=_read_stdout, name="stl-wpf-stdout", daemon=True)
    reader.start()

    ready = False
    deadline_ready = time.monotonic() + 10.0
    while time.monotonic() < deadline_ready:
        try:
            first_msg = out_queue.get(timeout=0.25)
        except queue.Empty:
            if proc.poll() is not None:
                break
            continue
        if first_msg is None:
            break
        if first_msg.get("ready") is True:
            ready = True
            break

    if not ready or proc.poll() is not None:
        try:
            proc.terminate()
        except OSError:
            pass
        if getattr(args, "engine", "auto") == "wpf":
            err_msg = ""
            try:
                err_msg = (proc.stderr.read() if proc.stderr else "").strip()
            except Exception:
                pass
            if err_msg:
                print(err_msg, file=sys.stderr)
            return 1
        return _run_tk_app(args, paths)

    def _path_sig(p: Path) -> tuple[int, int] | None:
        try:
            st = p.stat()
            return (st.st_mtime_ns, st.st_size)
        except OSError:
            return None

    def _read_sig() -> tuple[
        tuple[int, int] | None,
        tuple[int, int] | None,
        tuple[int, int] | None,
        tuple[int, int] | None,
    ]:
        return (
            _path_sig(paths.json_path),
            _path_sig(custom_recipes_path),
            _path_sig(session_path),
            _path_sig(sprites_dir),
        )

    entries = _load_sorted_entries(paths.json_path)
    entry_idx = 0
    visible = not bool(args.start_hidden)
    bubble_open = not bool(args.start_paused) and not bool(args.start_hidden)
    bubble_pinned = False
    bubble_hovered = False
    show_orig = False
    quote_expanded = False
    auto_hide_sec = float(getattr(args, "auto_hide_sec", DEFAULT_AUTO_HIDE_SEC) or 0.0)
    hide_deadline: float | None = None
    copied_until: float = 0.0
    status_message = ""
    status_kind = "ok"
    status_until: float = 0.0
    last_sig = _read_sig() if not prefs.get("paused") else None
    last_seen_id = str(entries[0].get("id") or "") if entries else ""
    last_seen_ts = str(entries[0].get("last_seen") or "") if entries else ""
    web_url = str(getattr(args, "web_url", None) or DEFAULT_WEB_URL)
    embed_base = web_url.rstrip("/")
    vault_override = getattr(args, "vault", None)
    session_summary = read_agent_session_summary(paths.data_dir, _normalize_lang_code(prefs.get("lang")))
    last_session_ttl_check = time.monotonic()
    last_activity_at = time.monotonic()
    eureka_until = 0.0
    eureka_seq = 0
    pet_seq = 0
    clipboard_text = ""
    clipboard_seq = 0
    quiz_seq = 0
    last_mood_sent = ""

    def _send_json(payload: dict[str, Any]) -> bool:
        if proc.stdin is None or proc.poll() is not None:
            return False
        try:
            proc.stdin.write(json.dumps(payload, ensure_ascii=True) + "\n")
            proc.stdin.flush()
            return True
        except OSError:
            return False

    def _push_state() -> bool:
        nonlocal last_mood_sent
        now = time.monotonic()
        rem: int | None = None
        if bubble_open and not bubble_pinned and not bubble_hovered and not prefs.get("paused") and hide_deadline is not None:
            rem = max(0, math.ceil(hide_deadline - now))
        cur_status = status_message if now < status_until else ""
        mood = _compute_companion_mood(
            paused=bool(prefs.get("paused", False)),
            session_summary=session_summary,
            eureka_active=(now < eureka_until),
            idle_sec=max(0.0, now - last_activity_at),
        )
        last_mood_sent = mood
        payload = _build_wpf_state_payload(
            prefs=prefs,
            paths=paths,
            entries=entries,
            entry_idx=entry_idx,
            visible=visible,
            bubble_open=bubble_open,
            bubble_pinned=bubble_pinned,
            show_orig=show_orig,
            remain_sec=rem,
            copied_flash=(now < copied_until),
            status_message=cur_status,
            status_kind=status_kind,
            session_summary=session_summary,
            custom_list=custom_list,
            custom_recipes=custom_recipes,
            quote_expanded=quote_expanded,
            companion_mood=mood,
            eureka_seq=eureka_seq,
            pet_seq=pet_seq,
            clipboard_text=clipboard_text,
            clipboard_seq=clipboard_seq,
            quiz_seq=quiz_seq,
        )
        return _send_json(payload)

    def _arm_timer() -> None:
        nonlocal hide_deadline
        if bubble_open and not bubble_pinned and auto_hide_sec > 0:
            hide_deadline = time.monotonic() + auto_hide_sec
        else:
            hide_deadline = None

    _arm_timer()
    _push_state()
    poll_interval = max(0.15, float(getattr(args, "interval", 0.35) or 0.35))
    next_poll = time.monotonic() + poll_interval
    last_rem_sent: int | None = None
    last_copied_sent = False
    last_status_active = False

    try:
        while proc.poll() is None:
            now = time.monotonic()
            dirty = False
            wait_sec = min(poll_interval, 0.25)
            try:
                msg = out_queue.get(timeout=wait_sec)
            except queue.Empty:
                msg = {"action": "__tick__"}

            if msg is None:
                break

            action = str(msg.get("action") or "")
            if action == "quit":
                _send_json({"type": "quit"})
                break
            elif action == "move":
                prefs["x"] = int(msg.get("x", prefs["x"]))
                prefs["y"] = int(msg.get("y", prefs["y"]))
                save_sprite_prefs(paths.data_dir, prefs)
            elif action == "hover":
                bubble_hovered = bool(msg.get("hovered", False))
                if not bubble_hovered and bubble_open and not bubble_pinned and auto_hide_sec > 0:
                    hide_deadline = max(hide_deadline or 0.0, time.monotonic() + min(auto_hide_sec, 6.0))
                dirty = True
            elif action == "toggle_bubble":
                if not visible:
                    visible = True
                    bubble_open = True
                    _arm_timer()
                else:
                    bubble_open = not bubble_open
                    _arm_timer()
                dirty = True
            elif action == "close_bubble":
                bubble_open = False
                hide_deadline = None
                dirty = True
            elif action == "toggle_pin":
                bubble_pinned = not bubble_pinned
                _arm_timer()
                dirty = True
            elif action == "toggle_pause":
                prefs["paused"] = not bool(prefs.get("paused", False))
                save_sprite_prefs(paths.data_dir, prefs)
                if not prefs["paused"]:
                    last_sig = _read_sig()
                    entries = _load_sorted_entries(paths.json_path)
                    custom_recipes = load_custom_recipes_list(custom_recipes_path)
                    custom_list = discover_custom_sprites(sprites_dir)
                    session_summary = read_agent_session_summary(paths.data_dir, _normalize_lang_code(prefs.get("lang")))
                    last_session_ttl_check = time.monotonic()
                    if entry_idx >= len(entries):
                        entry_idx = 0
                    _arm_timer()
                dirty = True
            elif action == "prev_entry":
                if entries:
                    entry_idx = (entry_idx - 1) % len(entries)
                    show_orig = False
                    quote_expanded = False
                _arm_timer()
                dirty = True
            elif action == "next_entry":
                if entries:
                    entry_idx = (entry_idx + 1) % len(entries)
                    show_orig = False
                    quote_expanded = False
                _arm_timer()
                dirty = True
            elif action == "toggle_quote":
                quote_expanded = not quote_expanded
                _arm_timer()
                dirty = True
            elif action == "toggle_orig":
                show_orig = not show_orig
                _arm_timer()
                dirty = True
            elif action == "copy":
                lang = _normalize_lang_code(prefs.get("lang"))
                t = SPRITE_I18N.get(lang, SPRITE_I18N["en"])
                copied_until = time.monotonic() + 1.8
                status_message = str(t["copied"])
                status_kind = "ok"
                status_until = copied_until
                _arm_timer()
                dirty = True
            elif action == "obsidian":
                if entries and 0 <= entry_idx < len(entries):
                    lang = _normalize_lang_code(prefs.get("lang"))
                    t = SPRITE_I18N.get(lang, SPRITE_I18N["en"])
                    msg_key, kind = _run_obsidian_single(
                        entries[entry_idx],
                        paths,
                        lang,
                        embed_url_base=embed_base,
                        vault_override=vault_override,
                    )
                    status_message = str(t.get(msg_key, msg_key))
                    status_kind = kind
                    status_until = time.monotonic() + 3.2
                    _arm_timer()
                    dirty = True
            elif action == "sync_all":
                lang = _normalize_lang_code(prefs.get("lang"))
                t = SPRITE_I18N.get(lang, SPRITE_I18N["en"])
                msg_key, kind = _run_obsidian_all(
                    paths,
                    lang,
                    embed_url_base=embed_base,
                    vault_override=vault_override,
                )
                status_message = str(t.get(msg_key, msg_key))
                status_kind = kind
                status_until = time.monotonic() + 3.5
                bubble_open = True
                _arm_timer()
                dirty = True
            elif action == "open_web":
                try:
                    webbrowser.open(web_url)
                except Exception:
                    pass
                _arm_timer()
            elif action == "open_sprites":
                try:
                    _open_folder_in_os(sprites_dir)
                except Exception:
                    pass
            elif action == "random_sprite":
                custom_list = discover_custom_sprites(sprites_dir)
                prefs["sprite"] = pick_random_sprite_id(str(prefs.get("sprite") or "woodlog"), custom_list)
                save_sprite_prefs(paths.data_dir, prefs)
                dirty = True
            elif action == "select_sprite":
                custom_list = discover_custom_sprites(sprites_dir)
                prefs["sprite"] = normalize_sprite_id(msg.get("id"), custom_list)
                save_sprite_prefs(paths.data_dir, prefs)
                dirty = True
            elif action == "select_theme":
                prefs["theme"] = normalize_theme(msg.get("id"))
                save_sprite_prefs(paths.data_dir, prefs)
                dirty = True
            elif action == "select_lang":
                new_lang = _normalize_lang_code(msg.get("code"))
                prefs["lang"] = new_lang
                save_sprite_prefs(paths.data_dir, prefs)
                show_orig = False
                if prefs.get("paused"):
                    session_summary = _format_agent_session_summary(session_summary, new_lang)
                else:
                    session_summary = read_agent_session_summary(paths.data_dir, new_lang)
                    last_session_ttl_check = time.monotonic()
                dirty = True
            elif action == "toggle_topmost":
                prefs["topmost"] = not bool(prefs.get("topmost", True))
                save_sprite_prefs(paths.data_dir, prefs)
                dirty = True
            elif action == "toggle_visible":
                visible = not visible
                if not visible:
                    bubble_open = False
                    hide_deadline = None
                last_activity_at = time.monotonic()
                dirty = True
            elif action == "toggle_mastered":
                if entries and 0 <= entry_idx < len(entries):
                    cur_entry = entries[entry_idx]
                    eid = str(cur_entry.get("id") or "").strip()
                    lang = _normalize_lang_code(prefs.get("lang"))
                    t = SPRITE_I18N.get(lang, SPRITE_I18N["en"])
                    if eid:
                        toggler = getattr(log_vocab, "toggle_mastered", None)
                        updated_mastered: bool | None = None
                        try:
                            if callable(toggler):
                                updated = toggler(paths, eid)
                                updated_mastered = bool(updated.get("mastered", False))
                            else:
                                store = log_vocab.load_store(paths.json_path)
                                for item in store.get("entries", []):
                                    if str(item.get("id") or "") == eid:
                                        updated_mastered = not bool(item.get("mastered", False))
                                        item["mastered"] = updated_mastered
                                        break
                                log_vocab.sync_outputs(paths, store)
                        except (KeyError, ValueError, OSError):
                            updated_mastered = None
                        entries = _load_sorted_entries(paths.json_path)
                        last_sig = _read_sig()
                        for i, item in enumerate(entries):
                            if str(item.get("id") or "") == eid:
                                entry_idx = i
                                break
                        if updated_mastered:
                            eureka_until = time.monotonic() + 3.5
                            eureka_seq += 1
                            status_message = str(t["mastered_toast"])
                            status_kind = "ok"
                            status_until = time.monotonic() + 2.8
                        last_activity_at = time.monotonic()
                        _arm_timer()
                        dirty = True
            elif action == "atlas_quick_prompt":
                lang = _normalize_lang_code(prefs.get("lang"))
                t = SPRITE_I18N.get(lang, SPRITE_I18N["en"])
                field_topic = str(msg.get("field") or "").strip() or "general terminology"
                prompt_out = _build_field_discovery_prompt_safe(field_topic, lang=lang)
                clipboard_text = prompt_out
                clipboard_seq += 1
                status_message = str(t["compass_copied"])
                status_kind = "ok"
                status_until = time.monotonic() + 2.8
                last_activity_at = time.monotonic()
                _arm_timer()
                dirty = True
            elif action == "toggle_click_through":
                prefs["click_through"] = not bool(prefs.get("click_through", False))
                save_sprite_prefs(paths.data_dir, prefs)
                if prefs["click_through"]:
                    lang = _normalize_lang_code(prefs.get("lang"))
                    t = SPRITE_I18N.get(lang, SPRITE_I18N["en"])
                    status_message = str(t["menu_click_through_hint"])
                    status_kind = "warn"
                    status_until = time.monotonic() + 3.5
                last_activity_at = time.monotonic()
                dirty = True
            elif action == "set_size":
                prefs["size"] = normalize_sprite_size(msg.get("size"))
                save_sprite_prefs(paths.data_dir, prefs)
                last_activity_at = time.monotonic()
                dirty = True
            elif action == "toggle_edge_peek":
                prefs["edge_peek"] = not bool(prefs.get("edge_peek", False))
                save_sprite_prefs(paths.data_dir, prefs)
                last_activity_at = time.monotonic()
                dirty = True
            elif action == "pet_head":
                lang = _normalize_lang_code(prefs.get("lang"))
                t = SPRITE_I18N.get(lang, SPRITE_I18N["en"])
                pet_seq += 1
                eureka_seq += 1
                eureka_until = time.monotonic() + 3.2
                last_activity_at = time.monotonic()
                status_message = str(t["pet_toast"])
                status_kind = "ok"
                status_until = time.monotonic() + 2.4
                dirty = True
            elif action == "srs_review":
                lang = _normalize_lang_code(prefs.get("lang"))
                t = SPRITE_I18N.get(lang, SPRITE_I18N["en"])
                quality = str(msg.get("quality") or "").strip().lower()
                if entries and 0 <= entry_idx < len(entries) and quality in ("again", "good", "easy"):
                    cur_id = str(entries[entry_idx].get("id") or "").strip()
                    was_gold = bool(
                        isinstance(entries[entry_idx].get("srs"), dict)
                        and entries[entry_idx]["srs"].get("gold_foil", False)
                    )
                    reviewed: dict[str, Any] | None = None
                    try:
                        reviewed, _store = log_vocab.review_entry_srs(paths, cur_id, quality)
                    except (KeyError, ValueError, OSError, AttributeError):
                        reviewed = None
                    entries = _load_sorted_entries(paths.json_path)
                    last_sig = _read_sig()
                    if reviewed is not None:
                        now_gold = bool(
                            isinstance(reviewed.get("srs"), dict) and reviewed["srs"].get("gold_foil", False)
                        )
                        if quality != "again":
                            eureka_until = time.monotonic() + 3.5
                            eureka_seq += 1
                        if now_gold and not was_gold:
                            status_message = str(t["gold_toast"])
                            status_kind = "warn"
                            status_until = time.monotonic() + 3.6
                        elif quality != "again":
                            status_message = str(t["mastered_toast"])
                            status_kind = "ok"
                            status_until = time.monotonic() + 2.4
                        try:
                            due_after = [
                                e for e in log_vocab.get_due_entries(entries)
                                if str(e.get("id") or "") != cur_id
                            ]
                        except Exception:
                            due_after = []
                        target_id = str(due_after[0].get("id") or "") if due_after else ""
                        if target_id:
                            for i, item in enumerate(entries):
                                if str(item.get("id") or "") == target_id:
                                    entry_idx = i
                                    break
                        elif entries:
                            entry_idx = (entry_idx + 1) % len(entries)
                        show_orig = False
                        quote_expanded = False
                    last_activity_at = time.monotonic()
                    _arm_timer()
                    dirty = True
            elif action == "jump_due":
                try:
                    due_now = log_vocab.get_due_entries(entries)
                except Exception:
                    due_now = []
                if due_now:
                    jump_id = str(due_now[0].get("id") or "")
                    for i, item in enumerate(entries):
                        if str(item.get("id") or "") == jump_id:
                            entry_idx = i
                            break
                    show_orig = False
                    quote_expanded = False
                visible = True
                bubble_open = True
                quiz_seq += 1
                last_activity_at = time.monotonic()
                _arm_timer()
                dirty = True

            if action and action != "__tick__" and action != "hover":
                last_activity_at = time.monotonic()

            now = time.monotonic()
            if not prefs.get("paused"):
                if now >= next_poll:
                    next_poll = now + poll_interval
                    sig = _read_sig()
                    if sig != last_sig:
                        sprites_changed = last_sig is None or sig[3] != last_sig[3]
                        last_sig = sig
                        new_entries = _load_sorted_entries(paths.json_path)
                        custom_recipes = load_custom_recipes_list(custom_recipes_path)
                        if sprites_changed:
                            custom_list = discover_custom_sprites(sprites_dir)
                        new_top_id = str(new_entries[0].get("id") or "") if new_entries else ""
                        new_top_ts = str(new_entries[0].get("last_seen") or "") if new_entries else ""
                        new_term_arrived = bool(
                            new_entries and (new_top_id != last_seen_id or new_top_ts != last_seen_ts)
                        )
                        entries = new_entries
                        last_seen_id = new_top_id
                        last_seen_ts = new_top_ts
                        if entry_idx >= len(entries):
                            entry_idx = 0
                        if new_term_arrived:
                            entry_idx = 0
                            show_orig = False
                            quote_expanded = False
                            visible = True
                            bubble_open = True
                            eureka_until = now + 3.5
                            eureka_seq += 1
                            last_activity_at = now
                            _arm_timer()
                            lang = _normalize_lang_code(prefs.get("lang"))
                            t = SPRITE_I18N.get(lang, SPRITE_I18N["en"])
                            top_win = _is_win_entry(entries[0])
                            status_message = str(t["win_badge"] if top_win else t["new_badge"])
                            status_kind = "warn" if top_win else "ok"
                            status_until = now + 2.6
                        session_summary = read_agent_session_summary(paths.data_dir, _normalize_lang_code(prefs.get("lang")))
                        last_session_ttl_check = now
                        dirty = True
                if now - last_session_ttl_check >= 30.0:
                    last_session_ttl_check = now
                    fresh_summary = read_agent_session_summary(paths.data_dir, _normalize_lang_code(prefs.get("lang")))
                    if fresh_summary.get("state") != session_summary.get("state"):
                        session_summary = fresh_summary
                        dirty = True
                    else:
                        session_summary = fresh_summary

            if (
                bubble_open
                and not bubble_pinned
                and not bubble_hovered
                and not prefs.get("paused")
                and hide_deadline is not None
            ):
                rem_now = max(0, math.ceil(hide_deadline - now))
                if rem_now <= 0:
                    bubble_open = False
                    hide_deadline = None
                    last_rem_sent = None
                    dirty = True
                elif rem_now != last_rem_sent:
                    last_rem_sent = rem_now
                    dirty = True

            copied_now = now < copied_until
            status_active = now < status_until
            cur_mood = _compute_companion_mood(
                paused=bool(prefs.get("paused", False)),
                session_summary=session_summary,
                eureka_active=(now < eureka_until),
                idle_sec=max(0.0, now - last_activity_at),
            )
            if copied_now != last_copied_sent or status_active != last_status_active or cur_mood != last_mood_sent:
                last_copied_sent = copied_now
                last_status_active = status_active
                dirty = True

            if dirty:
                if not _push_state():
                    break
    finally:
        try:
            _send_json({"type": "quit"})
        except Exception:
            pass
        try:
            proc.wait(timeout=2.0)
        except subprocess.TimeoutExpired:
            try:
                proc.terminate()
            except OSError:
                pass
    return 0


def _load_sorted_entries(json_path: Path) -> list[dict[str, Any]]:
    try:
        store = log_vocab.load_store(json_path)
    except ValueError:
        return []
    entries = list(store.get("entries", []))
    indexed = list(enumerate(entries))
    indexed.sort(key=lambda pair: (str(pair[1].get("last_seen", "")), pair[0]), reverse=True)
    return [pair[1] for pair in indexed]


def _run_tk_app(args: argparse.Namespace, paths: log_vocab.StoragePaths) -> int:
    if sys.platform == "win32":
        _enable_windows_dpi_awareness()
    try:
        import tkinter as tk
    except ImportError as exc:
        print(f"Error: tkinter is unavailable in this Python environment: {exc}", file=sys.stderr)
        return 1

    sprites_dir = paths.data_dir / "sprites"
    custom_recipes_path = paths.data_dir / "custom_recipes.json"
    session_path = log_vocab.session_file(paths)
    custom_list = discover_custom_sprites(sprites_dir)
    prefs = load_sprite_prefs(paths.data_dir)
    if args.sprite:
        prefs["sprite"] = normalize_sprite_id(args.sprite, custom_list)
    else:
        prefs["sprite"] = normalize_sprite_id(prefs.get("sprite"), custom_list)
    if args.theme:
        prefs["theme"] = normalize_theme(args.theme)
    if args.lang and args.lang in SPRITE_I18N:
        prefs["lang"] = args.lang
    if args.start_paused:
        prefs["paused"] = True

    auto_hide_sec = max(0.0, float(args.auto_hide_sec))
    is_windows = sys.platform == "win32"

    class FloatingDesktopSprite:
        def __init__(self) -> None:
            self.prefs = prefs
            self.root = tk.Tk()
            self.root.title("Speak-to-Learn Sprite")
            self.root.overrideredirect(True)
            self.root.attributes("-topmost", bool(prefs["topmost"]))

            bg_color = CHROMA_KEY if is_windows else BUBBLE_THEMES[prefs["theme"]]["bg"]
            self.root.configure(bg=bg_color)
            if is_windows:
                try:
                    self.root.attributes("-transparentcolor", CHROMA_KEY)
                except tk.TclError:
                    pass

            self.screen_w = self.root.winfo_screenwidth()
            self.screen_h = self.root.winfo_screenheight()
            vx0, vy0, vx1, vy1 = _get_virtual_screen_bounds(self.screen_w, self.screen_h)
            default_x = self.screen_w - SPRITE_CANVAS_SIZE - 28
            default_y = self.screen_h - SPRITE_CANVAS_SIZE - 86
            self.pos_x = prefs["x"] if prefs["x"] is not None else default_x
            self.pos_y = prefs["y"] if prefs["y"] is not None else default_y
            self.pos_x = max(vx0 + 8, min(max(vx0 + 8, vx1 - SPRITE_CANVAS_SIZE - 8), self.pos_x))
            self.pos_y = max(vy0 + 8, min(max(vy0 + 8, vy1 - SPRITE_CANVAS_SIZE - 48), self.pos_y))
            self.root.geometry(f"{SPRITE_CANVAS_SIZE}x{SPRITE_CANVAS_SIZE}+{self.pos_x}+{self.pos_y}")

            self.canvas = tk.Canvas(
                self.root,
                width=SPRITE_CANVAS_SIZE,
                height=SPRITE_CANVAS_SIZE,
                bg=bg_color,
                highlightthickness=0,
                bd=0,
                cursor="hand2",
            )
            self.canvas.pack(fill="both", expand=True)

            self._state_lock = threading.Lock()
            self.entries: list[dict[str, Any]] = _load_sorted_entries(paths.json_path)
            self.custom_recipes: list[dict[str, Any]] = load_custom_recipes_list(custom_recipes_path)
            self.paused = bool(prefs.get("paused", False))
            self.session_summary: dict[str, Any] = read_agent_session_summary(paths.data_dir, str(prefs["lang"]))
            self._last_session_ttl_check = time.monotonic()
            self.entry_idx = 0
            self.visible = True
            self.last_vocab_sig = None if self.paused else self._path_sig(paths.json_path)
            self.last_session_sig = None if self.paused else self._path_sig(session_path)
            self.last_sig = None if self.paused else self._file_signature()
            self.bubble_open = not bool(args.start_paused) and not bool(args.start_hidden)
            self.bubble_pinned = False
            self.bubble_hovered = False
            self.quote_expanded = False
            self.show_original_ids: set[str] = set()
            self.auto_hide_remaining = int(round(auto_hide_sec))
            self.tick = 0
            self.excited_ticks = 0
            self.blink_ticks = 0
            self.custom_photo: Any = None
            self.bundled_photos: dict[str, Any] = {}
            self._pill_fonts: dict[tuple[Any, ...], Any] = {}
            self.status_clear_job: str | None = None
            self.poll_job: str | None = None
            self.auto_hide_job: str | None = None
            self.anim_job: str | None = None
            self.tray_job: str | None = None

            self._drag_start_x = 0
            self._drag_start_y = 0
            self._win_start_x = self.pos_x
            self._win_start_y = self.pos_y
            self._dragged = False

            self.canvas.bind("<ButtonPress-1>", self._on_press)
            self.canvas.bind("<B1-Motion>", self._on_drag)
            self.canvas.bind("<ButtonRelease-1>", self._on_release)
            self.canvas.bind("<Button-3>", self._on_right_click)
            if sys.platform == "darwin":
                self.canvas.bind("<Button-2>", self._on_right_click)

            self.bubble: tk.Toplevel | None = None
            self.bubble_canvas: tk.Canvas | None = None
            self.menu_pop: tk.Toplevel | None = None
            self.status_var = tk.StringVar(value="")
            self.timer_var = tk.StringVar(value="")

            # Start Windows System Tray icon (pure stdlib ctypes, zero hooks)
            self.tray_queue: "queue.Queue[str]" = queue.Queue()
            self.tray: _WinTrayIcon | None = None
            if is_windows:
                try:
                    tray = _WinTrayIcon(
                        self.tray_queue,
                        self._snapshot_tray_state,
                        initial_sprite_id=str(prefs.get("sprite") or "woodlog"),
                    )
                    if tray.start():
                        self.tray = tray
                except Exception:
                    self.tray = None

            self._load_active_sprite_photo()
            self._draw_sprite()

            if args.start_hidden and self.tray is not None:
                with self._state_lock:
                    self.visible = False
                self.bubble_open = False
                self.root.withdraw()
            elif self.bubble_open:
                self._show_bubble()

            self.root.protocol("WM_DELETE_WINDOW", self._quit_app)
            self.anim_job = self.root.after(80, self._animate_loop)
            if self.tray is not None:
                self.tray_job = self.root.after(120, self._drain_tray_queue)
            if not self.paused:
                self._schedule_poll()

        def _snapshot_tray_state(self) -> tuple[str, bool, bool, dict[str, Any]]:
            with self._state_lock:
                return (str(prefs["lang"]), bool(self.visible), bool(self.paused), dict(self.session_summary))

        def _t(self, key: str) -> str:
            pack = SPRITE_I18N.get(prefs["lang"], SPRITE_I18N["zh-HK"])
            return pack.get(key, SPRITE_I18N["en"].get(key, key))

        def _close_menu_pop(self) -> None:
            pop = getattr(self, "menu_pop", None)
            self.menu_pop = None
            if pop is not None:
                try:
                    pop.destroy()
                except tk.TclError:
                    pass

        def _quit_app(self) -> None:
            self._close_menu_pop()
            for job_attr in ("anim_job", "tray_job", "poll_job", "auto_hide_job", "status_clear_job"):
                job = getattr(self, job_attr, None)
                if job is not None:
                    try:
                        self.root.after_cancel(job)
                    except tk.TclError:
                        pass
                    setattr(self, job_attr, None)
            if self.tray is not None:
                self.tray.stop()
            try:
                self.root.destroy()
            except tk.TclError:
                pass

        def _hide_to_tray(self) -> None:
            if self.tray is None:
                self._close_bubble()
                return
            self._close_bubble()
            with self._state_lock:
                self.visible = False
            try:
                self.root.withdraw()
            except tk.TclError:
                pass

        def _show_from_tray(self, open_bubble: bool = True) -> None:
            with self._state_lock:
                self.visible = True
            try:
                self.root.deiconify()
                self.root.attributes("-topmost", bool(prefs["topmost"]))
                self.root.lift()
            except tk.TclError:
                pass
            self._draw_sprite()
            if open_bubble:
                self._show_bubble()

        def _drain_tray_queue(self) -> None:
            while True:
                try:
                    cmd = self.tray_queue.get_nowait()
                except queue.Empty:
                    break
                if cmd == "toggle_visible":
                    if self.visible:
                        self._hide_to_tray()
                    else:
                        self._show_from_tray(open_bubble=True)
                elif cmd == "toggle_bubble":
                    if not self.visible:
                        self._show_from_tray(open_bubble=True)
                    elif self.bubble_open:
                        self._close_bubble()
                    else:
                        self._show_bubble()
                elif cmd == "random_sprite":
                    self._randomize_sprite()
                elif cmd == "toggle_pause":
                    self._toggle_pause()
                elif cmd == "open_web":
                    self._open_web()
                elif cmd == "quit":
                    self._quit_app()
                    return
            try:
                self.tray_job = self.root.after(120, self._drain_tray_queue)
            except tk.TclError:
                pass

        def _path_sig(self, file_path: Path) -> tuple[int, int] | None:
            try:
                st = file_path.stat()
                return (st.st_mtime_ns, st.st_size)
            except OSError:
                return None

        def _file_signature(
            self,
        ) -> tuple[tuple[int, int] | None, tuple[int, int] | None, tuple[int, int] | None]:
            return (
                self._path_sig(paths.json_path),
                self._path_sig(custom_recipes_path),
                self._path_sig(session_path),
            )

        def _load_active_sprite_photo(self) -> None:
            self.custom_photo = None
            sprite_id = normalize_sprite_id(prefs.get("sprite"))
            prefs["sprite"] = sprite_id
            if sprite_id.startswith("custom:"):
                filename = sprite_id[len("custom:") :]
                img_path = sprites_dir / filename
                if not img_path.is_file():
                    prefs["sprite"] = "woodlog"
                else:
                    try:
                        photo = tk.PhotoImage(file=str(img_path))
                        max_dim = max(photo.width(), photo.height())
                        if max_dim > 124:
                            factor = max(1, math.ceil(max_dim / 124))
                            photo = photo.subsample(factor, factor)
                        self.custom_photo = photo
                        return
                    except tk.TclError:
                        prefs["sprite"] = "woodlog"
            sprite_id = normalize_sprite_id(prefs.get("sprite"))
            if sprite_id in BUILTIN_SPRITE_IDS and sprite_id not in self.bundled_photos:
                png_path = ASSETS_SPRITES_DIR / f"{sprite_id}.png"
                if png_path.is_file():
                    try:
                        self.bundled_photos[sprite_id] = tk.PhotoImage(file=str(png_path))
                    except tk.TclError:
                        pass

        # ---------------- 38 3D Nano Banana PNGs + Custom PNG/GIF + Vector Fallback ----------------

        def _draw_sprite(self) -> None:
            c = self.canvas
            c.delete("all")

            bob_speed = 0.08 if self.paused else 0.16
            bob_amp = 1.6 if self.paused else 3.0
            bob = math.sin(self.tick * bob_speed) * bob_amp
            if self.excited_ticks > 0:
                bob -= abs(math.sin(self.excited_ticks * 0.65)) * 12.0

            cx = SPRITE_CANVAS_SIZE / 2
            cy = SPRITE_CANVAS_SIZE / 2 + bob

            sprite_id = normalize_sprite_id(prefs.get("sprite"))
            drawn_png = False
            if sprite_id.startswith("custom:") and self.custom_photo is not None:
                c.create_image(cx, cy + 1, image=self.custom_photo)
                drawn_png = True
            elif sprite_id in self.bundled_photos:
                c.create_image(cx, cy + 1, image=self.bundled_photos[sprite_id])
                drawn_png = True
            else:
                c.create_oval(cx - 26, SPRITE_CANVAS_SIZE - 15, cx + 26, SPRITE_CANVAS_SIZE - 6, fill="#333333", outline="")
                self._draw_vector_fallback(c, cx, cy, sprite_id)

            if self.paused:
                dim_color = CHROMA_KEY if is_windows else BUBBLE_THEMES[prefs["theme"]]["bg"]
                if drawn_png:
                    c.create_rectangle(
                        4, 8, SPRITE_CANVAS_SIZE - 4, SPRITE_CANVAS_SIZE - 4,
                        fill=dim_color, stipple="gray25", outline="",
                    )
                drift = (self.tick % 24) * 0.4
                badge_x = cx + 32
                badge_y = max(16.0, 22.0 - drift * 0.35)
                c.create_oval(badge_x - 18, badge_y - 11, badge_x + 18, badge_y + 11, fill="#1E293B", outline="#94A3B8", width=1)
                c.create_text(badge_x, badge_y, text="zZ", font=("Consolas", 10, "bold"), fill="#FDE68A")
            else:
                with self._state_lock:
                    dot_color = str(self.session_summary.get("color") or "#94A3B8")
                dot_x = SPRITE_CANVAS_SIZE - 14
                dot_y = 14
                ring_color = "#1F2B3D" if prefs["theme"] == "spatial" else "#E2E5EB"
                c.create_oval(dot_x - 6, dot_y - 6, dot_x + 6, dot_y + 6, fill=ring_color, outline="#FFFFFF", width=1)
                c.create_oval(dot_x - 4, dot_y - 4, dot_x + 4, dot_y + 4, fill=dot_color, outline="")

            if self.excited_ticks > 0:
                sp = self.excited_ticks
                for dx, dy, col in ((-44, -36, "#F59E0B"), (44, -30, "#2F5BFF"), (0, -56, "#FACC15")):
                    r = 4 + (sp % 4)
                    c.create_polygon(
                        cx + dx, cy + dy - r,
                        cx + dx + r * 0.4, cy + dy - r * 0.4,
                        cx + dx + r, cy + dy,
                        cx + dx + r * 0.4, cy + dy + r * 0.4,
                        cx + dx, cy + dy + r,
                        cx + dx - r * 0.4, cy + dy + r * 0.4,
                        cx + dx - r, cy + dy,
                        cx + dx - r * 0.4, cy + dy - r * 0.4,
                        fill=col,
                        outline="#1C1B18",
                        width=1,
                    )

        def _draw_vector_fallback(self, c: Any, cx: float, cy: float, sprite_id: str) -> None:
            if sprite_id == "potato":
                self._draw_potato(c, cx, cy)
            elif sprite_id == "bananafish":
                self._draw_bananafish(c, cx, cy)
            elif sprite_id == "paperclip":
                self._draw_paperclip(c, cx, cy)
            elif sprite_id == "clayfrog":
                self._draw_clayfrog(c, cx, cy)
            elif sprite_id == "toast":
                self._draw_toast(c, cx, cy)
            elif sprite_id == "shrimp":
                self._draw_shrimp(c, cx, cy)
            elif sprite_id == "duck":
                self._draw_duck(c, cx, cy)
            elif sprite_id == "cactus":
                self._draw_cactus(c, cx, cy)
            elif sprite_id == "crttv":
                self._draw_crttv(c, cx, cy)
            elif sprite_id == "moai":
                self._draw_moai(c, cx, cy)
            elif sprite_id == "router":
                self._draw_router(c, cx, cy)
            else:
                self._draw_woodlog(c, cx, cy)

        def _draw_woodlog(self, c: Any, cx: float, cy: float) -> None:
            blink = self.blink_ticks > 0
            c.create_line(cx - 12, cy + 28, cx - 12, cy + 44, fill="#7C4A22", width=5, capstyle="round")
            c.create_line(cx + 12, cy + 28, cx + 12, cy + 44, fill="#7C4A22", width=5, capstyle="round")
            c.create_oval(cx - 26, cy + 38, cx - 2, cy + 54, fill="#2F5BFF", outline="#1C1B18", width=2)
            c.create_rectangle(cx - 25, cy + 48, cx - 3, cy + 54, fill="#FFFFFF", outline="#1C1B18", width=1)
            c.create_oval(cx + 2, cy + 38, cx + 26, cy + 54, fill="#EF4444", outline="#1C1B18", width=2)
            c.create_rectangle(cx + 3, cy + 48, cx + 25, cy + 54, fill="#FACC15", outline="#1C1B18", width=1)
            c.create_rectangle(cx - 22, cy - 34, cx + 22, cy + 30, fill="#B0743F", outline="#3E230F", width=2)
            c.create_oval(cx - 22, cy - 42, cx + 22, cy - 26, fill="#D8A773", outline="#3E230F", width=2)
            c.create_oval(cx - 13, cy - 38, cx + 13, cy - 30, fill="", outline="#8C592B", width=1)
            c.create_line(cx - 12, cy - 20, cx - 12, cy + 22, fill="#8C592B", width=1)
            c.create_line(cx + 13, cy - 16, cx + 13, cy + 24, fill="#8C592B", width=1)
            c.create_oval(cx - 26, cy - 28, cx - 19, cy - 21, fill="#966031", outline="#3E230F", width=2)
            bonk = -14 if (self.excited_ticks > 0 and (self.excited_ticks % 6) < 3) else 0
            c.create_line(cx - 22, cy + 2, cx - 36, cy + 16 + bonk, fill="#7C4A22", width=4, capstyle="round")
            c.create_line(cx - 36, cy + 16 + bonk, cx - 48, cy + 2 + bonk, fill="#9A6232", width=4)
            c.create_rectangle(cx - 56, cy - 6 + bonk, cx - 40, cy + 8 + bonk, fill="#C58B51", outline="#3E230F", width=2)
            c.create_line(cx + 22, cy + 2, cx + 34, cy + 18, fill="#7C4A22", width=4, capstyle="round")
            if blink:
                c.create_line(cx - 17, cy - 11, cx - 3, cy - 11, fill="#1C1B18", width=3)
                c.create_line(cx + 3, cy - 12, cx + 17, cy - 12, fill="#1C1B18", width=3)
            else:
                c.create_oval(cx - 19, cy - 22, cx - 1, cy - 2, fill="#FFFFFF", outline="#1C1B18", width=2)
                c.create_oval(cx + 2, cy - 20, cx + 18, cy - 4, fill="#FFFFFF", outline="#1C1B18", width=2)
                c.create_oval(cx - 12, cy - 14, cx - 5, cy - 7, fill="#1C1B18", outline="")
                c.create_oval(cx + 8, cy - 14, cx + 14, cy - 8, fill="#1C1B18", outline="")
            c.create_line(cx - 10, cy + 7, cx + 10, cy + 5, fill="#3E230F", width=2, capstyle="round")

        def _draw_potato(self, c: Any, cx: float, cy: float) -> None:
            wave = math.sin(self.tick * 0.4) * 7
            c.create_line(cx - 12, cy + 32, cx - 16, cy + 50, fill="#1C1B18", width=3)
            c.create_line(cx + 12, cy + 32, cx + 16, cy + 50, fill="#1C1B18", width=3)
            c.create_line(cx - 26, cy + 2, cx - 44, cy - 12 + wave, fill="#1C1B18", width=3)
            c.create_line(cx + 26, cy + 2, cx + 44, cy - 12 - wave, fill="#1C1B18", width=3)
            c.create_oval(cx - 28, cy - 36, cx + 28, cy + 36, fill="#C99A55", outline="#1C1B18", width=3)
            c.create_oval(cx - 18, cy + 16, cx - 10, cy + 22, fill="#9D7234", outline="")
            c.create_oval(cx + 14, cy - 22, cx + 20, cy - 16, fill="#9D7234", outline="")
            c.create_oval(cx - 36, cy - 34, cx - 28, cy - 24, fill="#60A5FA", outline="#1C1B18", width=1)
            c.create_oval(cx + 30, cy - 38, cx + 38, cy - 28, fill="#60A5FA", outline="#1C1B18", width=1)
            c.create_oval(cx - 22, cy - 22, cx + 2, cy + 2, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_line(cx - 20, cy - 10, cx - 14, cy - 10, fill="#EF4444", width=1)
            c.create_line(cx - 4, cy - 18, cx - 8, cy - 13, fill="#EF4444", width=1)
            c.create_oval(cx - 14, cy - 14, cx - 7, cy - 7, fill="#1C1B18", outline="")
            c.create_oval(cx + 8, cy - 15, cx + 20, cy - 5, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx + 12, cy - 12, cx + 16, cy - 8, fill="#1C1B18", outline="")
            c.create_arc(cx - 12, cy + 2, cx + 14, cy + 22, start=180, extent=180, fill="#7F1D1D", outline="#1C1B18", width=2)
            c.create_rectangle(cx - 3, cy + 12, cx + 4, cy + 19, fill="#FFFFFF", outline="#1C1B18", width=1)

        def _draw_bananafish(self, c: Any, cx: float, cy: float) -> None:
            c.create_oval(cx - 24, cy + 32, cx - 1, cy + 52, fill="#2F5BFF", outline="#1C1B18", width=2)
            c.create_rectangle(cx - 23, cy + 44, cx - 2, cy + 52, fill="#FFFFFF", outline="#1C1B18", width=1)
            c.create_oval(cx + 1, cy + 32, cx + 24, cy + 52, fill="#2F5BFF", outline="#1C1B18", width=2)
            c.create_rectangle(cx + 2, cy + 44, cx + 23, cy + 52, fill="#FFFFFF", outline="#1C1B18", width=1)
            c.create_polygon(cx - 24, cy + 8, cx - 44, cy - 6, cx - 40, cy + 24, fill="#EAB308", outline="#1C1B18", width=2)
            c.create_oval(cx - 26, cy - 8, cx + 26, cy + 34, fill="#FDE047", outline="#1C1B18", width=2)
            c.create_oval(cx - 12, cy - 48, cx + 12, cy - 4, fill="#FEF08A", outline="#1C1B18", width=2)
            c.create_polygon(cx - 12, cy - 10, cx - 32, cy - 22, cx - 24, cy + 2, fill="#FACC15", outline="#1C1B18", width=2)
            c.create_polygon(cx + 12, cy - 10, cx + 32, cy - 22, cx + 24, cy + 2, fill="#FACC15", outline="#1C1B18", width=2)
            c.create_oval(cx - 6, cy + 2, cx + 10, cy + 18, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx + 12, cy + 2, cx + 25, cy + 16, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx + 1, cy + 7, cx + 6, cy + 12, fill="#1C1B18", outline="")
            c.create_oval(cx + 17, cy + 7, cx + 22, cy + 12, fill="#1C1B18", outline="")
            c.create_oval(cx + 5, cy + 19, cx + 19, cy + 28, fill="#991B1B", outline="#1C1B18", width=2)

        def _draw_paperclip(self, c: Any, cx: float, cy: float) -> None:
            c.create_oval(cx - 18, cy - 42, cx + 18, cy + 42, fill="", outline="#1C1B18", width=11)
            c.create_oval(cx - 18, cy - 42, cx + 18, cy + 42, fill="", outline="#CBD5E1", width=6)
            c.create_oval(cx - 9, cy - 28, cx + 9, cy + 32, fill="", outline="#1C1B18", width=8)
            c.create_oval(cx - 9, cy - 28, cx + 9, cy + 32, fill="", outline="#E2E8F0", width=4)
            c.create_line(cx - 18, cy + 6, cx - 36, cy + 12, fill="#1C1B18", width=4)
            c.create_oval(cx - 46, cy + 4, cx - 30, cy + 20, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_line(cx + 18, cy + 6, cx + 38, cy + 2, fill="#1C1B18", width=4)
            c.create_oval(cx + 32, cy - 6, cx + 48, cy + 10, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx - 24, cy - 24, cx - 1, cy - 1, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_line(cx - 22, cy - 14, cx - 16, cy - 12, fill="#EF4444", width=1)
            c.create_oval(cx - 15, cy - 15, cx - 9, cy - 9, fill="#1C1B18", outline="")
            c.create_oval(cx + 2, cy - 20, cx + 22, cy - 4, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx + 9, cy - 14, cx + 14, cy - 9, fill="#1C1B18", outline="")
            c.create_line(cx - 24, cy - 28, cx - 2, cy - 20, fill="#1C1B18", width=4)
            c.create_line(cx + 2, cy - 20, cx + 24, cy - 26, fill="#1C1B18", width=4)
            c.create_oval(cx - 10, cy + 4, cx + 10, cy + 18, fill="#7F1D1D", outline="#1C1B18", width=2)
            c.create_line(cx - 7, cy + 8, cx + 7, cy + 8, fill="#FFFFFF", width=2)

        def _draw_clayfrog(self, c: Any, cx: float, cy: float) -> None:
            c.create_line(cx - 24, cy + 8, cx - 42, cy + 20, cx - 16, cy + 26, fill="#657E48", width=6, capstyle="round")
            c.create_line(cx + 24, cy + 8, cx + 42, cy + 20, cx + 16, cy + 26, fill="#657E48", width=6, capstyle="round")
            c.create_oval(cx - 28, cy - 26, cx + 28, cy + 40, fill="#849B63", outline="#1C1B18", width=2)
            c.create_polygon(
                cx - 20, cy - 22, cx - 24, cy - 40, cx - 10, cy - 32,
                cx - 2, cy - 44, cx + 6, cy - 30, cx + 12, cy - 22,
                fill="#E5DCCB", outline="#1C1B18", width=2,
            )
            c.create_oval(cx - 24, cy - 24, cx + 2, cy + 2, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx - 15, cy - 15, cx - 6, cy - 6, fill="#1C1B18", outline="")
            c.create_oval(cx + 6, cy - 18, cx + 24, cy - 4, fill="#9DB37D", outline="#1C1B18", width=2)
            c.create_line(cx + 9, cy - 11, cx + 21, cy - 11, fill="#1C1B18", width=3)
            c.create_arc(cx - 14, cy + 2, cx + 14, cy + 16, start=190, extent=160, style="arc", outline="#1C1B18", width=2)
            c.create_rectangle(cx - 14, cy + 18, cx + 14, cy + 38, fill="#2F5BFF", outline="#1C1B18", width=2)
            c.create_rectangle(cx - 10, cy + 21, cx + 10, cy + 33, fill="#60A5FA", outline="#1E40AF", width=1)

        def _draw_toast(self, c: Any, cx: float, cy: float) -> None:
            c.create_line(cx - 12, cy + 28, cx - 12, cy + 48, fill="#F97316", width=4)
            c.create_line(cx - 12, cy + 48, cx - 20, cy + 52, fill="#F97316", width=3)
            c.create_line(cx - 12, cy + 48, cx - 4, cy + 52, fill="#F97316", width=3)
            c.create_line(cx + 12, cy + 28, cx + 12, cy + 48, fill="#F97316", width=4)
            c.create_line(cx + 12, cy + 48, cx + 4, cy + 52, fill="#F97316", width=3)
            c.create_line(cx + 12, cy + 48, cx + 20, cy + 52, fill="#F97316", width=3)
            c.create_line(cx - 28, cy + 2, cx - 40, cy + 12, cx - 26, cy + 20, fill="#1C1B18", width=3)
            c.create_line(cx + 28, cy + 2, cx + 40, cy + 12, cx + 26, cy + 20, fill="#1C1B18", width=3)
            c.create_oval(cx - 32, cy - 36, cx + 4, cy - 6, fill="#5C3A21", outline="#1C1B18", width=2)
            c.create_oval(cx - 4, cy - 36, cx + 32, cy - 6, fill="#5C3A21", outline="#1C1B18", width=2)
            c.create_rectangle(cx - 28, cy - 22, cx + 28, cy + 30, fill="#5C3A21", outline="#1C1B18", width=2)
            c.create_oval(cx - 26, cy - 30, cx + 2, cy - 8, fill="#E5B97B", outline="")
            c.create_oval(cx - 2, cy - 30, cx + 26, cy - 8, fill="#E5B97B", outline="")
            c.create_rectangle(cx - 23, cy - 20, cx + 23, cy + 24, fill="#E5B97B", outline="")
            c.create_oval(cx - 19, cy - 16, cx - 1, cy + 2, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx + 3, cy - 13, cx + 18, cy + 1, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx - 11, cy - 9, cx - 6, cy - 4, fill="#1C1B18", outline="")
            c.create_oval(cx + 9, cy - 8, cx + 14, cy - 3, fill="#1C1B18", outline="")
            c.create_line(cx - 20, cy - 18, cx - 2, cy - 11, fill="#1C1B18", width=3)
            c.create_line(cx + 3, cy - 11, cx + 19, cy - 16, fill="#1C1B18", width=3)
            c.create_line(cx - 12, cy + 14, cx - 4, cy + 10, cx + 4, cy + 14, cx + 12, cy + 10, fill="#1C1B18", width=2)

        def _draw_shrimp(self, c: Any, cx: float, cy: float) -> None:
            c.create_rectangle(cx - 20, cy + 26, cx - 6, cy + 48, fill="#92400E", outline="#1C1B18", width=2)
            c.create_polygon(cx - 26, cy + 48, cx - 4, cy + 48, cx - 4, cy + 40, cx - 22, cy + 40, fill="#78350F", outline="#1C1B18", width=2)
            c.create_rectangle(cx + 6, cy + 26, cx + 20, cy + 48, fill="#92400E", outline="#1C1B18", width=2)
            c.create_polygon(cx + 4, cy + 48, cx + 26, cy + 48, cx + 22, cy + 40, cx + 4, cy + 40, fill="#78350F", outline="#1C1B18", width=2)
            c.create_oval(cx - 26, cy - 38, cx + 22, cy + 14, fill="#FB7185", outline="#1C1B18", width=2)
            c.create_oval(cx - 18, cy - 2, cx + 24, cy + 32, fill="#F43F5E", outline="#1C1B18", width=2)
            c.create_line(cx - 24, cy + 2, cx - 42, cy - 6, cx - 36, cy - 20, fill="#FB7185", width=6, capstyle="round")
            c.create_line(cx + 22, cy + 2, cx + 40, cy - 6, cx + 34, cy - 20, fill="#FB7185", width=6, capstyle="round")
            c.create_line(cx + 12, cy - 34, cx + 30, cy - 52, fill="#BE123C", width=2)
            c.create_line(cx + 4, cy - 36, cx + 18, cy - 54, fill="#BE123C", width=2)
            c.create_oval(cx - 10, cy - 24, cx + 4, cy - 10, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx + 4, cy - 24, cx + 18, cy - 10, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx - 4, cy - 18, cx + 1, cy - 13, fill="#1C1B18", outline="")
            c.create_oval(cx + 9, cy - 18, cx + 14, cy - 13, fill="#1C1B18", outline="")

        def _draw_duck(self, c: Any, cx: float, cy: float) -> None:
            c.create_polygon(cx - 24, cy + 48, cx - 4, cy + 48, cx - 12, cy + 32, fill="#F97316", outline="#1C1B18", width=2)
            c.create_polygon(cx + 4, cy + 48, cx + 24, cy + 48, cx + 12, cy + 32, fill="#F97316", outline="#1C1B18", width=2)
            c.create_oval(cx - 28, cy - 6, cx + 28, cy + 38, fill="#FACC15", outline="#1C1B18", width=2)
            c.create_oval(cx - 22, cy - 40, cx + 22, cy + 2, fill="#FDE047", outline="#1C1B18", width=2)
            c.create_rectangle(cx - 22, cy - 26, cx - 2, cy - 14, fill="#111827", outline="#1C1B18", width=2)
            c.create_rectangle(cx + 2, cy - 26, cx + 22, cy - 14, fill="#111827", outline="#1C1B18", width=2)
            c.create_line(cx - 2, cy - 22, cx + 2, cy - 22, fill="#111827", width=3)
            c.create_polygon(cx - 4, cy - 10, cx + 28, cy - 14, cx + 24, cy - 2, cx - 4, cy - 2, fill="#F97316", outline="#1C1B18", width=2)
            c.create_line(cx - 26, cy + 12, cx - 44, cy - 4, fill="#94A3B8", width=5, capstyle="round")
            c.create_oval(cx - 52, cy - 12, cx - 38, cy + 2, fill="#CBD5E1", outline="#1C1B18", width=2)

        def _draw_cactus(self, c: Any, cx: float, cy: float) -> None:
            c.create_polygon(cx - 24, cy + 18, cx + 24, cy + 18, cx + 18, cy + 48, cx - 18, cy + 48, fill="#EA580C", outline="#1C1B18", width=2)
            c.create_rectangle(cx - 28, cy + 12, cx + 28, cy + 22, fill="#F97316", outline="#1C1B18", width=2)
            c.create_oval(cx - 42, cy - 22, cx - 18, cy + 4, fill="#22C55E", outline="#1C1B18", width=2)
            c.create_oval(cx + 18, cy - 26, cx + 42, cy, fill="#22C55E", outline="#1C1B18", width=2)
            c.create_oval(cx - 20, cy - 40, cx + 20, cy + 16, fill="#16A34A", outline="#1C1B18", width=2)
            c.create_oval(cx - 18, cy - 28, cx, cy - 8, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx + 1, cy - 24, cx + 17, cy - 8, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx - 11, cy - 20, cx - 6, cy - 15, fill="#1C1B18", outline="")
            c.create_oval(cx + 7, cy - 18, cx + 12, cy - 13, fill="#1C1B18", outline="")
            c.create_oval(cx - 8, cy - 4, cx + 8, cy + 10, fill="#7F1D1D", outline="#1C1B18", width=2)

        def _draw_crttv(self, c: Any, cx: float, cy: float) -> None:
            c.create_line(cx - 14, cy + 22, cx - 16, cy + 48, fill="#1C1B18", width=4)
            c.create_line(cx + 14, cy + 22, cx + 16, cy + 48, fill="#1C1B18", width=4)
            c.create_line(cx - 10, cy - 32, cx - 26, cy - 52, fill="#1C1B18", width=3)
            c.create_line(cx + 10, cy - 32, cx + 26, cy - 52, fill="#1C1B18", width=3)
            c.create_rectangle(cx - 36, cy - 32, cx + 36, cy + 24, fill="#E7E0D2", outline="#1C1B18", width=2)
            c.create_rectangle(cx - 28, cy - 24, cx + 28, cy + 14, fill="#111827", outline="#374151", width=2)
            msg = "PROMPT!" if (self.excited_ticks > 0 or (self.tick // 18) % 2 == 0) else "404"
            col = "#FACC15" if msg == "PROMPT!" else "#60A5FA"
            c.create_text(cx, cy - 5, text=msg, font=("Consolas", 11, "bold"), fill=col)
            c.create_oval(cx + 16, cy + 18, cx + 26, cy + 32, fill="#E7E0D2", outline="#1C1B18", width=2)

        def _draw_moai(self, c: Any, cx: float, cy: float) -> None:
            c.create_polygon(
                cx - 22, cy - 42, cx + 22, cy - 42,
                cx + 28, cy + 22, cx + 18, cy + 42,
                cx - 18, cy + 42, cx - 28, cy + 22,
                fill="#9CA3AF", outline="#1C1B18", width=2,
            )
            c.create_rectangle(cx - 22, cy - 24, cx + 22, cy - 12, fill="#6B7280", outline="#1C1B18", width=2)
            c.create_polygon(cx - 6, cy - 12, cx + 6, cy - 12, cx + 9, cy + 14, cx - 9, cy + 14, fill="#B0B7C3", outline="#1C1B18", width=2)
            c.create_line(cx - 12, cy + 26, cx + 12, cy + 26, fill="#1C1B18", width=3)
            c.create_arc(cx - 34, cy - 50, cx + 34, cy + 6, start=0, extent=180, style="arc", outline="#2F5BFF", width=6)
            c.create_oval(cx - 38, cy - 16, cx - 22, cy + 12, fill="#2F5BFF", outline="#1C1B18", width=2)
            c.create_oval(cx + 22, cy - 16, cx + 38, cy + 12, fill="#2F5BFF", outline="#1C1B18", width=2)

        def _draw_router(self, c: Any, cx: float, cy: float) -> None:
            step = math.sin(self.tick * 0.35) * 4
            c.create_line(cx - 14, cy + 24, cx - 18, cy + 48 + step, fill="#1C1B18", width=3)
            c.create_line(cx + 14, cy + 24, cx + 18, cy + 48 - step, fill="#1C1B18", width=3)
            c.create_line(cx - 22, cy - 16, cx - 32, cy - 48, fill="#1C1B18", width=4)
            c.create_line(cx + 22, cy - 16, cx + 32, cy - 48, fill="#1C1B18", width=4)
            c.create_oval(cx - 36, cy - 52, cx - 28, cy - 44, fill="#F59E0B", outline="#1C1B18", width=1)
            c.create_oval(cx + 28, cy - 52, cx + 36, cy - 44, fill="#2F5BFF", outline="#1C1B18", width=1)
            c.create_rectangle(cx - 36, cy - 16, cx + 36, cy + 26, fill="#F8FAFC", outline="#1C1B18", width=2)
            c.create_oval(cx - 22, cy - 10, cx - 4, cy + 8, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx + 4, cy - 8, cx + 20, cy + 8, fill="#FFFFFF", outline="#1C1B18", width=2)
            c.create_oval(cx - 14, cy - 2, cx - 9, cy + 3, fill="#1C1B18", outline="")
            c.create_oval(cx + 10, cy - 2, cx + 15, cy + 3, fill="#1C1B18", outline="")
            led1 = "#22C55E" if (self.tick % 8) < 4 else "#86EFAC"
            led2 = "#F59E0B" if (self.tick % 6) < 3 else "#EF4444"
            c.create_oval(cx - 24, cy + 14, cx - 16, cy + 22, fill=led1, outline="#1C1B18", width=1)
            c.create_oval(cx - 8, cy + 14, cx, cy + 22, fill=led2, outline="#1C1B18", width=1)
            c.create_oval(cx + 8, cy + 14, cx + 16, cy + 22, fill="#2F5BFF", outline="#1C1B18", width=1)

        # ---------------- Sleek Rounded Speech Bubble Coach Card ----------------

        def _make_pill_button(
            self,
            parent: Any,
            text: str,
            bg: str,
            fg: str,
            hover_bg: str,
            surface_bg: str,
            command: Any,
            font_spec: tuple[Any, ...] = ("Microsoft JhengHei UI", 8, "bold"),
            pad_x: int = 10,
            height: int = 27,
        ) -> Any:
            font_obj = self._pill_fonts.get(font_spec)
            if font_obj is None:
                try:
                    import tkinter.font as tkfont

                    font_obj = tkfont.Font(root=self.root, font=font_spec)
                    self._pill_fonts[font_spec] = font_obj
                except Exception:
                    font_obj = None
            est_w = _measure_pill_width(text, pad_x=pad_x, font_obj=font_obj, min_width=58)
            btn_cv = tk.Canvas(
                parent,
                width=est_w,
                height=height,
                bg=surface_bg,
                highlightthickness=0,
                bd=0,
                cursor="hand2",
            )
            pts = build_rounded_bubble_points(
                1.0, 1.0, est_w - 1.5, height - 1.5,
                radius=(height - 2.0) / 2.0,
                pointer_side="none",
                tail_len=0.0,
            )
            shape = btn_cv.create_polygon(pts, fill=bg, outline="", width=0)
            btn_cv.create_text(est_w / 2.0, height / 2.0, text=text, fill=fg, font=font_spec)

            def on_enter(_e: Any) -> None:
                btn_cv.itemconfigure(shape, fill=hover_bg)

            def on_leave(_e: Any) -> None:
                btn_cv.itemconfigure(shape, fill=bg)

            def on_click(_e: Any) -> None:
                self._reset_auto_hide_timer()
                command()

            btn_cv.bind("<Enter>", on_enter)
            btn_cv.bind("<Leave>", on_leave)
            btn_cv.bind("<ButtonRelease-1>", on_click)
            return btn_cv

        def _draw_bubble_backdrop(
            self,
            cv: Any,
            win_w: int,
            win_h: int,
            pointer_side: str,
            theme: dict[str, str],
        ) -> None:
            cv.delete("bubble_bg")
            radius = 3.0 if prefs["theme"] == "win95" else 18.0
            pad_l = 13.0 if pointer_side == "left" else 5.0
            pad_r = 15.0 if pointer_side == "right" else 7.0
            pad_t = 4.0
            pad_b = 9.0
            x0, y0 = pad_l, pad_t
            x1, y1 = float(win_w) - pad_r, float(win_h) - pad_b
            tail_y = y1 - 44.0

            shadow_pts = build_rounded_bubble_points(
                x0 + 3.0, y0 + 4.0, x1 + 3.0, y1 + 4.0,
                radius=radius, pointer_side=pointer_side, pointer_y=tail_y + 4.0, tail_len=10.0,
            )
            cv.create_polygon(shadow_pts, fill=theme["shadow"], outline="", tags="bubble_bg")

            card_pts = build_rounded_bubble_points(
                x0, y0, x1, y1,
                radius=radius, pointer_side=pointer_side, pointer_y=tail_y, tail_len=10.0,
            )
            cv.create_polygon(
                card_pts,
                fill=theme["card"],
                outline=theme["card_border"],
                width=1.5,
                tags="bubble_bg",
            )
            cv.tag_lower("bubble_bg")

        def _show_bubble(self) -> None:
            self._close_bubble()
            self.bubble_open = True
            self.bubble_hovered = False
            theme = BUBBLE_THEMES.get(prefs["theme"], BUBBLE_THEMES["spatial"])
            win_bg = CHROMA_KEY if is_windows else theme["bg"]

            win = tk.Toplevel(self.root)
            win.overrideredirect(True)
            win.attributes("-topmost", bool(prefs["topmost"]))
            win.configure(bg=win_bg)
            if is_windows:
                try:
                    win.attributes("-transparentcolor", CHROMA_KEY)
                except tk.TclError:
                    pass
            self.bubble = win

            cv = tk.Canvas(win, width=BUBBLE_WIDTH, height=BUBBLE_MIN_HEIGHT, bg=win_bg, highlightthickness=0, bd=0)
            cv.pack(fill="both", expand=True)
            self.bubble_canvas = cv

            inner_w = BUBBLE_WIDTH - 46
            body = tk.Frame(cv, bg=theme["card"])

            active_raw: dict[str, Any] | None = None
            if self.entries:
                self.entry_idx = max(0, min(len(self.entries) - 1, self.entry_idx))
                active_raw = self.entries[self.entry_idx]
            is_win = _is_win_entry(active_raw)
            hdr_fg = theme["warn_fg"] if is_win else theme["accent"]

            # --- Discreet Top Bar ---
            top_bar = tk.Frame(body, bg=theme["card"])
            top_bar.pack(fill="x", pady=(0, 6))

            title_row = tk.Frame(top_bar, bg=theme["card"])
            title_row.pack(side="left")
            tk.Label(
                title_row,
                text=f"{_tk_glyph('spark' if is_win else 'bubble')} {_strip_leading_ui_emoji(self._t('win_header' if is_win else 'header'))}",
                bg=theme["card"], fg=hdr_fg,
                font=("Microsoft JhengHei UI", 9, "bold"),
            ).pack(side="left")

            state_text = (
                f"{_tk_glyph('pause')} {_strip_leading_ui_emoji(self._t('paused_pill'))}"
                if self.paused
                else f"\u25cf {_strip_leading_ui_emoji(self._t('watching_pill'))}"
            )
            state_fg = theme["warn_fg"] if self.paused else theme["ok_fg"]
            state_pill = tk.Label(
                title_row,
                text=state_text,
                bg=theme["pill_bg"], fg=state_fg,
                font=("Microsoft JhengHei UI", 7, "bold"),
                padx=4, pady=1, cursor="hand2",
            )
            state_pill.pack(side="left", padx=(4, 0))
            state_pill.bind("<Button-1>", lambda _e: self._toggle_pause())

            controls = tk.Frame(top_bar, bg=theme["card"])
            controls.pack(side="right")

            def icon_btn(txt: str, cmd: Any, active: bool = False) -> None:
                fg = theme["accent"] if active else theme["muted"]
                bg = theme["pill_bg"] if active else theme["card"]
                lbl = tk.Label(
                    controls, text=txt, bg=bg, fg=fg,
                    font=("Microsoft JhengHei UI", 8, "bold"),
                    padx=2, pady=1, cursor="hand2",
                )
                lbl.pack(side="left", padx=1)
                lbl.bind("<Enter>", lambda _e, w=lbl: w.configure(bg=theme["pill_hover"], fg=theme["ink"]))
                lbl.bind("<Leave>", lambda _e, w=lbl, b=bg, f=fg: w.configure(bg=b, fg=f))
                lbl.bind("<ButtonRelease-1>", lambda _e, fn=cmd: (self._reset_auto_hide_timer(), fn()))

            icon_btn(_tk_glyph("pin"), self._toggle_pin, active=self.bubble_pinned)
            icon_btn(_tk_glyph("play" if self.paused else "pause"), self._toggle_pause, active=self.paused)
            icon_btn(_tk_glyph("dice"), self._randomize_sprite)
            if len(self.entries) > 1:
                icon_btn(_tk_glyph("prev"), self._prev_entry)
                tk.Label(
                    controls,
                    text=f"{self.entry_idx + 1:02d}/{len(self.entries):02d}",
                    bg=theme["card"], fg=theme["muted"], font=("Consolas", 8),
                ).pack(side="left", padx=2)
                icon_btn(_tk_glyph("next"), self._next_entry)
            if self.tray is not None:
                icon_btn(_tk_glyph("hide"), self._hide_to_tray)
            icon_btn(_tk_glyph("close"), self._close_bubble)

            tk.Frame(body, bg=theme["code_border"], height=1).pack(fill="x", pady=(0, 8))

            # --- Card Body ---
            if not self.entries:
                tk.Label(
                    body,
                    text=self._t("empty_title"),
                    bg=theme["card"], fg=theme["ink"], font=("Microsoft JhengHei UI", 10, "bold"),
                    anchor="w", justify="left",
                ).pack(fill="x")
                tk.Label(
                    body,
                    text=self._t("empty_body"),
                    bg=theme["card"], fg=theme["muted"], font=("Microsoft JhengHei UI", 8),
                    wraplength=inner_w, anchor="w", justify="left",
                ).pack(fill="x", pady=(4, 10))
                btn_row = tk.Frame(body, bg=theme["card"])
                btn_row.pack(fill="x")
                self._make_pill_button(
                    btn_row, _strip_leading_ui_emoji(self._t("sync_all_btn")),
                    theme["btn_obs_bg"], theme["btn_obs_fg"], theme["btn_obs_hover"], theme["card"],
                    self._sync_all_obsidian,
                ).pack(side="left", padx=(0, 6))
                self._make_pill_button(
                    btn_row, _strip_leading_ui_emoji(self._t("web")),
                    theme["btn_sec_bg"], theme["btn_sec_fg"], theme["btn_sec_hover"], theme["card"],
                    self._open_web,
                ).pack(side="left")
            else:
                self.entry_idx = max(0, min(len(self.entries) - 1, self.entry_idx))
                raw_entry = self.entries[self.entry_idx]
                eid = str(raw_entry.get("id") or "")
                show_orig = eid in self.show_original_ids
                loc_candidate = localize_sprite_entry(raw_entry, str(prefs["lang"]), self.custom_recipes)
                has_loc = loc_candidate is not raw_entry
                entry = raw_entry if show_orig else loc_candidate
                entry_is_win = _is_win_entry(entry)

                local_name = entry.get("term_local") or entry.get("term_zh") or ""
                title_text = entry.get("term", "") + (f" · {local_name}" if local_name else "")

                tk.Label(
                    body,
                    text=title_text,
                    bg=theme["card"], fg=theme["ink"], font=("Microsoft JhengHei UI", 10, "bold"),
                    wraplength=inner_w, anchor="w", justify="left",
                ).pack(fill="x")

                raw_spoken = str(entry.get("spoken_phrase") or "").strip()
                if raw_spoken:
                    is_long = len(raw_spoken) > 36
                    if self.quote_expanded or not is_long:
                        shown_quote = raw_spoken
                        arrow = " ▴" if is_long else ""
                    else:
                        shown_quote = raw_spoken[:34].rstrip() + "…"
                        arrow = " ▾"
                    spoken_box = tk.Frame(body, bg=theme["spoken_bg"], padx=8, pady=4)
                    spoken_box.pack(fill="x", pady=(6, 6))
                    spoken_lbl = tk.Label(
                        spoken_box,
                        text=f"💬 {self._t('win_spoken_label' if entry_is_win else 'spoken_label')}: 「{shown_quote}」{arrow}",
                        bg=theme["spoken_bg"], fg=theme["spoken_fg"],
                        font=("Microsoft JhengHei UI", 8),
                        wraplength=inner_w - 16, anchor="w", justify="left",
                        cursor="hand2" if is_long else "",
                    )
                    spoken_lbl.pack(fill="x")
                    if is_long:
                        spoken_lbl.bind("<ButtonRelease-1>", lambda _e: self._toggle_quote_expand())
                    if has_loc:
                        orig_lbl = tk.Label(
                            spoken_box,
                            text=f"🌐 {self._t('show_loc' if show_orig else 'show_orig')}",
                            bg=theme["spoken_bg"], fg=theme["accent"],
                            font=("Microsoft JhengHei UI", 7, "bold"),
                            anchor="e", cursor="hand2",
                        )
                        orig_lbl.pack(fill="x", pady=(2, 0))
                        orig_lbl.bind("<ButtonRelease-1>", lambda _e, key=eid: self._toggle_entry_original(key))

                raw_upgrade = str(entry.get("prompt_upgrade") or entry.get("plain_explanation") or "")
                upgrade_text = prevent_orphan_cjk_wrap(raw_upgrade)
                tk.Label(
                    body,
                    text=self._t("win_upgrade_label" if entry_is_win else "upgrade_label"),
                    bg=theme["card"], fg=theme["muted"], font=("Microsoft JhengHei UI", 8, "bold"),
                    anchor="w",
                ).pack(fill="x", pady=(2, 2))

                code_wrap = tk.Frame(body, bg=theme["code_border"], padx=1, pady=1)
                code_wrap.pack(fill="x", pady=(0, 9))
                code_inner = tk.Frame(code_wrap, bg=theme["code_bg"])
                code_inner.pack(fill="x")
                tk.Frame(code_inner, bg=hdr_fg, width=3).pack(side="left", fill="y")
                tk.Label(
                    code_inner,
                    text=upgrade_text,
                    bg=theme["code_bg"], fg=theme["code_fg"], font=("Consolas", 8),
                    wraplength=inner_w - 24, anchor="w", justify="left", padx=8, pady=6,
                ).pack(side="left", fill="x", expand=True)

                btn_row = tk.Frame(body, bg=theme["card"])
                btn_row.pack(fill="x")
                self._make_pill_button(
                    btn_row, _strip_leading_ui_emoji(self._t("copy")),
                    theme["btn_primary_bg"], theme["btn_primary_fg"], theme["btn_primary_hover"], theme["card"],
                    lambda txt=raw_upgrade: self._copy_prompt(txt),
                ).pack(side="left", padx=(0, 6))
                self._make_pill_button(
                    btn_row, _strip_leading_ui_emoji(self._t("obsidian")),
                    theme["btn_obs_bg"], theme["btn_obs_fg"], theme["btn_obs_hover"], theme["card"],
                    lambda e=raw_entry: self._export_single_obsidian(e),
                ).pack(side="left", padx=(0, 6))
                self._make_pill_button(
                    btn_row, _strip_leading_ui_emoji(self._t("web")),
                    theme["btn_sec_bg"], theme["btn_sec_fg"], theme["btn_sec_hover"], theme["card"],
                    self._open_web,
                ).pack(side="right")

            status_fg = theme["ok_fg"]
            cur_status = self.status_var.get()
            if self.paused and not cur_status:
                self.status_var.set(self._t("paused_hint"))
                status_fg = theme["warn_fg"]
            elif is_win and cur_status == self._t("win_badge"):
                status_fg = theme["warn_fg"]
            elif cur_status == self._t("paused_hint"):
                status_fg = theme["warn_fg"]
            self.status_label = tk.Label(
                body,
                textvariable=self.status_var,
                bg=theme["card"], fg=status_fg, font=("Microsoft JhengHei UI", 8, "bold"),
                anchor="w",
            )
            self.status_label.pack(fill="x", pady=(4, 0))

            if not self.paused:
                fresh_summary = read_agent_session_summary(paths.data_dir, str(prefs["lang"]))
                self._last_session_ttl_check = time.monotonic()
                with self._state_lock:
                    self.session_summary = fresh_summary
                    sess_summary = dict(self.session_summary)
            else:
                with self._state_lock:
                    sess_summary = _format_agent_session_summary(self.session_summary, str(prefs["lang"]))
                    self.session_summary = sess_summary

            agent_bar = tk.Frame(body, bg=theme["pill_bg"], padx=7, pady=3)
            agent_bar.pack(fill="x", pady=(4, 1))
            dot_cv = tk.Canvas(agent_bar, width=10, height=10, bg=theme["pill_bg"], highlightthickness=0, bd=0)
            dot_cv.create_oval(2, 2, 8, 8, fill=sess_summary["color"], outline="")
            dot_cv.pack(side="left", padx=(0, 5))
            tk.Label(
                agent_bar,
                text=sess_summary["badge_text_clean"],
                bg=theme["pill_bg"], fg=theme["pill_fg"], font=("Microsoft JhengHei UI", 7, "bold"),
                anchor="w", wraplength=inner_w - 30, justify="left",
            ).pack(side="left", fill="x", expand=True)

            footer = tk.Frame(body, bg=theme["card"])
            footer.pack(fill="x", pady=(3, 0))
            tk.Label(
                footer,
                text=_strip_leading_ui_emoji(self._t("privacy_badge")),
                bg=theme["card"], fg=theme["muted"], font=("Microsoft JhengHei UI", 7),
                anchor="w", wraplength=inner_w - 64, justify="left",
            ).pack(side="left", fill="x", expand=True)
            tk.Label(
                footer,
                textvariable=self.timer_var,
                bg=theme["card"], fg=theme["muted"], font=("Consolas", 7),
                anchor="e",
            ).pack(side="right")

            body.update_idletasks()
            req_inner_h = body.winfo_reqheight()
            win_h = max(BUBBLE_MIN_HEIGHT, req_inner_h + 36)
            vx0, vy0, vx1, vy1 = _get_virtual_screen_bounds(self.screen_w, self.screen_h)
            bx, by = compute_bubble_position(
                self.pos_x, self.pos_y, SPRITE_CANVAS_SIZE, BUBBLE_WIDTH, win_h, vx1, vy1, min_x=vx0, min_y=vy0
            )
            pointer_side = "right" if bx < self.pos_x else ("left" if bx > self.pos_x + SPRITE_CANVAS_SIZE // 2 else "none")
            pad_l = 13 if pointer_side == "left" else 5

            cv.configure(width=BUBBLE_WIDTH, height=win_h)
            self._draw_bubble_backdrop(cv, BUBBLE_WIDTH, win_h, pointer_side, theme)
            cv.create_window(pad_l + 14, 14, window=body, anchor="nw", width=inner_w)

            win.geometry(f"{BUBBLE_WIDTH}x{win_h}+{bx}+{by}")
            win.bind("<Button-3>", self._on_right_click)
            win.bind("<Enter>", self._on_bubble_enter)
            win.bind("<Leave>", self._on_bubble_leave)

            self._reset_auto_hide_timer()

        def _toggle_entry_original(self, entry_id: str) -> None:
            if entry_id in self.show_original_ids:
                self.show_original_ids.discard(entry_id)
            else:
                self.show_original_ids.add(entry_id)
            if self.bubble_open:
                self._show_bubble()

        def _close_bubble(self) -> None:
            self._close_menu_pop()
            if self.auto_hide_job is not None:
                try:
                    self.root.after_cancel(self.auto_hide_job)
                except tk.TclError:
                    pass
                self.auto_hide_job = None
            if self.bubble is not None:
                try:
                    self.bubble.destroy()
                except tk.TclError:
                    pass
                self.bubble = None
            self.bubble_canvas = None
            self.bubble_open = False
            self.bubble_hovered = False

        def _reposition_bubble(self) -> None:
            if self.bubble is None:
                return
            try:
                self.bubble.update_idletasks()
                bh = max(BUBBLE_MIN_HEIGHT, self.bubble.winfo_height())
                vx0, vy0, vx1, vy1 = _get_virtual_screen_bounds(self.screen_w, self.screen_h)
                bx, by = compute_bubble_position(
                    self.pos_x, self.pos_y, SPRITE_CANVAS_SIZE, BUBBLE_WIDTH, bh, vx1, vy1, min_x=vx0, min_y=vy0
                )
                self.bubble.geometry(f"+{bx}+{by}")
            except tk.TclError:
                pass

        def _update_timer_label(self) -> None:
            if self.bubble_pinned:
                self.timer_var.set(_strip_leading_ui_emoji(self._t("pinned_pill")))
            elif auto_hide_sec <= 0:
                self.timer_var.set("")
            else:
                self.timer_var.set(
                    _strip_leading_ui_emoji(self._t("auto_hide_fmt").format(sec=max(0, self.auto_hide_remaining)))
                )

        def _reset_auto_hide_timer(self) -> None:
            if self.auto_hide_job is not None:
                try:
                    self.root.after_cancel(self.auto_hide_job)
                except tk.TclError:
                    pass
                self.auto_hide_job = None
            self.auto_hide_remaining = int(round(auto_hide_sec))
            self._update_timer_label()
            if self.bubble_open and auto_hide_sec > 0:
                self.auto_hide_job = self.root.after(1000, self._tick_auto_hide)

        def _tick_auto_hide(self) -> None:
            self.auto_hide_job = None
            if not self.bubble_open or auto_hide_sec <= 0:
                return
            if not self.bubble_pinned and not self.bubble_hovered:
                self.auto_hide_remaining -= 1
                self._update_timer_label()
                if self.auto_hide_remaining <= 0:
                    self._close_bubble()
                    return
            self.auto_hide_job = self.root.after(1000, self._tick_auto_hide)

        def _on_bubble_enter(self, _event: Any) -> None:
            self.bubble_hovered = True

        def _on_bubble_leave(self, event: Any) -> None:
            if self.bubble is None:
                return
            try:
                bx = self.bubble.winfo_rootx()
                by = self.bubble.winfo_rooty()
                bw = self.bubble.winfo_width()
                bh = self.bubble.winfo_height()
                if bx <= event.x_root < bx + bw and by <= event.y_root < by + bh:
                    return
            except tk.TclError:
                pass
            self.bubble_hovered = False

        def _toggle_pin(self) -> None:
            self.bubble_pinned = not self.bubble_pinned
            self._update_timer_label()
            if self.bubble_open:
                self._show_bubble()

        def _toggle_quote_expand(self) -> None:
            self.quote_expanded = not self.quote_expanded
            if self.bubble_open:
                self._show_bubble()

        def _toggle_pause(self) -> None:
            with self._state_lock:
                self.paused = not self.paused
                prefs["paused"] = self.paused
                paused_now = self.paused
            save_sprite_prefs(paths.data_dir, prefs)
            if paused_now:
                if self.poll_job is not None:
                    try:
                        self.root.after_cancel(self.poll_job)
                    except tk.TclError:
                        pass
                    self.poll_job = None
                self.status_var.set(self._t("paused_hint"))
            else:
                self.last_vocab_sig = self._path_sig(paths.json_path)
                self.last_session_sig = self._path_sig(session_path)
                self.last_sig = self._file_signature()
                self.custom_recipes = load_custom_recipes_list(custom_recipes_path)
                fresh_summary = read_agent_session_summary(paths.data_dir, str(prefs["lang"]))
                self._last_session_ttl_check = time.monotonic()
                with self._state_lock:
                    self.session_summary = fresh_summary
                self.status_var.set("")
                self._schedule_poll()
            self._draw_sprite()
            if self.bubble_open:
                self._show_bubble()

        def _schedule_poll(self) -> None:
            if self.paused:
                return
            if self.poll_job is not None:
                try:
                    self.root.after_cancel(self.poll_job)
                except tk.TclError:
                    pass
            self.poll_job = self.root.after(int(max(0.1, args.interval) * 1000), self._poll_vocab)

        def _set_status(self, message: str, is_error: bool = False, is_win: bool = False) -> None:
            theme = BUBBLE_THEMES.get(prefs["theme"], BUBBLE_THEMES["spatial"])
            self.status_var.set(message)
            if hasattr(self, "status_label") and self.bubble is not None:
                try:
                    fg = theme["err_fg"] if is_error else (theme["warn_fg"] if is_win else theme["ok_fg"])
                    self.status_label.configure(fg=fg)
                except tk.TclError:
                    pass
            if self.status_clear_job is not None:
                try:
                    self.root.after_cancel(self.status_clear_job)
                except tk.TclError:
                    pass
            self.status_clear_job = self.root.after(2600, lambda: self.status_var.set(""))

        def _copy_prompt(self, text: str) -> None:
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            self.root.update()
            self._set_status(self._t("copied"))

        def _export_single_obsidian(self, entry: dict[str, Any]) -> None:
            vaults = log_vocab.discover_obsidian_vaults()
            if vaults:
                try:
                    store = log_vocab.load_store(paths.json_path)
                    _export_to_obsidian_with_lang(
                        store,
                        Path(vaults[0]["path"]),
                        lang=self.prefs.get("lang"),
                        folder="Speak-to-Learn",
                        entry_id=entry.get("id"),
                    )
                    self._set_status(f"{self._t('obs_ok')} ({vaults[0]['name']})")
                    return
                except (ValueError, KeyError, OSError):
                    pass
            uri = build_obsidian_uri(entry, lang=self.prefs.get("lang"))
            webbrowser.open(uri)
            self._set_status(self._t("obs_uri"))

        def _sync_all_obsidian(self) -> None:
            vaults = log_vocab.discover_obsidian_vaults()
            if not vaults:
                self._set_status("Obsidian vault not found", is_error=True)
                return
            try:
                store = log_vocab.load_store(paths.json_path)
                res = _export_to_obsidian_with_lang(
                    store,
                    Path(vaults[0]["path"]),
                    lang=self.prefs.get("lang"),
                    folder="Speak-to-Learn",
                    include_starter_pack=True,
                )
                self._set_status(
                    f"{self._t('obs_all_ok')} ({res['exported_notes']}+{res['starter_notes']} -> {vaults[0]['name']})"
                )
            except (ValueError, KeyError, OSError) as exc:
                self._set_status(str(exc), is_error=True)

        def _open_web(self) -> None:
            webbrowser.open(args.web_url)

        def _sync_entry_badge_on_switch(self) -> None:
            cur = self.status_var.get()
            if cur in (self._t("new_badge"), self._t("win_badge")) and self.entries:
                target_is_win = _is_win_entry(self.entries[self.entry_idx])
                self.status_var.set(self._t("win_badge" if target_is_win else "new_badge"))

        def _prev_entry(self) -> None:
            if self.entries:
                self.entry_idx = (self.entry_idx - 1) % len(self.entries)
                self.quote_expanded = False
                self._sync_entry_badge_on_switch()
                self._show_bubble()

        def _next_entry(self) -> None:
            if self.entries:
                self.entry_idx = (self.entry_idx + 1) % len(self.entries)
                self.quote_expanded = False
                self._sync_entry_badge_on_switch()
                self._show_bubble()

        def _randomize_sprite(self) -> None:
            customs = discover_custom_sprites(sprites_dir)
            new_id = pick_random_sprite_id(str(prefs.get("sprite") or "woodlog"), customs)
            self._select_sprite(new_id)

        # ---------------- Mouse & Context Menu ----------------

        def _on_press(self, event: Any) -> None:
            self._drag_start_x = event.x_root
            self._drag_start_y = event.y_root
            self._win_start_x = self.pos_x
            self._win_start_y = self.pos_y
            self._dragged = False

        def _on_drag(self, event: Any) -> None:
            dx = event.x_root - self._drag_start_x
            dy = event.y_root - self._drag_start_y
            if abs(dx) > 4 or abs(dy) > 4:
                self._dragged = True
            if self._dragged:
                vx0, vy0, vx1, vy1 = _get_virtual_screen_bounds(self.screen_w, self.screen_h)
                self.pos_x = max(vx0, min(max(vx0, vx1 - SPRITE_CANVAS_SIZE), self._win_start_x + dx))
                self.pos_y = max(vy0, min(max(vy0, vy1 - SPRITE_CANVAS_SIZE), self._win_start_y + dy))
                self.root.geometry(f"+{self.pos_x}+{self.pos_y}")
                self._reposition_bubble()

        def _on_release(self, _event: Any) -> None:
            if self._dragged:
                prefs["x"] = self.pos_x
                prefs["y"] = self.pos_y
                save_sprite_prefs(paths.data_dir, prefs)
            else:
                self.excited_ticks = 14
                if self.bubble_open:
                    self._close_bubble()
                else:
                    self._show_bubble()

        def _select_sprite(self, sprite_id: str) -> None:
            norm = normalize_sprite_id(sprite_id, discover_custom_sprites(sprites_dir))
            prefs["sprite"] = norm
            save_sprite_prefs(paths.data_dir, prefs)
            self._load_active_sprite_photo()
            if self.tray is not None:
                self.tray.update_sprite(norm)
            self.excited_ticks = 18
            self._draw_sprite()

        def _select_theme(self, theme_id: str) -> None:
            prefs["theme"] = theme_id
            save_sprite_prefs(paths.data_dir, prefs)
            if not is_windows:
                bg = BUBBLE_THEMES[theme_id]["bg"]
                self.root.configure(bg=bg)
                self.canvas.configure(bg=bg)
            if self.bubble_open:
                self._show_bubble()

        def _select_lang(self, lang_code: str) -> None:
            if not self.paused:
                fresh_summary = read_agent_session_summary(paths.data_dir, lang_code)
            else:
                fresh_summary = None
            with self._state_lock:
                prefs["lang"] = lang_code
                if fresh_summary is not None:
                    self.session_summary = fresh_summary
                else:
                    self.session_summary = _format_agent_session_summary(self.session_summary, lang_code)
            save_sprite_prefs(paths.data_dir, prefs)
            if self.bubble_open:
                self._show_bubble()

        def _toggle_topmost(self) -> None:
            prefs["topmost"] = not bool(prefs["topmost"])
            save_sprite_prefs(paths.data_dir, prefs)
            self.root.attributes("-topmost", prefs["topmost"])
            if self.bubble is not None:
                self.bubble.attributes("-topmost", prefs["topmost"])

        def _on_right_click(self, event: Any) -> None:
            self._close_menu_pop()
            if not self.paused:
                fresh_summary = read_agent_session_summary(paths.data_dir, str(prefs["lang"]))
                with self._state_lock:
                    self.session_summary = fresh_summary
                    sess_summary = dict(self.session_summary)
            else:
                with self._state_lock:
                    sess_summary = _format_agent_session_summary(self.session_summary, str(prefs["lang"]))
                    self.session_summary = sess_summary

            theme = BUBBLE_THEMES.get(prefs["theme"], BUBBLE_THEMES["spatial"])
            pop = tk.Toplevel(self.root)
            pop.withdraw()
            pop.overrideredirect(True)
            pop.attributes("-topmost", bool(prefs["topmost"]))
            pop.configure(bg=theme["card_border"])
            self.menu_pop = pop

            inner = tk.Frame(pop, bg=theme["card"], padx=9, pady=8)
            inner.pack(fill="both", expand=True, padx=1, pady=1)

            def _place_pop() -> None:
                if self.menu_pop is not pop:
                    return
                pop.update_idletasks()
                pw = max(276, pop.winfo_reqwidth())
                ph = pop.winfo_reqheight()
                vx0, vy0, vx1, vy1 = _get_virtual_screen_bounds(self.screen_w, self.screen_h)
                px = min(max(vx0 + 8, int(event.x_root) - pw + 24), max(vx0 + 8, vx1 - pw - 8))
                py = min(max(vy0 + 8, int(event.y_root) - ph + 12), max(vy0 + 8, vy1 - ph - 8))
                pop.geometry(f"{pw}x{ph}+{px}+{py}")

            # 1. Read-only live agent row (single dot + clean model name)
            sess_card = tk.Frame(inner, bg=theme["pill_bg"], padx=8, pady=6)
            sess_card.pack(fill="x", pady=(0, 6))
            sdot = tk.Canvas(sess_card, width=9, height=9, bg=theme["pill_bg"], highlightthickness=0, bd=0)
            sdot.create_oval(1, 1, 8, 8, fill=sess_summary["color"], outline="")
            sdot.pack(side="left", padx=(0, 6))
            tk.Label(
                sess_card,
                text=sess_summary["badge_text_clean"],
                bg=theme["pill_bg"],
                fg=theme["ink"],
                font=("Microsoft JhengHei UI", 8, "bold"),
                anchor="w",
                wraplength=228,
                justify="left",
            ).pack(side="left", fill="x", expand=True)

            def _add_sep() -> None:
                tk.Frame(inner, bg=theme["code_border"], height=1).pack(fill="x", pady=5)

            def _add_row(glyph: str, label: str, command: Any, *, active: bool = False) -> tk.Frame:
                base_bg = theme["pill_bg"] if active else theme["card"]
                fg = theme["accent"] if active else theme["ink"]
                row = tk.Frame(inner, bg=base_bg, padx=7, pady=5, cursor="hand2")
                row.pack(fill="x", pady=1)
                g_lbl = tk.Label(
                    row, text=glyph, bg=base_bg, fg=theme["accent"] if active else theme["muted"],
                    font=("Consolas", 8, "bold"), width=2, anchor="center",
                )
                g_lbl.pack(side="left", padx=(0, 4))
                t_lbl = tk.Label(
                    row, text=label, bg=base_bg, fg=fg,
                    font=("Microsoft JhengHei UI", 8, "bold" if active else "normal"),
                    anchor="w",
                )
                t_lbl.pack(side="left", fill="x", expand=True)

                def _hover_in(_e: Any) -> None:
                    for w in (row, g_lbl, t_lbl):
                        w.configure(bg=theme["pill_hover"])

                def _hover_out(_e: Any) -> None:
                    for w in (row, g_lbl, t_lbl):
                        w.configure(bg=base_bg)

                def _click(_e: Any) -> None:
                    self._close_menu_pop()
                    command()

                for w in (row, g_lbl, t_lbl):
                    w.bind("<Enter>", _hover_in)
                    w.bind("<Leave>", _hover_out)
                    w.bind("<ButtonRelease-1>", _click)
                return row

            _add_row(
                _tk_glyph("bubble"),
                _strip_leading_ui_emoji(self._t("menu_toggle")),
                lambda: self._close_bubble() if self.bubble_open else self._show_bubble(),
            )
            if self.tray is not None:
                _add_row(_tk_glyph("hide"), _strip_leading_ui_emoji(self._t("menu_hide_tray")), self._hide_to_tray)
            _add_row(
                _tk_glyph("play" if self.paused else "pause"),
                _strip_leading_ui_emoji(self._t("menu_resume" if self.paused else "menu_pause")),
                self._toggle_pause,
                active=self.paused,
            )
            _add_row(_tk_glyph("dice"), _strip_leading_ui_emoji(self._t("random_btn")), self._randomize_sprite)

            # Expandable 3D Mascots Scroll List
            sprites_expanded = [False]
            sprite_hdr = tk.Frame(inner, bg=theme["card"], padx=7, pady=5, cursor="hand2")
            sprite_hdr.pack(fill="x", pady=1)
            sh_g = tk.Label(sprite_hdr, text=_tk_glyph("next"), bg=theme["card"], fg=theme["muted"], font=("Consolas", 9, "bold"), width=2)
            sh_g.pack(side="left", padx=(0, 4))
            sh_t = tk.Label(
                sprite_hdr,
                text=_strip_leading_ui_emoji(self._t("menu_sprite")),
                bg=theme["card"], fg=theme["ink"], font=("Microsoft JhengHei UI", 8), anchor="w",
            )
            sh_t.pack(side="left", fill="x", expand=True)

            sprite_box = tk.Frame(inner, bg=theme["pill_bg"], padx=2, pady=2)
            scv = tk.Canvas(sprite_box, width=242, height=160, bg=theme["pill_bg"], highlightthickness=0, bd=0)
            ssb = tk.Scrollbar(sprite_box, orient="vertical", command=scv.yview)
            s_list = tk.Frame(scv, bg=theme["pill_bg"])
            s_list.bind("<Configure>", lambda _e: scv.configure(scrollregion=scv.bbox("all")))
            scv.create_window((0, 0), window=s_list, anchor="nw", width=224)
            scv.configure(yscrollcommand=ssb.set)
            scv.pack(side="left", fill="both", expand=True)
            ssb.pack(side="right", fill="y")

            all_sprite_items = list(BUILTIN_SPRITES) + list(discover_custom_sprites(sprites_dir))
            for item in all_sprite_items:
                sid = str(item["id"])
                is_cur = prefs["sprite"] == sid
                s_lbl_txt = _localized_sprite_label(item, str(prefs["lang"]))
                item_bg = theme["pill_hover"] if is_cur else theme["pill_bg"]
                item_fg = theme["accent"] if is_cur else theme["ink"]
                sl = tk.Label(
                    s_list,
                    text=("\u2713 " if is_cur else "   ") + s_lbl_txt,
                    bg=item_bg, fg=item_fg,
                    font=("Microsoft JhengHei UI", 8, "bold" if is_cur else "normal"),
                    anchor="w", padx=6, pady=3, cursor="hand2",
                )
                sl.pack(fill="x")
                sl.bind("<Enter>", lambda _e, w=sl: w.configure(bg=theme["pill_hover"]))
                sl.bind("<Leave>", lambda _e, w=sl, b=item_bg: w.configure(bg=b))
                sl.bind("<ButtonRelease-1>", lambda _e, target=sid: (self._close_menu_pop(), self._select_sprite(target)))

            open_custom = tk.Label(
                sprite_box,
                text=_strip_leading_ui_emoji(self._t("menu_open_sprites")),
                bg=theme["card"], fg=theme["accent"], font=("Microsoft JhengHei UI", 7, "bold"),
                anchor="w", padx=6, pady=4, cursor="hand2",
            )
            open_custom.pack(fill="x", side="bottom")
            open_custom.bind("<ButtonRelease-1>", lambda _e: (self._close_menu_pop(), _open_folder_in_os(sprites_dir)))

            def _toggle_sprite_drawer(_e: Any = None) -> None:
                sprites_expanded[0] = not sprites_expanded[0]
                if sprites_expanded[0]:
                    sh_g.configure(text=_tk_glyph("hide"))
                    sprite_box.pack(fill="x", after=sprite_hdr, pady=(2, 4))
                else:
                    sh_g.configure(text=_tk_glyph("next"))
                    sprite_box.pack_forget()
                _place_pop()

            for w in (sprite_hdr, sh_g, sh_t):
                w.bind("<Enter>", lambda _e: [x.configure(bg=theme["pill_hover"]) for x in (sprite_hdr, sh_g, sh_t)])
                w.bind("<Leave>", lambda _e: [x.configure(bg=theme["card"]) for x in (sprite_hdr, sh_g, sh_t)])
                w.bind("<ButtonRelease-1>", _toggle_sprite_drawer)

            _add_sep()

            # 1-Click Theme Segmented Row (Concept B vs Concept D)
            tk.Label(
                inner, text=_strip_leading_ui_emoji(self._t("menu_theme")),
                bg=theme["card"], fg=theme["muted"], font=("Microsoft JhengHei UI", 7, "bold"), anchor="w", padx=7,
            ).pack(fill="x", pady=(0, 3))
            t_row = tk.Frame(inner, bg=theme["card"], padx=6)
            t_row.pack(fill="x", pady=(0, 4))
            for col_idx, (tid, key_name) in enumerate((("spatial", "theme_spatial"), ("swiss", "theme_swiss"))):
                is_act = prefs["theme"] == tid
                c_bg = theme["btn_primary_bg"] if is_act else theme["pill_bg"]
                c_fg = theme["btn_primary_fg"] if is_act else theme["ink"]
                tb = tk.Label(
                    t_row, text=self._t(key_name), bg=c_bg, fg=c_fg,
                    font=("Microsoft JhengHei UI", 8, "bold"), padx=8, pady=4, cursor="hand2", anchor="center",
                )
                tb.grid(row=0, column=col_idx, sticky="ew", padx=(0 if col_idx == 0 else 3, 3 if col_idx == 0 else 0))
                t_row.columnconfigure(col_idx, weight=1)
                tb.bind("<ButtonRelease-1>", lambda _e, k=tid: (self._close_menu_pop(), self._select_theme(k)))

            # 1-Click 6-Language Pill Grid
            tk.Label(
                inner, text=_strip_leading_ui_emoji(self._t("menu_lang")),
                bg=theme["card"], fg=theme["muted"], font=("Microsoft JhengHei UI", 7, "bold"), anchor="w", padx=7,
            ).pack(fill="x", pady=(2, 3))
            l_grid = tk.Frame(inner, bg=theme["card"], padx=6)
            l_grid.pack(fill="x", pady=(0, 2))
            lang_chips = [
                ("zh-HK", "廣東話"),
                ("en", "English"),
                ("zh-CN", "简体"),
                ("ja", "日本語"),
                ("ko", "한국어"),
                ("es", "Español"),
            ]
            for idx_l, (code, lbl_short) in enumerate(lang_chips):
                is_l = prefs["lang"] == code
                l_bg = theme["btn_primary_bg"] if is_l else theme["pill_bg"]
                l_fg = theme["btn_primary_fg"] if is_l else theme["ink"]
                lb = tk.Label(
                    l_grid, text=lbl_short, bg=l_bg, fg=l_fg,
                    font=("Microsoft JhengHei UI", 7, "bold"), padx=6, pady=3, cursor="hand2", anchor="center",
                )
                r_idx, c_idx = divmod(idx_l, 3)
                lb.grid(row=r_idx, column=c_idx, sticky="ew", padx=2, pady=2)
                l_grid.columnconfigure(c_idx, weight=1)
                lb.bind("<ButtonRelease-1>", lambda _e, lc=code: (self._close_menu_pop(), self._select_lang(lc)))

            _add_sep()
            _add_row(
                "\u2713" if prefs["topmost"] else " ",
                _strip_leading_ui_emoji(self._t("menu_topmost")),
                self._toggle_topmost,
                active=bool(prefs["topmost"]),
            )
            _add_row(_tk_glyph("sync"), _strip_leading_ui_emoji(self._t("menu_sync_all")), self._sync_all_obsidian)
            _add_row(_tk_glyph("globe"), _strip_leading_ui_emoji(self._t("menu_web")), self._open_web)

            _add_sep()
            tk.Label(
                inner,
                text=_strip_leading_ui_emoji(self._t("privacy_menu")),
                bg=theme["card"], fg=theme["muted"], font=("Microsoft JhengHei UI", 7),
                anchor="w", padx=7, wraplength=256, justify="left",
            ).pack(fill="x", pady=(0, 3))
            _add_row(_tk_glyph("close"), _strip_leading_ui_emoji(self._t("menu_quit")), self._quit_app)

            _place_pop()
            pop.deiconify()
            if is_windows:
                _apply_win11_dwm_style(pop, dark=(prefs["theme"] == "spatial"), corner=2)
            pop.focus_force()
            pop.bind("<Escape>", lambda _e: self._close_menu_pop())

            def _on_focus_out(_e: Any = None) -> None:
                if self.menu_pop is not pop:
                    return
                try:
                    focused = pop.focus_get()
                except tk.TclError:
                    focused = None
                if focused is not None and (focused is pop or str(focused).startswith(str(pop) + ".")):
                    return
                self._close_menu_pop()

            pop.bind("<FocusOut>", lambda _e: pop.after(60, _on_focus_out))

        # ---------------- Animation & Live Vocab Polling ----------------

        def _animate_loop(self) -> None:
            self.tick += 1
            if self.excited_ticks > 0:
                self.excited_ticks -= 1
            if not self.paused:
                if self.blink_ticks > 0:
                    self.blink_ticks -= 1
                elif random.random() < 0.015:
                    self.blink_ticks = 3
            if self.visible:
                self._draw_sprite()
            self.anim_job = self.root.after(80, self._animate_loop)

        def _poll_vocab(self) -> None:
            self.poll_job = None
            if self.paused:
                return
            sig = self._file_signature()
            now_mono = time.monotonic()
            if sig != self.last_sig:
                vocab_sig, _recipes_sig, session_sig = sig
                vocab_changed = vocab_sig != self.last_vocab_sig
                session_changed = session_sig != self.last_session_sig
                self.last_sig = sig
                self.last_vocab_sig = vocab_sig
                self.last_session_sig = session_sig
                self.custom_recipes = load_custom_recipes_list(custom_recipes_path)
                fresh_summary = read_agent_session_summary(paths.data_dir, str(prefs["lang"]))
                self._last_session_ttl_check = now_mono
                with self._state_lock:
                    self.session_summary = fresh_summary
                if vocab_changed:
                    self.entries = _load_sorted_entries(paths.json_path)
                    self.entry_idx = 0
                    self.quote_expanded = False
                    if self.entries:
                        self.excited_ticks = 26
                        top_is_win = _is_win_entry(self.entries[0])
                        if not self.visible:
                            self._show_from_tray(open_bubble=True)
                        else:
                            self._show_bubble()
                        self._set_status(
                            self._t("win_badge" if top_is_win else "new_badge"),
                            is_win=top_is_win,
                        )
                    else:
                        self.excited_ticks = 0
                        self.status_var.set("")
                        if self.bubble_open and self.visible:
                            self._show_bubble()
                elif session_changed or (self.entries and self.bubble_open and self.visible):
                    if self.bubble_open and self.visible:
                        self._show_bubble()
                    if session_changed and self.visible:
                        self._draw_sprite()
            elif now_mono - self._last_session_ttl_check >= 30.0:
                self._last_session_ttl_check = now_mono
                fresh_summary = read_agent_session_summary(paths.data_dir, str(prefs["lang"]))
                with self._state_lock:
                    old_state = self.session_summary.get("state")
                    self.session_summary = fresh_summary
                if fresh_summary.get("state") != old_state:
                    if self.visible:
                        self._draw_sprite()
                    if self.bubble_open and self.visible:
                        self._show_bubble()
            self._schedule_poll()

        def run(self) -> None:
            try:
                self.root.mainloop()
            finally:
                self._close_menu_pop()
                if self.tray is not None:
                    self.tray.stop()

    app = FloatingDesktopSprite()
    app.run()
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="desktop_sprite.py",
        description="Launch the floating Speak-to-Learn Desktop Sprite companion (tkinter, zero deps).",
    )
    parser.add_argument(
        "--sprite",
        default=None,
        help=(
            "Initial sprite ID across 38 bundled 3D mascots (woodlog..onionknight, "
            "croissantcrab..staplerdino) or custom:<file>"
        ),
    )
    parser.add_argument(
        "--theme",
        choices=sorted(set(BUBBLE_THEMES.keys()) | set(LEGACY_THEME_MAP.keys())),
        default=None,
        help="Coach bubble theme (spatial or swiss; legacy names auto-migrate)",
    )
    parser.add_argument(
        "--engine",
        choices=["auto", "wpf", "tk"],
        default="auto",
        help="UI renderer: auto (WPF on Windows, Tk fallback), wpf, or tk",
    )
    parser.add_argument("--lang", choices=sorted(SPRITE_I18N.keys()), default=None, help="UI language code")
    parser.add_argument(
        "--interval",
        type=float,
        default=0.35,
        help="Polling interval in seconds when watching (default: 0.35; 0 disk checks when paused)",
    )
    parser.add_argument(
        "--auto-hide-sec",
        type=float,
        default=DEFAULT_AUTO_HIDE_SEC,
        help=f"Auto-hide speech bubble after N seconds (0 disables; default: {int(DEFAULT_AUTO_HIDE_SEC)})",
    )
    parser.add_argument(
        "--start-paused",
        action="store_true",
        help="Start in paused mode (0 disk polling of vocab.json until resumed via 1-click Watch)",
    )
    parser.add_argument(
        "--start-hidden",
        action="store_true",
        help="Start hidden in the Windows System Tray Notification Area until restored",
    )
    parser.add_argument("--web-url", default=DEFAULT_WEB_URL, help="Optional web companion URL")
    parser.add_argument("--data-dir", default=None, help="Directory for vocab.json, sprite_prefs.json, and sprites/")
    parser.add_argument("--json-path", default=None, help="Explicit path to vocab.json")
    parser.add_argument(
        "--list-sprites",
        action="store_true",
        help="List available built-in 3D, bundled PNG & custom sprites as JSON and exit",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    log_vocab._configure_utf8_streams()
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.interval <= 0 or math.isnan(args.interval) or math.isinf(args.interval):
        parser.error("--interval must be a positive finite number.")
    if args.auto_hide_sec < 0 or math.isnan(args.auto_hide_sec) or math.isinf(args.auto_hide_sec):
        parser.error("--auto-hide-sec must be a non-negative finite number.")

    paths = log_vocab.resolve_paths(data_dir=args.data_dir, json_path=args.json_path)
    if args.list_sprites:
        payload = {
            "builtin": list(BUILTIN_SPRITES),
            "bundled_dir": str(ASSETS_SPRITES_DIR),
            "bundled": discover_bundled_sprites(),
            "emoji": [],
            "custom_dir": str(paths.data_dir / "sprites"),
            "custom": discover_custom_sprites(paths.data_dir / "sprites"),
            "themes": sorted(BUBBLE_THEMES.keys()),
            "languages": sorted(SPRITE_I18N.keys()),
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    engine = getattr(args, "engine", "auto")
    if engine == "wpf" or (engine == "auto" and sys.platform == "win32" and WPF_COMPANION_SCRIPT.is_file()):
        return _run_wpf_app(args, paths)
    return _run_tk_app(args, paths)


if __name__ == "__main__":
    raise SystemExit(main())
