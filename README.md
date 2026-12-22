[English](README.md) | [廣東話 (繁體中文)](docs/README.zh-HK.md) | [简体中文](docs/README.zh-CN.md) | [日本語](docs/README.ja.md) | [한국어](docs/README.ko.md) | [Español](docs/README.es.md)

[![Cross-Platform CI](https://github.com/Jermen592/speak-to-learn-prompt-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/Jermen592/speak-to-learn-prompt-skill/actions/workflows/ci.yml) ![Zero Dependencies](https://img.shields.io/badge/Zero_Dependencies-Pure_Stdlib-10b981?style=flat-square) ![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776ab?style=flat-square&logo=python&logoColor=white) ![6 Languages](https://img.shields.io/badge/Languages-6-6366f1?style=flat-square) ![30+1 Demos](https://img.shields.io/badge/Interactive_Demos-30%2B1-f59e0b?style=flat-square) [![MIT License](https://img.shields.io/badge/License-MIT-0ea5e9?style=flat-square)](LICENSE)

# Speak to Learn Prompt Skill (`speak-to-learn-prompt-skill`)

> **Learn-as-You-Speak + V9.2 Prompt Grimoire** — A zero-dependency, open-source AI Agent Skill & Native Antigravity MCP App that quietly translates everyday human speech in 6 languages into **official AI prompts & community vibe-coding rescues** (from **Google Antigravity**, **Anthropic Claude**, **OpenAI**, **Google Gemini**, top GitHub prompt libraries, and developer forums) plus canonical AI, UI/UX, and engineering terminology — paired with **30+1 interactive Mini Demos**, **72 bespoke visual artboards + dynamic `demo_config.visual_spec` UI renderer for brand-new concepts**, **Pre-Flight Spell Composer & Combos**, **7-Domain Prompt DNA Radar**, **SM-2/FSRS 5s Recall + Mythic Gold Foil**, **12-Industry / 36-Term Field Atlas**, **native `log_prompt_term` MCP tool + Coaching Cadence (`smart`/`every`/`quiet`)**, **offline `speechSynthesis` TTS**, and the optional **KuroCat+ Zero-Keylogger Companion**.

![Speak to Learn Demo](assets/demo.gif)

---

## No Browser Required — Instant Inline Prompt Coach Right Below Every AI Reply

Open your AI agent (Antigravity, Claude Code, Cursor, Codex) and just talk. Whenever your reply touched an everyday concept, the answer ends with a scannable coaching box like this — while the term is logged silently in the background. No server, no browser tab, no setup:

```markdown
---
🎯 **Next Time Say This**
- **You said:** *"wait until I stop typing before it searches"*
- **Say this:** `Apply a 400ms debounce to the search input handler.`
- **Term unlocked:** **Debounce** → play with the `debounce` Mini Demo
```

### Three Frictionless Modes

| Mode | What You Get | Setup |
| --- | --- | --- |
| **1. Inline Prompt Coach** *(default)* | Dual-Mode Coaching inside Antigravity, Claude Code, Cursor, and Codex chats: a `🎯 Next Time Say This` upgrade box (or `🌟 Good Prompt Win` praise via `--good-prompt`) beneath replies + early logging via the native `log_prompt_term` MCP tool (or CLI fallback), configurable via **Coaching Cadence** (`smart` / `every` / `quiet`) to prevent coaching fatigue. | None — install the skill and talk |
| **2. Beside-Agent Live Companion** *(optional)* | Floating **V9.2 KuroCat+ Zero-Keylogger Companion** (`pythonw scripts/desktop_sprite.py` on Windows; `python3 scripts/desktop_sprite.py` on macOS/Linux; native zero-pip Windows WPF HUD via `--engine auto|wpf|tk`, **Click-Through Lock**, **3-Tab Menu**, **4-State Pixel Scholar Cat** + **38** 3D `.png` mascots, Coach / FSRS 5s Quiz + **Mythic Gold Foil** / Quick Term Compass bubble, S/M/L size, Edge Peek, `0%` keystroke hooks, **Storybook Day/Night**, **Spatial Liquid Glass** & **Swiss Monochrome Lab** themes, **41** localized concepts, Windows-only tray hide), split-terminal live coach (`watch`), Antigravity **V9.2 Open-Book Prompt Grimoire** (`composer`, `dna`, `atlas`, and FSRS `quiz` views + **72 bespoke artboards** + dynamic `visual_spec` renderer + honest offline custom-term language badges + offline TTS), and the 6-language Web Workbench (`serve_ui.py --open`) with **30+1 Mini Demos**, **12-Industry / 36-Term Field Atlas**, & **Colloquial Reverse-Finder**. | One command |
| **3. 1-Click Obsidian Prompt Import** | Auto-detects your local Obsidian vaults (or runs via opt-in `obsidian-prefs --auto-sync`, off by default) and writes zero-plugin Active-Recall notes (3-second Speak-It card with `spoken_cue`/`next_prompt`/`tldr` properties, tight frameless compact `/embed` demo, collapsed full template, side-by-side Before/After table, red/green Mermaid paths, transfer-scenario + fill-in-the-blank drill, Combo links), 6-language `Speak-to-Learn MOC.md`, readable `Speak-to-Learn Board.canvas`, Flashcard `Speak-to-Learn.base`, and **18 official + community starter recipes** — via `export-obsidian`, the Desktop Sprite, the Web UI **Import to Obsidian** modal, or single-card export / `obsidian://new`. | One command or one click |

### Platform & AI Host Support Matrix

| Capability | Windows | macOS / Linux | Antigravity | Claude Code / Cursor / Codex |
| --- | --- | --- | --- | --- |
| **Inline Prompt Coach + `SKILL.md`** | Full | Full | Full (Plugin or Skill) | Full (Standalone Skill) |
| **6-Language Offline Web Workbench (`serve_ui.py`)** | Full | Full | Full | Full |
| **1-Click Obsidian Export (`.md` / `.canvas` / `.base`)** | Full | Full | Full | Full |
| **Native Side-Pane MCP App + `log_prompt_term` Tool** | Full | Full | Full (Native Plugin) | CLI fallback (`log_vocab.py`) |
| **KuroCat+ Desktop Companion (`desktop_sprite.py`)** | Native WPF HUD + Click-Through + Tray | Upgraded Tkinter *(no WPF Click-Through / Windows tray; Linux may need `python3-tk`)* | Full | Full |

```bash
pythonw scripts/desktop_sprite.py                                  # Mode 2 (Windows; python3 on macOS/Linux): 3D Sprite
python scripts/log_vocab.py watch                                  # Mode 2: live coach beside your agent
python scripts/log_vocab.py export-obsidian --include-starter-pack # Mode 3: import notes + 18 starter recipes
```

---

## 🔒 Privacy & Zero-Telemetry Guarantee (No Microphone · No Listening · No OS Startup Persistence)

Designed to be audited before you run a single line:

1. **Zero Microphone, Audio, Keystroke, or Screen Capture**: Neither the Skill, `log_vocab.py watch`, nor `desktop_sprite.py` ever touches any microphone, audio API, keyboard hook, or screen recorder. The Desktop Sprite and `watch` mode strictly `stat()` and read local `~/.speak-to-learn/vocab.json` timestamps — any voice dictation is handled solely by your own AI client.
2. **Zero Outbound Network Requests or Telemetry**: `ui/index.html` is a single offline file with **0 external `http(s)://` URLs** (only optional local `obsidian://new` app URIs). `scripts/serve_ui.py` binds to `127.0.0.1` loopback only and enforces `Host`, `Origin`, and loopback-only export guards.
3. **Zero OS Startup Persistence & Hook-Free System Tray**: Never modifies Windows Registry `Run` keys, macOS LaunchAgents, or cron jobs. Everything runs strictly on demand; optional **Hide-to-System-Tray (Windows Notification Area overflow tray, `--start-hidden`)** uses a pure stdlib `ctypes` Notification Area icon (`Shell_NotifyIconW`) ONLY (zero `SetWindowsHookEx`/key hooks, zero mic), paired with 1-click **Pause / Watch (`⏸` / `▶`, `--start-paused`)**, **Auto-Hide (`--auto-hide-sec`)**, and a visible `🔒 Local vocab.json only · No Mic / No Network / Never Auto-Starts` badge.

---

## Philosophy & Vision ("Why We Built This")

**Great ideas shouldn't be bottlenecked by technical jargon.** Across the globe, millions of non-technical creators, indie makers, designers, PMs, and domain experts already know *what* they want an AI to build — they simply express it in plain everyday speech:

- *"Make the card look like frosted glass so the background peeks through."*
- *"Don't search on every keystroke, wait half a second after I stop typing."*
- *"Give the AI a couple of examples so it stops ignoring my format."*

We built **Learn-as-You-Speak + Visual Companion** so you never have to pause real creative work to memorize a textbook. When descriptions stay vague, AI models have to guess which design pattern, constraint, or safeguard you meant — causing inconsistent layouts, fragile outputs, and wasted retries. Knowing **1–2 exact technical terms per conversation** flips the equation:

1. **10× sharper AI prompts**: Naming the canonical concept (`Glassmorphism`, `Debounce`, `Few-Shot Prompting`) gives models an unambiguous specification on the first try.
2. **Global cross-team fluency**: Non-technical creators and multilingual builders gain the exact shared vocabulary engineers and designers use everywhere.
3. **Zero-friction visual retention**: The skill solves your real task first, quietly translates everyday speech into pro prompts and canonical terms, and lets you **play with 30+1 interactive Mini Demos** so every concept sticks visually.

### How It Works in Everyday Speech (Spoken vs. Pro)

| Everyday Speech (Multilingual Examples) | Canonical Term | `demo_type` | Pro Prompt Upgrade |
| --- | --- | --- | --- |
| **EN:** *"Give it 2–3 examples so it copies my exact format"* | **Few-Shot Prompting** | `few-shot-prompting` | `Use few-shot prompting with 3 examples matching this exact schema.` |
| **廣東話:** *"半透明磨砂玻璃咁，透到少少後面啲色"* | **Glassmorphism** | `glassmorphism` | `Style the card with glassmorphism using backdrop-filter blur and a subtle border.` |
| **简体中文:** *"加载的时候先显示几条闪动的灰色占位条，别一直转圈"* | **Skeleton Screen** | `skeleton-screen` | `Replace the spinner with a shimmer skeleton screen matching the card layout.` |
| **日本語:** *"1文字ごとに検索せず、入力が止まって少し待ってから実行して"* | **Debounce** | `debounce` | `Apply a 400ms debounce to the search input handler.` |
| **한국어:** *"AI가 마음대로 지어내지 말고 내가 준 문서부터 찾아보고 답해줘"* | **RAG (Retrieval-Augmented Generation)** | `rag` | `Implement a RAG workflow that retrieves matching chunks and cites sources.` |
| **Español:** *"Al guardar, muestra un aviso pequeño que desaparezca solo sin bloquear la pantalla"* | **Toast Notification** | `toast-notification` | `Use a non-blocking auto-dismissing toast notification for save feedback.` |

---

## Core Features

- **Everyday Speech ➔ Official & Community Prompt Playbook**: Translates casual voice phrasing and messy vibe-coding rants into structured prompts and agent commands grounded in official handbooks from **Google Antigravity**, **Anthropic Claude**, **OpenAI**, and **Google Gemini**, top GitHub prompt engineering libraries (`dair-ai/Prompt-Engineering-Guide`, `f/prompts.chat`, `danielmiessler/fabric`, `x1xhlol/system-prompts-and-models-of-ai-tools`), and global community findings — see [references/human-to-pro-prompts.md](references/human-to-pro-prompts.md) and [references/real-world-vague-speech.md](references/real-world-vague-speech.md).
- **V9.2 Prompt Grimoire & Personal Prompt Superpowers**:
  - **72 Bespoke Visual Artboards + Dynamic `demo_config.visual_spec` Engine**: Every built-in concept renders a real miniature UI mockup/diagram in the Grimoire, and **any brand-new concept** logged with declarative `demo_config.visual_spec` (`ui-card`, `layout-grid`, `flow-diagram`, `slider-lab`, `metric-compare`) immediately renders a custom interactive visual card in both the Native MCP App and Web Workbench with zero code edits.
  - **Native `log_prompt_term` MCP Tool & Coaching Cadence Control**: Agents inside Antigravity log concepts cleanly via structured JSON (`log_prompt_term`) with zero shell-escaping bugs or cross-workspace script-path issues, while users can tune **Coaching Cadence** (`smart` default / `every` / `quiet`) inside Plugin Settings to prevent coaching fatigue.
  - **Pre-Flight Spell Composer & Combos (`view: "composer"`)**: Pick 2–3 collected Grimoire cards or a 1-click Starter Combo (`safe-refactor-trio`, `anti-slop-ui-pack`, `truth-seeker-review`, `cinematic-visual-kit`) + a short goal to compile a Composite Power Prompt (`POST /api/compose`, `GET/POST/DELETE /api/combos`, MCP `app_compose_spell` / `app_save_combo` / `app_delete_combo`, stored locally in `combos.json`).
  - **7-Domain Prompt DNA Radar & Cross-Session Hook Memory (`view: "dna"`)**: Inline 7-axis Heptagon SVG radar (`GET /api/dna`) highlights weakest domains and Top 3 overdue/unmastered blind spots. `agent_hook.py` `SessionStart` appends **metadata-only** due/unmastered term IDs, canonical names, and active `cadence` (zero raw spoken text, zero PII) so your agent gently reinforces weak spots across sessions.
  - **Zero-Dep SM-2/FSRS Spaced Repetition & Mythic Gold Foil**: Grade 5s Recall trials with **Again `[1]`**, **Good `[2]`**, and **Easy `[3]`** across the Grimoire MCP App, Web UI, and KuroCat+ WPF bubble (`POST /api/srs/review`, MCP `app_review_srs`). Consistent recalls unlock a **Mythic Gold Foil** border & seal on mastered cards.
  - **Offline `speechSynthesis` Pronunciation TTS & Transparent Custom-Term Badges**: Click the speaker button on Grimoire cards, 5s Trial answers, and Atlas entries to hear canonical English terms via browser-native `window.speechSynthesis` (graceful no-op if unavailable; zero mic, zero external network). User-created custom terms without an offline translation for the selected UI language transparently show an honest `Custom offline (<lang>)` badge.
- **Open-Book Pixel Storybook Grimoire & 12-Industry Field Atlas (36 Sample Terms)**: Collect pro prompts inside a tactile two-page **Open-Book Prompt Grimoire** (colored bookmark tabs, RPG level & pixel XP bar, collected/pinned/mastered cards, plus `storybook-day` warm parchment & `storybook-night` midnight library themes) and explore the **12-Industry / 36-Term Field Atlas** (`references/field-atlas-directory.json` across `tech`, `creative`, and `pro` groups — "where to find pro terms" with authoritative free glossaries, 1-click Collect to Grimoire, and a **1-click AI Field-Mapper** prompt via `GET /api/atlas` or MCP `view: "atlas"`).
- **Zero Third-Party Dependencies & Multi-Theme Design System**: Pure Python 3.9+ standard library + single-file offline HTML/CSS/JS (no `npm install`, no `pip install`, no external fonts or CDNs). Across the Web Workbench, Native MCP App Grimoire, and KuroCat+ Companion, switch seamlessly among **Storybook Day / Night**, **Spatial Liquid Glass** (dark translucent glass + aurora teal), and **Swiss Monochrome Lab** (crisp white + electric cobalt) — plus **Storybook Minimal** inside the Native MCP App Grimoire.
- **Task-First, Dual-Mode Coaching**: Completes your code, UI, or prompt completely first, then logs early and appends either a concise `🎯 Next Time Say This` upgrade box — written in **your native spoken language** with canonical pro terms/commands/XML tags embedded — or **`🌟 Good Prompt Win`** praise (`--good-prompt` / `--kind good-prompt`) when you nail a clear pattern so strong habits stick.
- **7 Canonical Domains, 30+1 Interactive Mini Demos & Colloquial Reverse-Finder**: Search *"what is that called when..."* or hard-to-describe everyday phrasing in 6 languages, drag live sliders, test `Cmd+K` Command Palettes, simulate layout shift (CLS), trigger 10,000-row virtual lists, and compare UI aesthetics inside the local dashboard.
- **6-Language Visual Companion + Global Language Guarantee**: Switch seamlessly between `EN`, `廣東話`, `简体中文`, `日本語`, `한국어`, and `Español` — across chat replies, **30** interactive demos, **18** starter recipes (+ custom recipes), Colloquial Reverse-Finder cards, **41** Desktop Sprite concepts, and Obsidian exports/fallback URIs, explanations and `Next Time Say This` prompt upgrades always match your chosen language with zero cross-language leakage (and 1-click **`[Show original]`** toggle). In voice sessions, the concise takeaway is always delivered cleanly rather than silently skipped.
- **Instant Live Push (SSE Auto-Reconnect), Opt-In Obsidian Auto-Sync & Zero-Edit Extensibility**: Web UI receives **instant Server-Sent Events (`GET /api/events`)** updates in `< 200ms` with automatic backoff reconnection (`1s/2s/4s`, `0` external network) alongside **`0.35s` Desktop Sprite active watch** (`0` disk checks when paused); **opt-in local Obsidian Auto-Sync** (`obsidian_prefs.json`, off by default, zero network) keeps vault notes in sync automatically; future AI models can persist brand-new patterns locally in `~/.speak-to-learn/custom_recipes.json` (`recipe-add` CLI + UI custom recipe builder), while an **Option A cloud-only CI workflow** (`.github/workflows/official-handbook-radar.yml`) tracks upstream handbook updates monthly with zero end-user telemetry.
- **Cross-Conversation Deduplication**: Encountering a concept again increments its count, preserves your past colloquial phrases and timeline, and tracks `mastered` status.
- **Obsidian-Ready & Private by Default**: Writes personal logs to `~/.speak-to-learn/` (outside your project Git repo) and syncs both `vocab.json` and `glossary.md` atomically.

---

## Everyday Speech ➔ Official Prompt & Antigravity Playbook

Most users talk to AI in natural everyday speech — *"interview me before coding"*, *"stop glazing my half-baked idea"*, *"only output clean JSON"*. Beyond logging UI/UX and engineering terms, `speak-to-learn-prompt-skill` translates everyday voice requests and messy forum-style complaints into battle-tested prompt patterns curated across **119 multilingual mappings**, **37 real-world vague-speech rescues**, and **24 recipes** (including 18 Starter Pack recipes: 12 Official + 6 Community Vibe-Coding Rescues) in [references/human-to-pro-prompts.md](references/human-to-pro-prompts.md) and [references/real-world-vague-speech.md](references/real-world-vague-speech.md):

- **4 Official AI Prompt Handbooks**:
  - **Google Antigravity**: Native slash commands (`/plan`, `/goal`, `/grill-me`, `/compact`, `/learn`, `/schedule`), Skills, Rules, Subagents, and Workflows.
  - **Anthropic Claude**: XML tags (`<instructions>`, `<document>`), system prompt framing, few-shot examples, assistant prefilling, scratchpad thinking, and prompt chaining.
  - **OpenAI**: Clear delimiters, system/developer instruction hierarchy, affirmative directives, strict Structured Outputs, reasoning / Chain-of-Thought, and grounding.
  - **Google Gemini**: PTCF framework (*Persona – Task – Context – Format*), multimodal grounding, temperature/top-p control, and iterative corrective refinement.
- **4 Top GitHub Prompt Engineering Libraries**:
  - `dair-ai/Prompt-Engineering-Guide` — Chain-of-Thought, Tree of Thoughts, Self-Consistency, ReAct, Reflexion, PAL, Meta-Prompting, and Generated Knowledge.
  - `f/prompts.chat` — Curated expert role and persona prompt templates.
  - `danielmiessler/fabric` — Modular, single-purpose prompt patterns for clean extraction, synthesis, and critique.
  - `x1xhlol/system-prompts-and-models-of-ai-tools` — Production AI agent system-prompt scaffolding and tool-use guardrails.

| Everyday Voice Speech | Handbook / Library Technique | Pro Prompt / Antigravity Upgrade |
| --- | --- | --- |
| *"Don't rush into code — ask me the right questions and plan steps first."* | **Google Antigravity** (`/grill-me`, `/plan`) | Run `/grill-me` to resolve open design decisions, then `/plan` before editing. |
| *"Keep my pasted article separate from my instructions so nothing leaks or gets mixed up."* | **Anthropic Claude** (XML Tags) | Wrap source data in `<document>...</document>` separate from `<instructions>`. |
| *"Stop adding chatty intros — return strictly valid JSON matching my schema."* | **OpenAI** (Structured Outputs + Affirmative Directives) | Output only valid JSON conforming to the provided schema with no preamble. |
| *"Tell the model who to act as, what to do, the background, and exact layout."* | **Google Gemini** (PTCF Framework) | Define **Persona**, **Task**, **Context**, and **Format** explicitly. |
| *"Think across options, self-check, or apply a reusable expert pattern."* | **GitHub Libraries** (`dair-ai/Prompt-Engineering-Guide`, `f/prompts.chat`, `danielmiessler/fabric`, `x1xhlol/system-prompts-and-models-of-ai-tools`) | Combine Tree-of-Thoughts / ReAct checks, curated personas, and modular scaffolding. |

👉 Read all 24 recipes & cheat sheets in [references/human-to-pro-prompts.md](references/human-to-pro-prompts.md) and the 37-entry multilingual community complaint guide in [references/real-world-vague-speech.md](references/real-world-vague-speech.md).

---

## Learn-as-You-Speak Architecture

```text
  You speak naturally in any language (EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español)
  "Make it frosted glass and wait half a second after I stop typing before searching"
                │
                ▼
  AI Agent (guided by SKILL.md + domain-jargon.md + human-to-pro-prompts.md + real-world-vague-speech.md)
  ├─ 1. Translates everyday speech with official & community prompt patterns, solving your primary task first
  ├─ 2. Extracts 0–2 high-leverage terms & maps each to one of 31 demo_type IDs (30 + 1)
  ├─ 3. Silently logs via native MCP tool `log_prompt_term` (or CLI fallback `log_vocab.py add`):
  │       ├──► ~/.speak-to-learn/vocab.json   (structured store, dedup + visual_spec + FSRS state)
  │       └──► ~/.speak-to-learn/glossary.md  (Obsidian-friendly Markdown glossary)
  └─ 4. Appends a `🎯 Next Time Say This` inline prompt-upgrade box (honoring Coaching Cadence)
                │
                ▼
  V9.2 Open-Book Grimoire (Native MCP App + 6-Lang Web UI) · KuroCat+ Companion (`0.35s` local watch)
  └─ Instant SSE push `< 200ms` (4s fallback) · Switch EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español
     72 Bespoke Artboards + Dynamic visual_spec · Spell Composer & 4 Combos · 7-Domain DNA Radar
     FSRS 5s Recall + Gold Foil · 12-Industry Atlas · 30+1 live Mini Demos · 1-Click Obsidian Sync
```

---

## 5-Minute Hands-On Tutorial

Experience the full **Learn-as-You-Speak + Visual Companion** loop end-to-end in under five minutes:

1. **Minute 1 — Start a natural voice or colloquial chat session**
   Ask your AI agent (Antigravity, Claude Code, Cursor, or Codex) in plain everyday speech:
   > *"Build a frosted-glass search box that waits half a second after I stop typing before searching, and return clean JSON."*
   The agent completes your real code first, applies official prompting patterns from [references/human-to-pro-prompts.md](references/human-to-pro-prompts.md), and appends a compact 2–4 line learning summary at the bottom.
2. **Minute 2 — Silent JSON & Obsidian Markdown logging happens automatically**
   Under the hood, the agent quietly invokes `scripts/log_vocab.py` to deduplicate and save `Glassmorphism`, `Debounce`, and/or `Structured Output` to `~/.speak-to-learn/vocab.json` and `~/.speak-to-learn/glossary.md` — keeping your project repository clean.
3. **Minute 3–4 — Search the Colloquial Reverse-Finder & play with 30+1 live Mini Demos**
   Launch the Visual Companion dashboard locally (or pop open the optional **3D Desktop Sprite** via `pythonw scripts/desktop_sprite.py` on Windows or `python3 scripts/desktop_sprite.py` on macOS/Linux):
   ```bash
   python scripts/serve_ui.py --open
   ```
   Open `http://127.0.0.1:8765/`, switch the UI among `EN`, `廣東話`, `简体中文`, `日本語`, `한국어`, and `Español`, type messy descriptions into the **Colloquial Reverse-Finder** (e.g., *"purple AI slop"*, *"button jumped"*, *"10,000 rows lag"*), play inside the **30+1 Interactive Mini Demos**, copy any of the **18 Official & Community Rescue Recipes**, and click **Mastered** once a concept clicks.
4. **Minute 5 — Sync seamlessly into Obsidian**
   Point `SPEAK_TO_LEARN_DATA_DIR` to any folder inside your Obsidian Vault:
   ```bash
   export SPEAK_TO_LEARN_DATA_DIR="/path/to/ObsidianVault/AI-Glossary"
   python scripts/serve_ui.py --open
   ```
   Prefer zero config? Auto-detect your local vaults and import your notes (plus all **18 official + community prompt recipes**) in one command — or click **Import to Obsidian** in the Web Playground:
   ```bash
   python scripts/log_vocab.py export-obsidian --include-starter-pack
   ```
   Every future conversation automatically enriches your searchable personal knowledge base.

> 👉 Want a preview first? Browse six realistic end-to-end voice sessions (EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español) in [examples/voice-sessions.md](examples/voice-sessions.md), or import the ready-made [examples/sample-vocab.json](examples/sample-vocab.json) with `python scripts/log_vocab.py batch --file examples/sample-vocab.json`.

---

## 7-Domain Learning Directory & 30+1 Interactive Mini Demos

Every logged concept belongs to one of **7 Canonical Domains** (`Prompting`, `AI Architecture`, `Agents & Tools`, `UI / Visual`, `Layout`, `Motion & UX`, `Engineering & Perf`) and maps to one of **31 canonical `demo_type` IDs** (30 bespoke interactive Mini Demos + `before-after` universal fallback with dynamic `demo_config.visual_spec`).

<details>
<summary><strong>Expand all 7 Domains & 30+1 Interactive Mini Demos</strong></summary>

### 1. `Prompting`
*Why it matters:* Moves you from trial-and-error chatting to deterministic instructions that control reasoning steps, format consistency, honesty, and creativity.

| `demo_type` | Concept | Interactive Mini Demo |
| --- | --- | --- |
| `few-shot-prompting` | Few-Shot Prompting | Switch 0-Shot / 1-Shot / 3-Shot to watch output format consistency lock in |
| `chain-of-thought` | Chain-of-Thought | Compare direct guessing against step-by-step intermediate reasoning |
| `system-prompt` | System Prompt | Toggle personas and hard output rules on the exact same user message |
| `temperature` | Temperature | Drag a live `0.0–1.2` slider to see token probability bars and output variation |
| `structured-output` | Structured Output | Switch between free-form prose, strict JSON Schema, and Markdown table output |
| `anti-sycophancy` | Anti-Sycophancy / Red-Team Critique | Compare flattery-heavy yes-man praise against blunt staff-engineer critique |

### 2. `AI Architecture`
*Why it matters:* Explains why models forget early instructions, invent plausible-sounding falsehoods, or need grounded retrieval pipelines.

| `demo_type` | Concept | Interactive Mini Demo |
| --- | --- | --- |
| `rag` | RAG (Retrieval-Augmented Generation) | Toggle document retrieval grounding + source chunk citations vs. guessing |
| `context-window` | Context Window | Simulate token budget growth and see how early context drops out |
| `hallucination` | Hallucination | Compare confident fabrication against grounded verification and `"unknown"` rules |

### 3. `Agents & Tools`
*Why it matters:* Equips you to build agents that interact reliably with external tools while defending against untrusted inputs and collateral file edits.

| `demo_type` | Concept | Interactive Mini Demo |
| --- | --- | --- |
| `tool-calling` | Tool Calling | Compare plain-text guessing vs. structured schema function invocation |
| `prompt-injection` | Prompt Injection | Test how untrusted content tries to hijack instructions vs. data-instruction isolation |
| `scope-guard` | Blast-Radius Scope Guard & Minimal Diff | Compare unguarded multi-file sprawl + `// ...` truncation vs. locked minimal diffs |

### 4. `UI / Visual`
*Why it matters:* Gives you precise visual design vocabulary so generated interfaces avoid generic AI slop and feel intentional from the first draft.

| `demo_type` | Concept | Interactive Mini Demo |
| --- | --- | --- |
| `glassmorphism` | Glassmorphism | Adjust live blur and opacity sliders over colorful blobs and inspect CSS |
| `skeleton-screen` | Skeleton Screen | Compare a blocking spinner against a shimmer skeleton placeholder with replay |
| `hierarchy` | Visual Hierarchy | Toggle flat uniform text against crisp typographic scale, weight, and contrast |
| `empty-state` | Empty State | Compare a confusing blank page against a guided empty state with a primary CTA |
| `anti-slop-style` | Anti-AI-Slop & Design Aesthetics | Switch live between Purple AI Slop, Swiss Minimalism, Neo-Brutalism, and Neumorphism |

### 5. `Layout`
*Why it matters:* Replaces cramped, overflowing, or jumping screens with balanced spatial structure that adapts cleanly across devices.

| `demo_type` | Concept | Interactive Mini Demo |
| --- | --- | --- |
| `whitespace` | Whitespace | Drag a spacing slider (`4–24px`) to feel the shift from clutter to breathing room |
| `bento-grid` | Bento Grid | Switch between a flat single-column list and an asymmetric Bento Grid |
| `sticky-header` | Sticky Header | Scroll a live mini viewport comparing `static` vs. `sticky` top navigation |
| `responsive-layout` | Responsive Layout | Switch Mobile / Tablet / Desktop widths to watch columns reflow automatically |
| `masonry-vs-grid` | Masonry vs. Grid & CLS | Toggle rigid row gaps vs. Pinterest Masonry packing + simulate late-ad CLS jumps |

### 6. `Motion & UX`
*Why it matters:* Replaces jarring popups and sluggish menus with responsive tactile feedback, keyboard-first navigation, and non-blocking flows.

| `demo_type` | Concept | Interactive Mini Demo |
| --- | --- | --- |
| `micro-interaction` | Micro-interaction | Toggle spring/pop tactile animation on buttons and likes to feel the response |
| `toast-notification` | Toast Notification | Compare a non-blocking auto-dismissing toast against a blocking confirmation modal |
| `modal-vs-drawer` | Modal vs Drawer | Compare a centered blocking confirmation dialog against a slide-over side drawer |
| `command-palette` | Command Palette (`Cmd+K`) & Tooltip/Popover | Test a live searchable `Cmd+K` launcher plus hover Tooltip vs. click Popover |

### 7. `Engineering & Perf`
*Why it matters:* Protects real applications from redundant API calls, 10,000-row DOM lag, slow repeated computation, and burst traffic overload.

| `demo_type` | Concept | Interactive Mini Demo |
| --- | --- | --- |
| `debounce` | Debounce | Type live or trigger a keystroke burst to compare raw spam vs. debounced calls |
| `caching` | Caching | Compare repeated slow cache misses against instant TTL-backed cache hits |
| `rate-limiting` | Rate Limiting | Fire rapid requests to compare unthrottled overload vs. quota (`429`) protection |
| `virtual-list` | List Virtualization / Windowing | Compare naive 10,000-node DOM lag against 60fps windowed viewport rendering |

### Universal Fallback

| `demo_type` | Concept | Interactive Mini Demo |
| --- | --- | --- |
| `before-after` | *(Any other technical term)* | Interactive **Spoken / Split Comparison / Pro Upgrade** toggle + custom interactive UI mockups via `demo_config.visual_spec` |

</details>

---

## Global Quick Start & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Jermen592/speak-to-learn-prompt-skill.git
cd speak-to-learn-prompt-skill
```

### 2. Install as a Native Antigravity Plugin (Recommended) or Cross-Platform Skill

This repository is **dual-mode** from a single source of truth — choose whichever fits your AI client:

#### Option A — Native Antigravity Plugin (V9.2 Prompt Grimoire MCP App + `log_prompt_term` Tool + Cadence + 1-Click On/Off)

Run the zero-dependency installer to package the Skill, `plugin.json` (`9.2.0`), **V9.2 Native Antigravity Side-Pane & Sidebar MCP App** (`mcp_config.json` + zero-pip `mcp_app_server.py` + offline **Open-Book Prompt Grimoire** `ui/mcp_app.html` with `composer`, `dna`, `atlas`, and FSRS `quiz` views, 72 bespoke artboards, dynamic `visual_spec`, Coaching Cadence, offline `speechSynthesis` TTS & 1-click chat send), compact always-on rule (`rules/AGENTS.md` with auto-resolved skill script path), root metadata-only handshake & blind-spot hook (`hooks.json`), and SVG logo into `~/.gemini/config/plugins/speak-to-learn/`:

```bash
python -B scripts/install_plugin.py --clean-standalone
```

- Open **Speak to Learn** directly from Antigravity's **Side Pane (`+` menu)** or **Left Sidebar**, or toggle the whole bundle ON/OFF anytime in **Customizations / Plugins** (turning it off disables the MCP App, skill, rule, and hook together).
- Optional flags: `--scope workspace` (`.agents/plugins/speak-to-learn/`), `--no-mcp` (skip native side-pane MCP App), `--no-hooks` (zero hooks), `--no-rules`, `--status`, `--uninstall`.

#### Option B — Cross-Platform Standalone Skill (Claude Code, Cursor, Codex, OpenCode, or Antigravity Standalone)

Copy or symlink the `speak-to-learn-prompt-skill/` folder into your AI agent's skills directory:

- **Antigravity (standalone)**:
  - Global: `~/.agents/skills/speak-to-learn-prompt-skill/`
  - Project-level: `<your-project>/.agents/skills/speak-to-learn-prompt-skill/`
- **Claude Code**:
  - Global: `~/.claude/skills/speak-to-learn-prompt-skill/`
  - Project-level: `<your-project>/.claude/skills/speak-to-learn-prompt-skill/`
- **Cursor / Codex / Generic Agent Skills**:
  - Open standard project-level path: `<your-project>/.agents/skills/speak-to-learn-prompt-skill/`
  - Or your tool's global/project skills directory (e.g., `~/.codex/skills/speak-to-learn-prompt-skill/`, `<your-project>/.cursor/skills/speak-to-learn-prompt-skill/`).
  - **Global-install path note**: When installed globally (for example `~/.agents/skills/speak-to-learn-prompt-skill/` or `~/.claude/skills/speak-to-learn-prompt-skill/`) and invoked from another workspace, replace `scripts/...` with `<skill-dir>/scripts/...` (the folder containing `SKILL.md`).

### 3. Launch the 6-Language Visual Companion (Optional)

**macOS / Linux:**

```bash
python3 scripts/serve_ui.py --open
```

**Windows (PowerShell):**

```powershell
python scripts/serve_ui.py --open
```

Your browser opens `http://127.0.0.1:8765/` automatically (if `8765` is busy, the server scans consecutive ports unless `--strict-port` is passed; IPv6 `[::1]` same-origin requests work out of the box, `--obsidian-config <path>` sets a custom Obsidian config file, and `--host 0.0.0.0` enables opt-in LAN access). `GET /` serves strict `Content-Security-Policy` and `X-Frame-Options: DENY` headers. Even with 0 logged entries, you can switch directly to the **Interactive Demo Gallery (30+1)**, test the **Colloquial Reverse-Finder**, or load Demo Preview Mode and toggle the UI across `EN`, `廣東話`, `简体中文`, `日本語`, `한국어`, and `Español`.

### 4. Log Your First Term Manually (Optional)

```bash
python scripts/log_vocab.py add \
  --term "Glassmorphism" \
  --term-local "Glassmorphism" \
  --lang "en" \
  --category "UI / Visual" \
  --spoken "Make the card frosted glass so the background color peeks through" \
  --explanation "Uses a translucent fill, backdrop-filter blur, and a subtle border to create layered frosted glass." \
  --prompt-upgrade "Apply a glassmorphism card style with backdrop-filter blur and a subtle 1px border." \
  --demo-type "glassmorphism" \
  --tags "ui,css"
```

---

## Verify Live Voice / Agent Connection (`doctor` & Optional Heartbeat Hook)

Antigravity Live Voice uses a **two-layer voice flow**: a low-latency voice talker forwards complex coding or skill-backed turns to the underlying **Host Agent** (which reads loaded `<skills>`). Because Windows junctions or symlinks added mid-session are not indexed by an already-open chat, **open a fresh conversation** (or register your skill in `~/.gemini/config/skills.json`) after installing so the Host Agent sees `SKILL.md`.

1. **Run the read-only Connection Doctor** (or inspect the topbar **Agent Status Pill / Connection Doctor modal** in the Web Playground and the live agent badge on the **3D Desktop Sprite**):
   ```bash
   python scripts/log_vocab.py doctor
   ```
2. **Test your live voice session in one sentence** — speak this **Voice Handshake Test Phrase** directly to your agent:
   > *"Which AI agent and model am I talking to right now, and is `speak-to-learn-prompt-skill` connected in Voice Mode?"*
   The agent answers with its Host + Model + Voice/Chat mode and runs `log_vocab.py ping`, lighting up the Web Playground pill and 3D Sprite green (`🟢`).
3. **Optional Automatic Heartbeat Hook (Strictly Opt-In)**:
   - Install [`templates/antigravity-hooks.json`](templates/antigravity-hooks.json) into `~/.gemini/config/hooks.json` (using zero-dependency Python stdlib [`scripts/agent_hook.py`](scripts/agent_hook.py)) to auto-send metadata heartbeats on `SessionStart`, `PreInvocation`, and `Stop` (plus passing `--agent` / `--model` / `--mode` when logging).
   - **Privacy Guarantee**: **Zero microphone access, zero audio capture, zero keystrokes, and zero raw user prompt text** — `~/.speak-to-learn/session.json` stores only lightweight metadata (`agent`, `model`, `mode`, anonymized hashed `session_id`, timestamps), and on Antigravity `SessionStart` the hook injects only due/unmastered term IDs and canonical English names (zero raw spoken phrases, zero PII) for gentle blind-spot reinforcement.

---

## Data Storage & Obsidian Integration

To keep personal learning history out of open-source repositories, all vocabulary files live outside the project folder by default:

- **Default directory**: `~/.speak-to-learn/`
  - `~/.speak-to-learn/vocab.json`
  - `~/.speak-to-learn/glossary.md`
- **Sync directly to an Obsidian Vault**: Set `SPEAK_TO_LEARN_DATA_DIR` before launching the UI or CLI:

**macOS / Linux:**

```bash
export SPEAK_TO_LEARN_DATA_DIR="/path/to/ObsidianVault/AI-Glossary"
python3 scripts/serve_ui.py --open
```

**Windows (PowerShell):**

```powershell
$env:SPEAK_TO_LEARN_DATA_DIR = "C:\path\to\ObsidianVault\AI-Glossary"
python scripts/serve_ui.py --open
```

You can also override paths per command using `--data-dir`, `--json-path`, `--md-path`, or `--template`.

---

## CLI & Local REST API Reference

### `scripts/log_vocab.py`

```bash
python scripts/log_vocab.py add --term "..." --term-local "..." --lang "en" --spoken "..." --explanation "..." [--good-prompt]
python scripts/log_vocab.py batch --file - < entries.json
python scripts/log_vocab.py list --category "Prompting" --mastered false [--kind upgrade|good-prompt] --json
python scripts/log_vocab.py toggle-mastered --id glassmorphism
python scripts/log_vocab.py delete --id glassmorphism
python scripts/log_vocab.py render
python scripts/log_vocab.py watch [--once] [--interval 1.5] [--lang <code>]
python scripts/log_vocab.py obsidian-vaults [--json]
python scripts/log_vocab.py obsidian-prefs [--auto-sync true|false] [--vault-dir <path>] [--folder Speak-to-Learn] [--lang <code>] [--json]
python scripts/log_vocab.py export-obsidian [--vault-dir <path>] [--folder Speak-to-Learn] [--id <id>] [--lang <code>] [--include-starter-pack]
python scripts/log_vocab.py recipe-add --term "..." --spoken "..." --prompt "..." [--domain "Prompting"]
python scripts/log_vocab.py recipe-list [--json] [--domain "Prompting"]
python scripts/log_vocab.py recipe-delete --id <id>
```

> **Windows PowerShell 5.1 UTF-8 stdin note** (for non-ASCII `batch --file -` input):
> ```powershell
> $OutputEncoding = [System.Text.UTF8Encoding]::new($false)
> @'
> [{"term": "Toast Notification", "term_local": "Notificación Toast", "lang": "es", "category": "Motion & UX", "demo_type": "toast-notification", "spoken": "aviso pequeño que desaparece solo", "explanation": "Non-blocking auto-dismissing status banner."}]
> '@ | python scripts/log_vocab.py batch --file -
> ```

- `watch`: beside-agent live prompt coach — prints the latest logged term's spoken cue ➔ upgraded prompt ➔ Obsidian hint whenever `vocab.json` changes (`--once` prints a single snapshot; waiting and coach cards auto-localize across all 6 languages or match `--lang en|zh-HK|zh-CN|ja|ko|es`).
- `obsidian-vaults`: lists locally detected Obsidian vaults.
- `obsidian-prefs`: reads or configures opt-in local Obsidian auto-sync (`obsidian_prefs.json`, off by default, zero network) so new terms/wins sync into your chosen vault automatically.
- `export-obsidian`: zero-plugin Active-Recall export writing one note per term (normalizing domain tags cleanly, e.g. `UI / Visual` ➔ `speak-to-learn/ui-visual`, with a 3-second Speak-It card and `spoken_cue`/`next_prompt`/`tldr` YAML properties, tight frameless compact `/embed` demo, collapsed full template, side-by-side Before/After table, color-coded red/green `Mermaid` paths, transfer-scenario + fill-in-the-blank drill, and Combo links) along with a 6-language `Speak-to-Learn MOC.md`, readable `Speak-to-Learn Board.canvas`, and Flashcard `Speak-to-Learn.base` into `<vault>/<folder>`; omit `--vault-dir` to use the first open detected vault, use `--id` to export a single term, pass `--lang` to set note language, and add `--include-starter-pack` to also write the 18 official + community prompt recipes (works even with 0 logged terms).

- `--lang` accepts `en`, `zh-HK`, `zh-CN`, `ja`, `ko`, `es`.
- `--term-local` stores the localized term name (`--term-zh` remains supported for backwards compatibility).

### `scripts/desktop_sprite.py` (V9.2 KuroCat+ Zero-Keylogger Companion — Zero-Pip WPF HUD & Tk Fallback)

```bash
# Windows (windowless GUI — defaults to native WPF HUD via desktop_companion_wpf.ps1):
pythonw scripts/desktop_sprite.py [--engine auto|wpf|tk] [--theme spatial|swiss|storybook-day|storybook-night] [--lang <code>] [--start-paused] [--start-hidden] [--auto-hide-sec 25] [--sprite pixelcat|<id>] [--list-sprites]

# macOS / Linux (automatic upgraded Tkinter fallback; Linux may require: sudo apt install python3-tk):
python3 scripts/desktop_sprite.py [--theme spatial|swiss|storybook-day|storybook-night] [--lang <code>] [--start-paused] [--auto-hide-sec 25] [--sprite pixelcat|<id>] [--list-sprites]
```

- **KuroCat+ Zero-Keylogger WPF HUD + Upgraded Tk Fallback**: On Windows (`--engine auto|wpf|tk`), launches [`scripts/desktop_companion_wpf.ps1`](scripts/desktop_companion_wpf.ps1) with a Win32 **Click-Through Lock** (`WS_EX_TRANSPARENT`, always unlockable via tray/click), **3-Tab Right-Click Menu** (`Look` / `Learn` / `System`, with `Review Due (N)` shortcut), compact 3-mode bubble (**Coach**, **5s Recall Quiz** with **Again `[1]` / Good `[2]` / Easy `[3]`** FSRS grading & **Mythic Gold Foil** borders, **Quick Term Compass** with 1-click AI Field-Mapper prompts), **S/M/L** scaling, **Edge Peek**, keyboard shortcuts, **Storybook Day / Night**, **Spatial Liquid Glass**, and **Swiss Monochrome Lab** themes, and clean human-readable model display names; automatically falls back to upgraded Tkinter on macOS/Linux.
- Features the **4-State Pixel Scholar Cat** (`assets/sprites/pixelcat/{idle,think,eureka,sleep}.png`, driven purely by local `vocab.json` / pause / session state) **plus 38 sculptural 3D transparent `.png` mascots** (`128×128` RGBA, zero emoji stickers, plus custom `.png`/`.gif`) and **41** localized built-in concepts across 6 languages (auto-detects the OS system language on first run; `--lang en|zh-HK|zh-CN|ja|ko|es` still overrides), 1-click **Pause/Watch (`⏸` / `▶`)**, and **Auto-Hide** (`0.35s` active watch default, `0` disk checks when paused). `--start-hidden` and Notification Area System Tray hide/restore are **Windows-only**. **0% keystroke hooks**, zero mic, zero network, zero external fonts/URLs, zero OS startup persistence.

### `scripts/serve_ui.py` REST API

<details>
<summary><strong>Expand Local REST API Endpoints (21 routes, 127.0.0.1 loopback-only)</strong></summary>

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Serve the single-file offline Visual Companion UI (with strict `Content-Security-Policy` & `X-Frame-Options: DENY`) |
| `GET` | `/embed` | Serve read-only single-demo embed mode (`?demo=<id>&lang=<code>&theme=auto|dark|light&compact=1`) for Obsidian note `iframe`s (keeps `/` locked down with `X-Frame-Options: DENY`) |
| `GET` | `/api/health` | Return server health, schema version, and entry count |
| `GET` | `/api/session` | Return live/idle agent session status and Connection Doctor metadata |
| `POST` | `/api/session/ping` | Record a metadata-only agent heartbeat (`agent`, `model`, `mode`; CSRF `Origin` checked) |
| `GET` | `/api/events` | Stream real-time Server-Sent Events (`ready` + `update` in `< 200ms` on API or disk changes) |
| `GET` | `/api/vocab` | Return the full vocabulary JSON store, `custom_recipes`, and storage & demo metadata (`sse: true`) |
| `GET` | `/api/atlas` | Search the **12-Industry Field Atlas** & `domain-jargon.md` (`?q=...&group=...&lang=...`) + return 1-click AI Field-Mapper prompt |
| `GET` | `/api/dna` | Return **7-Domain Prompt DNA** scores, Top 3 blind spots, `due_count`, `gold_foil_count`, and mastery % |
| `GET` / `POST` / `DELETE` | `/api/combos` (`/<id>`) | List, save, or delete local **Spell Composer** combos in `<data_dir>/combos.json` (CSRF `Origin` checked) |
| `POST` | `/api/compose` | Compile 2–3 term/recipe/atlas IDs + a short goal into a localized Composite Power Prompt |
| `POST` | `/api/srs/review` | Grade an entry with **SM-2/FSRS** (`again` / `good` / `easy`), update due schedule & `gold_foil` seal |
| `POST` | `/api/vocab` | Create or deduplicate-increment a vocabulary entry (syncs JSON + Markdown; strict key validation returns `400` on unknown keys) |
| `PATCH` | `/api/vocab/<id>` | Toggle or explicitly set `mastered` (`true` / `false`; strict key validation returns `400` on unknown keys) |
| `DELETE` | `/api/vocab/<id>` | Delete an entry by ID and re-render `glossary.md` |
| `GET` | `/api/custom-recipes` | List local custom prompt recipes stored in `<data_dir>/custom_recipes.json` |
| `POST` | `/api/custom-recipes` | Save or update a local custom prompt recipe (`400` on unknown keys; CSRF `Origin` checked) |
| `DELETE` | `/api/custom-recipes/<id>` | Delete a local custom prompt recipe (`404` if missing; CSRF `Origin` checked) |
| `GET` | `/api/obsidian/vaults` | List locally detected Obsidian vaults |
| `GET` / `POST` | `/api/obsidian/prefs` | Read or update opt-in local Obsidian auto-sync preferences (`auto_sync`, `vault_path`, `folder`, `include_starter_pack`, `lang`; off by default) |
| `POST` | `/api/obsidian/export` | Export interactive notes + MOC/Canvas/Base (optionally the 18 starter recipes or a single `note`) into an Obsidian vault folder (`400` on unknown keys) |
| `GET` | `/api/export/markdown` | Download the latest rendered `glossary.md` |

- Optional flags: `--obsidian-config <path>`, `--host 0.0.0.0` (opt-in LAN access), `--strict-port`, `--no-open` (supports `http://127.0.0.1` and IPv6 `http://[::1]` same-origin requests).

</details>

---

## Project Structure & Source Transparency

End users require **zero `pip` or `npm` dependencies** (pre-built single-file `ui/mcp_app.html` and `ui/index.html` run 100% offline). Contributors who want to audit or modify the Native MCP App UI source can inspect [`mcp-app-src/`](mcp-app-src/) (`app.mjs` + `build.mjs` + `package.json`) and rebuild locally with `cd mcp-app-src && npm install && npm run build`.

<details>
<summary><strong>Expand Full Repository Directory Tree</strong></summary>

```text
speak-to-learn-prompt-skill/
├── .github/
│   └── workflows/
│       └── official-handbook-radar.yml # Cloud-only monthly CI handbook radar (0 user network calls; graceful 403 PR fallback)
├── SKILL.md                      # AI Agent Skill core instructions & 4-step workflow
├── assets/
│   ├── demo.gif                  # Animated walkthrough of Live voice logging, visual_spec, Mini Demos & Obsidian sync
│   ├── logo.svg                  # Square transparent SVG logo for the Antigravity Plugin card
│   └── sprites/                  # 38 sculptural 3D shaded transparent .png sprites (128x128 RGBA)
│       └── pixelcat/             # 4-state Pixel Scholar Cat PNGs (idle, think, eureka, sleep)
├── mcp-app-src/                  # Transparent contributor source for ui/mcp_app.html (optional local Node rebuild; 0 runtime deps)
│   ├── app.mjs                   # Source ES module (72 visual artboards, dynamic visual_spec, Cadence picker, 6-lang UI)
│   ├── build.mjs                 # Portable relative-path esbuild single-file offline bundler -> ../ui/mcp_app.html
│   └── package.json              # Dev-only build dependencies (node_modules is gitignored and never shipped)
├── plugin/
│   ├── plugin.json               # Native Antigravity plugin manifest (V9.2.0 manifest, logo, 3 starter prompts)
│   ├── mcp_config.json           # Native Antigravity MCP App server config (Side-Pane + Sidebar entrypoints)
│   ├── hooks.json                # Root-level metadata-only lifecycle, cadence & blind-spot hooks (zero mic / zero raw text)
│   └── rules/
│       └── AGENTS.md             # Compact always-on coaching trigger rule (prefers native log_prompt_term MCP tool)
├── docs/
│   ├── README.zh-HK.md           # 廣東話 / 繁體中文 documentation
│   ├── README.zh-CN.md           # 简体中文 documentation
│   ├── README.ja.md              # 日本語 documentation
│   ├── README.ko.md              # 한국어 documentation
│   └── README.es.md              # Español documentation
├── references/
│   ├── domain-jargon.md          # Multilingual / colloquial -> canonical term & demo_type map (119 terms)
│   ├── field-atlas-directory.json # 12-Industry / 36-Term Field Atlas ("where to find pro terms", 0 external URLs)
│   ├── human-to-pro-prompts.md   # Everyday speech -> official AI & community rescue playbook (24 recipes)
│   ├── obsidian-playbooks.json   # 6-language Active-Recall Obsidian note UI strings, combos & concept playbooks
│   ├── official-radar-state.json # Baseline state manifest for cloud-only Official Handbook Radar CI
│   ├── real-world-vague-speech.md # Global forum & YouTube "hard-to-describe" speech -> pro prompts (37 rescues)
│   ├── sprite-i18n.json          # Modular 6-language Desktop Companion copy, 41 concepts & prompt upgrades (0 URLs)
│   └── starter-recipes-i18n.json # Modular 6-language Starter Pack recipe metadata (0 URLs)
├── examples/
│   ├── voice-sessions.md         # End-to-end multilingual voice sessions (everyday speech -> pro prompts -> Mini Demos)
│   └── sample-vocab.json         # Importable sample vocabulary across all 7 domains & 6 languages
├── scripts/
│   ├── check_official_docs.py    # Cloud-only CI/maintainer official handbook drift checker (allowlisted HTTPS)
│   ├── agent_hook.py             # Zero-dependency stdlib metadata-only heartbeat, cadence & SessionStart blind-spot hook
│   ├── desktop_companion_wpf.ps1 # Pure-ASCII zero-pip Windows WPF KuroCat+ HUD (Click-Through, 3-Tab Menu, 0 hooks)
│   ├── desktop_sprite.py         # Floating KuroCat+ Companion (4-state Pixel Cat + 38 3D PNGs, local-only)
│   ├── install_plugin.py         # Zero-dependency Antigravity plugin packager, path resolver, installer & verifier
│   ├── log_vocab.py              # Vocabulary, FSRS, Spell Composer, DNA, Field Atlas & custom recipe CLI
│   ├── mcp_app_server.py         # Zero-dependency Python stdlib MCP App stdio server (V9.2 Grimoire + log_prompt_term + Cadence)
│   └── serve_ui.py               # Zero-dependency local HTTP + SSE server & REST API (/api/compose, /api/dna, /api/srs/review, /api/atlas)
├── templates/
│   ├── antigravity-hooks.json    # Strictly opt-in Antigravity metadata-only hook template
│   └── glossary-template.md      # Obsidian-friendly Markdown glossary template
├── ui/
│   ├── index.html                # Single-file offline 6-language workbench (V9.2 Grimoire, visual_spec, Composer, DNA, FSRS & Atlas)
│   └── mcp_app.html              # Pre-built single-file offline V9.2 Open-Book Prompt Grimoire MCP App (built from mcp-app-src/)
├── tests/
│   └── test_log_vocab.py         # Unit, CLI subprocess, MCP stdio, and HTTP integration tests
├── .gitignore
├── CONTRIBUTING.md               # Contribution guide for recipes, mappings, demos, mcp-app-src & docs
├── LICENSE                       # MIT License
└── README.md                     # English primary documentation
```

</details>

---

## Running Tests

```bash
python -B -m unittest discover -s tests -v
```

---

## Contributing

Contributions across languages, prompt patterns, and domains are warmly welcome! Read the full [Contributing Guide](CONTRIBUTING.md) for local setup and checklists:

1. **Add colloquial-to-pro mappings & prompt recipes**: Edit [references/domain-jargon.md](references/domain-jargon.md) or [references/human-to-pro-prompts.md](references/human-to-pro-prompts.md) to add everyday expressions in any language.
2. **Add a new interactive Mini Demo**: Register the ID in `scripts/log_vocab.py` (`SUPPORTED_DEMO_TYPES` / `DEMO_ALIASES`), implement the renderer in `ui/index.html` (`DEMO_CATALOG` / `DEMO_REGISTRY`), update `SKILL.md` + `references/domain-jargon.md` + `tests/test_log_vocab.py`, and verify all tests pass.
3. **Improve localized docs**: Submit updates to any translation in `docs/`.

---

## License

Released under the [MIT License](LICENSE).
