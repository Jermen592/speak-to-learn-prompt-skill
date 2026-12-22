[English](../README.md) | [廣東話 (繁體中文)](./README.zh-HK.md) | [简体中文](./README.zh-CN.md) | [日本語](./README.ja.md) | [한국어](./README.ko.md) | [Español](./README.es.md)

![Zero Dependencies](https://img.shields.io/badge/Zero_Dependencies-Pure_Stdlib-10b981?style=flat-square) ![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776ab?style=flat-square&logo=python&logoColor=white) ![6 Languages](https://img.shields.io/badge/Languages-6-6366f1?style=flat-square) ![30+1 Demos](https://img.shields.io/badge/Interactive_Demos-30%2B1-f59e0b?style=flat-square) [![MIT License](https://img.shields.io/badge/License-MIT-0ea5e9?style=flat-square)](../LICENSE)

# Speak to Learn Prompt Skill (`speak-to-learn-prompt-skill`)

> **边聊边学 + V9.2 魔法绘本（Learn-as-You-Speak + Prompt Grimoire）** — 一个零第三方依赖的开源 AI Agent Skill 与原生 Antigravity MCP App，悄悄将 6 种语言的日常口语（“人话”）转化为基于 **Google Antigravity**、**Anthropic Claude**、**OpenAI**、**Google Gemini** 官方提示词手册、顶级 GitHub 提示工程库与全球社区实战救援配方的专业 Prompt 和标准 AI、UI/UX、工程术语——并配套 **30+1 个可交互 Mini Demo**、**72 幅专属视觉草图 + 动态 `demo_config.visual_spec` 新概念实时渲染引擎**、**咒语合成器与连招（Spell Composer）**、**7 领域 Prompt DNA 雷达**、**SM-2/FSRS 5 秒抽考与神话金箔（Gold Foil）**、**12 大行业 / 36 词条术语地图**、**原生 `log_prompt_term` MCP 工具 + 教练频率控制（`smart`/`every`/`quiet`）**、**离线 `speechSynthesis` 发音**与可选 **KuroCat+ 零按键记录桌面伙伴**。

![Speak to Learn Demo](../assets/demo.gif)

---

## 无需打开网页 — 每条 AI 回复下方即时出现“Prompt 教练”

打开你常用的 AI Agent（Antigravity、Claude Code、Cursor、Codex），直接聊就行。只要你的表达用到了日常比喻，回复末尾就会附上一张一眼可读的教练卡片，同时后台静默记录这个术语。无需服务器、无需浏览器标签页、无需任何配置：

```markdown
---
🎯 **下次可以这么说（Next Time Say This）**
- **你刚才说：** “等我停手半秒再去搜索”
- **专业说法：** `给搜索输入框加上 400ms debounce，等我停手不再打字再发请求。`
- **解锁术语：** **Debounce（防抖）** → 试玩 `debounce` Mini Demo
```

### 三种零阻力使用模式

| 模式 | 你会得到什么 | 设置 |
| --- | --- | --- |
| **模式 1：即时内嵌 Prompt 教练**（*默认*） | 双模态教练：直接在 Antigravity、Claude Code、Cursor、Codex 对话中，每条回复下方附上 `🎯 Next Time Say This` 升级卡片（或高质量指令 `🌟 Good Prompt Win`），优先通过原生 `log_prompt_term` MCP 工具（或 CLI 回退）提前记录，并支持 **教练频率（`smart` / `every` / `quiet`）** 避免打扰疲劳。 | 无需配置 — 安装 Skill 即聊 |
| **模式 2：Agent 旁实时陪伴**（*可选*） | 浮空 **V9.2 KuroCat+ 零按键记录桌面伙伴**（Windows 使用 `pythonw scripts/desktop_sprite.py`，macOS / Linux 使用 `python3 scripts/desktop_sprite.py`；Windows 原生零 `pip` WPF HUD `--engine auto|wpf|tk`，**点击穿透锁定**、**3 分页右键菜单**、**4 态像素学者猫** + **38 个** 3D `.png` 角色、教练 / FSRS 5 秒抽考 + **神话金箔** / 行业罗盘三合一气泡、S/M/L 尺寸、贴边隐身、`0%` 按键钩子、**Storybook 日/夜**与 **Spatial / Swiss** 主题、**41** 个内置概念、仅限 Windows 托盘收起）、分屏终端实时教练（`watch`）、Antigravity **V9.2 翻开式 Prompt 绘本**（`composer`、`dna`、`atlas` 与 FSRS `quiz` 视图 + **72 幅视觉预览图** + 动态 `visual_spec` + 透明离线自定义词条语言徽章 + 离线发音），以及 6 语言网页工作台（`serve_ui.py --open`）配 **30+1 个 Mini Demo**、**12 大行业 / 36 词条术语地图**与**口语反查器**。 | 一条命令 |
| **模式 3：一键导入 Obsidian** | 自动检测本机 Obsidian Vault（也支持按需开启 `obsidian-prefs --auto-sync` 本地自动同步，默认关闭），写入零插件主动回忆笔记（3 秒开口说速记卡含 `spoken_cue`/`next_prompt`/`tldr` 属性、无边框紧凑 `/embed` 互动试玩、折叠式完整模板、并排 Before/After 对比表、红绿双色 `Mermaid` 路径图、实战迁移情境 + 填空自测、Combo 联动链接）、6 语言 `Speak-to-Learn MOC.md`、高可读性 `Speak-to-Learn Board.canvas`、记忆闪卡 `Speak-to-Learn.base` 与 **18 个官方 + 社区救援配方**——可使用 `export-obsidian`、桌面精灵、网页“**导入 Obsidian**”弹窗，或单卡直接导出 / `obsidian://new`。 | 一条命令或一次点击 |

### 平台与 AI 客户端支持矩阵

| 功能 | Windows | macOS / Linux | Antigravity | Claude Code / Cursor / Codex |
| --- | --- | --- | --- | --- |
| **内嵌 Prompt 教练 + `SKILL.md`** | 完整支持 | 完整支持 | 完整（插件或独立 Skill） | 完整（独立 Skill） |
| **6 语言离线网页工作台（`serve_ui.py`）** | 完整支持 | 完整支持 | 完整支持 | 完整支持 |
| **一键 Obsidian 导出（`.md` / `.canvas` / `.base`）** | 完整支持 | 完整支持 | 完整支持 | 完整支持 |
| **原生侧边栏 MCP App + `log_prompt_term` 工具** | 完整支持 | 完整支持 | 完整（原生插件） | CLI 回退（`log_vocab.py`） |
| **KuroCat+ 桌面伙伴（`desktop_sprite.py`）** | 原生 WPF HUD + 点击穿透 + 托盘 | 升级版 Tkinter（*无 WPF 穿透 / Windows 托盘；Linux 可能需 `python3-tk`*） | 完整支持 | 完整支持 |

```bash
pythonw scripts/desktop_sprite.py                                  # 模式 2（Windows；macOS/Linux 用 python3）：3D 桌面精灵
python scripts/log_vocab.py watch                                  # 模式 2：Agent 旁实时教练
python scripts/log_vocab.py export-obsidian --include-starter-pack # 模式 3：导入笔记 + 18 个入门配方
```

---

## 🔒 隐私与零遥测保证（不开麦・不监听・不写开机自启动）

为了让你安心审计并放心在开源项目中使用，整套工具做到彻底可验证：

1. **零麦克风、零音频、零键盘与屏幕捕获**：无论是 Skill、`log_vocab.py watch` 还是 `desktop_sprite.py`，都**绝不**访问麦克风、音频流、键盘钩子或屏幕像素。桌面精灵与 `watch` 模式仅在本地 `stat()` 并读取 `~/.speak-to-learn/vocab.json` 的时间戳；语音识别完全由你自己的 AI 客户端负责。
2. **零出站网络请求与遥测**：`ui/index.html` 为单文件离线网页，含 **0 条外部 `http(s)://` 网址**（仅包含可选的本地 `obsidian://new` 应用协议）；`scripts/serve_ui.py` 严格绑定 `127.0.0.1` 本地回环，并强制执行 `Host`、`Origin` 与本机导出校验。
3. **零系统开机常驻与无钩子系统托盘（No OS Startup Persistence）**：绝不修改 Windows 注册表 `Run`、macOS LaunchAgent 或 cron 定时任务——仅在你显式启动时运行；Windows **最小化到系统托盘（`--start-hidden`）** 仅使用纯 Python 标准库 `ctypes` 系统通知区域图标（`Shell_NotifyIconW`），**零键盘鼠标钩子**、零麦克风，并内置一键 **暂停 / 监听（`⏸` / `▶`、`--start-paused`）**、**自动隐藏（`--auto-hide-sec`）** 与底部 `🔒 Local vocab.json only · No Mic / No Network / Never Auto-Starts` 状态标识。

---

## 设计理念与愿景（Why We Built This）

**好的创意不该被专业黑话挡在门外。** 全球有数百万非技术背景的创作者、独立开发者、设计师与产品经理，其实非常清楚自己想让 AI 做出什么效果——只是习惯用日常比喻（“人话”）来表达：

- “把卡片做成半透明磨砂玻璃那样，能隐约透出后面的颜色。”
- “别每打一个字就搜索，等我停手半秒再查。”
- “给它两三个例子照着写，别总是不按我的格式输出。”

我们打造 **边聊边学 + 交互式视觉看板（Learn-as-You-Speak + Visual Companion）**，正是为了让全球创造者无需打断手头工作去死啃教材。日常口语留有模糊空间时，AI 只能靠猜，往往导致布局跑偏、格式混乱与重复返工。只要**每次对话顺带掌握 1–2 个精确的专业术语**，一切就会改变：

1. **Prompt 准确率提升 10 倍**：直接说出标准术语（如 `Glassmorphism`、`Debounce`、`Few-Shot Prompting`），模型第一轮就能获得毫无歧义的明确指令。
2. **全球跨团队无障碍协作**：非技术创作者与多语言团队都能拥有与世界各地工程师和设计师共通的专业词汇。
3. **无打断的视觉化记忆**：Agent 会先完成你的实际任务，静默将日常语音转化为专业 Prompt 与标准术语，并通过 **30+1 个可直接操作的实时 Mini Demo** 帮你看一眼就牢牢记住。

### 日常口语 vs 专业术语对照（多语言示例）

| 日常口语（多语言示例） | 标准术语 | `demo_type` | 升级版 Prompt 写法 |
| --- | --- | --- | --- |
| **简体中文：** “加载的时候先显示几条闪动的灰色占位条，别一直转圈” | **Skeleton Screen** | `skeleton-screen` | `Replace the spinner with a shimmer skeleton screen matching the card layout.` |
| **EN:** *"Give it 2–3 examples so it copies my exact format"* | **Few-Shot Prompting** | `few-shot-prompting` | `Use few-shot prompting with 3 examples matching this exact schema.` |
| **廣東話：** “半透明磨砂玻璃咁，透到少少後面啲色” | **Glassmorphism** | `glassmorphism` | `Style the card with glassmorphism using backdrop-filter blur and a subtle border.` |
| **日本語：** 「1文字ごとに検索せず、入力が止まって少し待ってから実行して」 | **Debounce** | `debounce` | `Apply a 400ms debounce to the search input handler.` |
| **한국어：** “AI가 마음대로 지어내지 말고 내가 준 문서부터 찾아보고 답해줘” | **RAG (Retrieval-Augmented Generation)** | `rag` | `Implement a RAG workflow that retrieves matching chunks and cites sources.` |
| **Español:** *"Al guardar, muestra un aviso pequeño que desaparezca solo sin bloquear la pantalla"* | **Toast Notification** | `toast-notification` | `Use a non-blocking auto-dismissing toast notification for save feedback.` |

---

## 核心特性

- **日常“人话” ➔ 官方与社区 Prompt 实战手册**：将日常口语需求与 Vibe Coding 常见痛点吐槽翻译为符合 **Google Antigravity**、**Anthropic Claude**、**OpenAI**、**Google Gemini** 官方手册、顶级 GitHub 提示工程库（`dair-ai/Prompt-Engineering-Guide`、`f/prompts.chat`、`danielmiessler/fabric`、`x1xhlol/system-prompts-and-models-of-ai-tools`）以及全球开发者社区实战方案的专业指令 —— 详见 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) 与 [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md)。
- **V9.2 Prompt 魔法绘本与个人超能力升级**：
  - **72 幅专属视觉草图 + 动态 `demo_config.visual_spec` 引擎**：内置概念直接渲染真实 UI 预览图，任何全新概念只要携带声明式 `demo_config.visual_spec`（`ui-card`、`layout-grid`、`flow-diagram`、`slider-lab`、`metric-compare`），无需改代码即可在原生插件和网页端实时生成交互卡片。
  - **原生 `log_prompt_term` MCP 工具 + 教练频率控制**：Antigravity 中通过结构化 JSON 直接记录，杜绝 Shell 转义报错与跨工作区路径问题；支持在插件设置切换 `smart`（默认）/ `every` / `quiet` 教练频率，并为无离线译文的自定义词条透明显示 `自定义离线（原语言）` 徽章。
  - **起手式咒语合成器与连招（`view: "composer"`）**：挑选 2–3 张已收集绘本卡片或一键套用 4 组默认连招（`safe-refactor-trio`、`anti-slop-ui-pack`、`truth-seeker-review`、`cinematic-visual-kit`），输入一句目标即可合成高威力复合指令（`POST /api/compose`、`GET/POST/DELETE /api/combos`、MCP `app_compose_spell` / `app_save_combo` / `app_delete_combo`，本地保存于 `combos.json`）。
  - **7 领域 Prompt DNA 盲点雷达 + 跨会话记忆 Hook（`view: "dna"`）**：内嵌 7 轴七边形 SVG 雷达图（`GET /api/dna`），直观呈现薄弱领域与 Top 3 到期/未掌握盲点；`agent_hook.py` 在 `SessionStart` 仅注入**纯元数据**术语 ID 与标准英文名（零原始口语文本、零 PII），帮助 AI 跨会话自然巩固薄弱点。
  - **零依赖 SM-2/FSRS 间隔重复 + 神话金箔（Gold Foil）**：在绘本 5 秒抽考、网页看板与 KuroCat+ WPF 气泡中统一提供 **Again `[1]` / Good `[2]` / Easy `[3]`** 三档评分（`POST /api/srs/review`、MCP `app_review_srs`），连续巩固即可解锁**神话金箔**金属边框与印章。
  - **离线 `speechSynthesis` 英语发音 TTS**：绘本卡片、5 秒抽考答案与 12 大行业地图条目均配备发音按钮，调用浏览器原生 `window.speechSynthesis`（不可用时静默降级；零麦克风、零外部联网）。
