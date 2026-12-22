[English](../README.md) | [廣東話 (繁體中文)](./README.zh-HK.md) | [简体中文](./README.zh-CN.md) | [日本語](./README.ja.md) | [한국어](./README.ko.md) | [Español](./README.es.md)

![Zero Dependencies](https://img.shields.io/badge/Zero_Dependencies-Pure_Stdlib-10b981?style=flat-square) ![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776ab?style=flat-square&logo=python&logoColor=white) ![6 Languages](https://img.shields.io/badge/Languages-6-6366f1?style=flat-square) ![30+1 Demos](https://img.shields.io/badge/Interactive_Demos-30%2B1-f59e0b?style=flat-square) [![MIT License](https://img.shields.io/badge/License-MIT-0ea5e9?style=flat-square)](../LICENSE)

# Speak to Learn Prompt Skill (`speak-to-learn-prompt-skill`)

> **邊講嘢邊睇住學 ＋ V9.2 魔法繪本（Learn-as-You-Speak + Prompt Grimoire）** — 一個零第三方依賴嘅開源 AI Agent Skill 與原生 Antigravity MCP App，默默將 6 種語言嘅日常口語（「人話」）翻譯成 **Google Antigravity**、**Anthropic Claude**、**OpenAI**、**Google Gemini** 官方提示手冊、頂級 GitHub 提示詞庫與全球社群實戰救援配方嘅專業指令，同時提煉標準 AI、UI/UX 同工程術語——配有 **30+1 個可玩互動 Mini Demo**、**72 幅專屬視覺設計草圖 ＋ 動態 `demo_config.visual_spec` 新概念即時視覺引擎**、**咒語合成器與連招（Spell Composer）**、**7 領域 Prompt DNA 雷達**、**SM-2/FSRS 5 秒抽考與神話金箔（Gold Foil）**、**12 大行業／36 詞條術語地圖**、**原生 `log_prompt_term` MCP 工具 ＋ 教練頻率開關（`smart`/`every`/`quiet`）**、**離線 `speechSynthesis` 發音**，以及可選 **KuroCat+ 零側錄桌面夥伴**。

![Speak to Learn Demo](../assets/demo.gif)

---

## 唔使開網頁 — 每次 AI 回覆下面即時有「Prompt 教練」

開你常用嘅 AI Agent（Antigravity、Claude Code、Cursor、Codex）直接傾就得。只要你句說話用咗日常比喻，AI 回覆最尾就會附上一個一眼睇清嘅教練卡，同時在背景靜靜地幫你記低術語。唔使開 Server、唔使開瀏覽器分頁、唔使任何設定：

```markdown
---
🎯 **下次可以咁講（Next Time Say This）**
- **你啱啱講：** 「等我停手半秒先去搜尋」
- **專業講法：** `幫個搜尋輸入框加上 400ms debounce，等我停手唔再打字先發請求。`
- **解鎖術語：** **Debounce（防抖）** → 試玩 `debounce` Mini Demo
```

### 三種零阻力使用模式

| 模式 | 你會得到乜 | 設定 |
| --- | --- | --- |
| **模式 1：即時內嵌 Prompt 教練**（*預設*） | 雙模態教練：直接喺 Antigravity、Claude Code、Cursor、Codex 對話入面，每次回覆底附上 `🎯 Next Time Say This` 升級卡（或高質素指令 `🌟 Good Prompt Win`），優先透過原生 `log_prompt_term` MCP 工具（或 CLI 後備）提早記錄，並支援 **教練頻率（`smart` / `every` / `quiet`）** 防止洗版疲勞。 | 無需設定 — 裝好 Skill 即傾 |
| **模式 2：Agent 旁邊即時陪伴**（*可選*） | 浮空 **V9.2 KuroCat+ 零側錄桌面夥伴**（Windows 用 `pythonw scripts/desktop_sprite.py`，macOS / Linux 用 `python3 scripts/desktop_sprite.py`；Windows 原生零 `pip` WPF HUD `--engine auto|wpf|tk`，**點擊穿透鎖定**、**3 分頁右鍵選單**、**4 態像素學者貓** ＋ **38 隻** 3D `.png` 角色、教練／FSRS 5 秒抽考＋**神話金箔**／行業羅盤三合一氣泡、S/M/L 尺寸、貼邊偷睇、`0%` 按鍵鉤子、**Storybook 日／夜**與 **Spatial / Swiss** 主題、**41** 個內置概念、僅限 Windows 托盤收起）、分屏終端機即時教練（`watch`）、Antigravity **V9.2 翻開式 Prompt 繪本**（`composer`、`dna`、`atlas` 與 FSRS `quiz` 分頁 ＋ **72 幅專屬 UI 預覽圖** ＋ 動態 `visual_spec` ＋ 自訂離線語言標籤 ＋ 離線發音），以及 6 語言網頁工作台（`serve_ui.py --open`）配 **30+1 個 Mini Demo**、**12 大行業／36 詞條術語地圖**同**口語反查器**。 | 一條指令 |
| **模式 3：一鍵匯入 Obsidian** | 自動偵測本機 Obsidian Vault（亦支援選擇性開啟 `obsidian-prefs --auto-sync` 本機自動同步，預設關閉），寫入零插件主動回憶筆記（3 秒開口講速記卡含 `spoken_cue`/`next_prompt`/`tldr` 屬性、無邊框緊湊 `/embed` 互動試玩、折疊式完整範本、並排 Before/After 對照表、紅綠雙色 `Mermaid` 路徑圖、實戰遷移情境＋填空自測、Combo 聯動連結）、6 語言 `Speak-to-Learn MOC.md`、高可讀性 `Speak-to-Learn Board.canvas`、記憶閃卡 `Speak-to-Learn.base` 同 **18 個官方＋社群救援食譜**——可用 `export-obsidian`、桌面小精靈、網頁「**匯入 Obsidian**」彈窗，或單卡直接匯出／`obsidian://new`。 | 一條指令或一次點擊 |

### 平台與 AI 客戶端支援矩陣

| 功能 | Windows | macOS / Linux | Antigravity | Claude Code / Cursor / Codex |
| --- | --- | --- | --- | --- |
| **對話內嵌 Prompt 教練 ＋ `SKILL.md`** | 完整支援 | 完整支援 | 完整（插件或獨立 Skill） | 完整（獨立 Skill） |
| **6 語言離線網頁工作台（`serve_ui.py`）** | 完整支援 | 完整支援 | 完整支援 | 完整支援 |
| **一鍵 Obsidian 匯出（`.md` / `.canvas` / `.base`）** | 完整支援 | 完整支援 | 完整支援 | 完整支援 |
| **原生側邊欄 MCP App ＋ `log_prompt_term` 工具** | 完整支援 | 完整支援 | 完整（原生插件） | CLI 後備（`log_vocab.py`） |
| **KuroCat+ 桌面夥伴（`desktop_sprite.py`）** | 原生 WPF HUD ＋ 點擊穿透 ＋ 托盤 | 升級版 Tkinter（*無 WPF 穿透／Windows 托盤；Linux 或需 `python3-tk`*） | 完整支援 | 完整支援 |

```bash
pythonw scripts/desktop_sprite.py                                  # 模式 2（Windows；macOS/Linux 用 python3）：3D 小精靈
python scripts/log_vocab.py watch                                  # 模式 2：Agent 旁邊即時教練
python scripts/log_vocab.py export-obsidian --include-starter-pack # 模式 3：匯入筆記＋18 個入門食譜
```

---

## 🔒 私隱與零遙測保證（唔開咪・唔監聽・唔寫開機自啟動）

為咗令大家開源放上 GitHub 用得安心，成套架構做到完全可審計：

1. **零收音、零監聽、零按鍵／螢幕擷取**：無論係 Skill、`log_vocab.py watch` 定係 `desktop_sprite.py`，都**絕對唔會**存取麥克風、音訊串流、鍵盤鉤子或螢幕截圖。小精靈同 `watch` 模式只會本機 `stat()` 同讀取 `~/.speak-to-learn/vocab.json` 檔案時間戳；語音輸入完全交由你原本使用嘅 AI 客戶端處理。
2. **零對外網絡連線與遙測**：`ui/index.html` 係單檔離線網頁，**0 條外部 `http(s)://` 網址**（只會觸發可選嘅本機 `obsidian://new` App URI）；`scripts/serve_ui.py` 嚴格綁定 `127.0.0.1` 本機迴環，並設有 `Host`、`Origin` 同本機匯出防護。
3. **零系統開機常駐與無鉤子系統托盤（No OS Startup Persistence）**：絕對唔會修改 Windows Registry `Run`、macOS LaunchAgent 或 cron 排程——淨係喺你主動執行時先運行；Windows **收埋到隱藏圖示（`--start-hidden`）** 僅使用純 Python 標準庫 `ctypes` 系統托盤圖示（`Shell_NotifyIconW`），**零鍵盤滑鼠鉤子**、零收音，搭配一鍵 **暫停／監看（`⏸` / `▶`、`--start-paused`）**、**自動收起氣泡（`--auto-hide-sec`）** 同底部 `🔒 Local vocab.json only · No Mic / No Network / Never Auto-Starts` 狀態說明。

---

## 設計理念與願景（Why We Built This）

**好點子唔應該被專業術語卡住。** 世界各地有數以百萬計非技術背景創作者、獨立開發者、設計師同 PM，其實好清楚自己想用 AI 整乜——只不過習慣用日常口語（「人話」）表達：

- 「整張卡好似半透明磨砂玻璃咁，透到少少後面啲色。」
- 「打字唔好每粒字都搜尋，等我停手半秒先查。」
- 「俾兩三個例子 AI 跟住寫，唔好次次都寫錯格式。」

我哋打造 **邊講嘢邊睇住學（Learn-as-You-Speak + Visual Companion）**，希望全球創作者唔使停低創作去死背教科書。日常口語留有模糊空間時，AI 只能靠估，導致版面走樣、格式亂跳同浪費來回修改時間。只要**每次對話順便記低 1–2 個精準專業術語**，成件事即刻改觀：

1. **Prompt 準確度提升 10 倍**：直接講出標準術語（例如 `Glassmorphism`、`Debounce`、`Few-Shot Prompting`），AI 第一下就收到清晰無歧義嘅規格。
2. **全球跨團隊無縫溝通**：非技術創作者、獨立開發者、PM 同多語言團隊，都可以用全球工程師同設計師共通嘅專業詞彙直接溝通。
3. **零負擔視覺化記憶**：Agent 會先完成你原本嘅任務，靜靜將日常口語轉成專業 Prompt 同標準術語，再配以 **30+1 個可親自操作嘅互動 Mini Demo**，令概念一睇就明、永遠記得。

### 日常口語 vs 專業術語對照（多語言實例）

| 日常口語（多語言範例） | 標準術語 | `demo_type` | 升級版 Prompt 講法 |
| --- | --- | --- | --- |
| **廣東話：** 「半透明磨砂玻璃咁，透到少少後面啲色」 | **Glassmorphism** | `glassmorphism` | `Style the card with glassmorphism using backdrop-filter blur and a subtle border.` |
| **EN:** *"Give it 2–3 examples so it copies my exact format"* | **Few-Shot Prompting** | `few-shot-prompting` | `Use few-shot prompting with 3 examples matching this exact schema.` |
| **简体中文：** 「加载的时候先显示几条闪动的灰色占位条，别一直转圈」 | **Skeleton Screen** | `skeleton-screen` | `Replace the spinner with a shimmer skeleton screen matching the card layout.` |
| **日本語：** 「1文字ごとに検索せず、入力が止まって少し待ってから実行して」 | **Debounce** | `debounce` | `Apply a 400ms debounce to the search input handler.` |
| **한국어：** 「AI가 마음대로 지어내지 말고 내가 준 문서부터 찾아보고 답해줘」 | **RAG (Retrieval-Augmented Generation)** | `rag` | `Implement a RAG workflow that retrieves matching chunks and cites sources.` |
| **Español：** *"Al guardar, muestra un aviso pequeño que desaparezca solo sin bloquear la pantalla"* | **Toast Notification** | `toast-notification` | `Use a non-blocking auto-dismissing toast notification for save feedback.` |

---

## 核心特色

- **日常「人話」➔ 官方與社群 Prompt 實戰手冊**：將口語需求同 Vibe Coding 常見崩潰吐糟翻譯成專業指令，整合 **Google Antigravity**、**Anthropic Claude**、**OpenAI**、**Google Gemini** 官方手冊、頂級 GitHub 提示詞庫（`dair-ai/Prompt-Engineering-Guide`、`f/prompts.chat`、`danielmiessler/fabric`、`x1xhlol/system-prompts-and-models-of-ai-tools`）以及全球開發者論壇實戰解法——詳見 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) 與 [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md)。
- **V9.2 Prompt 魔法繪本與個人超能力升級**：
  - **72 幅專屬視覺預覽圖 ＋ 動態 `demo_config.visual_spec` 引擎**：內置概念即刻呈現真實互動 UI 模型草圖，而任何全新概念只要帶上宣告式 `demo_config.visual_spec`（`ui-card`、`layout-grid`、`flow-diagram`、`slider-lab`、`metric-compare`），插件同網頁工作台免改碼即可渲染專屬互動卡片。
  - **原生 `log_prompt_term` MCP 工具 ＋ 教練頻率開關**：喺 Antigravity 透過結構化 JSON 直接記錄，告別 Shell 跳脫字元錯誤同跨工作區路徑問題；並可喺插件設定揀選 `smart`（預設）／`every`／`quiet` 教練頻率，以及對未有離線翻譯嘅自訂詞條透明標示 `自訂離線（原語言）`。
  - **起手式咒語合成器與連招（`view: "composer"`）**：揀選 2–3 張已收集繪本卡，或者一鍵套用 4 組預設連招（`safe-refactor-trio`、`anti-slop-ui-pack`、`truth-seeker-review`、`cinematic-visual-kit`），加一句目標即刻合成高威力複合指令（`POST /api/compose`、`GET/POST/DELETE /api/combos`、MCP `app_compose_spell` / `app_save_combo` / `app_delete_combo`，本機儲存於 `combos.json`）。
  - **7 領域 Prompt DNA 盲點雷達 ＋ 跨會話記憶 Hook（`view: "dna"`）**：內嵌 7 軸七邊形 SVG 雷達圖（`GET /api/dna`）一眼睇清最弱領域同頭 3 個到期／未掌握盲點；`agent_hook.py` 喺 `SessionStart` 僅附加**純中繼資料**術語 ID 同標準英文名（零原始口語文字、零 PII），等 AI 跨對話自然幫你溫故知新。
  - **零依賴 SM-2/FSRS 間隔重複 ＋ 神話金箔（Gold Foil）**：喺繪本 5 秒抽考、網頁看板同 KuroCat+ WPF 氣泡統一提供 **Again `[1]`／Good `[2]`／Easy `[3]`** 三段評分（`POST /api/srs/review`、MCP `app_review_srs`），連續答啱即解鎖專屬**神話金箔**邊框同印章。
  - **離線 `speechSynthesis` 英語發音 TTS**：繪本卡、5 秒抽考答案同 12 大行業地圖條目皆設有發音按鈕，直接調用瀏覽器原生 `window.speechSynthesis`（不支援時靜默跳過；零收音、零外部網絡連線）。
