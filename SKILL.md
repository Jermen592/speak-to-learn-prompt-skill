---
name: speak-to-learn-prompt-skill
description: >-
  Inline-first Learn-as-You-Speak Prompt Coach + 1-Click Obsidian Bridge that
  turns everyday, colloquial, or code-switched speech in any language (English,
  Cantonese, Mandarin, Japanese, Korean, Spanish, etc.) into canonical AI,
  agent, UI/UX, layout, and engineering terminology + copy-paste official Pro
  Prompts right beneath your reply—with zero browser setup required. Activate
  whenever a user describes a technical concept or AI workflow in plain speech
  without naming the pro term (e.g., "give it a few examples to copy", "don't
  edit my code before asking me questions", "make the card frosted glass",
  "整磨砂玻璃", "唔好一嚟就改 Code 問清楚我先", "叫 AI 睇住份文件先答",
  "例をいくつか見せて", "検索を少し待ってから実行"), or asks to sync/import
  unlocked prompts into Obsidian, run the split-terminal live coach, or open
  the optional V9.0 Prompt Grimoire MCP App side-pane, KuroCat+ companion, or
  6-language visual workbench. Activate on BOTH colloquial/vague
  speech (`🎯 Next Time Say This`) AND high-leverage prompts using canonical
  patterns (`🌟 Good Prompt Win` via `--good-prompt`). Skip ONLY trivial small
  talk (`ok`, `thanks`, casual greetings), automated CI/PR bots, or explicit
  user opt-out.
---

# Speak to Learn Prompt Skill (V9.0 Prompt Grimoire + Inline Coach + Obsidian Bridge)

## Core Philosophy & 3-Tier Frictionless UX

Users know *what* they want in everyday speech ("人話"), but often lack the canonical term or official prompt pattern that unlocks reliable AI results on the first try. **Never force users to open a webpage or terminal to learn**—deliver instant value inline first, with optional visual and Obsidian layers on demand:

1. **Tier 1 — Inline Prompt Coach (Default · Always On · Zero Setup)**: Solve the user's task first in their language, log early 1–2 unlocked terms or `🌟 Good Prompt Wins` (`--good-prompt`) via `scripts/log_vocab.py`, and append a compact **`🎯 Next Time Say This`** (or **`🌟 Good Prompt Win`**) box at the bottom of your chat reply. No browser or server required.
2. **Tier 2 — Beside-Agent Live Companion (Optional · On Demand)**:
   - **Native Antigravity MCP App Side-Pane (`open_speak_to_learn` / `install_plugin.py`)**: Single-file offline **V9.0 Open-Book Pixel Storybook Prompt Grimoire** (`ui/mcp_app.html` + stdlib `scripts/mcp_app_server.py`, `0` external runtime requests) inside Antigravity's Side Pane (`+`) & Left Sidebar across 8 views (`coach`, `composer`, `dna`, `atlas`, `quiz`, `vocab`, `recipes`, `obsidian`): **Pre-Flight Spell Composer & 4 Starter Combos** (`safe-refactor-trio`, `anti-slop-ui-pack`, `truth-seeker-review`, `cinematic-visual-kit`), **7-Domain Prompt DNA Radar** (Heptagon SVG + Top 3 blind spots, paired with metadata-only `agent_hook.py` `SessionStart` due/unmastered IDs & canonical names—`0` raw spoken text, `0` PII), **SM-2/FSRS 5s Recall Trial** (`Again [1]` / `Good [2]` / `Easy [3]` + **Mythic Gold Foil** seal), **12-Industry / 36-Term Field Atlas** (`tech`/`creative`/`pro`), and **offline `speechSynthesis` TTS**. For quick inline chat parameter widgets (`<= 450px`, zero server), `<agent-embed src="file:///<artifact_path>/widget.html"></agent-embed>` is also supported.
   - **Split-Terminal Live Coach (`watch`)**: Run `python scripts/log_vocab.py watch` (supports `--lang en|zh-HK|zh-CN|ja|ko|es`) beside Claude Code, `agy` CLI, Cursor, or Codex to stream live prompt-upgrade cards as `vocab.json` updates (`--once` for a single snapshot).
   - **KuroCat+ Zero-Keylogger Companion (`desktop_sprite.py`)**: Optional always-on-top Desktop Companion (`pythonw scripts/desktop_sprite.py` on Windows; `python3 scripts/desktop_sprite.py` on macOS/Linux — Linux may need `sudo apt install python3-tk`) using a **native zero-pip Windows WPF HUD** (`scripts/desktop_companion_wpf.ps1`, `--engine auto|wpf|tk`, upgraded Tkinter fallback on macOS/Linux) with Win32 **Click-Through Lock**, **3-Tab Menu** (`Look` / `Learn` / `System`), **4-state Pixel Scholar Cat** (`assets/sprites/pixelcat/{idle,think,eureka,sleep}.png`) **+ 38 sculptural 3D `.png` mascots**, 3-mode bubble (**Coach**, **FSRS 5s Recall + Mythic Gold Foil**, **Quick Term Compass**), **Storybook Day/Night**, **Spatial Liquid Glass**, & **Swiss Monochrome Lab** themes (`--theme spatial|swiss|storybook-day|storybook-night`), **41** localized built-in concepts, `0.35s` active watch (`0` disk checks when paused), `0%` keystroke hooks, `--start-paused`, `--auto-hide-sec`, and Windows-only tray hide (`--start-hidden`).
   - **6-Language Web Workbench (`serve_ui.py`)**: Launch `python scripts/serve_ui.py --open` (`http://127.0.0.1:8765/`) on demand for the **V9.0 Open-Book Prompt Grimoire**, **Spell Composer & Combos**, **7-Domain Prompt DNA Radar**, **SM-2/FSRS 5s Recall + Gold Foil**, **12-Industry / 36-Term Field Atlas**, **30+1 interactive Mini Demos**, **18 starter + custom recipes**, offline `speechSynthesis` TTS, SSE auto-reconnect (`< 200ms`, `0` external network), `🌟 Good Prompt Wins`, Colloquial Reverse-Finder, localized cards (+ **Show original**), and browser Obsidian sync.