- **翻开式像素绘本（Open-Book Prompt Grimoire）+ 12 大行业 / 36 词条术语地图（Field Atlas）**：在精装双页对开的**Prompt 魔法绘本**中收集专业指令（彩色书签页签、RPG 等级与像素 XP 进度条、收藏/置顶/已掌握卡片，提供 `storybook-day` 暖羊皮纸与 `storybook-night` 深夜图书馆主题）；结合 **12 大行业 / 36 条代表术语地图**（`references/field-atlas-directory.json` 覆盖 `tech`、`creative`、`pro` 三大组——解答“去哪找专业术语”+ 权威免费词典指引、一键收入绘本，以及通过 `GET /api/atlas` 或 MCP `view: "atlas"` 触发的**一键 AI 领域映射提示词**）。
- **零第三方依赖 + 多主题旗舰设计系统**：纯 Python 3.9+ 标准库 + 单文件离线 HTML/CSS/JS（无需 `npm install`、`pip install` 或外部字体/CDN）。网页工作台、原生 MCP App 绘本与 KuroCat+ 桌面伙伴统一支持 **Storybook Day / Night**、**Spatial Liquid Glass**（深色透亮玻璃 + 极光青绿）与 **Swiss Monochrome Lab**（利落纯白 + 钴蓝），原生 MCP App 绘本另提供 **Storybook Minimal** 主题。
- **任务优先，双模态教练**：先完整交付你的代码、设计或回答并提前静默记录，随后在回复末尾附上 `🎯 Next Time Say This` 升级卡片——用**你的母语口语**自然嵌入标准英文术语、斜杠命令或 XML 标签——或者当你本身用出好 Prompt 时送上 **`🌟 Good Prompt Win`**（`--good-prompt` / `--kind good-prompt`），把你的高光表达沉淀成可复用模板。
- **7 大专业领域、30+1 个交互式 Mini Demo + 口语反查器**：在“不知道怎么形容？”反查器中输入大白话（如“紫色 AI 模板”“页面突然一跳”“一万行卡死”），体验 `Cmd+K` 命令面板、CLS 版面跳动模拟、万行虚拟滚动与多种设计风格切换。
- **6 语言视觉交互看板 + 全球语言一致保障**：一键切换 `EN`、`廣東話`、`简体中文`、`日本語`、`한국어`、`Español`——覆盖对话教练、**30 个交互式 Demo**、**18 个入门配方**（含自定义配方）、**口语反查器**、**41 个桌面精灵内置概念**与 Obsidian 导出／回退 URI，解释、`Next Time Say This` 升级 Prompt 与笔记导出均严格遵循你选择的语言（绝不混入粤语或跨语种错漏），支持一键 **`[查看原记录]`（`[Show original]`）** 对照，语音对话也会稳定呈现精简学习收获。
- **实时 SSE 自动重连、按需 Obsidian 自动同步与免改代码扩展**：网页端通过 **实时 Server-Sent Events（`GET /api/events`）** 在 `< 200ms` 内实时刷新并支持 **`1s/2s/4s` 退避自动重连**（`0` 外部联网），桌面精灵启用监听时默认每 **`0.35s`** 检查一次（暂停时 `0` 次磁盘读取）；支持**按需开启本地 Obsidian 自动同步**（`obsidian_prefs.json`，默认关闭、零联网）；未来新模型的新 Prompt 技法可直接写入本地 `~/.speak-to-learn/custom_recipes.json`（`recipe-add` CLI + 网页 `+ 自定义配方` 表单），并配备 **仅限云端 CI 的月度官方手册雷达工作流**（`.github/workflows/official-handbook-radar.yml`）跟踪上游文档变更，终端用户设备保持 100% 离线。
- **跨对话自动去重与累计**：重复遇到同一概念会自动累加次数、保留历次口语表达与时间线，并支持标记“已掌握”。
- **Obsidian 即插即用与默认隐私保护**：默认将个人记录保存在项目仓库外的 `~/.speak-to-learn/`，原子同步写入 `vocab.json` 与 `glossary.md`。