- **翻開式像素繪本（Open-Book Prompt Grimoire）＋ 12 大行業／36 詞條術語地圖（Field Atlas）**：將解鎖過嘅專業 Prompt 收納落精裝雙頁對開**魔法繪本**（彩色書籤分頁、RPG 等級與像素 XP 進度條、收藏／釘選／已掌握卡片，支援 `storybook-day` 暖羊皮紙與 `storybook-night` 深夜圖書館主題）；配合 **12 大行業／36 條代表術語地圖**（`references/field-atlas-directory.json` 橫跨 `tech`、`creative`、`pro` 三大組，解答「去邊度搵專業術語」＋權威免費詞典線索、一鍵收入繪本，以及經由 `GET /api/atlas` 或 MCP `view: "atlas"` 嘅**一鍵 AI 領域繪圖師**提示詞）。
- **零第三方套件依賴 ＋ 多主題旗艦設計系統**：純 Python 3.9+ 標準庫 ＋ 單檔離線 HTML/CSS/JS（無需 `npm install`、`pip install` 或外部字型/CDN）。網頁工作台、原生 MCP App 繪本與 KuroCat+ 桌面夥伴統一支援 **Storybook Day / Night**、**Spatial Liquid Glass**（深色透亮玻璃 ＋ 極光青綠）與 **Swiss Monochrome Lab**（俐落純白 ＋ 鈷藍），原生 MCP App 繪本另提供 **Storybook Minimal** 主題。
- **任務優先，雙模態教練**：先專心完成你要求嘅程式碼、UI 設計或 Prompt，並提早靜默記錄，最後喺回覆底部附上 `🎯 Next Time Say This` 升級卡——用**你母語嘅自然口語**嵌入標準英文術語、斜線指令或 XML 標籤——或者當你講出好 Prompt 時附上 **`🌟 呢句講得好！（Good Prompt Win）`**（`--good-prompt` / `--kind good-prompt`），將你講得靚嘅寫法一併存成可複用高光範本。
- **7 大專業領域、30+1 個互動 Mini Demo ＋ 口語反查器**：用「唔知點形容？」反查器即打即搵（如「紫色漸變好膠」「改一行爆三行」「畫面跳咗」），實測 `Cmd+K` 命令面板、CLS 版面跳動、萬行虛擬列表同多風格設計對比。
- **6 語言視覺互動看板 ＋ 全球語言一致保證**：介面可即時切換 `EN`、`廣東話`、`简体中文`、`日本語`、`한국어`、`Español`——涵蓋對話教練、**30 個互動 Demo**、**18 個入門食譜**（連自訂食譜）、**口語反查器**、**41 個桌面小精靈概念**同 Obsidian 匯出／後備 URI，解釋、`Next Time Say This` 升級 Prompt 同埋筆記都會嚴格跟足你揀定嘅語言（絕唔會跨語言混入錯字），支援一鍵 **`[睇返原本廣東話／原文]`（`[Show original]`）** 對照，語音對話亦會穩定附上精簡教學重點。
- **即時 SSE 自動重連、選擇性 Obsidian 自動同步與免改碼擴充**：網頁端支援 **即時 Server-Sent Events（`GET /api/events`）** 喺 `< 200ms` 內自動刷新並附 **`1s/2s/4s` 自動重連**（`0` 對外聯網），桌面小精靈啟用中預設每 **`0.35s`** 檢查時間戳（暫停時 `0` 次磁碟讀取）；支援 **選擇性本機 Obsidian 自動同步**（`obsidian_prefs.json`，預設關閉、零聯網）；未來新模型新手法可直接透過 `~/.speak-to-learn/custom_recipes.json`（`recipe-add` 指令＋網頁「＋自訂配方」）本機擴充，另有 **僅限雲端月度官方手冊追蹤 CI 工作流**（`.github/workflows/official-handbook-radar.yml`）追蹤官方更新，用戶本機保持 100% 離線。
- **跨對話自動去重與累計**：重覆遇到同一個概念會自動累計次數、保留過往各種口語講法同時間線，並支援標記「已掌握」。
- **Obsidian 即插即用與預設私隱保護**：個人紀錄預設存於 `~/.speak-to-learn/`（專案 Git 倉庫以外），每次改動原子同步更新 `vocab.json` 同 `glossary.md`。