3. **Tier 3 — Active-Recall Obsidian Study Library & Opt-In Auto-Sync (On Demand)**: Sync vocabulary + 18 starter recipes into a zero-plugin active-recall library via `export-obsidian` or opt-in `obsidian-prefs --auto-sync true` (off by default, local files only, zero network): 3-second Speak-It card (`spoken_cue`, `next_prompt`, `tldr` properties), tight frameless compact `/embed` demo, collapsed full template, side-by-side Before/After table, red/green Mermaid paths, transfer-scenario + fill-in-the-blank drill, Combo links, plus 6-language `Speak-to-Learn MOC.md`, readable `Speak-to-Learn Board.canvas`, and Flashcard `Speak-to-Learn.base`.

> **🔒 Privacy & Zero-Listening**: 100% local and on-demand—never touches your microphone, audio, keystrokes, screen, cloud telemetry, or OS startup persistence; `desktop_sprite.py` (`0.35s` active watch, `0` disk checks when paused) and `watch` only inspect local `~/.speak-to-learn/` timestamps (optional cloud-only CI handbook drift checks live strictly in `.github/workflows/official-handbook-radar.yml` + `scripts/check_official_docs.py` — end-user machines stay 100% offline).

---

## 4-Step Turn Workflow (Tier 1 Default)

### Step 1: Solve the user's primary task first

Deliver the full answer, code, UI, or prompt cleanly **in the user's language** before showing any coaching note.

- When the user describes *how* an AI should plan, format, ground, reason, or remember in everyday speech—or vents messy complaints (e.g., sycophancy, broken files, doom loops, AI slop, *"what is that UI thing called?"*)—consult [`references/human-to-pro-prompts.md`](references/human-to-pro-prompts.md) and [`references/real-world-vague-speech.md`](references/real-world-vague-speech.md) and **actively apply the matching official or community rescue pattern** (Antigravity `/plan`/`/grill-me`/`/goal`/`/compact`/`/learn`, Claude XML tags & `<thinking>` scratchpads, OpenAI affirmative directives & JSON schemas, Gemini PTCF & media-first grounding, DAIR.AI ToT/ReAct/Reflexion/PAL, `fabric`, `f/prompts.chat`, `x1xhlol`, or community vibe-coding rescue recipes).

### Step 2: Select 0–2 high-leverage terms

Scan the user's phrasing across the 7 canonical domains (`Prompting`, `AI Architecture`, `Agents & Tools`, `UI / Visual`, `Layout`, `Motion & UX`, `Engineering & Perf`):