---

## 日常口语（“人话”）➔ 官方 Prompt 与 Antigravity 实战手册

大多数人与 AI 对话时习惯直接说“人话”——例如“别光顺着我夸，给我挑挑毛病”、“改一行别给我顺手改坏三个文件”、“只要纯 JSON 不要废话”。除了提炼 UI/UX 与工程术语，`speak-to-learn-prompt-skill` 还会结合 **119 条多语言口语映射**、**37 条真实社区模糊口语救援**与 **24 个实战配方**（包含 18 个入门包配方：12 个官方手册 + 6 个社区 Vibe-Coding 救援配方），详见 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) 与 [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md)：

- **4 大官方 Prompt 手册**：
  - **Google Antigravity**：原生斜杠命令（`/plan`、`/goal`、`/grill-me`、`/compact`、`/learn`、`/schedule`）、Skills、Rules、Subagents 与 Workflows。
  - **Anthropic Claude**：XML 标签隔离（`<instructions>`、`<document>`）、系统提示词定调、Few-Shot 示例、Assistant Prefilling 预填充、Scratchpad 思考与 Prompt Chaining 链式拆解。
  - **OpenAI**：清晰分隔符、System/Developer 指令层级、正向明确指令（Affirmative Directives）、严格 Structured Outputs、推理 / Chain-of-Thought 与依据约束。
  - **Google Gemini**：PTCF 框架（*Persona 角色 – Task 任务 – Context 背景 – Format 格式*）、多模态 Grounding、Temperature/Top-P 调优与迭代纠偏。
- **4 大顶级 GitHub 提示工程库**：
  - `dair-ai/Prompt-Engineering-Guide` — 思维链、Tree of Thoughts、Self-Consistency、ReAct、Reflexion、PAL、Meta-Prompting 与 Generated Knowledge。
  - `f/prompts.chat` — 经过实战打磨的专家角色与 Persona 提示词模板。
  - `danielmiessler/fabric` — 模块化、单一职责的可复用 Prompt Pattern。
  - `x1xhlol/system-prompts-and-models-of-ai-tools` — 真实 AI 编程代理的系统提示词脚手架与工具调用边界设计。

| 日常语音（“人话”） | 官方手册 / 开源库技术 | 专业 Prompt / Antigravity 升级写法 |
| --- | --- | --- |
| “先别急着写代码，先反问我理清方案并列出步骤。” | **Google Antigravity**（`/grill-me`、`/plan`） | 先运行 `/grill-me` 对齐关键决策，再用 `/plan` 拆解步骤后再实施。 |
| “把我的指令和贴进来的长文章隔开，别混在一起。” | **Anthropic Claude**（XML 标签隔离） | 使用 `<document>...</document>` 包裹原文内容，与 `<instructions>` 明确分离。 |
| “每次都只给我规范的 JSON，别加客套开场白。” | **OpenAI**（Structured Outputs + 正向指令） | 仅输出严格匹配 JSON Schema 的有效 JSON，不附带额外解释文本。 |
| “交代清楚让它扮演谁、做什么、背景和输出格式。” | **Google Gemini**（PTCF 框架） | 显式定义 **Persona**、**Task**、**Context** 与 **Format** 四要素。 |
| “让它多路径推理并自检，或直接套用成熟模块模板。” | **GitHub 提示库**（`dair-ai/Prompt-Engineering-Guide`、`f/prompts.chat`、`danielmiessler/fabric`、`x1xhlol/system-prompts-and-models-of-ai-tools`） | 组合 Tree-of-Thoughts / ReAct 自检、角色模板与模块化系统提示框架。 |