---

## 日常口語（「人話」）➔ 官方 Prompt 與 Antigravity 實戰手冊

平時同 AI 講嘢，大家多數直接講「人話」——例如「咪再擦我鞋講真話」、「改一行爆三行」、「只要純 JSON 唔好講廢話」。除咗提煉 UI/UX 同工程術語，`speak-to-learn-prompt-skill` 亦會依據 **119 條多語言映射**、**37 條真實論壇模糊口語救援**與 **24 個實戰食譜**（包括 18 個入門包食譜：12 個官方手冊 ＋ 6 個社群 Vibe-Coding 救援解法），詳見 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) 同 [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md)：

- **4 大官方 Prompt 手冊**：
  - **Google Antigravity**：原生斜線指令（`/plan`、`/goal`、`/grill-me`、`/compact`、`/learn`、`/schedule`）、Skills、Rules、Subagents 與 Workflows。
  - **Anthropic Claude**：XML 標籤隔離（`<instructions>`、`<document>`）、系統提示詞設定、Few-Shot 範例、Assistant Prefilling 預填引導、Scratchpad 思考與 Prompt Chaining 拆解。
  - **OpenAI**：清晰分隔符、System/Developer 指令層級、正向明確要求（Affirmative Directives）、嚴格 Structured Outputs、推理／Chain-of-Thought 與事實依據約束。
  - **Google Gemini**：PTCF 框架（*Persona 角色 – Task 任務 – Context 背景 – Format 格式*）、多模態 Grounding、Temperature/Top-P 調校與迭代修正。
- **4 大頂級 GitHub 提示工程資源庫**：
  - `dair-ai/Prompt-Engineering-Guide` — 思維鏈、Tree of Thoughts、Self-Consistency、ReAct、Reflexion、PAL、Meta-Prompting 與 Generated Knowledge。
  - `f/prompts.chat` — 經實戰驗證嘅專家角色與 Persona 範本庫。
  - `danielmiessler/fabric` — 模組化、單一職責嘅高複用 Prompt Pattern。
  - `x1xhlol/system-prompts-and-models-of-ai-tools` — 真實 AI 程式代理嘅系統提示詞架構與工具調用護欄。

| 日常語音（「人話」） | 官方手冊 / 社群技術 | 專業 Prompt / Antigravity 升級寫法 |
| --- | --- | --- |
| 「唔好即刻亂寫住，問清我需求同排好步驟先做。」 | **Google Antigravity**（`/grill-me`、`/plan`） | 先執行 `/grill-me` 釐清關鍵決策，再用 `/plan` 規劃步驟後先動手。 |
| 「分開我嘅指令同貼上去段文章，唔好撈亂佢。」 | **Anthropic Claude**（XML 標籤隔離） | 用 `<document>...</document>` 包住原文資料，同 `<instructions>` 分開。 |
| 「次次都淨係俾齊整 JSON 我，唔好加廢話開場白。」 | **OpenAI**（Structured Outputs ＋ 正向指令） | 只輸出符合指定 JSON Schema 嘅結果，省略所有額外文字。 |
| 「講清楚佢要扮咩專家、做咩任務、背景同輸出格式。」 | **Google Gemini**（PTCF 框架） | 明確拆開寫好 **Persona**、**Task**、**Context** 同 **Format**。 |
| 「要佢多角度推演再自我檢查，或者套用成熟模組範本。」 | **GitHub 提示庫**（`dair-ai/Prompt-Engineering-Guide`、`f/prompts.chat`、`danielmiessler/fabric`、`x1xhlol/system-prompts-and-models-of-ai-tools`） | 結合 Tree-of-Thoughts / ReAct 驗證、角色設定或模組化系統提示架構。 |