- Map colloquial cues via [`references/domain-jargon.md`](references/domain-jargon.md) and messy 6-language rants via [`references/real-world-vague-speech.md`](references/real-world-vague-speech.md); craft an exact 1-line `--prompt-upgrade` using [`references/human-to-pro-prompts.md`](references/human-to-pro-prompts.md).
- **Live Voice & Agent Identity Handshake**: Whenever the user asks (in any language) which voice/chat agent they are speaking to or whether `speak-to-learn-prompt-skill` is active, explicitly state your **Host Agent + Model name** and **Voice Mode vs Text Chat** in their language, and run `python scripts/log_vocab.py ping --agent "<Host>" --model "<Model>" --mode voice|chat --quiet` to light up the Web Playground & 3D Sprite green. On the **first coaching turn of a Voice Mode session**, include a concise 1-line localized identity badge (e.g., `🟢 Speak-to-Learn · <Host> (<Model>)`).
- **Global 6-Language & Voice-Mode Guarantee**: ALWAYS match the user's spoken/written language (`en`, `zh-HK`, `zh-CN`, `ja`, `ko`, `es`, etc.) for explanations, `--prompt-upgrade`, Obsidian exports (`--lang`), and coaching boxes—NEVER emit Cantonese to non-Cantonese users. In voice conversations, ALWAYS deliver the concise spoken/visual coaching takeaway rather than silently dropping it.
- **Local-Language Prompt Rule**: ALWAYS write `--prompt-upgrade` in **the user's natural spoken language** (`zh-HK`, `zh-CN`, `ja`, `ko`, `es`, `en`, etc.), naturally embedding the canonical English technical term, slash command, or XML tag so voice users can speak it out loud directly. Never dump pure English prompts on non-English users unless they explicitly request English.
- **Dual-Mode Coaching (`--good-prompt` / `--kind good-prompt`)**: Activate on BOTH vague phrasing and strong canonical prompts—log clear wins with `--good-prompt` (`kind="good-prompt"`) so effective habits are praised and saved alongside upgrades. Log **0** items ONLY for trivial small talk (`ok`, `thanks`, greetings), CI/PR bots, or explicit user opt-out (cap at **2 total items/turn**).

### Step 3: Log early to local JSON & Markdown

**Log Early & Match User Language**: Once you identify 0–2 terms or good-prompt wins, run `scripts/log_vocab.py` early (in parallel with reads/research or before writing a long final answer) so SSE UI, Desktop Sprite, and optional auto-synced Obsidian Vault update immediately. Pass `--agent`, `--model`, and `--mode voice|chat` on `add`/`batch` whenever known so the live agent pill updates automatically. Writes go to `~/.speak-to-learn/vocab.json` and `glossary.md` (or `$SPEAK_TO_LEARN_DATA_DIR`). When installed globally (e.g., `~/.agents/skills/speak-to-learn-prompt-skill/` or `~/.claude/skills/...`) and running from another workspace, replace `scripts/...` with `<skill-dir>/scripts/...` (where this `SKILL.md` lives). Strictly match the user's `--lang` (`en`, `zh-HK`, `zh-CN`, `ja`, `ko`, `es`, etc.) for explanations, `--prompt-upgrade`, and Obsidian `--lang` exports (NEVER emit Cantonese to non-Cantonese users); pass `--term-local` (`--term-zh` for Traditional Chinese) and one of the 7 canonical domains for `--category`.

**Single term (`add`):**
```bash
python scripts/log_vocab.py add --agent "Antigravity" --model "Gemini" --mode chat \
  --term "Glassmorphism" \
  --term-local "毛玻璃擬態" \
  --term-zh "毛玻璃擬態" \
  --lang "zh-HK" \
  --category "UI / Visual" \
  --spoken "想要半透明磨砂玻璃質感，睇到少少後面啲色" \
  --explanation "用半透明底色加 backdrop-filter: blur() 同幼亮邊框做出磨砂玻璃層次。" \
  --prompt-upgrade "用 glassmorphism 風格設計呢張卡，加 backdrop-filter: blur() 磨砂同 1px 半透明幼邊框。" \
  --when-to-use "Floating toolbars, overlays, or cards over rich gradients" \
  --demo-type "glassmorphism" \
  --tags "ui,css" \
  --quiet
```

