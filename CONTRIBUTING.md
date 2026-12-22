# Contributing to Speak to Learn Prompt Skill

Thank you for helping make technical and AI fluency effortless for everyday speakers around the world! Whether you speak English, Cantonese (`zh-HK`), Mandarin (`zh-CN`), Japanese (`ja`), Korean (`ko`), Spanish (`es`), or another language, your contributions are warmly welcome.

---

## Ways to Contribute

### 1. Add Everyday Speech ➔ Official Prompt Recipes

Edit [`references/human-to-pro-prompts.md`](references/human-to-pro-prompts.md) (official handbooks + community rescue playbooks) or [`references/real-world-vague-speech.md`](references/real-world-vague-speech.md) (everyday messy speech & forum complaints) to expand colloquial voice phrases mapped to verified techniques from:

- **Official Prompt Handbooks**: Google Antigravity, Anthropic Claude, OpenAI, Google Gemini
- **Open-Source Prompt Libraries**: `dair-ai/Prompt-Engineering-Guide`, `f/prompts.chat`, `danielmiessler/fabric`, `x1xhlol/system-prompts-and-models-of-ai-tools`
- **Community Vibe-Coding & UI/UX Patterns**: Clearly distinguish sourced forum themes (`[S]`) from representative native-register phrasing (`[R]`) — never fabricate verbatim quotes.

Please keep recipes grounded in documented techniques and include:
1. Natural everyday spoken wording (in one or more languages)
2. The canonical technique name and source reference
3. A copy-pasteable pro prompt or Antigravity slash command

### 2. Add Multilingual Colloquial ➔ Canonical Term Mappings

Edit [`references/domain-jargon.md`](references/domain-jargon.md) to add everyday metaphors or spoken descriptions mapped to one of the **7 Canonical Domains** (`Prompting`, `AI Architecture`, `Agents & Tools`, `UI / Visual`, `Layout`, `Motion & UX`, `Engineering & Perf`) and one of the **31 canonical `demo_type` IDs** (30 interactive demos + `before-after` fallback).

- If a concept does not match one of the 30 bespoke interactive demos, map it to `before-after` (the universal fallback comparator).
- Include a concise plain explanation and an actionable `Pro Prompt Upgrade`.

### 3. Add or Improve an Interactive Mini Demo (or `visual_spec`)

End-user runtime remains **zero-dependency** (Python 3.9+ standard library and single-file offline HTML/CSS/JS with no external CDNs, `pip install`, or `npm install`). For brand-new concepts outside the 31 canonical `demo_type` IDs, pass declarative `demo_config.visual_spec` (`ui-card`, `layout-grid`, `flow-diagram`, `slider-lab`, `metric-compare`) via the native `log_prompt_term` MCP tool or `log_vocab.py add --demo-config`. To propose a permanent new bespoke interactive demo:

1. Register the canonical ID in `SUPPORTED_DEMO_TYPES` (and optional aliases in `DEMO_ALIASES`) in [`scripts/log_vocab.py`](scripts/log_vocab.py).
2. Add its catalog entry and interactive renderer to `DEMO_CATALOG` and `DEMO_REGISTRY` in [`ui/index.html`](ui/index.html), supporting all 6 UI languages (`EN`, `廣東話`, `简体中文`, `日本語`, `한국어`, `Español`).
3. Update [`SKILL.md`](SKILL.md), [`references/domain-jargon.md`](references/domain-jargon.md), [`README.md`](README.md), and all 5 localized guides in [`docs/`](docs/).
4. Add or update coverage in [`tests/test_log_vocab.py`](tests/test_log_vocab.py).

### 4. Expand the 12-Industry Field Atlas, Static i18n Modules, or Native MCP App UI

- **12-Industry Field Atlas & Static i18n Data**: Edit [`references/field-atlas-directory.json`](references/field-atlas-directory.json) (`tech`, `creative`, `pro` groups; 12 industries / 36 sample terms), [`references/sprite-i18n.json`](references/sprite-i18n.json) (6-language Desktop Companion copy & 41 concepts), or [`references/starter-recipes-i18n.json`](references/starter-recipes-i18n.json) (6-language Starter Pack copy) while keeping **0 external `http(s)://` URLs** and matching 6-language metadata.
- **Native Antigravity Plugin & MCP App Source (`mcp-app-src/`)**: Keep [`plugin/plugin.json`](plugin/plugin.json), [`scripts/mcp_app_server.py`](scripts/mcp_app_server.py) (including the model-visible `log_prompt_term` tool and Coaching Cadence prefs), and the committed pre-built [`ui/mcp_app.html`](ui/mcp_app.html) zero-dependency and 100% offline. If you edit the MCP App frontend source in [`mcp-app-src/app.mjs`](mcp-app-src/app.mjs), rebuild the single-file bundle locally (optional contributor toolchain only — end users never need Node.js):
  ```bash
  cd mcp-app-src
  npm install
  npm run build
  ```
  Never commit `mcp-app-src/node_modules/` or hardcode local machine paths in `mcp-app-src/build.mjs`.