👉 查看完整 24 个口语转化配方与跨平台速查表：[../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md)，37 条多语言论坛“不知道怎么形容”口语汇编：[../references/real-world-vague-speech.md](../references/real-world-vague-speech.md)。

---

## 边聊边学工作架构

```text
  你用任意自然语言描述需求（EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español）
  “做成半透明磨砂玻璃卡片，并且输入停手半秒后再搜索”
                │
                ▼
  AI Agent（遵循 SKILL.md + domain-jargon.md + human-to-pro-prompts.md + real-world-vague-speech.md）
  ├─ 1. 将“人话”转化为官方与社区专业 Prompt 范式并优先完成你的核心任务
  ├─ 2. 提炼 0–2 个高杠杆专业术语，并映射到 31 个标准 demo_type ID 之一（30 + 1）
  ├─ 3. 优先通过原生 MCP 工具 `log_prompt_term`（或回退 `log_vocab.py add`）静默记录：
  │       ├──► ~/.speak-to-learn/vocab.json   （结构化存储，自动去重 + visual_spec + FSRS 状态）
  │       └──► ~/.speak-to-learn/glossary.md  （Obsidian 友好的 Markdown 术语笔记）
  └─ 4. 按教练频率（`smart`/`every`/`quiet`）在回复末尾附上 `🎯 Next Time Say This` 内嵌升级卡片
                │
                ▼
  V9.2 翻开式魔法绘本（原生 MCP App + 6 语言网页工作台）· KuroCat+ 桌面伙伴（`0.35s` 本地监听）
  └─ 实时 SSE `< 200ms` 推送（4 秒回退轮询）· 自由切换 EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español
     72 幅视觉草图 + 动态 visual_spec · 咒语合成器与 4 组连招 · 7 领域 DNA 雷达 · FSRS 5 秒抽考 + 金箔
     12 大行业 / 36 词条地图 · 试玩 30+1 个实时 Mini Demo · 一键复制 18 个入门配方 · 导出 Obsidian
```

---

## 5 分钟上手实战教程 (5-Minute Hands-On Tutorial)

五分钟内完整走通一次“**边聊边学 + 视觉交互看板**”闭环：

1. **第 1 分钟 — 用自然口语发起对话**
   用日常口语向你的 AI Agent（Antigravity、Claude Code、Cursor 或 Codex）提需求：
   > “帮我做一个半透明磨砂玻璃搜索框，等我停手半秒后再发请求，并且严格返回 JSON。”
   Agent 会优先完成代码交付，依据 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) 应用官方 Prompt 技巧，并在回复末尾附上 2–4 行学习总结。
2. **第 2 分钟 — 自动静默写入 JSON 与 Obsidian Markdown**
   后台自动调用 `scripts/log_vocab.py`，将 `Glassmorphism`、`Debounce` 等术语去重累加保存到 `~/.speak-to-learn/vocab.json` 与 `~/.speak-to-learn/glossary.md`，完全不污染项目 Git 仓库。
3. **第 3–4 分钟 — 使用口语反查器并体验 30+1 个实时交互 Mini Demo**
   启动本地视觉交互看板（也可运行 Windows `pythonw scripts/desktop_sprite.py` 或 macOS / Linux `python3 scripts/desktop_sprite.py` 开启可选 **3D 桌面精灵**）：
   ```bash
   python scripts/serve_ui.py --open
   ```
   打开 `http://127.0.0.1:8765/`，在 `EN`、`廣東話`、`简体中文`、`日本語`、`한국어`、`Español` 间随时切换，在**口语反查器**输入大白话（如“紫色 AI 模板”“页面突然跳了”“一万行卡顿”），试玩 **30+1 个实时 Mini Demo**、一键复制 **18 个官方 + 社区救援配方**，并标记“已掌握”。
4. **第 5 分钟 — 直接同步至 Obsidian Vault**
   将 `SPEAK_TO_LEARN_DATA_DIR` 指向你的 Obsidian 笔记库目录：
   ```bash
   export SPEAK_TO_LEARN_DATA_DIR="/path/to/ObsidianVault/AI-Glossary"
   python scripts/serve_ui.py --open
   ```
   不想设置环境变量？一条命令即可自动检测本机 Vault，并连同 **18 个官方 + 社区 Prompt 配方**一起导入；也可以在网页游乐场点击“**导入 Obsidian**”：
   ```bash
   python scripts/log_vocab.py export-obsidian --include-starter-pack
   ```
   从此每次 AI 对话都会持续沉淀为你的个人知识图谱。

> 👉 想先看看实际效果？浏览 [../examples/voice-sessions.md](../examples/voice-sessions.md) 中 6 段真实的多语言语音对话全流程示范，或使用 `python scripts/log_vocab.py batch --file examples/sample-vocab.json` 导入现成的 [../examples/sample-vocab.json](../examples/sample-vocab.json)。

---

## 7 大领域学习目录与 30+1 个交互式 Mini Demo

每个记录的概念都归属于 **7 大标准领域** 之一，并对应 **31 个标准 `demo_type` ID**（30 个定制交互演示 + 1 个通用对比兜底演示）。

### 1. `Prompting`（提示工程）
*为什么重要：* 让你告别“碰运气式对话”，用可复现的确定性指令精准控制推理深度、输出格式、客观诚实度与随机性。

| `demo_type` | 术语 | 交互 Mini Demo 内容 |
| --- | --- | --- |
| `few-shot-prompting` | Few-Shot Prompting（少样本提示） | 切换 0-Shot / 1-Shot / 3-Shot，直观对比输出格式稳定性 |
| `chain-of-thought` | Chain-of-Thought（思维链推理） | 对比直接拍脑袋猜答案与分步推导计算的准确率差异 |
| `system-prompt` | System Prompt（系统提示词） | 在同一句用户输入下切换不同人设与硬性输出约束 |
| `temperature` | Temperature（温度参数） | 拖动 `0.0–1.2` 实时滑块，观察词元概率分布柱状图变化 |
| `structured-output` | Structured Output（结构化输出） | 切换自由段落、严格 JSON Schema 与 Markdown 表格输出 |
| `anti-sycophancy` | Anti-Sycophancy（反奉承 / 红队批判） | 对比一味“彩虹屁”迎合与资深工程师犀利挑刺的回复差异 |

### 2. `AI Architecture`（AI 架构与原理）
*为什么重要：* 帮你理解模型为什么会遗忘早期指令、为什么会一本正经地编造事实，以及如何通过检索增强保证可信度。

| `demo_type` | 术语 | 交互 Mini Demo 内容 |
| --- | --- | --- |
| `rag` | RAG（检索增强生成） | 开关文档检索锚定 + 来源片段高亮引用，对比无依据猜测 |
| `context-window` | Context Window（上下文窗口） | 模拟 Token 预算占满的过程，观察早期指令如何被挤出窗口 |
| `hallucination` | Hallucination（模型幻觉） | 对比自信编造事实与基于上下文核验及“未知”护栏 |