👉 完整 24 個口語轉換食譜與速查表請見 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md)，37 條多語言論壇實戰「唔知點形容」圖鑑請見 [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md)。

---

## 邊講嘢邊學運作架構

```text
  你用任何日常語言自然描述需求（EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español）
  「整張半透明磨砂玻璃卡，仲要停手半秒先搜尋」
                │
                ▼
  AI Agent（依循 SKILL.md + domain-jargon.md + human-to-pro-prompts.md + real-world-vague-speech.md）
  ├─ 1. 先將「人話」轉為官方與社群專業 Prompt 並完整解決你嘅主要任務
  ├─ 2. 提煉 0–2 個高回報專業術語，對應 31 個標準 demo_type ID 之一（30 + 1）
  ├─ 3. 優先透過原生 MCP 工具 `log_prompt_term`（或後備 `log_vocab.py add`）靜默記錄：
  │       ├──► ~/.speak-to-learn/vocab.json   （結構化紀錄：自動去重＋visual_spec＋FSRS 狀態）
  │       └──► ~/.speak-to-learn/glossary.md  （Obsidian 友善 Markdown 術語筆記）
  └─ 4. 按教練頻率（`smart`/`every`/`quiet`）喺回覆最尾加上 `🎯 Next Time Say This` 內嵌升級卡
                │
                ▼
  V9.2 翻開式魔法繪本（原生 MCP App ＋ 6 語言網頁工作台）· KuroCat+ 桌面夥伴（`0.35s` 本機監看）
  └─ 即時 SSE `< 200ms` 推送（4 秒後備輪詢）· 自由切換 EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español
     72 幅專屬視覺圖 ＋ 動態 visual_spec · 咒語合成器與 4 組連招 · 7 領域 DNA 雷達 · FSRS 5 秒抽考＋金箔
     12 大行業／36 詞條地圖 · 試玩 30+1 個 Mini Demo · 複製 18 個入門食譜 · 一鍵匯出 Obsidian
```

---

## 5 分鐘實戰上手教學 (5-Minute Hands-On Tutorial)

五分鐘內親身體驗一次完整嘅「**邊講嘢邊學 + 互動看板**」閉環：

1. **第 1 分鐘 — 用自然口語（「人話」）同 AI 對話**
   向你常用嘅 AI Agent（Antigravity、Claude Code、Cursor 或 Codex）直接開口講：
   > 「幫我整張半透明磨砂玻璃搜尋卡，等我停手半秒先搜尋，並用純 JSON 回覆格式。」
   Agent 會先完成你嘅程式碼，套用 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) 嘅官方 Prompt 寫法，並喺回覆最尾附上 2–4 行學習重點。
2. **第 2 分鐘 — 自動靜默寫入 JSON 與 Obsidian Markdown**
   背景會自動呼叫 `scripts/log_vocab.py`，將 `Glassmorphism`、`Debounce` 等術語去重累計並寫入 `~/.speak-to-learn/vocab.json` 同 `~/.speak-to-learn/glossary.md`，完全唔會污染專案 Git 目錄。
3. **第 3–4 分鐘 — 用「唔知點形容」口語反查器 ＋ 試玩 30+1 個即時互動 Mini Demo**
   啟動本地視覺互動看板（亦可用 Windows `pythonw scripts/desktop_sprite.py` 或 macOS / Linux `python3 scripts/desktop_sprite.py` 開啟可選 **3D 桌面小精靈**）：
   ```bash
   python scripts/serve_ui.py --open
   ```
   開啟 `http://127.0.0.1:8765/`，自由切換 `EN`、`廣東話`、`简体中文`、`日本語`、`한국어`、`Español`，喺**口語反查器**直接輸入日常吐糟（例如「紫色 AI 模板」「撳制跳位」「成萬行窒」），試玩 **30+1 個互動 Mini Demo**、複製 **18 個官方＋社群救援食譜**，學會咗就標記「已掌握」。
4. **第 5 分鐘 — 無縫同步去你嘅 Obsidian Vault**
   將 `SPEAK_TO_LEARN_DATA_DIR` 指去 Obsidian 資料夾：
   ```bash
   export SPEAK_TO_LEARN_DATA_DIR="/path/to/ObsidianVault/AI-Glossary"
   python scripts/serve_ui.py --open
   ```
   唔想設定環境變數？一條指令自動偵測本機 Vault，連同 **18 個官方＋社群 Prompt 食譜** 一齊匯入；或者喺網頁遊樂場撳「**匯入 Obsidian**」：
   ```bash
   python scripts/log_vocab.py export-obsidian --include-starter-pack
   ```
   以後每次對話都會自動幫你累積屬於自己嘅 AI 與設計知識庫。

> 👉 想先睇睇實際效果？瀏覽 [../examples/voice-sessions.md](../examples/voice-sessions.md) 入面 6 段貼地嘅多語言語音對話示範，或者用 `python scripts/log_vocab.py batch --file examples/sample-vocab.json` 匯入現成嘅 [../examples/sample-vocab.json](../examples/sample-vocab.json)。

---

## 7 大學習領域與 30+1 個互動 Mini Demo

每個記錄落嚟嘅概念都歸類喺 **7 大標準領域** 之中，並對應 **31 個標準 `demo_type` ID**（30 個專屬互動實物示範 ＋ 1 個通用對比示範）。

### 1. `Prompting`（提示工程）
*點解重要：* 幫你由撞彩式傾偈，升級做穩定、可重現嘅精準指令，控制推理深度、格式一致性、誠實度同輸出隨機度。

| `demo_type` | 術語 | 互動 Mini Demo 內容 |
| --- | --- | --- |
| `few-shot-prompting` | Few-Shot Prompting（少樣本提示） | 切換 0-Shot / 1-Shot / 3-Shot，即時睇輸出格式點樣穩陣對齊 |
| `chain-of-thought` | Chain-of-Thought（思維鏈推理） | 對比直接估答案 vs 逐步中間推導，睇準確率差距 |
| `system-prompt` | System Prompt（系統提示詞） | 同一句輸入下切換唔同角色人設同硬性格式規矩 |
| `temperature` | Temperature（溫度參數） | 拖動 `0.0–1.2` 即時滑桿，觀察選字機率柱狀圖同創意變化 |
| `structured-output` | Structured Output（結構化輸出） | 切換自由段落、嚴格 JSON Schema 同 Markdown 表格輸出 |
| `anti-sycophancy` | Anti-Sycophancy（反擦鞋／紅隊批判） | 對比無腦讚好「擦鞋」回覆 vs 尖銳資深工程師直指漏洞 |

### 2. `AI Architecture`（AI 架構與原理）
*點解重要：* 幫你睇清點解 AI 會唔記得前面講過乜、點解會一本正經老作，以及點樣靠檢索文件保持準確。

| `demo_type` | 術語 | 互動 Mini Demo 內容 |
| --- | --- | --- |
| `rag` | RAG（檢索增強生成） | 開關文件檢索 grounding ＋ 段落出處引用，對比憑空亂估 |
| `context-window` | Context Window（上下文視窗） | 模擬 Token 容量漸滿，親眼睇早期指令點樣被擠出視窗 |
| `hallucination` | Hallucination（模型幻覺） | 對比自信編造假資料 vs 有根據核實同「未知」護欄 |

### 3. `Agents & Tools`（代理與工具安全）
*點解重要：* 令你識得設計會自己呼叫 API 查真實資料、唔會亂改無關檔案，同時又防得住惡意網頁隱藏指令嘅 AI Agent 工作流。

