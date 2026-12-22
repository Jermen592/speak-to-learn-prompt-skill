[English](../README.md) | [廣東話 (繁體中文)](./README.zh-HK.md) | [简体中文](./README.zh-CN.md) | [日本語](./README.ja.md) | [한국어](./README.ko.md) | [Español](./README.es.md)

![Zero Dependencies](https://img.shields.io/badge/Zero_Dependencies-Pure_Stdlib-10b981?style=flat-square) ![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776ab?style=flat-square&logo=python&logoColor=white) ![6 Languages](https://img.shields.io/badge/Languages-6-6366f1?style=flat-square) ![30+1 Demos](https://img.shields.io/badge/Interactive_Demos-30%2B1-f59e0b?style=flat-square) [![MIT License](https://img.shields.io/badge/License-MIT-0ea5e9?style=flat-square)](../LICENSE)

# Speak to Learn Prompt Skill (`speak-to-learn-prompt-skill`)

> **話しながら目で見て学ぶ ＋ V9.2 プロンプト魔導書（Learn-as-You-Speak + Prompt Grimoire）** — 日常の話し言葉（6言語対応）を、**Google Antigravity**・**Anthropic Claude**・**OpenAI**・**Google Gemini** の公式プロンプトハンドブック、トップ GitHub プロンプト工学ライブラリ、開発者コミュニティの実践知見に基づくプロ仕様プロンプトと正確な専門用語へと静かに変換する外部依存ゼロのオープンソース AI Agent Skill ＆ ネイティブ Antigravity MCP App です——**30+1個のインタラクティブなミニデモ**、**72種のビジュアルモックアップ ＋ 動的 `demo_config.visual_spec` レンダラー**、**スペルコンポーザー＆コンボ**、**7ドメイン Prompt DNA レーダー**、**SM-2/FSRS 5秒リコール＆ゴールドフォイル**、**12業界／36用語アトラス**、**ネイティブ `log_prompt_term` MCP ツール ＋ コーチ頻度制御（`smart`/`every`/`quiet`）**、**オフライン `speechSynthesis` 発音**、任意の **KuroCat+ コンパニオン**を備えています。

![Speak to Learn Demo](../assets/demo.gif)

---

## ブラウザ不要 — AI の返信のすぐ下に、その場で効くプロンプトコーチ

いつもの AI エージェント（Antigravity、Claude Code、Cursor、Codex）に話しかけるだけです。日常の比喩で伝えた表現があれば、回答の最後に一目で読めるコーチカードが追記され、用語はバックグラウンドで静かに記録されます。サーバーもブラウザのタブも、設定も不要です：

```markdown
---
🎯 **次はこう言ってみよう（Next Time Say This）**
- **あなたの言葉：** 「入力が止まって半秒待ってから検索して」
- **プロの言い方：** `検索入力ハンドラーに 400ms の debounce を入れて、入力が止まってから検索するようにして。`
- **解放した用語：** **Debounce（デバウンス）** → `debounce` ミニデモで体験
```

### 3つのフリクションレスモード

| モード | 得られるもの | セットアップ |
| --- | --- | --- |
| **モード1：インライン・プロンプトコーチ**（*デフォルト*） | デュアルモードコーチ：Antigravity・Claude Code・Cursor・Codex のチャット内で、`🎯 Next Time Say This` 改善カード（または的確な指示への `🌟 Good Prompt Win`）を添え、ネイティブ `log_prompt_term` MCP ツール（または CLI）で静かに記録。**コーチ頻度（`smart` / `every` / `quiet`）**で通知疲れも防げます。 | 不要 — Skill を入れて話すだけ |
| **モード2：エージェント横のライブコンパニオン**（*任意*） | 常駐 **V9.2 KuroCat+ キーロガーゼロ・デスクトップコンパニオン**（Windows は `pythonw scripts/desktop_sprite.py`、macOS / Linux は `python3 scripts/desktop_sprite.py`。Windows ネイティブ・`pip` 不要の WPF HUD `--engine auto|wpf|tk`、**クリックスルーロック**、**3タブ右クリックメニュー**、**4状態ピクセル学者猫** ＋ **38種** 3D `.png`、コーチ／FSRS 5秒クイズ＋**ゴールドフォイル**／業界コンパス統合バブル、S/M/L サイズ、エッジピーク、`0%` キーフック、**Storybook Day/Night** ＆ **Spatial / Swiss** テーマ、**41** の組み込み概念、Windows 限定トレイ格納）、分割ターミナルコーチ（`watch`）、Antigravity **V9.2 見開きプロンプト魔導書**（`composer`・`dna`・`atlas`・FSRS `quiz` ビュー ＋ **72種のビジュアルモックアップ** ＋ 動的 `visual_spec` ＋ カスタム用語オフライン言語バッジ ＋ オフライン TTS）、そして **30+1 ミニデモ**＆**12業界／36用語アトラス**＆**口語逆引き**を備えた 6 言語 Web ワークベンチ（`serve_ui.py --open`）。 | コマンド1つ |
| **モード3：1クリック Obsidian インポート** | ローカルの Obsidian Vault を自動検出（必要に応じて `obsidian-prefs --auto-sync` でローカル自動同期も選択可能、既定はオフ）し、プラグイン不要のアクティブ・リコールノート（`spoken_cue`/`next_prompt`/`tldr` 属性付きの 3 秒音読カード、余白のないフレームレス `/embed` デモ、折りたたみ式フルテンプレート、左右対比の Before/After 表、赤緑カラー分け `Mermaid` パス、応用シナリオ＋穴埋めドリル、Combo 連携リンク）、6 言語 `Speak-to-Learn MOC.md`、見やすい `Speak-to-Learn Board.canvas`、フラッシュカード形式 `Speak-to-Learn.base`、**18 個の公式＋コミュニティ実践レシピ**を書き出します——`export-obsidian`、デスクトップマスコット、Web UI の「**Obsidian へインポート**」モーダル、または単一カード書き出し / `obsidian://new` で実行できます。 | コマンド1つ、またはワンクリック |

### プラットフォーム & AI ホスト対応マトリクス

| 機能 | Windows | macOS / Linux | Antigravity | Claude Code / Cursor / Codex |
| --- | --- | --- | --- | --- |
| **インライン・プロンプトコーチ ＋ `SKILL.md`** | 完全対応 | 完全対応 | 完全（プラグイン / Skill） | 完全（独立 Skill） |
| **6言語オフライン Web ワークベンチ（`serve_ui.py`）** | 完全対応 | 完全対応 | 完全対応 | 完全対応 |
| **1クリック Obsidian 書き出し（`.md` / `.canvas` / `.base`）** | 完全対応 | 完全対応 | 完全対応 | 完全対応 |
| **ネイティブサイドパネル MCP App ＋ `log_prompt_term`** | 完全対応 | 完全対応 | 完全（ネイティブプラグイン） | CLI フォールバック（`log_vocab.py`） |
| **KuroCat+ デスクトップコンパニオン（`desktop_sprite.py`）** | ネイティブ WPF HUD ＋ クリックスルー ＋ トレイ | 改良版 Tkinter（*WPF 透過ロック・Windows トレイなし；Linux は `python3-tk` が必要な場合あり*） | 完全対応 | 完全対応 |

```bash
pythonw scripts/desktop_sprite.py                                  # モード2（Windows；macOS/Linux は python3）：3D マスコット
python scripts/log_vocab.py watch                                  # モード2：エージェント横のライブコーチ
python scripts/log_vocab.py export-obsidian --include-starter-pack # モード3：ノート＋18個のレシピをインポート
```

---

## 🔒 プライバシーとゼロ・テレメトリー保証（マイク不使用・常時監視なし・OS 自動起動登録なし）

利用前にコード全体を安心して監査できるよう、3つの原則を徹底しています：

1. **マイク・音声・キー入力・画面キャプチャ一切なし**：Skill、`log_vocab.py watch`、`desktop_sprite.py` のいずれもマイク、音声 API、キーロガー、画面キャプチャには一切アクセスしません。デスクトップマスコットと `watch` モードはローカルの `~/.speak-to-learn/vocab.json` の更新時刻のみを `stat()` して読み込みます。音声入力はお使いの AI クライアント側だけで完結します。
2. **外部ネットワーク通信・テレメトリーゼロ**：`ui/index.html` は単一ファイルで完全オフライン動作し、**外部の `http(s)://` URL は 0 件**です（任意のローカル `obsidian://new` アプリ URI のみ使用）。`scripts/serve_ui.py` は `127.0.0.1` ループバックのみにバインドし、`Host`・`Origin`・ローカル限定エクスポートのガードを実装しています。
3. **OS 自動起動への登録ゼロ ＆ フックなしシステムトレイ**：Windows レジストリの `Run`、macOS LaunchAgent、cron ジョブには一切書き込みません。ユーザーが明示的に起動したときだけ動作し、Windows の**タスクトレイ格納（`--start-hidden`）**も純粋な標準ライブラリ `ctypes` の通知領域アイコン（`Shell_NotifyIconW`）のみを使用（**キーボード／マウスフックゼロ**・マイク不使用）、ワンクリックの **一時停止／再開（`⏸` / `▶`、`--start-paused`）**、**自動非表示（`--auto-hide-sec`）**、および `🔒 Local vocab.json only · No Mic / No Network / Never Auto-Starts` 表示を備えています。

---

## 哲学とビジョン（Why We Built This）

**素晴らしいアイデアが専門用語の壁に阻まれるべきではありません。** 世界中の非エンジニアのクリエイター、個人開発者、デザイナー、PM は「何を作りたいか」をすでに頭の中に描いています——ただ、それを普段の日常の話し言葉で伝えているだけです：

- 「後ろが少し透けて見えるすりガラスみたいなカードにして」
- 「1文字打つたびに検索せず、入力が止まって半秒待ってから実行して」
- 「形式を守ってほしいから、最初にいくつか見本を見せて書いてもらって」

私たちが **話しながら目で見て学ぶ（Learn-as-You-Speak + Visual Companion）** を作ったのは、教科書を読むために創作の手を止める必要をなくすためです。曖昧な日常表現のままでは AI が推測に頼り、レイアウト崩れや手戻りが増えます。**1回の会話につき 1〜2 個の正確な専門用語**を知るだけで状況は劇的に変わります：

1. **AI プロンプトの精度が 10 倍に向上**：`Glassmorphism`、`Debounce`、`Few-Shot Prompting` のような正式名称を使うことで、AI は初回から曖昧さのない仕様を受け取れます。
2. **世界中のエンジニア・デザイナーと共通言語で会話できる**：非エンジニアや多言語チームでも、設計意図をプロと対等に共有できるようになります。
3. **作業を止めない視覚的定着**：エージェントはまず本来のタスクを完了させ、日常の話し言葉をプロンプトと標準用語へ静かに変換し、**触って動かせる 30+1 個のミニデモ**で一生忘れない理解へと変えます。

### 日常の話し言葉 vs プロの専門用語（多言語の例）

| 日常の話し言葉（多言語の例） | 正式な専門用語 | `demo_type` | アップグレード版プロンプト |
| --- | --- | --- | --- |
| **日本語：** 「1文字ごとに検索せず、入力が止まって少し待ってから実行して」 | **Debounce** | `debounce` | `Apply a 400ms debounce to the search input handler.` |
| **EN:** *"Give it 2–3 examples so it copies my exact format"* | **Few-Shot Prompting** | `few-shot-prompting` | `Use few-shot prompting with 3 examples matching this exact schema.` |
| **廣東話：** 「半透明磨砂玻璃咁，透到少少後面啲色」 | **Glassmorphism** | `glassmorphism` | `Style the card with glassmorphism using backdrop-filter blur and a subtle border.` |
| **简体中文：** 「加载的时候先显示几条闪动的灰色占位条，别一直转圈」 | **Skeleton Screen** | `skeleton-screen` | `Replace the spinner with a shimmer skeleton screen matching the card layout.` |
| **한국어：** 「AI가 마음대로 지어내지 말고 내가 준 문서부터 찾아보고 답해줘」 | **RAG (Retrieval-Augmented Generation)** | `rag` | `Implement a RAG workflow that retrieves matching chunks and cites sources.` |
| **Español:** *"Al guardar, muestra un aviso pequeño que desaparezca solo sin bloquear la pantalla"* | **Toast Notification** | `toast-notification` | `Use a non-blocking auto-dismissing toast notification for save feedback.` |

---

## 主な特徴

- **日常の話し言葉 ➔ 公式＆コミュニティ実践プレイブック**：カジュアルな音声依頼や Vibe Coding あるあるの不満を、**Google Antigravity**・**Anthropic Claude**・**OpenAI**・**Google Gemini** の公式ハンドブック、主要 GitHub ライブラリ（`dair-ai/Prompt-Engineering-Guide`、`f/prompts.chat`、`danielmiessler/fabric`、`x1xhlol/system-prompts-and-models-of-ai-tools`）、および開発者コミュニティの実践知見に沿ったコマンドへ変換します — 詳細は [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) と [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md) を参照。
- **V9.2 プロンプト魔導書 ＆ パーソナル Prompt スーパーパワー**：
  - **72種のビジュアルモックアップ ＋ 動的 `demo_config.visual_spec` エンジン**：組み込み用語はすべて専用 UI モックを表示し、新しい概念でも宣言的 `demo_config.visual_spec`（`ui-card`、`layout-grid`、`flow-diagram`、`slider-lab`、`metric-compare`）を渡せばコード変更なしで即時インタラクティブ描画されます。
  - **ネイティブ `log_prompt_term` MCP ツール ＋ コーチ頻度制御**：Antigravity 上で構造化 JSON を直接渡せるためシェルエスケープや別ワークスペースでのパス問題を解消。プラグイン設定で `smart`（既定）/ `every` / `quiet` を切替でき、オフライン訳のないカスタム用語には `カスタム（元言語）` バッジを正直に表示します。
  - **スペルコンポーザー＆コンボ（`view: "composer"`）**：収集済み魔導書カード 2〜3 枚または 4 種のスターターコンボ（`safe-refactor-trio`、`anti-slop-ui-pack`、`truth-seeker-review`、`cinematic-visual-kit`）＋短いゴールを組み合わせて複合プロンプトを合成（`POST /api/compose`、`GET/POST/DELETE /api/combos`、MCP `app_compose_spell` / `app_save_combo` / `app_delete_combo`、ローカル `combos.json` 保存）。
  - **7ドメイン Prompt DNA レーダー＆セッション横断記憶 Hook（`view: "dna"`）**：インライン 7 軸七角形 SVG レーダー（`GET /api/dna`）で苦手ドメインと上位 3 件の期限切れ／未習得盲点を可視化。`agent_hook.py` の `SessionStart` は**メタデータのみ**（用語 ID と正式英語名のみ、生の発話・PII ゼロ）を注入し、次の会話でも自然に復習を促します。
  - **外部依存ゼロ SM-2/FSRS 間隔反復＆ミシック・ゴールドフォイル（Gold Foil）**：魔導書の 5 秒リコール試験、Web UI、KuroCat+ WPF バブルで **Again `[1]` / Good `[2]` / Easy `[3]`** の 3 段階評価に対応（`POST /api/srs/review`、MCP `app_review_srs`）。定着したカードには**ゴールドフォイル**の枠と刻印が解放されます。
  - **オフライン `speechSynthesis` 英語発音 TTS**：魔導書カード、5 秒テスト回答、12 業界アトラス項目にスピーカーボタンを搭載し、ブラウザ標準の `window.speechSynthesis` で発音（非対応環境では静かに無効化；マイク・外部通信ゼロ）。
- **見開きピクセル絵本（Open-Book Prompt Grimoire）＋ 12業界／36用語アトラス（Field Atlas）**：革装見開きの**プロンプト魔導書**に専門プロンプトを収集（色分けブックマークタブ、RPG レベル＆ピクセル XP バー、収集／ピン留め／習得済みカード、`storybook-day` 羊皮紙＆`storybook-night` 深夜書斎テーマ）。さらに **12業界／36代表用語アトラス**（`references/field-atlas-directory.json` の `tech` / `creative` / `pro` 3グループで「専門用語はどこで探すか」と無料権威辞典を案内し、ワンクリック収集と `GET /api/atlas`・MCP `view: "atlas"` 経由の**1クリック AI 領域マップ作成プロンプト**を提供）。
- **外部依存完全ゼロ ＋ マルチテーマ・デザインシステム**：Python 3.9+ 標準ライブラリ ＋ 単一ファイル・オフライン HTML/CSS/JS のみ（`npm install`、`pip install`、外部フォント・CDN 一切不要）。Web ワークベンチ、ネイティブ MCP App 魔導書、KuroCat+ コンパニオンで **Storybook Day / Night**、**Spatial Liquid Glass**（半透明ダークガラス＋オーロラティール）、**Swiss Monochrome Lab**（精緻なホワイト＋コバルト）を切り替え可能（ネイティブ MCP App 魔導書は **Storybook Minimal** も搭載）。
- **タスク最優先・デュアルモードコーチ**：まずコード作成・UI 設計・プロンプト作成を完了し早めに記録したうえで、回答の最後に `🎯 Next Time Say This` 改善カード（**ユーザーの母語**に英語技術用語・スラッシュコマンド・XML タグを自然に組み込んだ表現）または質の高いプロンプトへの **`🌟 Good Prompt Win`**（`--good-prompt` / `--kind good-prompt`）を添えて再利用パターンを蓄積します。
- **7つの標準ドメイン、30+1個のミニデモ ＆ 口語逆引きファインダー**：「何て呼ぶんだっけ？」を6言語の話し言葉（例：「紫グラデの AI っぽさ」「押した瞬間にズレる」「1万行でカクつく」）から即座に検索し、`Cmd+K` コマンドパレットや CLS・仮想リストなどを実体験できます。
- **6言語対応ビジュアル・コンパニオン ＋ グローバル言語一貫性保証**：`EN`・`廣東話`・`简体中文`・`日本語`・`한국어`・`Español` の6言語をシームレスに切り替え可能。チャット返信、**30個のミニデモ**、**18個のスターターレシピ**（＋カスタムレシピ）、**口語逆引きファインダー**、**41個のデスクトップマスコット概念**、および Obsidian エクスポート／フォールバック URI まで、解説と `Next Time Say This` 改善文が選択言語に厳密に一致し（他言語の混入ゼロ）、ワンクリック **`[元の記録を見る]`（`[Show original]`）** 切り替えと音声会話での簡潔なコーチ提示を保証します。
- **SSE 自動再接続・任意ローカル Obsidian 自動同期・コード編集不要の拡張性**：Web UI は **SSE（`GET /api/events`）** により `< 200ms` で即時反映し、切断時は **`1s/2s/4s` バックオフで自動再接続**（外部通信ゼロ）。デスクトップマスコットは監視中 **`0.35s`** 間隔（一時停止中はディスク監視 `0` 回）。**任意のローカル Obsidian 自動同期**（`obsidian_prefs.json`、既定オフ、通信ゼロ）にも対応し、将来の AI モデル向け新手法はローカルの `~/.speak-to-learn/custom_recipes.json`（`recipe-add` CLI や UI のカスタムレシピ作成機能）に保存でき、**クラウド CI 専用の月次公式ハンドブック監視ワークフロー**（`.github/workflows/official-handbook-radar.yml`）はユーザー端末を 100% オフラインのまま維持しつつ公式変更を追跡します。
- **会話横断の重複排除と学習履歴**：同じ概念に再会すると出現回数を自動でインクリメントし、過去の言い回しやタイムライン、`mastered`（習得済み）状態を保持します。
- **Obsidian 連携 ＆ プライバシー優先設計**：個人ログはリポジトリ外の `~/.speak-to-learn/` にデフォルト保存され、`vocab.json` と `glossary.md` をアトミックに同期します。

---

## 日常の話し言葉 ➔ 公式プロンプト & Antigravity プレイブック

AI に頼むとき、多くの人は日常の話し言葉でそのまま話しかけます——たとえば「お世辞ばかり言わず欠点を指摘して」「関係ないファイルを勝手に書き換えないで」「前置きなしで綺麗な JSON だけ返して」。UI/UX やエンジニアリング用語の記録に加えて、`speak-to-learn-prompt-skill` は **119 の多言語マッピング**、**37 件のフォーラム口語パターン**、および **24 個のレシピ**（うちスターターパック 18 種：公式12種＋コミュニティレスキュー6種）を収録した [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) と [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md) を参照します：

- **4大公式プロンプトハンドブック**：
  - **Google Antigravity**：ネイティブスラッシュコマンド（`/plan`、`/goal`、`/grill-me`、`/compact`、`/learn`、`/schedule`）、Skills、Rules、Subagents、Workflows。
  - **Anthropic Claude**：XML タグ分離（`<instructions>`、`<document>`）、システムプロンプト設計、Few-Shot 例示、Assistant Prefilling、Scratchpad 思考、Prompt Chaining。
  - **OpenAI**：明確なデリミタ、System/Developer 指示階層、肯定形ディレクティブ（Affirmative Directives）、厳格な Structured Outputs、推論 / Chain-of-Thought、グラウンディング。
  - **Google Gemini**：PTCF フレームワーク（*Persona・Task・Context・Format*）、マルチモーダル・グラウンディング、Temperature/Top-P 制御、反復的修正フィードバック。
- **トップ4 GitHub プロンプトエンジニアリング・ライブラリ**：
  - `dair-ai/Prompt-Engineering-Guide` — Chain-of-Thought、Tree of Thoughts、Self-Consistency、ReAct、Reflexion、PAL、Meta-Prompting、Generated Knowledge。
  - `f/prompts.chat` — 実績ある専門家ロール／ペルソナ・テンプレート集。
  - `danielmiessler/fabric` — 抽出・要約・レビュー向けのモジュール式・単一目的プロンプトパターン。
  - `x1xhlol/system-prompts-and-models-of-ai-tools` — 実運用 AI コーディングエージェントのシステムプロンプト構造とツール呼び出しガードレール。

| 日常の音声表現 | 公式ハンドブック / OSS 手法 | プロ仕様プロンプト / Antigravity コマンド |
| --- | --- | --- |
| 「いきなりコードを書かず、まず質問して設計計画を作って」 | **Google Antigravity**（`/grill-me`、`/plan`） | `/grill-me` で設計方針を擦り合わせてから `/plan` で手順を策定する。 |
| 「貼り付けた記事と指示文がごちゃ混ぜにならないように分けて」 | **Anthropic Claude**（XML タグ分離） | 本文データを `<document>...</document>` で囲み、`<instructions>` と分離する。 |
| 「余計な挨拶は省いて、毎回スキーマ通りの純粋な JSON だけ返して」 | **OpenAI**（Structured Outputs ＋ 肯定形指示） | 前置きなしで指定した JSON Schema に準拠した有効な JSON のみを出力させる。 |
| 「誰になりきるか・何をするか・背景・出力形式をきっちり指定したい」 | **Google Gemini**（PTCF フレームワーク） | **Persona**・**Task**・**Context**・**Format** の4要素を明示する。 |
| 「複数案を比較して自己検証したり、再利用できる型を当てはめたりしたい」 | **GitHub ライブラリ**（`dair-ai/Prompt-Engineering-Guide`、`f/prompts.chat`、`danielmiessler/fabric`、`x1xhlol/system-prompts-and-models-of-ai-tools`） | Tree-of-Thoughts / ReAct 検証、ロール設定、モジュール型システム指示を組み合わせる。 |

👉 全24個の変換レシピと比較チートシートは [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md)、世界の掲示板・YouTube の「言い表しにくい不満」37選は [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md) をご覧ください。

---

## Learn-as-You-Speak アーキテクチャ

```text
  日常の話し言葉で自然に依頼（EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español）
  「すりガラス風のカードにして、入力が止まって半秒後に検索するようにして」
                │
                ▼
  AI Agent（SKILL.md + domain-jargon.md + human-to-pro-prompts.md + real-world-vague-speech.md で動作）
  ├─ 1. 日常の話し言葉を公式＆コミュニティ手法へ変換しつつ、まず本来のタスクを完璧に遂行
  ├─ 2. 効果の高い専門用語を 0〜2 個抽出し、31 種の demo_type ID（30 + 1）にマッピング
  ├─ 3. ネイティブ MCP ツール `log_prompt_term`（または CLI `log_vocab.py add`）で静かに記録：
  │       ├──► ~/.speak-to-learn/vocab.json   （重複排除＋visual_spec＋FSRS 状態つきの構造化 JSON）
  │       └──► ~/.speak-to-learn/glossary.md  （Obsidian 対応 Markdown 用語集）
  └─ 4. コーチ頻度（`smart`/`every`/`quiet`）に応じて `🎯 Next Time Say This` カードを追記
                │
                ▼
  V9.2 見開き魔導書（ネイティブ MCP App ＋ 6言語 Web UI）· KuroCat+ コンパニオン（`0.35s` ローカル監視）
  └─ 即時 SSE `< 200ms` 配信（4秒フォールバック）· EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español を切替
     72種モックアップ＋動的 visual_spec · スペルコンポーザー＆4種コンボ · 7ドメイン DNA レーダー
     FSRS 5秒リコール＋ゴールドフォイル · 12業界アトラス · 30+1個のミニデモ · 1クリック Obsidian 同期
```

---

## 5分で体験するハンズオン・チュートリアル (5-Minute Hands-On Tutorial)

**Learn-as-You-Speak + Visual Companion** の一連の流れを 5 分で実際に体験してみましょう：

1. **1分目 — 普段の話し言葉で AI に話しかける**
   お使いの AI エージェント（Antigravity、Claude Code、Cursor、Codex）にいつもの口調で依頼します：
   > 「後ろが透けるすりガラス風の検索カードを作って。入力が止まって半秒後に検索し、JSON だけで返して」
   エージェントはまず実装を完了し、[../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) の公式手法を適用したうえで、末尾に 2〜4 行の用語サマリーを添えます。
2. **2分目 — JSON と Obsidian 用 Markdown が裏で自動記録される**
   裏側で `scripts/log_vocab.py` が静かに実行され、`Glassmorphism` や `Debounce` などが重複排除されて `~/.speak-to-learn/vocab.json` と `~/.speak-to-learn/glossary.md` に保存されます（Git リポジトリは汚れません）。
3. **3〜4分目 — 口語逆引きファインダーと 30+1個のインタラクティブ・ミニデモを触って遊ぶ**
   ローカルのビジュアル・コンパニオンを起動します（Windows では `pythonw scripts/desktop_sprite.py`、macOS / Linux では `python3 scripts/desktop_sprite.py` で任意の **3D デスクトップマスコット**も起動できます）：
   ```bash
   python scripts/serve_ui.py --open
   ```
   `http://127.0.0.1:8765/` を開き、`EN`・`廣東話`・`简体中文`・`日本語`・`한국어`・`Español` を切り替えながら**口語逆引きファインダー**（例：「紫グラデ」「画面がガクッとズレる」「1万行で重い」）を試し、**30+1個のライブ・ミニデモ**を操作して、**18個の公式＋コミュニティレシピ**をコピーします。
4. **5分目 — Obsidian Vault へシームレスに同期する**
   環境変数 `SPEAK_TO_LEARN_DATA_DIR` にお使いの Obsidian フォルダを指定します：
   ```bash
   export SPEAK_TO_LEARN_DATA_DIR="/path/to/ObsidianVault/AI-Glossary"
   python scripts/serve_ui.py --open
   ```
   設定なしで済ましたい場合は、コマンド1つでローカルの Vault を自動検出し、**18個の公式＋コミュニティレシピ**ごとインポートできます（Web プレイグラウンドの「**Obsidian へインポート**」ボタンでもOK）：
   ```bash
   python scripts/log_vocab.py export-obsidian --include-starter-pack
   ```
   これ以降の会話すべてが、自動で検索可能な個人の知識グラフに蓄積されます。

> 👉 まずは雰囲気を知りたい方へ：6言語のリアルな音声セッション全編を [../examples/voice-sessions.md](../examples/voice-sessions.md) で確認するか、`python scripts/log_vocab.py batch --file examples/sample-vocab.json` で用意済みの [../examples/sample-vocab.json](../examples/sample-vocab.json) をインポートできます。

---

## 7つの学習ドメイン & 30+1個のインタラクティブ・ミニデモ

記録された用語は **7つの標準ドメイン** のいずれかに分類され、**31個の標準 `demo_type` ID**（専用インタラクティブデモ 30種 ＋ 汎用フォールバック 1種）に対応付けられます。

### 1. `Prompting`（プロンプト設計）
*なぜ重要か：* 試行錯誤のチャットから抜け出し、推論の深さ・出力フォーマット・客観的批評・ランダム性を安定して制御できます。

| `demo_type` | 用語 | インタラクティブ・ミニデモ内容 |
| --- | --- | --- |
| `few-shot-prompting` | Few-Shot Prompting（少例示プロンプティング） | 0-Shot / 1-Shot / 3-Shot を切り替えて出力形式の安定度を比較 |
| `chain-of-thought` | Chain-of-Thought（思考連鎖） | いきなり答えを当てさせる場合と段階的推論を行う場合の精度を比較 |
| `system-prompt` | System Prompt（システムプロンプト） | 同じユーザー入力に対して異なるペルソナや厳格なルールを適用 |
| `temperature` | Temperature（温度パラメータ） | `0.0–1.2` のスライダーを動かし、トークン確率分布の変化を可視化 |
| `structured-output` | Structured Output（構造化出力） | 自由文、厳密な JSON Schema、Markdown テーブル出力を切り替え |
| `anti-sycophancy` | Anti-Sycophancy（過度な追従の抑制） | 何でも肯定するイエスマン応答と、欠点を指摘するシニアレビューを比較 |

### 2. `AI Architecture`（AI アーキテクチャ）
*なぜ重要か：* モデルが序盤の指示を忘れる理由や、事実と異なる内容を堂々と捏造する原因、外部文書参照の仕組みを理解できます。

| `demo_type` | 用語 | インタラクティブ・ミニデモ内容 |
| --- | --- | --- |
| `rag` | RAG（検索拡張生成） | 文書チャンク検索＋出典引用の有効/無効を切り替え、根拠なき推測と比較 |
| `context-window` | Context Window（コンテキストウィンドウ） | トークン消費が進むにつれて初期の指示が押し出される様子を再現 |
| `hallucination` | Hallucination（ハルシネーション） | 自信満々な捏造と、根拠確認および「不明」ガードレールの挙動を比較 |

### 3. `Agents & Tools`（エージェント & ツール連携）
*なぜ重要か：* 外部ツールを安全に呼び出し、他ファイルの勝手な破壊や悪意ある指示注入からコードベースを守る設計力が身につきます。

| `demo_type` | 用語 | インタラクティブ・ミニデモ内容 |
| --- | --- | --- |
| `tool-calling` | Tool Calling（ツール呼び出し） | テキスト推測と、構造化スキーマを用いた外部関数呼び出しを比較 |
| `prompt-injection` | Prompt Injection（プロンプトインジェクション） | 信頼できない外部テキストによる指示乗っ取りとデータ/指示分離の防御を実験 |
| `scope-guard` | Scope Guard & Minimal Diff（影響範囲ガード） | 無関係なファイル書き換え＋省略（`// ...`）と、対象限定の最小 Diff を比較 |

### 4. `UI / Visual`（UI / ビジュアル設計）
*なぜ重要か：* 正確なビジュアル語彙を持つことで、ありがちな紫グラデの「AI っぽさ」を避け、意図のある洗練された UI を生成できます。

| `demo_type` | 用語 | インタラクティブ・ミニデモ内容 |
| --- | --- | --- |
| `glassmorphism` | Glassmorphism（グラスモーフィズム） | カラフルな背景上で Blur と透過率スライダーを調整し CSS を確認 |
| `skeleton-screen` | Skeleton Screen（スケルトンスクリーン） | 回転スピナーとシマー効果付きスケルトン表示を比較（リプレイ対応） |
| `hierarchy` | Visual Hierarchy（視覚的階層） | 平坦なテキストと、文字サイズ・太さ・コントラストによる階層設計を比較 |
| `empty-state` | Empty State（エンプティステート） | 空白だけの味気ない画面と、案内文＋CTA ボタン付きの空状態を比較 |
| `anti-slop-style` | Anti-AI-Slop & Design Aesthetics（脱 AI スロップ美学） | 紫 AI テンプレート、スイス・ミニマリズム、ネオブルータリズム、ニューモーフィズムを切替比較 |

### 5. `Layout`（レイアウト & 空間設計）
*なぜ重要か：* 窮屈さや読み込み時のガクッとしたズレを防ぎ、あらゆる画面幅で破綻しない空間構成を作れます。

| `demo_type` | 用語 | インタラクティブ・ミニデモ内容 |
| --- | --- | --- |
| `whitespace` | Whitespace（余白・ホワイトスペース） | 余白スライダー（`4–24px`）を動かし、過密さと余裕のある見た目を体感 |
| `bento-grid` | Bento Grid（ベントーグリッド） | 単調な1列リストと、大小のカードを美しく組み合わせた Bento 配列を切替 |
| `sticky-header` | Sticky Header（追従ヘッダー） | スクロール可能なミニ画面で `static` と `sticky` ナビゲーションを比較 |
| `responsive-layout` | Responsive Layout（レスポンシブレイアウト） | Mobile / Tablet / Desktop 幅を切り替えてカラムの自動折り返しを確認 |
| `masonry-vs-grid` | Masonry vs. Grid & CLS（メイソンリー & CLS 対策） | 等高グリッドと Pinterest 風メイソンリーを切り替え、遅延バナーによる CLS ズレを検証 |

### 6. `Motion & UX`（モーション & UX）
*なぜ重要か：* 味気ないクリックや操作を遮るポップアップを減らし、キーボード操作の快適さとストレスのない体験を実現します。

| `demo_type` | 用語 | インタラクティブ・ミニデモ内容 |
| --- | --- | --- |
| `micro-interaction` | Micro-interaction（マイクロインタラクション） | ボタンやいいねアイコンの弾むフィードバック演出の ON/OFF を体感 |
| `toast-notification` | Toast Notification（トースト通知） | 作業を邪魔せず自動で消える Toast と、操作を止めるモーダルを比較 |
| `modal-vs-drawer` | Modal vs Drawer（モーダル vs ドロワー） | 中央で確認を迫るブロッキングモーダルと、横から開く補助ドロワーを比較 |
| `command-palette` | Command Palette（`Cmd+K` コマンドパレット）& Tooltip/Popover | 検索可能な `Cmd+K` ランチャーと、ホバー Tooltip 対クリック Popover を実体験 |

### 7. `Engineering & Perf`（エンジニアリング & 性能）
*なぜ重要か：* 無駄な API 呼び出しや 1万件リストのスクロール遅延、重複計算によるサーバー負荷を防ぐ堅牢な実装を指定できます。

| `demo_type` | 用語 | インタラクティブ・ミニデモ内容 |
| --- | --- | --- |
| `debounce` | Debounce（デバウンス） | リアルタイム入力や連打テストで生リクエスト数と抑制後の回数を比較 |
| `caching` | Caching（キャッシュ） | 毎回再計算する Cache Miss の遅延と TTL 内の即時応答 Cache Hit を比較 |
| `rate-limiting` | Rate Limiting（レート制限） | 連続アクセスを発生させ、無制限の過負荷と `429` クォータ保護を比較 |
| `virtual-list` | List Virtualization（仮想スクロール） | 10,000 件全描画の重さと、表示領域のみ描画する 60fps ウィンドウ化を比較 |

### 汎用フォールバック（Universal Fallback）

| `demo_type` | 用語 | インタラクティブ・ミニデモ内容 |
| --- | --- | --- |
| `before-after` | *(その他のあらゆる専門用語)* | **元の口語 / 左右比較 / プロ版プロンプト**を切り替え表示（`--demo-config` でカスタマイズ可） |

---

## クイックスタート & インストール

### 1. リポジトリを取得

```bash
git clone https://github.com/Jermen592/speak-to-learn-prompt-skill.git
cd speak-to-learn-prompt-skill
```

### 2. ネイティブ Antigravity プラグイン（推奨）または汎用 Skill として導入

このリポジトリは単一ソースで**プラグイン／スタンドアロン Skill の両対応**です。お使いのツールに合わせて選択できます。

#### 方法 A — ネイティブ Antigravity プラグイン（V9.2 魔導書 MCP App ＋ `log_prompt_term` ツール ＋ 頻度制御 ＋ ワンクリック ON/OFF）

外部依存ゼロのインストーラーを実行すると、Skill・`plugin.json`（`9.2.0`）・**V9.2 ネイティブ Antigravity サイドパネル＆左サイドバー MCP App**（`mcp_config.json` ＋ Python 標準ライブラリ製 `mcp_app_server.py` ＋ 単一ファイルオフラインの**見開きプロンプト魔導書** `ui/mcp_app.html`：`composer`・`dna`・`atlas`・FSRS `quiz` ビュー、72種モックアップ、動的 `visual_spec`、コーチ頻度設定、オフライン `speechSynthesis` TTS、ワンクリックチャット送信）・簡潔な常時ルール（`rules/AGENTS.md`：絶対スクリプトパス自動解決）・ルート配置のメタデータ専用ハンドシェイク＆盲点リマインダー Hook（`hooks.json`）・SVG ロゴを `~/.gemini/config/plugins/speak-to-learn/` にまとめます。

```bash
python3 -B scripts/install_plugin.py --clean-standalone
```

- Antigravity の **右サイドパネル `+` メニュー**や**左サイドバー**から **Speak to Learn** を直接開けるほか、**Customizations / Plugins** 画面からワンクリックで有効・無効化できます（無効化すると MCP App・Skill・ルール・Hook が一括停止します）。
- 主なオプション：`--scope workspace`（`.agents/plugins/speak-to-learn/` へ導入）、`--no-mcp`（ネイティブサイドパネル MCP App をスキップ）、`--no-hooks`（Hook なし）、`--no-rules`、`--status`、`--uninstall`。

#### 方法 B — クロスプラットフォーム独立 Skill（Claude Code / Cursor / Codex / OpenCode / Antigravity 単体）

`speak-to-learn-prompt-skill/` フォルダをお使いのエージェントのスキルディレクトリへコピーまたはシンボリックリンクします。

- **Antigravity（独立 Skill）**：
  - グローバル：`~/.agents/skills/speak-to-learn-prompt-skill/`
  - プロジェクト単位：`<your-project>/.agents/skills/speak-to-learn-prompt-skill/`
- **Claude Code**：
  - グローバル：`~/.claude/skills/speak-to-learn-prompt-skill/`
  - プロジェクト単位：`<your-project>/.claude/skills/speak-to-learn-prompt-skill/`
- **Cursor / Codex / 汎用 Agent Skills**：
  - 共通標準プロジェクトパス：`<your-project>/.agents/skills/speak-to-learn-prompt-skill/`
  - または各ツールのスキルフォルダ（例：`~/.codex/skills/speak-to-learn-prompt-skill/`、`<your-project>/.cursor/skills/speak-to-learn-prompt-skill/`）。
  - **グローバルインストール時のパス注意**：グローバルフォルダ（例：`~/.agents/skills/speak-to-learn-prompt-skill/` や `~/.claude/skills/speak-to-learn-prompt-skill/`）にインストールして別のワークスペースから実行する場合は、`scripts/...` を `<skill-dir>/scripts/...`（`SKILL.md` が置かれているフォルダ）に置き換えてください。

### 3. 6言語ビジュアル・コンパニオンを起動（任意）

**macOS / Linux：**

```bash
python3 scripts/serve_ui.py --open
```

**Windows (PowerShell)：**

```powershell
python scripts/serve_ui.py --open
```

ブラウザで `http://127.0.0.1:8765/` が自動的に開きます（`8765` が使用中の場合は `--strict-port` 指定時を除き後続ポートを自動探索します。IPv6 `[::1]` 同一オリジン接続に対応し、`--obsidian-config <path>` で設定ファイルを指定、`--host 0.0.0.0` で任意に LAN 公開も可能です）。`GET /` には厳格な `Content-Security-Policy` と `X-Frame-Options: DENY` ヘッダーが付与されます。用語がまだ 0 件の状態でも、**インタラクティブ・デモ図鑑 (30+1)**、**口語逆引きファインダー**、または「デモプレビューモード」をすぐに試せ、UI 言語を `EN`、`廣東話`、`简体中文`、`日本語`、`한국어`、`Español` に切り替えられます。

### 4. 手動で最初の用語を記録してみる（任意）

```bash
python scripts/log_vocab.py add \
  --term "Debounce" \
  --term-local "デバウンス" \
  --lang "ja" \
  --category "Engineering & Perf" \
  --spoken "1文字ごとに検索せず、入力が止まって半秒待ってから実行して" \
  --explanation "連続入力中はタイマーをリセットし、操作が止まって一定時間経ってから1回だけ処理を実行する手法。" \
  --prompt-upgrade "検索入力に 400ms の debounce を入れて、連続入力が止まってから API を呼んで。" \
  --demo-type "debounce" \
  --tags "engineering,performance"
```

---

## ライブ音声・エージェント接続を確認する（`doctor` と任意のハートビート Hook）

Antigravity の Live Voice は**2層構造の音声フロー**で動作します。低遅延の音声トーカーが応答を受け、コーディングや Skill を使うターンは背後の **Host Agent**（`<skills>` を読み込む本体）へ引き渡されます。会話の途中で作成した Windows ジャンクションやシンボリックリンクは既存のチャットには反映されないため、導入後は**新しい会話を開始**する（または `~/.gemini/config/skills.json` に登録する）ことで `SKILL.md` が確実に読み込まれます。

1. **読み取り専用の接続診断 `doctor` を実行する**（Web プレイグラウンド上部の **エージェント状態ピル／接続診断モーダル** や **3D デスクトップマスコット** のバッジでも確認できます）：
   ```bash
   python scripts/log_vocab.py doctor
   ```
2. **ひとことでライブ音声接続をテストする** — 次の**音声ハンドシェイクテストフレーズ**をそのままエージェントに話しかけてみてください：
   > 「今どの AI Agent とどの Model に話しかけていますか？`speak-to-learn-prompt-skill` の Voice Mode は接続されていますか？」
   エージェントが Host Agent・Model 名と Voice/Chat モードを日本語で答え、`log_vocab.py ping` を実行して Web UI ピルと 3D マスコットを緑色（`🟢`）に点灯させます。
3. **任意の自動ハートビート Hook（完全オプトイン）**：
   - [../templates/antigravity-hooks.json](../templates/antigravity-hooks.json) を `~/.gemini/config/hooks.json` に導入すると（外部依存ゼロの Python 標準ライブラリ [../scripts/agent_hook.py](../scripts/agent_hook.py) を使用）、`SessionStart`・`PreInvocation`・`Stop` でメタデータのみを自動送信できます（ログ記録時の `--agent` / `--model` / `--mode` 付与にも対応）。
   - **プライバシー保証**：**マイクアクセスゼロ、音声録音ゼロ、キーロガーゼロ、生のプロンプト本文保存ゼロ**——`~/.speak-to-learn/session.json` にはメタデータ（`agent`、`model`、`mode`、ハッシュ化 `session_id`、タイムスタンプ）のみが書き込まれ、Antigravity の `SessionStart` でも期限切れ／未習得の用語 ID と正式英語名のみ（生の発話・PII ゼロ）を注入して自然な復習を促します。

---

## データ保存と Obsidian 連携

個人の学習ログが誤って公開リポジトリへコミットされないよう、語彙データはデフォルトでリポジトリ外に保存されます。

- **デフォルト保存先**：`~/.speak-to-learn/`
  - `~/.speak-to-learn/vocab.json`
  - `~/.speak-to-learn/glossary.md`
- **Obsidian Vault へ直接同期**：環境変数 `SPEAK_TO_LEARN_DATA_DIR` を設定してから起動します。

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

コマンドごとに `--data-dir`、`--json-path`、`--md-path`、`--template` を指定して上書きすることも可能です。

---

## CLI & ローカル REST API リファレンス

### `scripts/log_vocab.py`

```bash
python scripts/log_vocab.py add --term "..." --term-local "..." --lang "ja" --spoken "..." --explanation "..." [--good-prompt]
python scripts/log_vocab.py batch --file - < entries.json
python scripts/log_vocab.py list --category "Prompting" --mastered false [--kind upgrade|good-prompt] --json
python scripts/log_vocab.py toggle-mastered --id debounce
python scripts/log_vocab.py delete --id debounce
python scripts/log_vocab.py render
python scripts/log_vocab.py watch [--once] [--interval 1.5] [--lang <code>]
python scripts/log_vocab.py obsidian-vaults [--json]
python scripts/log_vocab.py obsidian-prefs [--auto-sync true|false] [--vault-dir <path>] [--folder Speak-to-Learn] [--lang <code>] [--json]
python scripts/log_vocab.py export-obsidian [--vault-dir <path>] [--folder Speak-to-Learn] [--id <id>] [--lang <code>] [--include-starter-pack]
python scripts/log_vocab.py recipe-add --term "..." --spoken "..." --prompt "..." [--domain "Prompting"]
python scripts/log_vocab.py recipe-list [--json] [--domain "Prompting"]
python scripts/log_vocab.py recipe-delete --id <id>
```

> **Windows PowerShell 5.1 UTF-8 標準入力メモ**（日本語など非 ASCII 文字を `batch --file -` に渡す場合）：
> ```powershell
> $OutputEncoding = [System.Text.UTF8Encoding]::new($false)
> @'
> [{"term": "Debounce", "term_local": "デバウンス", "lang": "ja", "category": "Engineering & Perf", "demo_type": "debounce", "spoken": "入力が止まって半秒待ってから検索", "explanation": "連続入力中の実行を遅らせ、最後の入力後に1回だけ実行します。"}]
> '@ | python scripts/log_vocab.py batch --file -
> ```

- `watch`：エージェント横のライブプロンプトコーチ——`vocab.json` が変わるたびに、最新用語の「元の口語 ➔ アップグレード版プロンプト ➔ Obsidian へのヒント」を表示します（`--once` で単発スナップショット。待機画面とコーチカードは 6 言語に自動ローカライズされ、`--lang en|zh-HK|zh-CN|ja|ko|es` での明示指定も可能です）。
- `obsidian-vaults`：ローカルで検出された Obsidian Vault を一覧表示します。
- `obsidian-prefs`：任意のローカル Obsidian 自動同期設定（`obsidian_prefs.json`、既定オフ・通信ゼロ）を参照・更新し、新しい記録時に指定 Vault へ自動同期します。
- `export-obsidian`：プラグイン不要のアクティブ・リコール書き出し——用語ごとのノート（ドメインタグを `UI / Visual` ➔ `speak-to-learn/ui-visual` のように正規化し、`spoken_cue`/`next_prompt`/`tldr` YAML プロパティ付きの 3 秒音読カード、余白なしフレームレス compact `/embed` デモ、折りたたみ式フルテンプレート、左右対比の Before/After 表、赤緑カラー分け `Mermaid` パス、応用シナリオ＋穴埋めドリル、Combo 連携リンクを含む）と 6 言語 `Speak-to-Learn MOC.md`、見やすい `Speak-to-Learn Board.canvas`、フラッシュカード `Speak-to-Learn.base` を `<vault>/<folder>` へ出力します。`--vault-dir` 省略時は開いている最初の Vault を使用し、`--id` で単一用語のみ、`--lang` で出力言語を指定、`--include-starter-pack` で 18 個の公式＋コミュニティレシピも書き出します（記録が 0 件でも利用可能）。

- `--lang` には `en`、`zh-HK`、`zh-CN`、`ja`、`ko`、`es` を指定できます。
- `--term-local` に各言語の訳語を保存します（後方互換のため `--term-zh` も利用可能）。

### `scripts/desktop_sprite.py`（V9.2 KuroCat+ キーロガーゼロ・コンパニオン — pip 不要 WPF HUD ＆ Tk フォールバック）

```bash
# Windows（コンソール枠なし — desktop_companion_wpf.ps1 によるネイティブ WPF UI が既定）：
pythonw scripts/desktop_sprite.py [--engine auto|wpf|tk] [--theme spatial|swiss|storybook-day|storybook-night] [--lang <code>] [--start-paused] [--start-hidden] [--auto-hide-sec 25] [--sprite pixelcat|<id>] [--list-sprites]

# macOS / Linux（改良版 Tkinter へ自動フォールバック；Linux で tkinter がない場合：sudo apt install python3-tk）：
python3 scripts/desktop_sprite.py [--theme spatial|swiss|storybook-day|storybook-night] [--lang <code>] [--start-paused] [--auto-hide-sec 25] [--sprite pixelcat|<id>] [--list-sprites]
```

- **KuroCat+ キーロガーゼロ WPF HUD ＋ 改良版 Tk フォールバック**：Windows（`--engine auto|wpf|tk`）では [`../scripts/desktop_companion_wpf.ps1`](../scripts/desktop_companion_wpf.ps1) により Win32 **クリックスルーロック**（`WS_EX_TRANSPARENT`、トレイやクリックで常に解除可能）、**3タブ右クリックメニュー**（`Look` / `Learn` / `System`、`Review Due (N)` 導線付き）、3モード統合コンパクトバブル（**コーチ**・**5秒リコールクイズ**（**Again `[1]` / Good `[2]` / Easy `[3]`** FSRS 評価＆**ゴールドフォイル**枠）・**クイック業界コンパス**で AI マップ用プロンプトを1クリックコピー）、**S/M/L** スケーリング、**エッジピーク（Edge Peek）**、キーボードショートカット、**Storybook Day/Night**・**Spatial Liquid Glass**・**Swiss Monochrome Lab** テーマ、読みやすいモデル名を表示し、macOS / Linux では改良版 Tkinter へ自動フォールバックします。
- ローカル状態（`vocab.json`・一時停止・セッション）だけで切り替わる **4状態ピクセル学者猫**（`assets/sprites/pixelcat/{idle,think,eureka,sleep}.png`）**＋ 38 種の立体造形 3D 透過 `.png` キャラクター**（`128×128` RGBA、絵文字ステッカーなし、カスタム `.png`/`.gif` 対応）と **41 の 6 言語組み込み概念**（初回起動時は OS 言語を自動検出し、`--lang en|zh-HK|zh-CN|ja|ko|es` で上書き可能）、ワンクリック **一時停止／再開（`⏸` / `▶`）**・**自動非表示** 付きで動作します（監視時は既定 `0.35s`、一時停止時はディスク確認 `0` 回）。`--start-hidden` とトレイ格納は **Windows 専用**。**0% キーフック**、マイク・通信・外部フォント/URL・OS 自動起動は一切ありません。

### `scripts/serve_ui.py` REST API エンドポイント

| Method | Endpoint | 用途 |
| --- | --- | --- |
| `GET` | `/` | 単一ファイル・オフライン対応のビジュアル・コンパニオン UI を配信（厳格な `Content-Security-Policy` と `X-Frame-Options: DENY` 付き） |
| `GET` | `/embed` | Obsidian ノート内 `iframe` 向けの読み取り専用単一デモ埋め込みモード（`?demo=<id>&lang=<code>&theme=auto|dark|light&compact=1`）を配信（`/` は引き続き `X-Frame-Options: DENY` で保護） |
| `GET` | `/api/health` | サーバー稼働状態、スキーマバージョン、登録語彙数を返却 |
| `GET` | `/api/session` | ライブ／アイドル状態のエージェントセッション情報と接続診断（Connection Doctor）メタデータを返却 |
| `POST` | `/api/session/ping` | メタデータ専用のエージェントハートビート（`agent`、`model`、`mode`；`Origin` 検証あり）を記録 |
| `GET` | `/api/events` | リアルタイム Server-Sent Events 配信ストリーム（API・ファイル更新後 `< 200ms` で通知） |
| `GET` | `/api/vocab` | 用語 JSON ストア全体、`custom_recipes`、保存先・対応デモメタデータを返却（`sse: true`） |
| `GET` | `/api/atlas` | **12業界用語アトラス**と `domain-jargon.md` を検索（`?q=...&group=...&lang=...`）＋1クリック AI マップ作成プロンプトを返却 |
| `GET` | `/api/dna` | **7ドメイン Prompt DNA** スコア・上位 3 盲点・`due_count`・`gold_foil_count`・習得率を返却 |
| `GET` / `POST` / `DELETE` | `/api/combos`（`/<id>`） | ローカルの **スペルコンポーザー** コンボ（`<data_dir>/combos.json`）を一覧・保存・削除（`Origin` 検証あり） |
| `POST` | `/api/compose` | 用語／レシピ／アトラス ID 2〜3 個＋短いゴールから複合パワープロンプトを生成 |
| `POST` | `/api/srs/review` | **SM-2/FSRS** 評価（`again` / `good` / `easy`）を記録し、復習期限と `gold_foil` を更新 |
| `POST` | `/api/vocab` | 用語の新規登録または重複加算更新（JSON と Markdown を同期。厳格なキー検証で未知キーは `400`） |
| `PATCH` | `/api/vocab/<id>` | `mastered` 状態のトグルまたは明示的な設定（`true` / `false`。未知キーは `400`） |
| `DELETE` | `/api/vocab/<id>` | 指定 ID の用語を削除し `glossary.md` を再生成 |
| `GET` | `/api/custom-recipes` | ローカル `<data_dir>/custom_recipes.json` のカスタムレシピ一覧を取得 |
| `POST` | `/api/custom-recipes` | ローカルのカスタムレシピを保存・更新（未知キーは `400`、`Origin` 検証あり） |
| `DELETE` | `/api/custom-recipes/<id>` | 指定 ID のカスタムレシピを削除（未登録時は `404`、`Origin` 検証あり） |
| `GET` | `/api/obsidian/vaults` | ローカルで検出された Obsidian Vault を一覧表示 |
| `GET` / `POST` | `/api/obsidian/prefs` | 任意のローカル Obsidian 自動同期設定を参照・更新（`auto_sync`、`vault_path`、`folder`、`include_starter_pack`、`lang`。既定はオフ） |
| `POST` | `/api/obsidian/export` | インタラクティブノートと MOC/Canvas/Base（任意で 18 個のスターターレシピや単一 `note` も）を Obsidian Vault へ書き出し（未知キーは `400`） |
| `GET` | `/api/export/markdown` | 最新の `glossary.md` をダウンロード |

- 主な追加オプション：`--obsidian-config <path>`、`--host 0.0.0.0`（任意の LAN 公開）、`--strict-port`、`--no-open`（`http://127.0.0.1` と IPv6 `http://[::1]` の同一オリジン接続に対応）。

---

## プロジェクト構成とソースの透明性

エンドユーザーは **`pip` も `npm` も不要**（同梱のオフライン単一ファイル `ui/mcp_app.html` と `ui/index.html` をそのまま実行）です。MCP App UI のソースを監査・編集したいコントリビューターは [`../mcp-app-src/`](../mcp-app-src/) を参照し、`cd mcp-app-src && npm install && npm run build` でローカル再ビルドできます。

```text
speak-to-learn-prompt-skill/
├── .github/
│   └── workflows/
│       └── official-handbook-radar.yml # クラウド CI 専用の月次公式ハンドブック監視（端末通信ゼロ・403 PR 緩和付き）
├── SKILL.md                      # AI Agent Skill のコア指示と4ステップワークフロー
├── assets/
│   ├── demo.gif                  # 音声記録・visual_spec・ミニデモ・Obsidian 連携アニメーションデモ
│   ├── logo.svg                  # Antigravity プラグインカード用の正方形透過 SVG ロゴ
│   └── sprites/                  # 同梱の立体造形 3D 透過 .png マスコット 38種（128x128 RGBA）
│       └── pixelcat/             # 4状態ピクセル学者猫透過 PNG（idle, think, eureka, sleep）
├── mcp-app-src/                  # ui/mcp_app.html の透明なフロントエンドソース（任意ローカル再ビルド用・実行時依存ゼロ）
│   ├── app.mjs                   # ES モジュール本体（72種モックアップ・動的 visual_spec・コーチ頻度・6言語 UI）
│   ├── build.mjs                 # 相対パス対応単一ファイルバンドラー -> ../ui/mcp_app.html
│   └── package.json              # 開発時専用ビルド設定（node_modules は gitignore 済み）
├── plugin/
│   ├── plugin.json               # ネイティブ Antigravity プラグインマニフェスト（V9.2.0 マニフェスト・ロゴ・プロンプト3件）
│   ├── mcp_config.json           # ネイティブ Antigravity MCP App 設定（サイドパネル＋サイドバー入口）
│   ├── hooks.json                # ルート配置のメタデータ専用ライフサイクル・頻度＆盲点リマインダー Hook（マイク・生テキスト不使用）
│   └── rules/
│       └── AGENTS.md             # プラグイン有効時のみ働く簡潔な常時コーチングルール（log_prompt_term 優先）
├── docs/
│   ├── README.zh-HK.md           # 廣東話 / 繁體中文ドキュメント
│   ├── README.zh-CN.md           # 简体中文ドキュメント
│   ├── README.ja.md              # 日本語ドキュメント
│   ├── README.ko.md              # 한국어ドキュメント
│   └── README.es.md              # Español ドキュメント
├── references/
│   ├── domain-jargon.md          # 多言語の日常表現 ➔ 標準用語・demo_type 対応表（119 語）
│   ├── field-atlas-directory.json # 12業界／36用語アトラス（「専門用語はどこで探すか」、0 外部 URL）
│   ├── human-to-pro-prompts.md   # 日常の話し言葉 ➔ 公式 AI & コミュニティレシピ集（24種）
│   ├── obsidian-playbooks.json   # 6言語アクティブ・リコール Obsidian ノート UI 文字列・コンボ・概念教材
│   ├── official-radar-state.json # クラウド専用公式ハンドブック監視 CI のベースライン状態ファイル
│   ├── real-world-vague-speech.md # 海外フォーラム／YouTube の「言語化しにくい表現」逆引き集（37件）
│   ├── sprite-i18n.json          # モジュール化 6 言語デスクトップコンパニオン文言・41 概念（0 外部 URL）
│   └── starter-recipes-i18n.json # モジュール化 6 言語スターターレシピデータ（0 外部 URL）
├── examples/
│   ├── voice-sessions.md         # 6言語の音声セッション全編デモ（話し言葉 ➔ プロ版プロンプト ➔ ミニデモ）
│   └── sample-vocab.json         # 7ドメイン・6言語を網羅したインポート可能なサンプル用語集
├── scripts/
│   ├── check_official_docs.py    # クラウド CI／メンテナー専用の公式ドキュメント差分チェッカー（HTTPS許可リスト）
│   ├── agent_hook.py             # 外部依存ゼロの Python 標準ライブラリ製メタデータ専用ハートビート・頻度＆盲点 Hook
│   ├── desktop_companion_wpf.ps1 # 純 ASCII・pip 不要 Windows WPF KuroCat+ HUD（透過ロック・3タブ・0フック）
│   ├── desktop_sprite.py         # KuroCat+ デスクトップコンパニオン（4状態ピクセル猫 + 38種3D PNG・ローカル専用）
│   ├── install_plugin.py         # 外部依存ゼロの Antigravity プラグインパッケージャ・パス解決・インストーラー
│   ├── log_vocab.py              # 用語・FSRS・スペル合成・DNA・業界アトラス・カスタムレシピ CLI
│   ├── mcp_app_server.py         # 外部依存ゼロ Python 標準ライブラリ MCP App stdio サーバー（V9.2 魔導書・log_prompt_term・頻度制御）
│   └── serve_ui.py               # 外部依存ゼロのローカル HTTP + SSE サーバー & REST API（/api/compose・/api/dna・/api/srs/review・/api/atlas）
├── templates/
│   ├── antigravity-hooks.json    # 完全オプトインの Antigravity メタデータ専用 Hook テンプレート
│   └── glossary-template.md      # Obsidian 向け Markdown 用語集テンプレート
├── ui/
│   ├── index.html                # 単一ファイル・オフライン 6言語ワークベンチ（V9.2 魔導書・visual_spec・合成・DNA・FSRS・アトラス）
│   └── mcp_app.html              # 事前ビルド済み単一ファイル・オフライン V9.2 見開き魔導書 MCP App（mcp-app-src/ から生成）
├── tests/
│   └── test_log_vocab.py         # 単体テスト・CLI サブプロセス・MCP stdio・HTTP 結合テスト
├── .gitignore
├── CONTRIBUTING.md               # レシピ・用語マッピング・ミニデモ・mcp-app-src・多言語ドキュメント貢献ガイド
├── LICENSE                       # MIT License
└── README.md                     # 英語メインドキュメント
```

---

## テストの実行

```bash
python -B -m unittest discover -s tests -v
```

---

## コントリビューション (Contributing)

各言語での言い回しや新しいミニデモの提案を歓迎します！手順と確認チェックリストは [../CONTRIBUTING.md](../CONTRIBUTING.md) をご覧ください：

1. **口語マッピングとプロンプトレシピの追加**：[../references/domain-jargon.md](../references/domain-jargon.md) や [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) を編集して新しい日常表現を追加します。
2. **専用ミニデモの追加**：`scripts/log_vocab.py`（`SUPPORTED_DEMO_TYPES` / `DEMO_ALIASES`）に ID を登録し、`ui/index.html`（`DEMO_CATALOG` / `DEMO_REGISTRY`）にレンダラを実装して、`SKILL.md`・`references/domain-jargon.md`・`tests/test_log_vocab.py` を更新します。
3. **多言語ドキュメントの改善**：`docs/` 配下の各言語版 README の改善も歓迎です。

---

## ライセンス (License)

本プロジェクトは [MIT License](../LICENSE) のもとで公開されています。