### 3. `Agents & Tools`（智能体与工具安全）
*为什么重要：* 帮助你设计能够可靠调用外部工具、锁定改动范围不误伤其他文件、并抵御恶意隐藏指令的 Agent 工作流。

| `demo_type` | 术语 | 交互 Mini Demo 内容 |
| --- | --- | --- |
| `tool-calling` | Tool Calling（工具调用） | 对比纯文本臆测与基于结构化 Schema 的函数调用过程 |
| `prompt-injection` | Prompt Injection（提示词注入） | 测试不可信外部文本如何企图劫持指令，对比数据与指令隔离 |
| `scope-guard` | Scope Guard & Minimal Diff（改动范围锁定） | 对比跨文件乱改 + `// ...` 偷懒省略与锁定单文件最小 Diff |

### 4. `UI / Visual`（视觉与组件设计）
*为什么重要：* 为你提供精确的视觉设计语言，摆脱千篇一律的紫色“AI 模板味”，让界面从初稿起就层次分明、耐看高级。

| `demo_type` | 术语 | 交互 Mini Demo 内容 |
| --- | --- | --- |
| `glassmorphism` | Glassmorphism（毛玻璃拟态） | 在多彩背景上实时调节模糊度与透明度滑块并查看生成的 CSS |
| `skeleton-screen` | Skeleton Screen（骨架屏） | 对比传统转圈 Spinner 与微光骨架占位加载（支持重放） |
| `hierarchy` | Visual Hierarchy（视觉层级） | 切换平铺无主次的纯文本与清晰的字号、字重及对比度层级 |
| `empty-state` | Empty State（空状态设计） | 对比令人困惑的空白页面与带指引文案及主操作按钮的空状态 |
| `anti-slop-style` | Anti-AI-Slop & Design Aesthetics（去 AI 味与设计美学） | 一键对比紫色 AI 模板、瑞士极简主义、新粗野主义（Neo-Brutalism）与新拟态 |

### 5. `Layout`（布局与排版）
*为什么重要：* 告别拥挤爆版与页面跳动，构建在手机、平板与桌面端都能稳定舒展的响应式空间结构。

| `demo_type` | 术语 | 交互 Mini Demo 内容 |
| --- | --- | --- |
| `whitespace` | Whitespace（留白） | 拖动间距滑块（`4–24px`），直观感受拥挤杂乱与呼吸感的差距 |
| `bento-grid` | Bento Grid（便当盒网格） | 切换单列平铺列表与大小错落拼合的便当盒网格布局 |
| `sticky-header` | Sticky Header（粘性顶栏） | 在真实可滚动迷你视口中对比 `static` 与 `sticky` 导航栏 |
| `responsive-layout` | Responsive Layout（响应式布局） | 切换手机 / 平板 / 桌面宽度，观察栏位自动折行重组 |
| `masonry-vs-grid` | Masonry vs. Grid & CLS（瀑布流与累计布局偏移） | 对比呆板等高网格与小红书/Pinterest 式瀑布流，并模拟广告晚加载导致的 CLS 跳动 |

### 6. `Motion & UX`（动效与交互体验）
*为什么重要：* 用自然的微反馈、键盘快捷命令面板与非打断式提示替代生硬交互和烦人弹窗，显著提升用户操作流畅度。

| `demo_type` | 术语 | 交互 Mini Demo 内容 |
| --- | --- | --- |
| `micro-interaction` | Micro-interaction（微交互） | 开关按钮与点赞的弹性反馈动效，亲手点击体验手感差异 |
| `toast-notification` | Toast Notification（轻提示浮窗） | 对比不打断操作的自动消失 Toast 与阻断式确认弹窗 |
| `modal-vs-drawer` | Modal vs Drawer（模态弹窗 vs 侧边抽屉） | 对比居中强阻断确认对话框与侧滑辅助编辑抽屉 |
| `command-palette` | Command Palette（`Cmd+K` 命令面板）& Tooltip/Popover | 亲自操作实时可搜索的 `Cmd+K` 面板，并对比悬停 Tooltip 与点击 Popover |

### 7. `Engineering & Perf`（工程与性能）
*为什么重要：* 用成熟的工程实践保护应用与接口，避免重复请求、万行长列表卡顿、冗余计算和突发流量冲击。

| `demo_type` | 术语 | 交互 Mini Demo 内容 |
| --- | --- | --- |
| `debounce` | Debounce（防抖） | 实时打字或模拟连续输入，直观对比原始请求次数与防抖后次数 |
| `caching` | Caching（缓存） | 对比每次重新计算的 Cache Miss 延迟与 TTL 有效期内秒回的 Cache Hit |
| `rate-limiting` | Rate Limiting（速率限制） | 触发高频请求突发，对比无保护过载与配额限流保护（`429`） |
| `virtual-list` | List Virtualization（虚拟列表 / 窗口化渲染） | 对比直接挂载 10,000 个 DOM 节点卡顿与仅渲染可见区域 60fps 流畅滚动 |

### 通用兜底演示（Universal Fallback）

| `demo_type` | 术语 | 交互 Mini Demo 内容 |
| --- | --- | --- |
| `before-after` | *(其他任意专业术语)* | 交互式切换“**原始口语 / 左右对比 / 专业升级**”（支持通过 `--demo-config` 定制） |

---

## 快速开始与全局安装

### 1. 克隆仓库

```bash
git clone https://github.com/Jermen592/speak-to-learn-prompt-skill.git
cd speak-to-learn-prompt-skill
```

### 2. 安装为原生 Antigravity 插件（推荐）或跨平台 AI Agent Skill

本项目以单一源码支持**双轨安装模式**，按你的 AI 工具按需选择：

#### 方式 A — 原生 Antigravity 插件（V9.2 绘本 MCP App + `log_prompt_term` 工具 + 教练频率 + 一键开关）

运行零依赖安装脚本，自动将 Skill、`plugin.json`（`9.2.0`）、**V9.2 原生 Antigravity 侧边栏及左侧栏 MCP App**（`mcp_config.json` + 纯标准库 `mcp_app_server.py` + 单文件离线**翻开式 Prompt 绘本** `ui/mcp_app.html`，支持 `composer`、`dna`、`atlas` 与 FSRS `quiz` 视图、72 幅视觉草图、动态 `visual_spec`、教练频率、离线 `speechSynthesis` TTS 与一键发送至对话）、精简常驻规则（`rules/AGENTS.md`，自动解析安装后的绝对脚本路径）、根目录纯元数据握手与盲点提醒 Hook（`hooks.json`）与 SVG 图标打包安装至 `~/.gemini/config/plugins/speak-to-learn/`：

```bash
python -B scripts/install_plugin.py --clean-standalone
```

- 随时在 Antigravity **右侧边栏 `+` 菜单**或**左侧工具栏**打开 **Speak to Learn**，也可在 **Customizations / Plugins** 页面一键开关整套插件（关闭时连同 MCP App、Skill、规则与 Hook 同步停用）。
- 可选参数：`--scope workspace`（安装至 `.agents/plugins/speak-to-learn/`）、`--no-mcp`（跳过原生侧边栏 MCP App）、`--no-hooks`（不装任何 Hook）、`--no-rules`、`--status`、`--uninstall`。

#### 方式 B — 跨平台独立 Skill（Claude Code / Cursor / Codex / OpenCode / Antigravity 独立模式）

将整个 `speak-to-learn-prompt-skill/` 目录复制或软链接到你所使用的 AI 工具 Skills 目录：