### 5. Improve Documentation & Translations

Help keep [`README.md`](README.md) and its 5 companion translations aligned:

- [`docs/README.zh-HK.md`](docs/README.zh-HK.md) (廣東話 / 繁體中文)
- [`docs/README.zh-CN.md`](docs/README.zh-CN.md) (简体中文)
- [`docs/README.ja.md`](docs/README.ja.md) (日本語)
- [`docs/README.ko.md`](docs/README.ko.md) (한국어)
- [`docs/README.es.md`](docs/README.es.md) (Español)

When updating docs, preserve:
- The 6-language top switcher
- All 7 canonical domain names
- All 31 canonical `demo_type` IDs wrapped in backticks
- Accurate relative links (`references/...` and `assets/...` from `README.md`, `../references/...` and `../assets/...` from `docs/`)

---

## Local Verification Checklist

Before opening a pull request, please verify your changes locally:

1. **Run the full test suite** (must pass with Python 3.9+ stdlib only):
   ```bash
   python -B -m unittest discover -s tests -v
   ```
2. **Smoke-test the Visual Companion UI & Native Plugin Bundle** (if you changed UI, MCP App, or demo behavior):
   ```bash
   python -B scripts/install_plugin.py --dry-run --json
   python scripts/serve_ui.py --open
   ```
   Confirm the Open-Book Grimoire, Spell Composer, 7-Domain DNA Radar, SM-2/FSRS 5s Recall, 12-Industry Field Atlas, 30+1 interactive demos, language switching, Markdown export, and the **Import to Obsidian** modal work offline with zero console errors.
3. **Smoke-test the Obsidian bridge & KuroCat+ Companion** (if you changed export, note rendering, `watch`, or sprite i18n) against a throwaway folder:
   ```bash
   python scripts/log_vocab.py export-obsidian --vault-dir <temp-vault-dir> --include-starter-pack
   python scripts/log_vocab.py watch --once --lang en
   pythonw scripts/desktop_sprite.py --list-sprites   # Windows (use python3 on macOS/Linux; Linux may need python3-tk)
   ```
   - On Windows PowerShell 5.1, set `$OutputEncoding = [System.Text.UTF8Encoding]::new($false)` before piping UTF-8 JSON into `log_vocab.py batch --file -`.
   - Note that `--start-hidden` and Notification Area System Tray hide/restore in `desktop_sprite.py` are Windows-only (macOS/Linux keep the sprite window visible normally), bundled mascots include the **4-state Pixel Scholar Cat** (`assets/sprites/pixelcat/*.png`) + **38** 3D `.png` sprites, and built-in sprite i18n covers **41** concepts across 6 languages.
4. **Privacy, Zero-Telemetry & Security Hygiene Checklist**:
   - **Zero microphone, audio, keystroke, or screen capture**: Never introduce audio capture APIs, keyboard/mouse hooks (`SetWindowsHookEx`, `GetAsyncKeyState`), or background listeners; the KuroCat+ Companion (including its pure Windows `ctypes` Notification Area tray icon and `desktop_companion_wpf.ps1` HUD) and `watch` mode must only `stat()`/read local `vocab.json`.
   - **Zero outbound network requests**: `ui/index.html`, `references/field-atlas-directory.json`, `references/sprite-i18n.json`, and `references/starter-recipes-i18n.json` must maintain `0` external `http(s)://` URLs (`ui/mcp_app.html` must perform `0` external runtime network fetches), and `KNOWN_ENTRY_I18N` / 6-language colloquial localization must stay free of cross-language leakage; `serve_ui.py` binds `127.0.0.1` by default (opt-in `--host 0.0.0.0` for LAN), enforces `Host`/`Origin` + strict `Content-Security-Policy` & `X-Frame-Options: DENY` headers, and validates write keys strictly (`400` on unknown keys).
   - **Zero OS startup persistence**: Never add Windows Registry `Run` keys, macOS LaunchAgents, or cron auto-installers.
   - **Clean git hygiene**: Never commit `node_modules/`, `mcp-app-src/node_modules/`, personal `.speak-to-learn/`, `vocab.json`, `glossary.md`, `combos.json`, `custom_recipes.json`, `obsidian_prefs.json`, `mcp_ui_prefs.json`, `session.json`, `sprite_prefs.json`, `.env`, API keys, or PII.

---

## Pull Request Guidelines

- Keep PRs focused on one clear improvement (e.g., new colloquial mappings, a UI demo fix, or a translation update).
- Describe *what* changed and *why* in your PR summary, along with test results.
- **Recommended GitHub Topics** (for repository maintainers): `ai-agents`, `prompt-engineering`, `antigravity`, `claude-code`, `obsidian`, `zero-dependency`, `python`, `multilingual`, `vibe-coding`.
- By contributing, you agree that your contributions are released under the [MIT License](LICENSE).