| `demo_type` | 術語 | 互動 Mini Demo 內容 |
| --- | --- | --- |
| `tool-calling` | Tool Calling（工具呼叫） | 對比純文字估答案 vs 透過結構化 Schema 呼叫真實外部函數 |
| `prompt-injection` | Prompt Injection（提示詞注入） | 實測外部內容點樣企圖騎劫指令，對比「資料與指令隔離」防禦 |
| `scope-guard` | Scope Guard & Minimal Diff（改動範圍鎖定） | 對比亂改多檔＋省略偷懶（`// ...`）vs 鎖定單檔最小 Diff 交付 |

### 4. `UI / Visual`（視覺與元件設計）
*點解重要：* 掌握精準視覺詞彙，避開千篇一律「紫色 AI 味」，令介面由第一稿開始就有層次、易閱讀。

| `demo_type` | 術語 | 互動 Mini Demo 內容 |
| --- | --- | --- |
| `glassmorphism` | Glassmorphism（毛玻璃擬態） | 喺彩色背景上即時調校 Blur 模糊度同透明度並查看 CSS |
| `skeleton-screen` | Skeleton Screen（骨架屏） | 對比轉圈 Spinner vs 閃動骨架佔位載入，支援重播 |
| `hierarchy` | Visual Hierarchy（視覺層級） | 切換平淡無主次純文字 vs 清晰字級、粗幼同對比層次 |
| `empty-state` | Empty State（空狀態設計） | 對比令人迷惘嘅全白空畫面 vs 有說明同行動按鈕嘅引導狀態 |
| `anti-slop-style` | Anti-AI-Slop & Design Aesthetics（去 AI 味與美學風格） | 即時切換紫色 AI 模板、瑞士極簡風、新粗野主義（Neo-Brutalism）同新擬態 |

### 5. `Layout`（版面與排版）
*點解重要：* 解決畫面迫夾爆版同載入跳位問題，令手機、平板同桌面視窗都可以穩陣呼吸、自動折疊排版。

| `demo_type` | 術語 | 互動 Mini Demo 內容 |
| --- | --- | --- |
| `whitespace` | Whitespace（留白） | 拖動間距滑桿（`4–24px`），即刻感受擠迫與呼吸感分別 |
| `bento-grid` | Bento Grid（便當盒網格） | 切換普通單欄列表 vs 大小方格拼合嘅不對稱 Bento 網格 |
| `sticky-header` | Sticky Header（黏性頂欄） | 喺真實可捲動迷你視窗對比 `static` vs `sticky` 導航列 |
| `responsive-layout` | Responsive Layout（響應式佈局） | 切換手機 / 平板 / 桌面闊度，睇欄位點樣自動重新排列 |
| `masonry-vs-grid` | Masonry vs. Grid & CLS（瀑布流磚牆與版面偏移） | 對比死板等高留白 vs Pinterest 瀑布流，並實測遲載入引致嘅 CLS 跳位 |

### 6. `Motion & UX`（動效與互動體驗）
*點解重要：* 用輕盈手感、鍵盤極速指令列同非阻斷提示取代生硬點擊同煩人彈窗，大幅提升操作流暢度。

| `demo_type` | 術語 | 互動 Mini Demo 內容 |
| --- | --- | --- |
| `micro-interaction` | Micro-interaction（微互動） | 開關按鈕同點讚嘅彈跳回饋動效，親自撳落去試手感 |
| `toast-notification` | Toast Notification（輕提示浮窗） | 對比唔阻斷操作嘅自動消失 Toast vs 打斷流程嘅確認視窗 |
| `modal-vs-drawer` | Modal vs Drawer（模態彈窗 vs 側邊抽屜） | 對比置中鎖定確認彈窗 vs 側邊滑出檢視／編輯抽屜 |
| `command-palette` | Command Palette（`Cmd+K` 命令面板）& Tooltip/Popover | 即場試玩可搜尋嘅 `Cmd+K` 快捷指令面板，並對比懸停 Tooltip 與點擊 Popover |

### 7. `Engineering & Perf`（工程與效能）
*點解重要：* 用經過實戰驗證嘅工程防護，避免重複請求、萬行長列表卡頓、算力浪費同高流量打爆伺服器。

| `demo_type` | 術語 | 互動 Mini Demo 內容 |
| --- | --- | --- |
| `debounce` | Debounce（防抖） | 真實打字或一鍵模擬連打，對比請求次數暴跌效果 |
| `caching` | Caching（快取） | 對比每次重計嘅 Cache Miss 延遲 vs TTL 內秒覆嘅 Cache Hit |
| `rate-limiting` | Rate Limiting（速率限制） | 連續狂發請求，對比無限制過載 vs 配額限流保護（`429`） |
| `virtual-list` | List Virtualization（虛擬滾動／視窗化） | 對比一次過塞入 10,000 個 DOM 節點卡死 vs 僅渲染可見列數順滑 60fps |

### 通用後備示範（Universal Fallback）

| `demo_type` | 術語 | 互動 Mini Demo 內容 |
| --- | --- | --- |
| `before-after` | *(任何其他專業術語)* | 互動切換「**原本口語 / 左右對比 / 專業升級**」（支援透過 `--demo-config` 自訂） |

---

## 快速開始與全球安裝 (Quick Start)

### 1. 下載專案

```bash
git clone https://github.com/Jermen592/speak-to-learn-prompt-skill.git
cd speak-to-learn-prompt-skill
```

### 2. 安裝成原生 Antigravity 插件（推薦）或跨平台 AI Agent Skill

本專案以單一原始碼支援**雙軌安裝模式**，按你使用嘅 AI 工具自由揀選：

#### 方式 A — 原生 Antigravity 插件（V9.2 繪本 MCP App ＋ `log_prompt_term` 工具 ＋ 教練頻率 ＋ 一鍵開關）

執行零依賴安裝腳本，自動將 Skill、`plugin.json`（`9.2.0`）、**V9.2 原生 Antigravity 側邊欄及左側欄 MCP App**（`mcp_config.json` ＋ 純標準庫 `mcp_app_server.py` ＋ 單檔離線**翻開式 Prompt 繪本** `ui/mcp_app.html`，支援 `composer`、`dna`、`atlas` 與 FSRS `quiz` 分頁、72 幅視覺預覽圖、動態 `visual_spec`、教練頻率、離線 `speechSynthesis` TTS 同一鍵發送到對話）、精簡常駐規則（`rules/AGENTS.md`，自動代入安裝後嘅絕對腳本路徑）、根目錄純中繼資料握手與盲點提醒 Hook（`hooks.json`）同 SVG 圖示打包裝入 `~/.gemini/config/plugins/speak-to-learn/`：

```bash
python -B scripts/install_plugin.py --clean-standalone
```

- 裝完即可喺 Antigravity **右側邊欄 `+` 選單**或**左側工具欄**直接打開 **Speak to Learn**，亦隨時可喺 **Customizations / Plugins** 一掣開關整套插件（關閉時會連同 MCP App、Skill、規則同 Hook 徹底停用）。
- 可選參數：`--scope workspace`（裝落 `.agents/plugins/speak-to-learn/`）、`--no-mcp`（唔啟用原生側邊欄 MCP App）、`--no-hooks`（唔裝任何 Hook）、`--no-rules`、`--status`、`--uninstall`。

#### 方式 B — 跨平台獨立 Skill（Claude Code / Cursor / Codex / OpenCode / Antigravity 獨立模式）

將成個 `speak-to-learn-prompt-skill/` 資料夾複製或者建立軟連結去你所用工具嘅 Skills 目錄：

- **Antigravity（獨立 Skill）**：
  - 全局：`~/.agents/skills/speak-to-learn-prompt-skill/`
  - 專案級：`<your-project>/.agents/skills/speak-to-learn-prompt-skill/`