**Multiple terms (`batch` via stdin JSON array — macOS / Linux / Git Bash `<< 'EOF'`):**
```bash
python scripts/log_vocab.py batch --quiet << 'EOF'
[
  {
    "term": "Debounce",
    "term_local": "Debounce",
    "lang": "en",
    "category": "Engineering & Perf",
    "spoken_phrase": "wait until I stop typing for half a second before searching",
    "plain_explanation": "Delays execution until input pauses for a set interval, preventing redundant API calls.",
    "prompt_upgrade": "Apply a 400ms debounce to the search input handler.",
    "when_to_use": "Live search inputs, form validation, resize listeners",
    "demo_type": "debounce",
    "tags": ["engineering", "performance"]
  },
  {
    "term": "Tool Calling",
    "term_local": "ツール呼び出し",
    "term_zh": "工具呼叫",
    "lang": "ja",
    "category": "Agents & Tools",
    "spoken_phrase": "AIが自分で天気APIを実行して最新情報を取ってきてほしい",
    "plain_explanation": "モデルが構造化引数を出力して外部APIや関数を呼び出し、実データをもとに回答する仕組み。",
    "prompt_upgrade": "天気APIを取得する読み取り専用の tool calling スキーマを用意して。",
    "when_to_use": "Fetching live data, querying databases, running safe external actions",
    "demo_type": "tool-calling",
    "tags": ["agents", "tools"]
  }
]
EOF
```

**Windows PowerShell 5.1 equivalent:**
```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
@'
[{"term":"Debounce","spoken_phrase":"wait before searching","plain_explanation":"Delays until typing pauses.","demo_type":"debounce"}]
'@ | python scripts/log_vocab.py batch --quiet
```

**Good Prompt Win (`--good-prompt`, sets `kind="good-prompt"`, increments `win_count`, marks `mastered=true`):**
```bash
python scripts/log_vocab.py add --agent "Antigravity" --model "Gemini" --mode voice --term "Chain-of-Thought" --term-local "思維鏈" --lang "zh-HK" --category "Prompting" --spoken "先逐條列出優惠條件再計最終價錢" --explanation "Asked for explicit step-by-step calculation before the final total." --prompt-upgrade "用 chain-of-thought 逐條列出步驟計數先俾最終答案。" --demo-type "chain-of-thought" --good-prompt --quiet
```

**Brand-new concepts outside the 31 canonical `demo_type` IDs (`--demo-config` `visual_spec`):**
Pass `--demo-type "before-after"` plus a declarative `--demo-config '{"visual_spec":{...}}'` so the Antigravity Plugin Side-Pane and Web Workbench immediately render a live interactive UI mockup or schematic for that brand-new prompt:
- `ui-card`: `{"visual_spec":{"kind":"ui-card","style":"neubrutalism"|"glass"|"editorial"|"minimal"|"cyber"|"storybook","title":"...","subtitle":"...","badge":"...","cta":"...","accent":"#FF5C00","metrics":[{"label":"...","value":"..."}],"before_title":"...","before_subtitle":"..."}}`
- `layout-grid`: `{"visual_spec":{"kind":"layout-grid","blocks":[{"label":"Hero","span":4,"tone":"accent"},{"label":"Card","span":2,"tone":"default"}]}}` (`span`: `1..4`; `tone`: `default|accent|ok|warn|danger`)
- `flow-diagram`: `{"visual_spec":{"kind":"flow-diagram","nodes":[{"label":"Input","sub":"Raw","tone":"default"},{"label":"Guard","sub":"Checked","tone":"ok"}]}}`
- `slider-lab`: `{"visual_spec":{"kind":"slider-lab","prop":"radius"|"blur"|"gap"|"shadow"|"opacity","param_label":"Radius","min":0,"max":32,"value":16,"unit":"px","title":"Preview"}}`
- `metric-compare`: `{"visual_spec":{"kind":"metric-compare","bars":[{"label":"DOM Nodes","before_pct":95,"after_pct":12}]}}`

**Privacy & reliability rules:**
- **Never log sensitive data**: Strip API keys, passwords, tokens, private URLs, PII (names, emails, phones), and proprietary client details from `spoken_phrase`, `prompt_upgrade`, and `context`.
- **Use only the 31 canonical `demo_type` IDs**: Pick from the table below, or pass `before-after` with `--demo-config '{"visual_spec":{...}}'` (also supports `"before_text"`, `"after_text"`, `"steps":[...]`) for any brand-new concept. Also avoid appending duplicate `(English)` inside `--term-local` (e.g. pass `"毛玻璃擬態"`, not `"毛玻璃擬態 (Glassmorphism)"`).
- **Graceful fallback**: If shell execution or filesystem writes are blocked, skip logging silently without breaking your main answer, and still render Step 4.