- **Antigravity（独立 Skill）**：
  - 全局：`~/.agents/skills/speak-to-learn-prompt-skill/`
  - 项目级：`<your-project>/.agents/skills/speak-to-learn-prompt-skill/`
- **Claude Code**：
  - 全局：`~/.claude/skills/speak-to-learn-prompt-skill/`
  - 项目级：`<your-project>/.claude/skills/speak-to-learn-prompt-skill/`
- **Cursor / Codex / 通用 Agent Skills**：
  - 开放标准项目目录：`<your-project>/.agents/skills/speak-to-learn-prompt-skill/`
  - 或对应工具的全局/项目 Skills 目录（如 `~/.codex/skills/speak-to-learn-prompt-skill/`、`<your-project>/.cursor/skills/speak-to-learn-prompt-skill/`）。
  - **全局安装路径说明**：如果安装在全局目录（例如 `~/.agents/skills/speak-to-learn-prompt-skill/` 或 `~/.claude/skills/speak-to-learn-prompt-skill/`）并在其他项目工作区运行脚本，请将命令中的 `scripts/...` 替换为 `<skill-dir>/scripts/...`（即 `SKILL.md` 所在目录）。

### 3. 启动 6 语言视觉交互看板（可选）

**macOS / Linux：**

```bash
python3 scripts/serve_ui.py --open
```

**Windows (PowerShell)：**

```powershell
python scripts/serve_ui.py --open
```

浏览器会自动打开 `http://127.0.0.1:8765/`（若 `8765` 端口被占用会自动顺延探测后续端口，如需严格指定请加 `--strict-port`；默认支持 IPv6 `[::1]` 同源请求，可通过 `--obsidian-config <path>` 指定 Obsidian 配置文件，或通过 `--host 0.0.0.0` 按需开启局域网访问）。`GET /` 会返回严格的 `Content-Security-Policy` 与 `X-Frame-Options: DENY` 安全响应头。即使还没有任何记录，也可以直接切换到“**交互演示图鉴 (30+1)**”、使用**口语反查器**，或加载“演示预览模式”，并在 `EN`、`廣東話`、`简体中文`、`日本語`、`한국어`、`Español` 之间切换界面语言。

### 4. 手动记录第一条术语（可选）

```bash
python scripts/log_vocab.py add \
  --term "Glassmorphism" \
  --term-local "毛玻璃拟态" \
  --lang "zh-CN" \
  --category "UI / Visual" \
  --spoken "半透明磨砂玻璃那样，隐约透出后面的颜色" \
  --explanation "使用半透明背景叠加 backdrop-filter: blur() 与细微边框，营造磨砂玻璃浮起层次。" \
  --prompt-upgrade "用 glassmorphism 风格设计这张卡片，加上 backdrop-filter blur 磨砂和微透明边框。" \
  --demo-type "glassmorphism" \
  --tags "ui,css"
```

---

## 验证实时语音 / Agent 连接（`doctor` 与可选心跳 Hook）

Antigravity 实时语音采用**双层语音架构**：低延迟语音对话层会将编程或需要 Skill 协作的任务交给底层 **Host Agent**（由它加载 `<skills>`）。由于对话中途新建的 Windows 联接点（Junction）或符号链接不会自动注入已打开的旧会话，安装好 Skill 后请**新建一个对话**（或将路径登记进 `~/.gemini/config/skills.json`），让 Host Agent 正确识别 `SKILL.md`。

1. **运行只读连接诊断 `doctor`**（也可以查看网页看板顶部的 **Agent 状态胶囊 / 连接诊断弹窗**，以及 **3D 桌面精灵** 上的实时 Agent 徽章）：
   ```bash
   python scripts/log_vocab.py doctor
   ```
2. **一句话实测实时语音连接** — 直接对你的 Agent 说出下面这句**语音握手测试语**：
   > “我现在正在和哪个 AI Agent、哪个 Model 对话？`speak-to-learn-prompt-skill` 的 Voice Mode 已经连好了吗？”
   Agent 会用你的语言告知 Host Agent + Model 名称及 Voice/Chat 模式，并执行 `log_vocab.py ping`，让网页看板胶囊与 3D 精灵立刻亮起绿灯（`🟢`）。
3. **可选自动心跳 Hook（严格自愿开启 / Opt-In）**：
   - 可参考 [../templates/antigravity-hooks.json](../templates/antigravity-hooks.json) 配置到 `~/.gemini/config/hooks.json`（调用零依赖 Python 标准库脚本 [../scripts/agent_hook.py](../scripts/agent_hook.py)），在 `SessionStart`、`PreInvocation` 和 `Stop` 时自动发送纯元数据心跳（并在记录术语时带上 `--agent` / `--model` / `--mode`）。
   - **隐私铁律承诺**：**零麦克风访问、零录音、零按键记录、零截屏，且绝不保存任何原始用户 Prompt 文本**——`~/.speak-to-learn/session.json` 仅记录轻量元数据（`agent`、`model`、`mode`、匿名哈希 `session_id` 与时间戳），且在 Antigravity `SessionStart` 时仅注入到期/未掌握术语 ID 与标准英文名（零原始口语文本、零 PII）用于自然巩固薄弱点。

---

## 数据存储与 Obsidian 集成

为防止个人学习记录被误提交到开源仓库，所有词汇文件默认保存在项目目录之外：

- **默认目录**：`~/.speak-to-learn/`
  - `~/.speak-to-learn/vocab.json`
  - `~/.speak-to-learn/glossary.md`
- **直接同步到 Obsidian Vault**：通过环境变量 `SPEAK_TO_LEARN_DATA_DIR` 指定目录：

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

也可以在每次命令中通过 `--data-dir`、`--json-path`、`--md-path` 或 `--template` 显式覆盖路径。

---

## CLI 与本地 REST API 速查

### `scripts/log_vocab.py`