- **Claude Code**：
  - 全局：`~/.claude/skills/speak-to-learn-prompt-skill/`
  - 專案級：`<your-project>/.claude/skills/speak-to-learn-prompt-skill/`
- **Cursor / Codex / 通用 Agent Skills**：
  - 開放標準專案目錄：`<your-project>/.agents/skills/speak-to-learn-prompt-skill/`
  - 或對應工具嘅 Skills 目錄（例如 `~/.codex/skills/speak-to-learn-prompt-skill/`、`<your-project>/.cursor/skills/speak-to-learn-prompt-skill/`）。
  - **全局安裝路徑提示**：若你將 Skill 安裝喺全局目錄（例如 `~/.agents/skills/speak-to-learn-prompt-skill/` 或 `~/.claude/skills/speak-to-learn-prompt-skill/`）並喺其他專案工作區執行指令，請將下文嘅 `scripts/...` 換成 `<skill-dir>/scripts/...`（即係 `SKILL.md` 所在資料夾）。

### 3. 啟動 6 語言視覺互動看板（可選）

**macOS / Linux：**

```bash
python3 scripts/serve_ui.py --open
```

**Windows (PowerShell)：**

```powershell
python scripts/serve_ui.py --open
```

瀏覽器會自動開啟 `http://127.0.0.1:8765/`（若 `8765` 已被佔用會自動順延試下一個埠，或加 `--strict-port` 嚴格指定；開箱即支援 IPv6 `[::1]` 同源請求，亦可用 `--obsidian-config <path>` 指定 Obsidian 設定檔，或用 `--host 0.0.0.0` 選擇性開放區網連線）。`GET /` 會強制加上嚴格 `Content-Security-Policy` 與 `X-Frame-Options: DENY` 安全標頭。就算一條紀錄都未有，一樣可以直接切去「**互動示範圖鑑 (30+1)**」、試用**口語反查器**，或者載入「示範預覽模式」，並隨時切換 `EN`、`廣東話`、`简体中文`、`日本語`、`한국어`、`Español` 介面。

### 4. 手動試記第一條詞彙（可選）

```bash
python scripts/log_vocab.py add \
  --term "Glassmorphism" \
  --term-local "毛玻璃擬態" \
  --lang "zh-HK" \
  --category "UI / Visual" \
  --spoken "半透明磨砂玻璃咁，透到少少後面啲色" \
  --explanation "用半透明底色加 backdrop-filter: blur() 同幼邊框，營造磨砂玻璃浮起層次。" \
  --prompt-upgrade "用 glassmorphism 風格設計呢張卡，加 backdrop-filter blur 磨砂同半透明幼邊框。" \
  --demo-type "glassmorphism" \
  --tags "ui,css"
```

---

## 驗證即時語音／Agent 連線（`doctor` 與可選心跳 Hook）

Antigravity 即時語音採用**雙層語音流程**：低延遲語音對話層會將寫程式或需要 Skill 輔助的請求轉交底層 **Host Agent**（負責讀取已載入嘅 `<skills>`）。由於對話進行期間先新增嘅 Windows Junction 或符號連結唔會即時載入到舊對話，安裝完成後請**開一個新對話**（或將 Skill 路徑登記到 `~/.gemini/config/skills.json`），等 Host Agent 正式載入 `SKILL.md`。

1. **執行唯讀連線診斷 `doctor`**（亦可直接睇網頁互動看板頂部嘅 **Agent 狀態膠囊／連線診斷彈窗**，以及 **3D 桌面小精靈** 上面嘅即時 Agent 徽章）：
   ```bash
   python scripts/log_vocab.py doctor
   ```
2. **一句話測試即時語音連線** — 直接用廣東話向你嘅 Agent 講出呢句 **語音握手測試句**：
   > 「我而家同緊邊個 AI Agent 同邊個 Model 講嘢？`speak-to-learn-prompt-skill` 嘅 Voice Mode 連好未？」
   Agent 會用你嘅語言答出主控 Agent + Model 名稱同 Voice/Chat 模式，並執行 `log_vocab.py ping`，令網頁看板膠囊同 3D 小精靈即刻亮起綠燈（`🟢`）。
3. **可選自動心跳 Hook（嚴格自願啟用 / Opt-In）**：
   - 可參考 [../templates/antigravity-hooks.json](../templates/antigravity-hooks.json) 裝入 `~/.gemini/config/hooks.json`（使用零第三方依賴 Python 標準庫 [../scripts/agent_hook.py](../scripts/agent_hook.py)），喺 `SessionStart`、`PreInvocation` 同 `Stop` 時自動發送純中繼資料心跳（並在記錄詞條時附帶 `--agent` / `--model` / `--mode`）。
   - **私隱鐵律保證**：**零收音、零錄音、零鍵盤側錄、零截圖，亦絕唔儲存任何原始用戶 Prompt 文字**——`~/.speak-to-learn/session.json` 只會記錄輕量中繼資料（`agent`、`model`、`mode`、匿名雜湊 `session_id` 與時間戳），而 Antigravity `SessionStart` 亦只會附加到期／未掌握術語 ID 同標準英文名（零原始口語文字、零 PII）作自然溫習提醒。

---

## 資料儲存與 Obsidian 整合

為免個人學習紀錄意外推上開源倉庫，所有詞彙檔案預設儲存喺專案目錄以外：

- **預設目錄**：`~/.speak-to-learn/`
  - `~/.speak-to-learn/vocab.json`
  - `~/.speak-to-learn/glossary.md`
- **直接同步至 Obsidian Vault**：設定環境變數 `SPEAK_TO_LEARN_DATA_DIR`：

**macOS / Linux：**

```bash
export SPEAK_TO_LEARN_DATA_DIR="/path/to/ObsidianVault/AI-Glossary"
python3 scripts/serve_ui.py --open
```

**Windows (PowerShell)：**

```powershell
$env:SPEAK_TO_LEARN_DATA_DIR = "C:\path\to\ObsidianVault\AI-Glossary"
python scripts/serve_ui.py --open
```

你亦可以喺任何指令加上 `--data-dir`、`--json-path`、`--md-path` 或 `--template` 自訂路徑。

---

## CLI 與本地 REST API 速查

### `scripts/log_vocab.py`