### Step 4: Append the `🎯 Next Time Say This` Inline Prompt Upgrade Box

At the very end of your reply, render a scannable box following the **Local-Language Prompt Rule** (**what you said ➔ spoken local-language 1-line Pro Prompt with canonical English term / command / XML tag embedded ➔ term unlocked**):

**Example 1 — Cantonese (`zh-HK`):**
```markdown
---
🎯 **下次可以咁講（Next Time Say This）**
- **你啱啱講**：「唔好一嚟就改我啲 Code，睇清楚再逐條問題問返我先」
  - **一行專業指令**：`/plan /grill-me 先睇清楚成個 repo，逐條問返我邊界問題兼俾埋建議答案，等我批準咗先好寫 code。`
  - **解鎖術語**：**Plan-First & Inversion of Control（先規劃後執行／反向提問）** — 令 Agent 動手改檔前先對齊邊界條件，避免改錯方向。
```

**Example 2 — Casual English (`en`, 2 terms):**
```markdown
---
🎯 **Next Time Say This**
- **You said**: *"wait until I stop typing before calling search"*
  - **1-Line Pro Prompt**: `"Apply a 400ms debounce to the search input before firing API requests."`
  - **Term Unlocked**: **Debounce** — Waits for typing to pause before executing, slashing wasted API calls.
- **You said**: *"show something helpful when there are zero results"*
  - **1-Line Pro Prompt**: `"Design an empty state with clear guidance and a Reset Filters CTA."`
  - **Term Unlocked**: **Empty State** — Replaces dead-end blank screens with actionable next steps.
```

**Example 3 — Dual-Mode Praise (`🌟 Good Prompt Win`, e.g. `zh-HK`):**
```markdown
---
🌟 **呢句講得好！（Good Prompt Win）**
- **你啱啱講**：「先逐條列出優惠條件再計最終價錢，仲要包埋 `<thinking>` 檢查」
- **點解有效**：你主動要求咗 **Chain-of-Thought（思維鏈）** 同明確順序約束，令 AI 計數唔會跳步出錯。
- **可複用範本**：`用 chain-of-thought 逐條列出計算步驟再俾最終答案。`
```

---

## Tier 2 & Tier 3 On-Demand Commands (Live Companion & Obsidian Import)

Run these only when the user asks to watch live, practice visually, or import prompts into **Obsidian**:

```bash
# If installed globally and running from another workspace, use <skill-dir>/scripts/... instead of scripts/...
# Tier 2A: Native Antigravity Plugin (V9.0 Grimoire MCP App + Rule + Metadata Hook) & KuroCat+ Companion
python -B scripts/install_plugin.py --clean-standalone   # package into ~/.gemini/config/plugins/speak-to-learn/
pythonw scripts/desktop_sprite.py   # Windows (python3 on macOS/Linux; Linux may need python3-tk)
# flags: --engine auto|wpf|tk, --theme spatial|swiss|storybook-day|storybook-night, --sprite pixelcat|<id>, --lang <code>, --start-hidden (Win tray), --start-paused, --list-sprites

# Tier 2B: Split-terminal coach & Connection Doctor / Handshake ping
python scripts/log_vocab.py watch   # auto-localizes to entry lang; optional --lang en|zh-HK|zh-CN|ja|ko|es
python scripts/log_vocab.py doctor --json   # check installed hosts, hooks, and live session heartbeat
python scripts/log_vocab.py ping --agent "Antigravity" --model "Gemini" --mode voice --quiet

# Tier 2C: Optional 6-language Web Workbench (Grimoire, Composer, DNA Radar, FSRS 5s Recall, 12-Industry Atlas, 30+1 Demos, SSE < 200ms)
python scripts/serve_ui.py --open

# Option B: Persist brand-new future-model prompt patterns locally in <data_dir>/custom_recipes.json (no repo edits)
python scripts/log_vocab.py recipe-add --term "..." --spoken "..." --prompt "..." --domain "Prompting" --quiet
python scripts/log_vocab.py recipe-list --json   # or delete with: recipe-delete --id <id> --quiet

# Tier 3A: Auto-detect vaults or configure opt-in local auto-sync (off by default, 0 network)
python scripts/log_vocab.py obsidian-vaults --json
python scripts/log_vocab.py obsidian-prefs --auto-sync true --vault-dir <path> --folder "Speak-to-Learn" --json

# Tier 3B: 1-Click Obsidian export (auto-picks open vault, or pass --vault-dir / --id / --lang)
python scripts/log_vocab.py export-obsidian --folder "Speak-to-Learn" --include-starter-pack
```