```bash
python scripts/log_vocab.py add --term "..." --term-local "..." --lang "zh-CN" --spoken "..." --explanation "..." [--good-prompt]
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

> **Windows PowerShell 5.1 UTF-8 标准输入说明**（通过 `batch --file -` 传入中文或非 ASCII 内容时）：
> ```powershell
> $OutputEncoding = [System.Text.UTF8Encoding]::new($false)
> @'
> [{"term": "Glassmorphism", "term_local": "毛玻璃拟态", "lang": "zh-CN", "category": "UI / Visual", "demo_type": "glassmorphism", "spoken": "半透明磨砂玻璃", "explanation": "半透明磨砂玻璃浮起卡片。"}]
> '@ | python scripts/log_vocab.py batch --file -
> ```

- `watch`：Agent 旁实时 Prompt 教练——每当 `vocab.json` 发生变化，即打印最新术语的“原始口语 ➔ 升级 Prompt ➔ Obsidian 提示”（`--once` 仅输出一次快照；等待画面和教练卡片会自动匹配 6 种语言，也可用 `--lang en|zh-HK|zh-CN|ja|ko|es` 显式指定）。
- `obsidian-vaults`：列出本机检测到的 Obsidian Vault。
- `obsidian-prefs`：读取或配置按需开启的本地 Obsidian 自动同步（`obsidian_prefs.json`，默认关闭、零联网），开启后每次记录新术语或高光 Prompt 会自动同步至指定 Vault。
- `export-obsidian`：零插件主动回忆导出——将每个术语写成一张高效复习笔记（对领域标签进行规范化，如 `UI / Visual` ➔ `speak-to-learn/ui-visual`，并包含 3 秒开口说速记卡及 `spoken_cue`/`next_prompt`/`tldr` YAML 属性、无边框紧凑 `/embed` 试玩、折叠式完整模板、并排 Before/After 对比表、红绿双色 `Mermaid` 路径图、迁移应用题 + 填空自测与 Combo 联动链接），连同 6 语言 `Speak-to-Learn MOC.md`、高可读性 `Speak-to-Learn Board.canvas` 与记忆闪卡 `Speak-to-Learn.base` 写入 `<vault>/<folder>`；省略 `--vault-dir` 时使用第一个检测到的已打开 Vault，`--id` 可仅导出单个术语，`--lang` 可指定笔记语言，`--include-starter-pack` 会同时写入 18 个官方 + 社区 Prompt 配方（即使尚无任何记录也可使用）。

- `--lang` 支持 `en`、`zh-HK`、`zh-CN`、`ja`、`ko`、`es`。
- `--term-local` 用于保存本地化术语名称（同时向后兼容 `--term-zh`）。

### `scripts/desktop_sprite.py`（V9.2 KuroCat+ 零按键记录桌面伙伴 — 零 pip 原生 WPF HUD 与 Tk 回退）

```bash
# Windows（无命令行窗口 — 默认启用 desktop_companion_wpf.ps1 原生 WPF 界面）：
pythonw scripts/desktop_sprite.py [--engine auto|wpf|tk] [--theme spatial|swiss|storybook-day|storybook-night] [--lang <code>] [--start-paused] [--start-hidden] [--auto-hide-sec 25] [--sprite pixelcat|<id>] [--list-sprites]

# macOS / Linux（自动回退至升级版 Tkinter；Linux 如缺 tkinter 可运行 sudo apt install python3-tk）：
python3 scripts/desktop_sprite.py [--theme spatial|swiss|storybook-day|storybook-night] [--lang <code>] [--start-paused] [--auto-hide-sec 25] [--sprite pixelcat|<id>] [--list-sprites]
```

- **KuroCat+ 零按键记录 WPF HUD + 升级版 Tk 回退**：在 Windows（`--engine auto|wpf|tk`）通过 [`../scripts/desktop_companion_wpf.ps1`](../scripts/desktop_companion_wpf.ps1) 提供 Win32 **点击穿透锁定**（`WS_EX_TRANSPARENT`，可经托盘或点击解锁）、**3 分页右键菜单**（`Look` / `Learn` / `System`，含 `Review Due (N)` 入口）、三合一紧凑气泡（**教练**、**5 秒回忆抽考**配 **Again `[1]` / Good `[2]` / Easy `[3]`** FSRS 评分与**神话金箔**边框、**行业术语快查罗盘**一键复制 AI 映射提示词）、**S/M/L** 缩放、**贴边隐身（Edge Peek）**、键盘快捷键、**Storybook 日/夜**、**Spatial Liquid Glass** 与 **Swiss Monochrome Lab** 主题，以及易读模型显示名称；在 macOS/Linux 自动回退至升级版 Tkinter。
- 内置 **4 态像素学者猫**（`assets/sprites/pixelcat/{idle,think,eureka,sleep}.png`，纯本地 `vocab.json` / 暂停 / 会话状态驱动）**加 38 个 3D 立体雕塑感透明 `.png` 角色**（`128×128` RGBA，零 Emoji 贴纸，支持自定义 `.png`/`.gif`），配合 **41 个 6 语言内置概念**（首次启动自动检测操作系统语言，`--lang en|zh-HK|zh-CN|ja|ko|es` 仍可覆盖）、一键 **暂停 / 监听（`⏸` / `▶`）** 与 **自动收起**（监听时默认 `0.35s` 轮询，暂停时 `0` 次磁盘读取）。`--start-hidden` 与系统托盘最小化/恢复**仅限 Windows**。**0% 按键钩子**、零麦克风、零联网、零外部字体/URL、零开机自启动。

### `scripts/serve_ui.py` REST API 端点

| Method | Endpoint | 说明 |
| --- | --- | --- |
| `GET` | `/` | 返回单文件离线视觉交互看板页面（含严格 `Content-Security-Policy` 与 `X-Frame-Options: DENY` 响应头） |
| `GET` | `/embed` | 提供只读单 Demo 内嵌模式（`?demo=<id>&lang=<code>&theme=auto|dark|light&compact=1`），供 Obsidian 笔记 `iframe` 嵌入（`/` 仍保持 `X-Frame-Options: DENY` 锁定） |
| `GET` | `/api/health` | 检查服务器健康状态、Schema 版本与词条总数 |
| `GET` | `/api/session` | 返回实时/空闲 Agent 会话状态与连接诊断（Connection Doctor）元数据 |
| `POST` | `/api/session/ping` | 记录纯元数据 Agent 心跳（`agent`、`model`、`mode`；校验 `Origin`） |
| `GET` | `/api/events` | 实时 Server-Sent Events 推送流（API 或文件变更 `< 200ms` 内实时更新） |
| `GET` | `/api/vocab` | 获取完整词汇 JSON 数据、`custom_recipes` 及存储与演示元数据（`sse: true`） |
| `GET` | `/api/atlas` | 搜索 **12 大行业术语地图**与 `domain-jargon.md`（`?q=...&group=...&lang=...`）并返回一键 AI 领域映射提示词 |
| `GET` | `/api/dna` | 返回 **7 领域 Prompt DNA** 得分、Top 3 盲点、`due_count`、`gold_foil_count` 与掌握率 |
| `GET` / `POST` / `DELETE` | `/api/combos`（`/<id>`） | 读取、保存或删除本地 **咒语合成器** 连招（`<data_dir>/combos.json`，校验 `Origin`） |
| `POST` | `/api/compose` | 将 2–3 个术语/配方/地图 ID 与目标合成为本地化复合高威力 Prompt |
| `POST` | `/api/srs/review` | 执行 **SM-2/FSRS** 评分（`again` / `good` / `easy`），更新到期时间与 `gold_foil` 金箔印章 |
| `POST` | `/api/vocab` | 新增或去重累加词汇（同步更新 JSON + Markdown；严格校验字段，未知键返回 `400`） |
| `PATCH` | `/api/vocab/<id>` | 切换或指定 `mastered` 状态（`true` / `false`；严格校验字段，未知键返回 `400`） |
| `DELETE` | `/api/vocab/<id>` | 按 ID 删除词条并重新渲染 `glossary.md` |
| `GET` | `/api/custom-recipes` | 列出本地 `<data_dir>/custom_recipes.json` 自定义 Prompt 配方 |
| `POST` | `/api/custom-recipes` | 保存或更新本地自定义 Prompt 配方（未知键返回 `400`，校验 `Origin`） |
| `DELETE` | `/api/custom-recipes/<id>` | 删除本地自定义配方（不存在返回 `404`，校验 `Origin`） |
| `GET` | `/api/obsidian/vaults` | 列出本机检测到的 Obsidian Vault |
| `GET` / `POST` | `/api/obsidian/prefs` | 读取或更新按需开启的本地 Obsidian 自动同步偏好（`auto_sync`、`vault_path`、`folder`、`include_starter_pack`、`lang`；默认关闭） |
| `POST` | `/api/obsidian/export` | 将交互笔记与 MOC/Canvas/Base（可选附带 18 个入门配方或单条 `note`）导出到 Obsidian Vault 文件夹（未知键返回 `400`） |
| `GET` | `/api/export/markdown` | 下载最新生成的 `glossary.md` |

- 其他可选参数：`--obsidian-config <path>`、`--host 0.0.0.0`（按需开放局域网访问）、`--strict-port`、`--no-open`（支持 `http://127.0.0.1` 与 IPv6 `http://[::1]` 同源请求）。