```bash
python scripts/log_vocab.py add --term "..." --term-local "..." --lang "zh-HK" --spoken "..." --explanation "..." [--good-prompt]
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

> **Windows PowerShell 5.1 UTF-8 管線提示**（用 `batch --file -` 匯入中文／非 ASCII 內容時）：
> ```powershell
> $OutputEncoding = [System.Text.UTF8Encoding]::new($false)
> @'
> [{"term": "Glassmorphism", "term_local": "毛玻璃擬態", "lang": "zh-HK", "category": "UI / Visual", "demo_type": "glassmorphism", "spoken": "半透明磨砂玻璃", "explanation": "磨砂半透明浮起卡片。"}]
> '@ | python scripts/log_vocab.py batch --file -
> ```

- `watch`：Agent 旁邊即時 Prompt 教練——每當 `vocab.json` 有變動，即印出最新術語嘅「原本口語 ➔ 升級 Prompt ➔ Obsidian 提示」（`--once` 只印一次快照；等待畫面同教練卡會自動切換 6 種語言，亦可用 `--lang en|zh-HK|zh-CN|ja|ko|es` 指定）。
- `obsidian-vaults`：列出本機偵測到嘅 Obsidian Vault。
- `obsidian-prefs`：讀取或設定選擇性本機 Obsidian 自動同步（`obsidian_prefs.json`，預設關閉、零聯網），開啟後每次記錄新詞彙或高光 Prompt 會自動同步到你指定嘅 Vault。
- `export-obsidian`：零插件主動回憶匯出——將每個術語寫成一張高效復習筆記（領域標籤乾淨正規化，如 `UI / Visual` ➔ `speak-to-learn/ui-visual`，並內建 3 秒開口講速記卡連 `spoken_cue`/`next_prompt`/`tldr` 屬性、無邊框緊湊 `/embed` 試玩、折疊式完整範本、並排 Before/After 對照表、紅綠分色 `Mermaid` 路徑圖、遷移應用題＋填空自測與 Combo 聯動連結），連同 6 語言 `Speak-to-Learn MOC.md`、高可讀性 `Speak-to-Learn Board.canvas` 同記憶閃卡 `Speak-to-Learn.base` 寫入 `<vault>/<folder>`；唔加 `--vault-dir` 就用第一個偵測到嘅開啟中 Vault，`--id` 可只匯出單一術語，`--lang` 可指定筆記語言，`--include-starter-pack` 會同時寫入 18 個官方＋社群 Prompt 食譜（即使未有任何紀錄都用得）。

- `--lang` 支援 `en`、`zh-HK`、`zh-CN`、`ja`、`ko`、`es`。
- `--term-local` 用於記錄本地語言術語譯名（亦向下相容舊參數 `--term-zh`）。

### `scripts/desktop_sprite.py`（V9.2 KuroCat+ 零側錄桌面夥伴 — 零 pip 原生 WPF HUD 與 Tk 後備模式）

```bash
# Windows（無終端機視窗 — 預設啟用 desktop_companion_wpf.ps1 原生 WPF 介面）：
pythonw scripts/desktop_sprite.py [--engine auto|wpf|tk] [--theme spatial|swiss|storybook-day|storybook-night] [--lang <code>] [--start-paused] [--start-hidden] [--auto-hide-sec 25] [--sprite pixelcat|<id>] [--list-sprites]

# macOS / Linux（自動切換升級版 Tkinter 後備模式；Linux 如缺 tkinter 可安裝 sudo apt install python3-tk）：
python3 scripts/desktop_sprite.py [--theme spatial|swiss|storybook-day|storybook-night] [--lang <code>] [--start-paused] [--auto-hide-sec 25] [--sprite pixelcat|<id>] [--list-sprites]
```

- **KuroCat+ 零側錄 WPF HUD ＋ 升級版 Tk 後備**：喺 Windows（`--engine auto|wpf|tk`）透過 [`../scripts/desktop_companion_wpf.ps1`](../scripts/desktop_companion_wpf.ps1) 提供 Win32 **點擊穿透鎖定**（`WS_EX_TRANSPARENT`，可經托盤或點擊解鎖）、**3 分頁右鍵選單**（`Look` / `Learn` / `System`，含 `Review Due (N)` 快捷鍵）、三合一緊湊氣泡（**教練**、**5 秒回憶抽考**配 **Again `[1]`／Good `[2]`／Easy `[3]`** FSRS 評分與**神話金箔**邊框、**行業術語快查羅盤**一鍵複製 AI 映射提示詞）、**S/M/L** 縮放、**貼邊偷睇（Edge Peek）**、鍵盤快捷鍵、**Storybook 日／夜**、**Spatial Liquid Glass** 與 **Swiss Monochrome Lab** 主題，以及易讀模型顯示名稱；喺 macOS/Linux 自動降級至升級版 Tkinter。
- 內置 **4 態像素學者貓**（`assets/sprites/pixelcat/{idle,think,eureka,sleep}.png`，純粹按本機 `vocab.json` / 暫停 / 會話狀態切換）**加 38 隻 3D 立體雕塑感透明 `.png` 角色**（`128×128` RGBA，零 Emoji 貼圖，另支援自訂 `.png`/`.gif`），配合 **41 個 6 語言內置概念**（首次啟動自動偵測系統語言，`--lang en|zh-HK|zh-CN|ja|ko|es` 仍可覆寫）、一鍵 **暫停／監看（`⏸` / `▶`）** 與 **自動收起**（監看時預設 `0.35s` 輪詢，暫停時 `0` 次磁碟讀取）。`--start-hidden` 同托盤收起／還原僅支援 **Windows**。**0% 按鍵鉤子**、零收音、零聯網、零外部字型/URL、零開機自啟動。

### `scripts/serve_ui.py` REST API 端點

| Method | Endpoint | 用途 |
| --- | --- | --- |
| `GET` | `/` | 載入單檔離線視覺互動看板（附嚴格 `Content-Security-Policy` 與 `X-Frame-Options: DENY` 標頭） |
| `GET` | `/embed` | 提供唯讀單一 Demo 內嵌模式（`?demo=<id>&lang=<code>&theme=auto|dark|light&compact=1`）畀 Obsidian 筆記 `iframe` 嵌入（`/` 仍維持 `X-Frame-Options: DENY` 鎖定） |
| `GET` | `/api/health` | 伺服器健康檢查、Schema 版本與詞條數量 |
| `GET` | `/api/session` | 回傳即時／閒置 Agent 會話狀態與連線診斷（Connection Doctor）中繼資料 |
| `POST` | `/api/session/ping` | 記錄純中繼資料 Agent 心跳（`agent`、`model`、`mode`；檢查 `Origin`） |
| `GET` | `/api/events` | 即時 Server-Sent Events 推送串流（API 或寫檔變動 `< 200ms` 內觸發更新） |
| `GET` | `/api/vocab` | 取得完整詞彙 JSON 庫、`custom_recipes` 及儲存與示範中繼資料（`sse: true`） |
| `GET` | `/api/atlas` | 搜尋 **12 大行業術語地圖**與 `domain-jargon.md`（`?q=...&group=...&lang=...`）並回傳一鍵 AI 領域繪圖提示詞 |
| `GET` | `/api/dna` | 回傳 **7 領域 Prompt DNA** 分數、頭 3 個盲點、`due_count`、`gold_foil_count` 同掌握率 |
| `GET` / `POST` / `DELETE` | `/api/combos`（`/<id>`） | 讀取、儲存或刪除本機 **咒語合成器** 連招（`<data_dir>/combos.json`，檢查 `Origin`） |
| `POST` | `/api/compose` | 將 2–3 個術語／食譜／地圖 ID 加一句目標合成高威力複合 Prompt |
| `POST` | `/api/srs/review` | 進行 **SM-2/FSRS** 評分（`again` / `good` / `easy`），更新到期時間同 `gold_foil` 金箔印章 |
| `POST` | `/api/vocab` | 新增或累計更新詞彙（同步更新 JSON ＋ Markdown；嚴格驗證欄位，未知 key 回傳 `400`） |
| `PATCH` | `/api/vocab/<id>` | 切換或明確設定 `mastered` 狀態（`true` / `false`；嚴格驗證欄位，未知 key 回傳 `400`） |
| `DELETE` | `/api/vocab/<id>` | 刪除指定詞彙並重新渲染 `glossary.md` |
| `GET` | `/api/custom-recipes` | 列出本機 `<data_dir>/custom_recipes.json` 自訂 Prompt 食譜 |
| `POST` | `/api/custom-recipes` | 新增或更新本機自訂 Prompt 食譜（未知 key 回傳 `400`，檢查 `Origin`） |
| `DELETE` | `/api/custom-recipes/<id>` | 刪除指定本機自訂食譜（不存在回傳 `404`，檢查 `Origin`） |
| `GET` | `/api/obsidian/vaults` | 列出本機偵測到嘅 Obsidian Vault |
| `GET` / `POST` | `/api/obsidian/prefs` | 讀取或更新選擇性本機 Obsidian 自動同步設定（`auto_sync`、`vault_path`、`folder`、`include_starter_pack`、`lang`；預設關閉） |
| `POST` | `/api/obsidian/export` | 將互動筆記與 MOC/Canvas/Base（可選附帶 18 個入門食譜或單條 `note`）匯出去 Obsidian Vault 資料夾（未知 key 回傳 `400`） |
| `GET` | `/api/export/markdown` | 下載最新渲染嘅 `glossary.md` |

- 其他選用參數：`--obsidian-config <path>`、`--host 0.0.0.0`（選擇性區網開放）、`--strict-port`、`--no-open`（支援 `http://127.0.0.1` 與 IPv6 `http://[::1]` 同源請求）。