- `export-obsidian` writes zero-plugin active-recall Obsidian notes (3-second Speak-It card with `spoken_cue`/`next_prompt`/`tldr` properties, tight frameless compact `/embed` demo, collapsed full template, side-by-side Before/After table, color-coded red/green Mermaid paths, transfer-scenario + fill-in-the-blank drill, and Combo links), plus 6-language `Speak-to-Learn MOC.md`, readable `Speak-to-Learn Board.canvas`, and Flashcard `Speak-to-Learn.base` (`Official Prompt Recipes/` when `--include-starter-pack` is set). Opt-in `obsidian-prefs --auto-sync true` keeps notes updated locally on every log turn (off by default, zero network).

---

## Official Prompting & Antigravity Playbook

See [`references/human-to-pro-prompts.md`](references/human-to-pro-prompts.md) for **24 copy-paste "Everyday Speech (人話) ➔ Official & Community Pro Prompt" recipes** (18 official + 6 community rescue) and a Provider Comparison Cheat Sheet, plus [`references/real-world-vague-speech.md`](references/real-world-vague-speech.md) for **37 messy 6-language forum complaints**:

| Guide / Repo | Core Official & Rescue Patterns to Apply Automatically |
| --- | --- |
| **Google Antigravity** | `/plan`, `/grill-me`, `/goal`, `/boost`, `/teamwork`, `/learn`, `/compact`, `/browser`, `/schedule`, `/swarm`; `.agents/` Rules (`AGENTS.md`), Progressive Skills (`SKILL.md`), Hooks, MCP, Subagents |
| **Anthropic Claude** | XML tags (`<instructions>`, `<document>`), System/Role framing, Few-shot examples, Assistant Prefilling (`{`), `<thinking>` scratchpads, Prompt Chaining |
| **OpenAI** | `Developer` > `User` hierarchy, `"""` / XML delimiters, Affirmative Directives, `response_format` JSON Schemas, grounded `"unknown"` refusal |
| **Google Gemini** | **PTCF** (`Persona-Task-Context-Format`), data/media-first long-context ordering, Multimodal & Search Grounding, `Temperature`/`Top-P` tuning, `"Make this a power prompt"` |
| **GitHub Masters** | `dair-ai/Prompt-Engineering-Guide` (ToT, Self-Consistency, Meta-Prompting, ReAct, Reflexion, PAL, Generated Knowledge), `danielmiessler/fabric` (`system.md` sections), `f/prompts.chat` personas, `x1xhlol` production scaffolding |
| **Community Rescue** | Recipes 19–24: `anti-sycophancy-red-team`, `surgical-minimal-diff-no-truncation`, `doom-loop-breaker-handoff`, `de-ai-ify-anti-slop-audit`, `voice-to-spec-socratic-discovery`, `screenshot-to-design-tokens-json` |

---

## Canonical Domains & 31 `demo_type` Quick Reference (`30 + 1`)

See [`references/domain-jargon.md`](references/domain-jargon.md) for 119 multilingual cues, [`references/real-world-vague-speech.md`](references/real-world-vague-speech.md) for 37 real-world complaints, and [`references/human-to-pro-prompts.md`](references/human-to-pro-prompts.md) for all 24 prompt recipes. Only pass these 7 domain names and 31 canonical `demo_type` IDs:

| Domain | `demo_type` | Concept | Interactive Mini Demo |
| --- | --- | --- | --- |
| `Prompting` | `few-shot-prompting` | Few-Shot Prompting | Switch 0-Shot / 1-Shot / 3-Shot consistency |
| `Prompting` | `chain-of-thought` | Chain-of-Thought | Compare direct guess vs step-by-step reasoning |
| `Prompting` | `system-prompt` | System Prompt | Toggle persona + hard constraints on same prompt |
| `Prompting` | `temperature` | Temperature | Live `0.0–1.2` token probability bar chart |
| `Prompting` | `structured-output` | Structured Output | Switch Prose / JSON Schema / Markdown Table |
| `Prompting` | `anti-sycophancy` | Anti-Sycophancy | Toggle Yes-Man glazing vs skeptical Red-Team critique |
| `AI Architecture` | `rag` | RAG | Toggle retrieval grounding + source chunk highlights |
| `AI Architecture` | `context-window` | Context Window | Budget bar showing prompt + history overflow risk |
| `AI Architecture` | `hallucination` | Hallucination | Compare ungrounded guess vs source-cited refusal |
| `Agents & Tools` | `tool-calling` | Tool Calling | Inspect model JSON args -> live tool execution loop |
| `Agents & Tools` | `prompt-injection` | Prompt Injection | Test untrusted input override vs guarded isolation |
| `Agents & Tools` | `scope-guard` | Scope Guard | Compare collateral damage + `...` vs surgical minimal diff |
| `UI / Visual` | `glassmorphism` | Glassmorphism | Live Blur (`0–24px`) & Alpha sliders over gradient |
| `UI / Visual` | `skeleton-screen` | Skeleton Screen | Compare Spinner vs Shimmer Skeleton + replay |
| `UI / Visual` | `hierarchy` | Visual Hierarchy | Toggle flat unstyled text vs scaled typography |
| `UI / Visual` | `empty-state` | Empty State | Compare blank list vs guided CTA empty state |
| `UI / Visual` | `anti-slop-style` | Anti-AI-Slop Styles | Switch Purple AI Slop vs Swiss vs Neo-Brutalism vs Neumorphism |
| `Layout` | `whitespace` | Whitespace | Drag padding/gap slider (`4–24px`) for breathing room |
| `Layout` | `bento-grid` | Bento Grid | Toggle single-column stack vs asymmetric Bento Grid |
| `Layout` | `sticky-header` | Sticky Header | Scrollable mini viewport (`static` vs `sticky` bar) |
| `Layout` | `responsive-layout` | Responsive Layout | Resize viewport across Mobile / Tablet / Desktop |
| `Layout` | `masonry-vs-grid` | Masonry & CLS Guard | Compare uniform grid vs Masonry + late-ad CLS jump simulator |
| `Motion & UX` | `micro-interaction` | Micro-interaction | Toggle spring/pop feedback on Like & Submit UI |
| `Motion & UX` | `toast-notification` | Toast Notification | Compare non-blocking Toast vs blocking alert |
| `Motion & UX` | `modal-vs-drawer` | Modal vs Drawer | Switch centered Modal vs slide-over Side Drawer |
| `Motion & UX` | `command-palette` | Command Palette & Overlays | Live `Cmd+K` fuzzy launcher + Tooltip vs Popover toggle |
| `Engineering & Perf` | `debounce` | Debounce | Typing burst simulator comparing API call counts |
| `Engineering & Perf` | `caching` | Caching | Cache hit vs miss latency & compute comparison |
| `Engineering & Perf` | `rate-limiting` | Rate Limiting | Burst request tester showing token-bucket throttling |
| `Engineering & Perf` | `virtual-list` | Virtual List (Windowing) | 10,000-row naive DOM vs windowed visible-row scroll |
| Universal Fallback | `before-after` | Any Brand-New Term | Dynamic `visual_spec` interactive UI/diagram + Before/After upgrade |

---

## Anti-Patterns to Avoid

- **Do not lecture up front or require a browser**: Complete the user's task first in their language and deliver value via the inline `🎯 Next Time Say This` box; never push the Web UI unless requested.
- **Do not overload or suppress valid wins**: Never log more than 2 total items per turn (`upgrade` + `good-prompt`). Skip logging ONLY on trivial small talk (`ok`, `thanks`, greetings), CI/PR bots, or explicit user opt-out—never silently skip high-leverage canonical wins or voice-mode takeaways.
- **Do not invent `demo_type` or domain strings**: Only use the 7 canonical domain names and 31 `demo_type` IDs above (omit `--demo-type` to resolve to `before-after`).
- **Do not log secrets or PII**: Never persist API keys, credentials, private URLs, personal names, or confidential data.
- **Do not pollute the skill repo**: Store user data in `~/.speak-to-learn/` or `$SPEAK_TO_LEARN_DATA_DIR`, never inside this repository unless explicitly requested.