---

## 项目结构与源码透明性

终端用户运行时**零 `pip` / 零 `npm` 依赖**（直接运行预构建单文件离线 `ui/mcp_app.html` 与 `ui/index.html`）。开发者如需审计或定制 MCP App 前端源码，可查看 [`../mcp-app-src/`](../mcp-app-src/) 并通过 `cd mcp-app-src && npm install && npm run build` 本地重新构建。

```text
speak-to-learn-prompt-skill/
├── .github/
│   └── workflows/
│       └── official-handbook-radar.yml # 仅限云端 CI 的月度官方手册跟踪工作流（终端用户零联网；含 403 PR 兜底）
├── SKILL.md                      # AI Agent Skill 核心指令与 4 步工作流
├── assets/
│   ├── demo.gif                  # 语音记录、visual_spec、Mini Demo 与 Obsidian 同步流程动态演示
│   ├── logo.svg                  # Antigravity 插件卡片专用方形透明底 SVG 图标
│   └── sprites/                  # 38 个预置 3D 立体雕塑感透明 .png 桌面精灵（128x128 RGBA）
│       └── pixelcat/             # 4 态像素学者猫透明 PNG（idle, think, eureka, sleep）
├── mcp-app-src/                  # ui/mcp_app.html 透明开源前端源码（贡献者可选本地重构，运行期零依赖）
│   ├── app.mjs                   # ES 模块源码（72 幅视觉草图、动态 visual_spec、教练频率、6 语言 UI）
│   ├── build.mjs                 # 可移植相对路径单文件离线打包脚本 -> ../ui/mcp_app.html
│   └── package.json              # 仅开发期使用的构建依赖（node_modules 已 gitignore）
├── plugin/
│   ├── plugin.json               # 原生 Antigravity 插件清单（V9.2.0 清单、图标、3 条快捷提示词）
│   ├── mcp_config.json           # 原生 Antigravity MCP App 配置（侧边栏 + 左侧栏入口）
│   ├── hooks.json                # 根目录纯元数据生命周期、频率与盲点提醒 Hook（零录音/零原文）
│   └── rules/
│       └── AGENTS.md             # 插件启用时生效的精简常驻教练触发规则（优先用 log_prompt_term）
├── docs/
│   ├── README.zh-HK.md           # 廣東話 / 繁體中文文档
│   ├── README.zh-CN.md           # 简体中文文档
│   ├── README.ja.md              # 日本語ドキュメント
│   ├── README.ko.md              # 한국어 문서
│   └── README.es.md              # Documentación en Español
├── references/
│   ├── domain-jargon.md          # 多语言口语 ➔ 标准术语与 demo_type 映射表（119 词条）
│   ├── field-atlas-directory.json # 12 大行业 / 36 词条术语地图（“去哪找专业术语”，0 外部网址）
│   ├── human-to-pro-prompts.md   # 日常“人话” ➔ 官方 AI 与社区救援手册（24 个配方）
│   ├── obsidian-playbooks.json   # 6 语言主动回忆 Obsidian 笔记界面文案、连招与概念教材
│   ├── official-radar-state.json # 云端官方手册雷达 CI 基线状态清单
│   ├── real-world-vague-speech.md # 全球论坛与 YouTube“不知道怎么形容”口语汇编（37 条救援）
│   ├── sprite-i18n.json          # 模块化 6 语言桌面伙伴文案、41 概念与升级提示词（0 外部网址）
│   └── starter-recipes-i18n.json # 模块化 6 语言入门配方数据（0 外部网址）
├── examples/
│   ├── voice-sessions.md         # 多语言语音对话全流程示范（人话 ➔ 专业 Prompt ➔ Mini Demo）
│   └── sample-vocab.json         # 覆盖 7 大领域与 6 种语言的可导入示例词汇库
├── scripts/
│   ├── check_official_docs.py    # 仅限云端 CI／维护者的官方文档变动检查脚本（白名单 HTTPS）
│   ├── agent_hook.py             # 零依赖 Python 标准库纯元数据心跳、频率与 SessionStart 盲点提醒 Hook
│   ├── desktop_companion_wpf.ps1 # 纯 ASCII 零 pip Windows WPF KuroCat+ HUD（穿透锁、3 分页菜单、0 钩子）
│   ├── desktop_sprite.py         # KuroCat+ 桌面伙伴（4 态像素猫 + 38 个 3D PNG、纯本地）
│   ├── install_plugin.py         # 零依赖 Antigravity 插件打包、路径解析、安装与状态检查脚本
│   ├── log_vocab.py              # 词汇、FSRS、咒语合成、DNA、行业地图与自定义配方 CLI
│   ├── mcp_app_server.py         # 零依赖 Python 标准库 MCP App stdio 服务（V9.2 绘本、log_prompt_term 与教练频率）
│   └── serve_ui.py               # 零依赖本地 HTTP + SSE 服务与 REST API（/api/compose、/api/dna、/api/srs/review、/api/atlas）
├── templates/
│   ├── antigravity-hooks.json    # 严格自愿启用的 Antigravity 纯元数据 Hook 模板
│   └── glossary-template.md      # Obsidian 友好的 Markdown 术语模板
├── ui/
│   ├── index.html                # 纯 HTML/CSS/JS 单文件离线 6 语言工作台（V9.2 绘本、visual_spec、合成器、DNA、FSRS 与地图）
│   └── mcp_app.html              # 预构建单文件离线 V9.2 翻开式 Prompt 绘本 MCP App（由 mcp-app-src/ 构建）
├── tests/
│   └── test_log_vocab.py         # 单元测试、CLI 子进程、MCP stdio 与 HTTP 集成测试
├── .gitignore
├── CONTRIBUTING.md               # 贡献指南（配方、术语映射、Mini Demo、mcp-app-src 与多语言文档）
├── LICENSE                       # MIT License
└── README.md                     # 英文主文档
```

---

## 运行测试

```bash
python -B -m unittest discover -s tests -v
```

---

## 参与贡献 (Contributing)

欢迎来自不同语言与技术背景的开发者共同完善本工具！完整指南与本地检查清单请见 [../CONTRIBUTING.md](../CONTRIBUTING.md)：

1. **补充口语映射词条与 Prompt 配方**：编辑 [../references/domain-jargon.md](../references/domain-jargon.md) 或 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md)，添加更多语言的日常口语表达。
2. **新增专属 Mini Demo**：在 `scripts/log_vocab.py`（`SUPPORTED_DEMO_TYPES` / `DEMO_ALIASES`）注册新 ID，在 `ui/index.html`（`DEMO_CATALOG` / `DEMO_REGISTRY`）实现交互渲染器，并同步更新 `SKILL.md`、`references/domain-jargon.md` 与 `tests/test_log_vocab.py`。
3. **优化多语言文档**：欢迎向 `docs/` 提交翻译校对或地道案例补充。

---

## 开源协议 (License)

本项目基于 [MIT License](../LICENSE) 开源发布。