---

## 專案結構與原始碼透明性

一般用戶運行時**零 `pip` / 零 `npm` 依賴**（直接使用倉庫內預先打包嘅離線單檔 `ui/mcp_app.html` 與 `ui/index.html`）；貢獻者如想審計或修改 MCP App 前端原始碼，可直接查閱 [`../mcp-app-src/`](../mcp-app-src/) 並以 `cd mcp-app-src && npm install && npm run build` 本機重編。

```text
speak-to-learn-prompt-skill/
├── .github/
│   └── workflows/
│       └── official-handbook-radar.yml # 僅限雲端 CI 嘅每月官方手冊追蹤工作流（用戶零聯網；含 403 PR 後備）
├── SKILL.md                      # AI Agent Skill 主指令與 4 步工作流
├── assets/
│   ├── demo.gif                  # 語音記錄、visual_spec、Mini Demo 與 Obsidian 同步動態示範
│   ├── logo.svg                  # Antigravity 插件卡片專用方形透明底 SVG 圖示
│   └── sprites/                  # 38 隻預置 3D 立體雕塑感透明 .png 桌面小精靈（128x128 RGBA）
│       └── pixelcat/             # 4 態像素學者貓透明 PNG（idle, think, eureka, sleep）
├── mcp-app-src/                  # ui/mcp_app.html 透明開源前端原始碼（貢獻者可選本機重編，執行期零依賴）
│   ├── app.mjs                   # 原始 ES 模組（72 幅視覺草圖、動態 visual_spec、教練頻率、6 語言 UI）
│   ├── build.mjs                 # 可攜相對路徑單檔離線打包腳本 -> ../ui/mcp_app.html
│   └── package.json              # 僅供開發期使用嘅重編設定（node_modules 已 gitignore）
├── plugin/
│   ├── plugin.json               # 原生 Antigravity 插件清單（V9.2.0 清單、圖示、3 條快速試玩提示詞）
│   ├── mcp_config.json           # 原生 Antigravity MCP App 設定（側邊欄 + 左側欄入口）
│   ├── hooks.json                # 根目錄純中繼資料生命週期、頻率與盲點提醒 Hook（零收音／零原文）
│   └── rules/
│       └── AGENTS.md             # 插件啟用時生效嘅精簡常駐教練觸發規則（優先用 log_prompt_term）
├── docs/
│   ├── README.zh-HK.md           # 廣東話 / 繁體中文說明文件
│   ├── README.zh-CN.md           # 简体中文说明文档
│   ├── README.ja.md              # 日本語ドキュメント
│   ├── README.ko.md              # 한국어 문서
│   └── README.es.md              # Documentación en Español
├── references/
│   ├── domain-jargon.md          # 多語言口語 ➔ 標準術語與 demo_type 對照表（119 詞條）
│   ├── field-atlas-directory.json # 12 大行業／36 詞條術語地圖（「去邊度搵專業術語」，0 外部網址）
│   ├── human-to-pro-prompts.md   # 日常「人話」➔ 官方 AI 與社群救援手冊（24 個食譜）
│   ├── obsidian-playbooks.json   # 6 語言主動回憶 Obsidian 筆記介面字串、連招與概念教材
│   ├── official-radar-state.json # 雲端官方手冊追蹤 CI 基準狀態清單
│   ├── real-world-vague-speech.md # 全球論壇／YouTube「唔知點形容」口語大彙整（37 條救援）
│   ├── sprite-i18n.json          # 模組化 6 語言桌面夥伴文案、41 概念與升級提示詞（0 外部網址）
│   └── starter-recipes-i18n.json # 模組化 6 語言入門食譜資料（0 外部網址）
├── examples/
│   ├── voice-sessions.md         # 多語言語音對話全流程示範（人話 ➔ 專業 Prompt ➔ Mini Demo）
│   └── sample-vocab.json         # 涵蓋 7 大領域與 6 種語言嘅可匯入範例詞彙庫
├── scripts/
│   ├── check_official_docs.py    # 僅限雲端 CI／維護者使用嘅官方文件異動檢查腳本（嚴格白名單 HTTPS）
│   ├── agent_hook.py             # 零依賴 Python 標準庫純中繼資料心跳、頻率與 SessionStart 盲點提醒 Hook
│   ├── desktop_companion_wpf.ps1 # 純 ASCII 零 pip Windows WPF KuroCat+ HUD（穿透鎖、3 分頁選單、0 鉤子）
│   ├── desktop_sprite.py         # KuroCat+ 桌面夥伴（4 態像素貓 + 38 隻 3D PNG、純本機）
│   ├── install_plugin.py         # 零依賴 Antigravity 插件打包、路徑解析、安裝與狀態檢查工具
│   ├── log_vocab.py              # 詞彙、FSRS、咒語合成、DNA、行業地圖與自訂食譜 CLI
│   ├── mcp_app_server.py         # 零依賴 Python 標準庫 MCP App stdio Server（V9.2 繪本、log_prompt_term 與教練頻率）
│   └── serve_ui.py               # 零依賴本地 HTTP + SSE Server 與 REST API（/api/compose、/api/dna、/api/srs/review、/api/atlas）
├── templates/
│   ├── antigravity-hooks.json    # 嚴格自願啟用嘅 Antigravity 純中繼資料 Hook 範本
│   └── glossary-template.md      # Obsidian 友善 Markdown 筆記範本
├── ui/
│   ├── index.html                # 純 HTML/CSS/JS 單檔離線 6 語言工作台（V9.2 繪本、visual_spec、合成器、DNA、FSRS 與地圖）
│   └── mcp_app.html              # 預先編譯單檔離線 V9.2 翻開式 Prompt 繪本 MCP App（由 mcp-app-src/ 生成）
├── tests/
│   └── test_log_vocab.py         # 單元測試、CLI 子程序、MCP stdio 與 HTTP 整合測試
├── .gitignore
├── CONTRIBUTING.md               # 貢獻指南（食譜、詞條映射、Mini Demo、mcp-app-src 與多語言文件）
├── LICENSE                       # MIT License
└── README.md                     # 英文主說明文件
```

---

## 執行測試

```bash
python -B -m unittest discover -s tests -v
```

---

## 參與貢獻 (Contributing)

歡迎世界各地開發者與創作者一齊擴充更多語言口語對照同互動示範！完整流程與檢查清單請參閱 [../CONTRIBUTING.md](../CONTRIBUTING.md)：

1. **新增口語對應詞條與 Prompt 食譜**：編輯 [../references/domain-jargon.md](../references/domain-jargon.md) 或 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) 補充日常講法。
2. **新增專屬 Mini Demo**：喺 `scripts/log_vocab.py`（`SUPPORTED_DEMO_TYPES` / `DEMO_ALIASES`）註冊 ID，喺 `ui/index.html`（`DEMO_CATALOG` / `DEMO_REGISTRY`）實作互動渲染器，並同步更新 `SKILL.md`、`references/domain-jargon.md` 同 `tests/test_log_vocab.py`。
3. **改善多語言翻譯文件**：歡迎向 `docs/` 提交修訂或實例補充。

---

## 授權條款 (License)

本專案採用 [MIT License](../LICENSE) 開源釋出。
