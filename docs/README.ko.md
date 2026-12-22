[English](../README.md) | [廣東話 (繁體中文)](./README.zh-HK.md) | [简体中文](./README.zh-CN.md) | [日本語](./README.ja.md) | [한국어](./README.ko.md) | [Español](./README.es.md)

![Zero Dependencies](https://img.shields.io/badge/Zero_Dependencies-Pure_Stdlib-10b981?style=flat-square) ![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776ab?style=flat-square&logo=python&logoColor=white) ![6 Languages](https://img.shields.io/badge/Languages-6-6366f1?style=flat-square) ![30+1 Demos](https://img.shields.io/badge/Interactive_Demos-30%2B1-f59e0b?style=flat-square) [![MIT License](https://img.shields.io/badge/License-MIT-0ea5e9?style=flat-square)](../LICENSE)

# Speak to Learn Prompt Skill (`speak-to-learn-prompt-skill`)

> **말하면서 보고 배우는 AI 용어 동반자 + V9.2 프롬프트 마도서 (Learn-as-You-Speak + Prompt Grimoire)** — 6개 언어의 일상적인 말을 **Google Antigravity**, **Anthropic Claude**, **OpenAI**, **Google Gemini** 공식 프롬프트 핸드북, 대표 GitHub 라이브러리, 개발자 커뮤니티 실전 해법에 기반한 프로 프롬프트 및 표준 전문 용어로 정리해 주는 무의존성 오픈소스 AI Agent Skill & 네이티브 Antigravity MCP App입니다 — **30+1개 인터랙티브 미니 데모**, **72종 비주얼 아트보드 + 동적 `demo_config.visual_spec` 렌더러**, **스펠 컴포저 & 콤보**, **7도메인 Prompt DNA 레이더**, **SM-2/FSRS 5초 리콜 & 골드 포일**, **12개 산업 / 36개 용어 아틀라스**, **네이티브 `log_prompt_term` MCP 도구 + 코칭 빈도 제어(`smart`/`every`/`quiet`)**, **오프라인 `speechSynthesis` 발음**, 선택형 **KuroCat+ 데스크톱 컴패니언**을 제공합니다.

![Speak to Learn Demo](../assets/demo.gif)

---

## 브라우저 없이 — AI 답변 바로 아래에서 즉시 만나는 프롬프트 코치

평소 쓰던 AI 에이전트(Antigravity, Claude Code, Cursor, Codex)에게 그냥 말하면 됩니다. 일상 비유로 표현한 개념이 있다면 답변 마지막에 한눈에 들어오는 코칭 카드가 붙고, 용어는 백그라운드에서 조용히 기록됩니다. 서버도, 브라우저 탭도, 설정도 필요 없습니다:

```markdown
---
🎯 **다음에는 이렇게 말해 보세요 (Next Time Say This)**
- **방금 한 말:** "입력을 멈추고 반 초 뒤에 검색해 줘"
- **프로 표현:** `검색 입력 핸들러에 400ms debounce를 걸어서 타이핑이 멈춘 뒤에 검색하게 해줘.`
- **해금한 용어:** **Debounce (디바운스)** → `debounce` 미니 데모로 체험
```

### 마찰 없는 3가지 모드

| 모드 | 얻을 수 있는 것 | 설정 |
| --- | --- | --- |
| **모드 1: 인라인 프롬프트 코치** (*기본*) | 듀얼 모드 코칭: Antigravity·Claude Code·Cursor·Codex 대화 안에서 `🎯 Next Time Say This` 업그레이드 카드(또는 `🌟 Good Prompt Win`)를 붙이고, 네이티브 `log_prompt_term` MCP 도구(또는 CLI)로 조용히 기록하며 **코칭 빈도(`smart` / `every` / `quiet`)**로 알림 피로를 방지합니다. | 없음 — Skill만 설치하고 말하세요 |
| **모드 2: 에이전트 옆 라이브 컴패니언** (*선택*) | 상주 **V9.2 KuroCat+ 키로거 제로 데스크톱 컴패니언**(Windows: `pythonw scripts/desktop_sprite.py`, macOS/Linux: `python3 scripts/desktop_sprite.py`; 네이티브 무의존성 Windows WPF HUD `--engine auto|wpf|tk`, **클릭 투과 잠금**, **3탭 우클릭 메뉴**, **4상태 픽셀 학자 고양이** + **38종** 3D `.png`, 코치 / FSRS 5초 퀴즈 + **골드 포일** / 빠른 분야 나침반 통합 버블, S/M/L 크기, 엣지 피크, `0%` 키 후킹, **Storybook Day/Night** & **Spatial / Swiss** 테마, **41개** 내장 개념, Windows 전용 트레이 숨기기), 분할 터미널 라이브 코치(`watch`), Antigravity **V9.2 펼침형 프롬프트 마도서**(`composer`, `dna`, `atlas`, FSRS `quiz` 뷰 + **72종 비주얼 아트보드** + 동적 `visual_spec` + 투명한 오프라인 커스텀 언어 배지 + 오프라인 TTS), **30+1 미니 데모**·**12개 산업 / 36개 용어 아틀라스**·**구어체 역검색**을 갖춘 6개 언어 웹 워크벤치(`serve_ui.py --open`). | 명령 한 줄 |
| **모드 3: 1클릭 Obsidian 프롬프트 가져오기** | 로컬 Obsidian Vault를 자동 감지(선택형 `obsidian-prefs --auto-sync` 로컬 자동 동기화도 지원, 기본 비활성)해 무플러그인 액티브 리콜 노트(`spoken_cue`/`next_prompt`/`tldr` 속성 포함 3초 말하기 카드, 여백 없는 프레임리스 `/embed` 데모, 접이식 전체 템플릿, 나란한 Before/After 비교표, 빨강/초록 `Mermaid` 경로, 응용 시나리오＋빈칸 채우기 드릴, Combo 연결 링크), 6개 언어 `Speak-to-Learn MOC.md`, 읽기 편한 `Speak-to-Learn Board.canvas`, 플래시카드형 `Speak-to-Learn.base`, **공식+커뮤니티 스타터 레시피 18개**를 작성합니다 — `export-obsidian`, 데스크톱 마스코트, 웹 UI의 **Obsidian으로 가져오기** 모달, 또는 카드별 직접 내보내기 / `obsidian://new`로 실행할 수 있습니다. | 명령 한 줄 또는 한 번 클릭 |

### 플랫폼 및 AI 호스트 지원 매트릭스

| 기능 | Windows | macOS / Linux | Antigravity | Claude Code / Cursor / Codex |
| --- | --- | --- | --- | --- |
| **인라인 프롬프트 코치 + `SKILL.md`** | 완전 지원 | 완전 지원 | 완전(플러그인 또는 Skill) | 완전(독립 Skill) |
| **6개 언어 오프라인 웹 워크벤치(`serve_ui.py`)** | 완전 지원 | 완전 지원 | 완전 지원 | 완전 지원 |
| **1클릭 Obsidian 내보내기(`.md` / `.canvas` / `.base`)** | 완전 지원 | 완전 지원 | 완전 지원 | 완전 지원 |
| **네이티브 사이드 패널 MCP App + `log_prompt_term`** | 완전 지원 | 완전 지원 | 완전(네이티브 플러그인) | CLI 폴백(`log_vocab.py`) |
| **KuroCat+ 데스크톱 컴패니언(`desktop_sprite.py`)** | 네이티브 WPF HUD + 클릭 투과 + 트레이 | 업그레이드 Tkinter(*WPF 투과/Windows 트레이 없음; Linux는 `python3-tk` 필요할 수 있음*) | 완전 지원 | 완전 지원 |

```bash
pythonw scripts/desktop_sprite.py                                  # 모드 2 (Windows; macOS/Linux는 python3): 3D 마스코트
python scripts/log_vocab.py watch                                  # 모드 2: 에이전트 옆 라이브 코치
python scripts/log_vocab.py export-obsidian --include-starter-pack # 모드 3: 노트 + 18개 레시피 가져오기
```

---

## 🔒 프라이버시 및 제로 텔레메트리 보장 (마이크 없음 · 도청 없음 · OS 시작프로그램 등록 없음)

오픈소스 저장소에 올리기 전에 누구나 직접 감사(Audit)할 수 있도록 3가지 원칙을 보장합니다:

1. **마이크·오디오·키 입력·화면 캡처 완전 제로**: Skill, `log_vocab.py watch`, `desktop_sprite.py` 모두 마이크, 오디오 API, 키보드 후킹, 화면 캡처에 **절대** 접근하지 않습니다. 데스크톱 마스코트와 `watch` 모드는 로컬 `~/.speak-to-learn/vocab.json` 파일의 타임스탬프만 `stat()`으로 확인해 읽으며, 음성 인식은 오직 사용자가 쓰는 AI 클라이언트에서 처리됩니다.
2. **외부 네트워크 통신·텔레메트리 제로**: `ui/index.html`은 단일 파일 오프라인 웹페이지로 **외부 `http(s)://` URL이 0개**입니다(선택적 로컬 `obsidian://new` 앱 URI만 사용). `scripts/serve_ui.py`는 `127.0.0.1` 루프백에만 바인딩하며 `Host`, `Origin`, 로컬 전용 내보내기 가드를 강제합니다.
3. **OS 시작프로그램 등록 제로 & 후킹 없는 시스템 트레이 (No OS Startup Persistence)**: Windows 레지스트리 `Run`, macOS LaunchAgent, cron 작업에 절대 등록하지 않습니다. 사용자가 명시적으로 실행할 때만 동작하며, Windows **시스템 트레이 숨기기(`--start-hidden`)**도 순수 표준 라이브러리 `ctypes` 알림 영역 아이콘(`Shell_NotifyIconW`)만 사용합니다(**키보드/마우스 후킹 제로**·마이크 없음). 마스코트에는 원클릭 **일시정지/재개(`⏸` / `▶`, `--start-paused`)**, **자동 숨김(`--auto-hide-sec`)**, 그리고 하단 `🔒 Local vocab.json only · No Mic / No Network / Never Auto-Starts` 안내가 표시됩니다.

---

## 철학 및 비전 (Why We Built This)

**좋은 아이디어가 전문 용어의 장벽에 막혀서는 안 됩니다.** 전 세계 수많은 비개발자 크리에이터, 1인 개발자, 디자이너, PM은 AI로 무엇을 만들고 싶은지 이미 명확히 알고 있습니다. 다만 편안한 일상적인 말로 풀어서 표현할 뿐입니다:

- *"뒤 배경이 살짝 비치는 반투명 간유리 카드처럼 만들어 줘."*
- *"글자를 칠 때마다 검색하지 말고, 입력을 멈추고 반 초 뒤에 검색해 줘."*
- *"형식을 자꾸 무시하니까 예시를 두세 개 보여주고 그대로 쓰게 해 줘."*

**Learn-as-You-Speak + Visual Companion**은 창작의 흐름을 끊고 두꺼운 교재를 공부하지 않아도 자연스럽게 실력이 쌓이도록 설계했습니다. 모호한 구어체 대신 **대화당 단 1~2개의 정확한 전문 용어**만 익혀도 결과는 완전히 달라집니다:

1. **10배 더 정확한 AI 프롬프트**: `Glassmorphism`, `Debounce`, `Few-Shot Prompting`처럼 표준 개념 이름을 쓰면 AI가 첫 번째 시도부터 명확한 명세로 이해합니다.
2. **글로벌 팀과의 원활한 협업**: 비개발자 크리에이터와 다국어 팀 모두가 전 세계 엔지니어·디자이너들이 쓰는 공통 전문 언어를 자연스럽게 구사할 수 있습니다.
3. **흐름을 끊지 않는 시각적 학습**: 에이전트는 먼저 요청한 작업을 완수하고, 일상 표현을 프로 프롬프트와 표준 용어로 조용히 변환한 뒤 **30+1개의 직접 조작하는 미니 데모**로 오래 기억하게 돕습니다.

### 일상 표현 vs 전문가 용어 비교 (다국어 예시)

| 일상 표현 (다국어 예시) | 표준 전문 용어 | `demo_type` | 업그레이드 프롬프트 |
| --- | --- | --- | --- |
| **한국어:** *"AI가 마음대로 지어내지 말고 내가 준 문서부터 찾아보고 답해줘"* | **RAG (Retrieval-Augmented Generation)** | `rag` | `Implement a RAG workflow that retrieves matching chunks and cites sources.` |
| **EN:** *"Give it 2–3 examples so it copies my exact format"* | **Few-Shot Prompting** | `few-shot-prompting` | `Use few-shot prompting with 3 examples matching this exact schema.` |
| **廣東話:** *"半透明磨砂玻璃咁，透到少少後面啲色"* | **Glassmorphism** | `glassmorphism` | `Style the card with glassmorphism using backdrop-filter blur and a subtle border.` |
| **简体中文:** *"加载的时候先显示几条闪动的灰色占位条，别一直转圈"* | **Skeleton Screen** | `skeleton-screen` | `Replace the spinner with a shimmer skeleton screen matching the card layout.` |
| **日本語:** *"1文字ごとに検索せず、入力が止まって少し待ってから実行して"* | **Debounce** | `debounce` | `Apply a 400ms debounce to the search input handler.` |
| **Español:** *"Al guardar, muestra un aviso pequeño que desaparezca solo sin bloquear la pantalla"* | **Toast Notification** | `toast-notification` | `Use a non-blocking auto-dismissing toast notification for save feedback.` |

---

## 주요 기능

- **일상 말투 ➔ 공식 & 커뮤니티 프롬프트 플레이북**: 자연스러운 음성 요청과 바이브 코딩 불만 표현을 **Google Antigravity**, **Anthropic Claude**, **OpenAI**, **Google Gemini** 공식 핸드북, 인기 GitHub 라이브러리(`dair-ai/Prompt-Engineering-Guide`, `f/prompts.chat`, `danielmiessler/fabric`, `x1xhlol/system-prompts-and-models-of-ai-tools`), 글로벌 개발자 커뮤니티 해법에 맞춘 명령으로 변환합니다 — [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) 및 [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md) 참고.
- **V9.2 프롬프트 마도서 & 개인 Prompt 슈퍼파워 업그레이드**:
  - **72종 비주얼 아트보드 + 동적 `demo_config.visual_spec` 엔진**: 내장 개념마다 실제 UI 목업을 렌더링하며, 새로운 개념도 선언형 `demo_config.visual_spec`(`ui-card`, `layout-grid`, `flow-diagram`, `slider-lab`, `metric-compare`)을 전달하면 코드 수정 없이 플러그인과 웹에서 인터랙티브 카드로 즉시 표시됩니다.
  - **네이티브 `log_prompt_term` MCP 도구 + 코칭 빈도 제어**: Antigravity에서 구조화된 JSON으로 직접 기록해 셸 이스케이프 오류와 타 워크스페이스 경로 문제를 없앴으며, 플러그인 설정에서 `smart`(기본) / `every` / `quiet` 코칭 빈도를 조절하고 오프라인 번역이 없는 커스텀 항목에는 `커스텀 오프라인(원문 언어)` 배지를 투명하게 표시합니다.
  - **스펠 컴포저 & 콤보(`view: "composer"`)**: 수집한 마도서 카드 2~3개 또는 4종 스타터 콤보(`safe-refactor-trio`, `anti-slop-ui-pack`, `truth-seeker-review`, `cinematic-visual-kit`)에 짧은 목표를 더해 복합 파워 프롬프트를 즉시 합성합니다(`POST /api/compose`, `GET/POST/DELETE /api/combos`, MCP `app_compose_spell` / `app_save_combo` / `app_delete_combo`, 로컬 `combos.json` 저장).
  - **7도메인 Prompt DNA 레이더 & 세션 간 기억 Hook(`view: "dna"`)**: 인라인 7축 칠각형 SVG 레이더(`GET /api/dna`)로 약한 도메인과 상위 3개 기한 도래/미숙달 블라인드 스폿을 보여줍니다. `agent_hook.py` `SessionStart`는 **순수 메타데이터**(용어 ID와 표준 영문명만, 원본 발화·PII 제로)만 전달해 다음 대화에서도 자연스럽게 복습을 유도합니다.
  - **무의존성 SM-2/FSRS 간격 반복 & 신화 골드 포일(Gold Foil)**: 마도서 5초 트라이얼, 웹 UI, KuroCat+ WPF 버블에서 **Again `[1]` / Good `[2]` / Easy `[3]`** 3단계 평가를 지원하며(`POST /api/srs/review`, MCP `app_review_srs`), 꾸준히 복습한 카드에 **골드 포일** 테두리와 씰이 해금됩니다.
  - **오프라인 `speechSynthesis` 영어 발음 TTS**: 마도서 카드, 5초 테스트 정답, 아틀라스 항목에 브라우저 내장 `window.speechSynthesis` 기반 발음 버튼을 제공합니다(미지원 환경에서는 안전하게 무시, 마이크·외부 네트워크 제로).
- **펼침형 픽셀 스토리북 마도서(Open-Book Prompt Grimoire) + 12개 산업 / 36개 용어 아틀라스(Field Atlas)**: 가죽 장정 양면 **프롬프트 마도서**에 프로 프롬프트를 수집하고(컬러 북마크 탭, RPG 레벨 & 픽셀 XP 바, 수집/고정/숙달 카드, `storybook-day` 양피지 & `storybook-night` 심야 서재 테마), **12개 산업 / 36개 대표 용어 아틀라스**(`references/field-atlas-directory.json`의 `tech`, `creative`, `pro` 3개 그룹 — "전문 용어를 어디서 찾을까" 안내 + 무료 권위 용어집, 원클릭 마도서 수집, `GET /api/atlas`·MCP `view: "atlas"` 기반 **원클릭 AI 분야 매핑 프롬프트**)를 탐색할 수 있습니다.
- **서드파티 의존성 제로 + 멀티 테마 디자인 시스템**: 순수 Python 3.9+ 표준 라이브러리 + 단일 파일 오프라인 HTML/CSS/JS(`npm install`, `pip install`, 외부 폰트·CDN 불필요). 웹 워크벤치, 네이티브 MCP App 마도서, KuroCat+ 컴패니언 모두 **Storybook Day / Night**, **Spatial Liquid Glass**(다크 반투명 글라스 + 오로라 틸), **Swiss Monochrome Lab**(정밀 화이트 + 코발트) 테마를 지원하며, 네이티브 MCP App 마도서는 **Storybook Minimal**도 함께 제공합니다.
- **작업 우선, 듀얼 모드 코칭**: 코드·UI·프롬프트 작업을 먼저 완벽히 끝내고 빠르게 기록한 뒤, 응답 하단에 `🎯 Next Time Say This` 업그레이드 카드(영어 전문 용어·슬래시 커맨드·XML 태그가 녹아든 **모국어 구어체**) 또는 훌륭한 지시를 냈을 때 **`🌟 Good Prompt Win`**(`--good-prompt` / `--kind good-prompt`) 칭찬 카드를 덧붙여 좋은 습관까지 저장합니다.
- **7대 표준 도메인, 30+1 인터랙티브 미니 데모 & 구어체 역검색 파인더**: "이걸 뭐라고 부르지?"를 6개 언어 일상 표현(예: "보라색 AI 템플릿", "버튼 누를 때 밀림", "1만 행 렉")으로 바로 찾고, `Cmd+K` 커맨드 팔레트, CLS 레이아웃 시프트, 가상 스크롤, 디자인 미학 비교를 직접 체험할 수 있습니다.
- **6개 언어 비주얼 컴패니언 + 글로벌 언어 일관성 보장**: 대시보드 UI를 `EN`, `廣東話`, `简体中文`, `日本語`, `한국어`, `Español`로 즉시 전환할 수 있으며, 채팅 코칭, **30개 인터랙티브 데모**, **18개 스타터 레시피**(+ 커스텀 레시피), **구어체 역검색 파인더**, **41개 데스크톱 마스코트 개념**, Obsidian 내보내기/폴백 URI까지 모든 설명과 `Next Time Say This` 프롬프트가 선택한 언어에 엄격히 일치합니다(타 언어 혼입 제로). 원클릭 **`[원문 보기]` (`[Show original]`)** 토글과 음성 대화 시 핵심 학습 요약 제공을 보장합니다.
- **실시간 SSE 자동 재연결, 선택형 Obsidian 자동 동기화 & 코드 수정 없는 확장성**: 웹 UI는 **실시간 Server-Sent Events(`GET /api/events`)**로 `< 200ms` 이내 즉시 새로고침되며 끊김 시 **`1s/2s/4s` 자동 재연결**을 지원합니다(외부 네트워크 요청 `0`). 데스크톱 마스코트는 감시 중 기본 **`0.35s`** 간격(일시정지 시 디스크 확인 `0`회)으로 동작하며, **선택형 로컬 Obsidian 자동 동기화**(`obsidian_prefs.json`, 기본 비활성, 네트워크 `0`)를 지원합니다. 차세대 모델용 새 프롬프트 기법은 로컬 `~/.speak-to-learn/custom_recipes.json`(`recipe-add` CLI 및 UI 커스텀 레시피 빌더)에 저장할 수 있고, **클라우드 CI 전용 월간 공식 핸드북 레이더**(`.github/workflows/official-handbook-radar.yml`)는 사용자 기기를 100% 오프라인으로 유지한 채 공식 문서 변경사항만 추적합니다.
- **대화 간 자동 중복 제거 및 누적**: 같은 개념을 다시 접하면 횟수를 누적하고, 과거의 다양한 구어체 표현과 타임라인, `mastered`(숙달 여부) 상태를 보존합니다.
- **Obsidian 즉시 연동 및 기본 프라이버시 보호**: 개인 학습 기록은 프로젝트 Git 저장소 바깥인 `~/.speak-to-learn/`에 저장되며 `vocab.json`과 `glossary.md`를 원자적으로 동기화합니다.

---

## 일상 말투 ➔ 공식 프롬프트 & Antigravity 플레이북

대부분의 사용자는 AI에게 *"맞장구만 치지 말고 허점을 짚어줘"*, *"버튼 하나 고치랬더니 다른 파일 망가뜨리지 마"*, *"인사말 빼고 깔끔한 JSON만 내놔"*처럼 자연스러운 일상 말투로 지시합니다. `speak-to-learn-prompt-skill`은 UI/UX·엔지니어링 용어 기록에 더해 **119 다국어 매핑**, **37개 실제 포럼 모호 표현 패턴**, **24개 레시피**(스타터 팩 18종 포함: 공식 12종 + 커뮤니티 바이브 코딩 구조 6종)를 담은 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) 및 [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md)를 활용합니다:

- **4대 공식 AI 프롬프트 핸드북**:
  - **Google Antigravity**: 네이티브 슬래시 커맨드(`/plan`, `/goal`, `/grill-me`, `/compact`, `/learn`, `/schedule`), Skills, Rules, Subagents, Workflows.
  - **Anthropic Claude**: XML 태그 분리(`<instructions>`, `<document>`), 시스템 프롬프트 프레이밍, Few-Shot 예시, Assistant Prefilling, Scratchpad 사고, Prompt Chaining.
  - **OpenAI**: 명확한 구분자(Delimiters), System/Developer 지시 계층, 긍정 지시문(Affirmative Directives), 엄격한 Structured Outputs, 추론 / Chain-of-Thought, 그라운딩.
  - **Google Gemini**: PTCF 프레임워크(*Persona – Task – Context – Format*), 멀티모달 그라운딩, Temperature/Top-P 제어, 반복 교정 피드백.
- **상위 4개 GitHub 프롬프트 엔지니어링 라이브러리**:
  - `dair-ai/Prompt-Engineering-Guide` — Chain-of-Thought, Tree of Thoughts, Self-Consistency, ReAct, Reflexion, PAL, Meta-Prompting, Generated Knowledge.
  - `f/prompts.chat` — 검증된 전문가 역할 및 페르소나 프롬프트 템플릿.
  - `danielmiessler/fabric` — 추출·요약·비평에 특화된 모듈형 단일 목적 프롬프트 패턴.
  - `x1xhlol/system-prompts-and-models-of-ai-tools` — 실제 AI 코딩 에이전트 시스템 프롬프트 구조와 도구 호출 가드레일.

| 일상 음성 표현 | 공식 핸드북 / 라이브러리 기법 | 프로 프롬프트 / Antigravity 업그레이드 |
| --- | --- | --- |
| *"무작정 코드부터 짜지 말고 먼저 질문하고 단계별 계획부터 잡아 줘."* | **Google Antigravity** (`/grill-me`, `/plan`) | `/grill-me`로 핵심 설계 결정을 맞춘 뒤 `/plan`으로 구현 순서를 정리합니다. |
| *"붙여 넣은 글이랑 내 지시사항이 뒤섞이지 않게 구분해 줘."* | **Anthropic Claude** (XML 태그 분리) | 원문 데이터는 `<document>...</document>`로 감싸 `<instructions>`와 분리합니다. |
| *"잡담이나 서론 빼고 매번 내 스키마에 맞는 유효한 JSON만 출력해."* | **OpenAI** (Structured Outputs + 긍정 지시문) | 지정한 JSON Schema에 부합하는 유효한 JSON 객체만 단독 출력하도록 명시합니다. |
| *"어떤 전문가 역할인지, 할 일, 배경 맥락, 출력 양식을 딱 부러지게 정해 줘."* | **Google Gemini** (PTCF 프레임워크) | **Persona**, **Task**, **Context**, **Format** 4요소를 구조화해 지정합니다. |
| *"여러 선택지를 비교·자가 검증하거나 재사용 가능한 패턴을 적용해 줘."* | **GitHub 라이브러리** (`dair-ai/Prompt-Engineering-Guide`, `f/prompts.chat`, `danielmiessler/fabric`, `x1xhlol/system-prompts-and-models-of-ai-tools`) | Tree-of-Thoughts / ReAct 검증, 페르소나 템플릿, 모듈형 시스템 스캐폴딩을 조합합니다. |

👉 전체 24개 변환 레시피와 제공사별 치트시트는 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md), 글로벌 커뮤니티의 "표현하기 어려운 불만" 37선은 [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md)에서 확인할 수 있습니다.

---

## Learn-as-You-Speak 아키텍처

```text
  어떤 언어로든 일상 표현으로 요청 (EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español)
  "반투명 간유리 카드로 만들고, 입력을 멈추고 반 초 뒤에 검색되게 해줘"
                │
                ▼
  AI Agent (SKILL.md + domain-jargon.md + human-to-pro-prompts.md + real-world-vague-speech.md 기반 동작)
  ├─ 1. 일상 말투를 공식·커뮤니티 패턴으로 변환하며 사용자의 핵심 작업을 먼저 완수
  ├─ 2. 핵심 레버리지 용어 0~2개를 추출해 31개 표준 demo_type ID 중 하나(30 + 1)에 매핑
  ├─ 3. 네이티브 MCP 도구 `log_prompt_term`(또는 CLI `log_vocab.py add`)로 조용히 기록:
  │       ├──► ~/.speak-to-learn/vocab.json   (구조화된 JSON, 중복 제거 + visual_spec + FSRS 상태 저장)
  │       └──► ~/.speak-to-learn/glossary.md  (Obsidian 친화형 Markdown 용어집)
  └─ 4. 코칭 빈도(`smart`/`every`/`quiet`)에 맞춰 `🎯 Next Time Say This` 업그레이드 카드 덧붙이기
                │
                ▼
  V9.2 펼침형 마도서 (네이티브 MCP App + 6개 언어 웹 UI) · KuroCat+ 컴패니언 (`0.35s` 로컬 감시)
  └─ 실시간 SSE `< 200ms` 푸시 (4초 폴백 폴링) · EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español 전환
     72종 아트보드 + 동적 visual_spec · 스펠 컴포저 & 4종 콤보 · 7도메인 DNA 레이더 · FSRS 5초 리콜 + 골드 포일
     12개 산업 아틀라스 · 30+1개 미니 데모 체험 · 18개 스타터 레시피 복사 · 1클릭 Obsidian 동기화
```

---

## 5분 실습 튜토리얼 (5-Minute Hands-On Tutorial)

5분 안에 **Learn-as-You-Speak + Visual Companion** 전체 흐름을 직접 체험해 보세요:

1. **1분 차 — 자연스러운 일상 말투로 AI와 대화 시작**
   사용 중인 AI 에이전트(Antigravity, Claude Code, Cursor, Codex)에게 편한 말투로 요청합니다:
   > *"반투명 간유리 스타일 검색 카드를 만들고, 입력을 멈추고 반 초 뒤에 검색한 뒤 깔끔한 JSON으로 반환해 줘."*
   에이전트는 먼저 코드를 완성하고 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md)의 공식 패턴을 적용한 다음, 응답 하단에 2~4줄의 학습 요약을 덧붙입니다.
2. **2분 차 — JSON & Obsidian Markdown 자동 백그라운드 기록**
   내부적으로 `scripts/log_vocab.py`가 조용히 실행되어 `Glassmorphism`, `Debounce` 등의 용어를 중복 없이 `~/.speak-to-learn/vocab.json`과 `~/.speak-to-learn/glossary.md`에 저장합니다(프로젝트 Git 저장소는 깔끔하게 유지됩니다).
3. **3~4분 차 — 구어체 역검색 파인더 & 30+1개 실시간 인터랙티브 미니 데모 체험**
   로컬 비주얼 컴패니언을 실행합니다(Windows는 `pythonw scripts/desktop_sprite.py`, macOS/Linux는 `python3 scripts/desktop_sprite.py`로 선택형 **3D 데스크톱 마스코트**도 띄울 수 있습니다):
   ```bash
   python scripts/serve_ui.py --open
   ```
   `http://127.0.0.1:8765/`에 접속해 `EN`, `廣東話`, `简体中文`, `日本語`, `한국어`, `Español`을 전환하며 **구어체 역검색 파인더**(예: "보라색 AI 슬롭", "버튼 밀림", "1만 행 렉")를 검색해 보고 **30+1개 라이브 미니 데모**와 **18개 공식+커뮤니티 레시피**를 체험하세요.
4. **5분 차 — Obsidian Vault와 바로 동기화**
   `SPEAK_TO_LEARN_DATA_DIR`을 Obsidian 볼트 폴더로 지정합니다:
   ```bash
   export SPEAK_TO_LEARN_DATA_DIR="/path/to/ObsidianVault/AI-Glossary"
   python scripts/serve_ui.py --open
   ```
   설정 없이 끝내고 싶다면, 명령 한 줄로 로컬 Vault를 자동 감지해 **공식+커뮤니티 프롬프트 레시피 18개**와 함께 가져올 수 있습니다(웹 플레이그라운드의 **Obsidian으로 가져오기** 버튼도 가능):
   ```bash
   python scripts/log_vocab.py export-obsidian --include-starter-pack
   ```
   이제 모든 대화가 자동으로 나만의 검색 가능한 지식 그래프로 축적됩니다.

> 👉 먼저 맛보기를 원하시나요? [../examples/voice-sessions.md](../examples/voice-sessions.md)에서 6개 언어의 실제 음성 대화 시나리오를 확인하거나, `python scripts/log_vocab.py batch --file examples/sample-vocab.json`으로 준비된 [../examples/sample-vocab.json](../examples/sample-vocab.json)을 가져오세요.

---

## 7대 학습 도메인 & 30+1 인터랙티브 미니 데모

기록된 모든 개념은 **7대 표준 도메인**에 속하며, **31개의 표준 `demo_type` ID**(전용 인터랙티브 데모 30종 + 범용 폴백 1종) 중 하나와 연결됩니다.

### 1. `Prompting` (프롬프팅)
*왜 중요한가요?* 감에 의존한 대화를 벗어나 추론 깊이, 출력 형식 일관성, 객관적 검증, 창의성 수준을 제어할 수 있습니다.

| `demo_type` | 개념 | 인터랙티브 미니 데모 내용 |
| --- | --- | --- |
| `few-shot-prompting` | Few-Shot Prompting (소수 예시 프롬프팅) | 0-Shot / 1-Shot / 3-Shot을 전환하며 출력 형식 안정성 비교 |
| `chain-of-thought` | Chain-of-Thought (사고의 연쇄) | 바로 답을 추측하는 방식 vs 단계별 중간 추론의 정확도 비교 |
| `system-prompt` | System Prompt (시스템 프롬프트) | 동일한 사용자 입력에 서로 다른 페르소나와 엄격한 출력 규칙 적용 |
| `temperature` | Temperature (온도 파라미터) | `0.0–1.2` 슬라이더를 움직여 토큰 확률 분포 막대와 출력 변화 확인 |
| `structured-output` | Structured Output (구조화된 출력) | 자유 서술문, 엄격한 JSON Schema, Markdown 표 출력 전환 |
| `anti-sycophancy` | Anti-Sycophancy (아첨 억제 / 레드팀 비평) | 무조건 맞장구치는 응답 vs 냉철한 시니어 엔지니어 리뷰 비교 |

### 2. `AI Architecture` (AI 아키텍처)
*왜 중요한가요?* 모델이 앞선 지시를 잊어버리거나 그럴듯한 거짓말을 지어내는 이유, 그리고 외부 문서 검색이 필요한 이유를 이해하게 됩니다.

| `demo_type` | 개념 | 인터랙티브 미니 데모 내용 |
| --- | --- | --- |
| `rag` | RAG (검색 증강 생성) | 문서 청크 검색 기반 답변 + 출처 인용 켜기/끄기와 근거 없는 추측 비교 |
| `context-window` | Context Window (컨텍스트 윈도우) | 토큰 예산이 차오르며 초기 지시문이 컨텍스트에서 밀려나는 과정 시뮬레이션 |
| `hallucination` | Hallucination (환각 현상) | 근거 없는 자신만만한 거짓 답변 vs 출처 검증 및 `"모름"` 가드레일 비교 |

### 3. `Agents & Tools` (에이전트 & 도구 연동)
*왜 중요한가요?* 외부 API를 신뢰성 있게 호출하고 엉뚱한 파일 수정과 악성 명령 주입을 동시에 막는 에이전트 설계 역량을 길러 줍니다.

| `demo_type` | 개념 | 인터랙티브 미니 데모 내용 |
| --- | --- | --- |
| `tool-calling` | Tool Calling (도구 호출) | 일반 텍스트 추측 vs 구조화된 스키마 기반 함수 호출 비교 |
| `prompt-injection` | Prompt Injection (프롬프트 인젝션) | 신뢰할 수 없는 외부 텍스트의 지시 탈취 시도 vs 데이터·지시 격리 방어 테스트 |
| `scope-guard` | Scope Guard & Minimal Diff (변경 범위 잠금) | 무관한 파일 수정 + `// ...` 생략 vs 단일 파일 최소 Diff 비교 |

### 4. `UI / Visual` (UI / 시각 디자인)
*왜 중요한가요?* 정확한 시각 디자인 용어를 사용하면 천편일률적인 보라색 AI 템플릿을 피하고 첫 시안부터 정돈된 UI를 얻을 수 있습니다.

| `demo_type` | 개념 | 인터랙티브 미니 데모 내용 |
| --- | --- | --- |
| `glassmorphism` | Glassmorphism (글래스모피즘) | 다채로운 배경 위에서 Blur 및 투명도 슬라이더를 조절하고 CSS 확인 |
| `skeleton-screen` | Skeleton Screen (스켈레톤 스크린) | 회전 스피너 vs 반짝이는 스켈레톤 플레이스홀더 로딩 비교 (다시 보기 지원) |
| `hierarchy` | Visual Hierarchy (시각적 위계) | 밋밋한 동일 크기 텍스트 vs 뚜렷한 타이포그래피 크기·굵기·대비 위계 전환 |
| `empty-state` | Empty State (빈 상태 화면) | 텅 빈 막막한 화면 vs 안내 문구와 명확한 CTA 버튼이 있는 빈 상태 비교 |
| `anti-slop-style` | Anti-AI-Slop & Design Aesthetics (AI 티 벗기기) | 보라색 AI 슬롭, 스위스 미니멀리즘, 네오 브루탈리즘, 뉴모피즘 실시간 전환 |

### 5. `Layout` (레이아웃)
*왜 중요한가요?* 답답하게 뭉치거나 로딩 중 화면이 덜컥 밀리는 현상을 없애고 모든 기기에 적응하는 구조를 만듭니다.

| `demo_type` | 개념 | 인터랙티브 미니 데모 내용 |
| --- | --- | --- |
| `whitespace` | Whitespace (여백) | 간격 슬라이더(`4–24px`)를 드래그해 빽빽함과 시각적 여유로움의 차이 체감 |
| `bento-grid` | Bento Grid (벤토 그리드) | 평범한 1열 목록 vs 크기 조합이 다채로운 비대칭 벤토 카드 그리드 전환 |
| `sticky-header` | Sticky Header (고정 상단 바) | 실제 스크롤 가능한 미니 뷰포트에서 `static` vs `sticky` 내비게이션 비교 |
| `responsive-layout` | Responsive Layout (반응형 레이아웃) | Mobile / Tablet / Desktop 너비 전환으로 자동 열(Column) 재배치 확인 |
| `masonry-vs-grid` | Masonry vs. Grid & CLS (메이슨리 & 레이아웃 시프트) | 균일 그리드 vs 핀터레스트형 메이슨리 전환 + 지연 배너 CLS 밀림 시뮬레이션 |

### 6. `Motion & UX` (모션 & UX)
*왜 중요한가요?* 맥락을 끊는 갑작스러운 팝업 대신 자연스러운 손맛과 빠른 키보드 커맨드 팔레트를 제공합니다.

| `demo_type` | 개념 | 인터랙티브 미니 데모 내용 |
| --- | --- | --- |
| `micro-interaction` | Micro-interaction (마이크로 인터랙션) | 버튼과 좋아요 아이콘의 탄성 피드백 애니메이션 토글 및 직접 클릭 체험 |
| `toast-notification` | Toast Notification (토스트 알림) | 흐름을 방해하지 않고 사라지는 Toast vs 확인을 강제하는 Modal 비교 |
| `modal-vs-drawer` | Modal vs Drawer (모달 vs 드로어) | 화면 중앙을 잠그는 확인용 Modal vs 옆에서 슬라이드되는 보조 편집 Drawer 비교 |
| `command-palette` | Command Palette (`Cmd+K`) & Tooltip/Popover | 실시간 검색 가능한 `Cmd+K` 팔레트와 호버 Tooltip 대 클릭 Popover 비교 |

### 7. `Engineering & Perf` (엔지니어링 & 성능)
*왜 중요한가요?* 불필요한 중복 요청, 1만 행 리스트의 스크롤 렉, 트래픽 폭주로부터 실제 앱을 지키는 패턴을 적용할 수 있습니다.

| `demo_type` | 개념 | 인터랙티브 미니 데모 내용 |
| --- | --- | --- |
| `debounce` | Debounce (디바운스) | 실시간 타이핑 또는 연속 입력 시뮬레이션으로 원본 호출 횟수와 절감 효과 비교 |
| `caching` | Caching (캐싱) | 매번 다시 계산하는 Cache Miss 지연 vs TTL 기반 즉시 응답 Cache Hit 비교 |
| `rate-limiting` | Rate Limiting (요청 속도 제한) | 연속 요청 폭주 시 무제한 과부하 vs 할당량 기반 `429` 제한 보호 비교 |
| `virtual-list` | List Virtualization (가상 스크롤) | 10,000개 전체 DOM 렌더링 렉 vs 화면에 보이는 행만 마운트하는 60fps 윈도잉 비교 |

### 범용 폴백 데모 (Universal Fallback)

| `demo_type` | 개념 | 인터랙티브 미니 데모 내용 |
| --- | --- | --- |
| `before-after` | *(그 외 모든 전문 용어)* | **원래 말투 / 좌우 비교 / 전문가 프롬프트** 전환 뷰어 (`--demo-config`로 맞춤 설정 가능) |

---

## 빠른 시작 & 글로벌 설치 (Quick Start)

### 1. 저장소 클론

```bash
git clone https://github.com/Jermen592/speak-to-learn-prompt-skill.git
cd speak-to-learn-prompt-skill
```

### 2. 네이티브 Antigravity 플러그인(권장) 또는 범용 Skill로 설치

이 저장소는 단일 소스로 **플러그인 / 독립 Skill 듀얼 모드**를 모두 지원합니다.

#### 방법 A — 네이티브 Antigravity 플러그인 (V9.2 마도서 MCP App + `log_prompt_term` 도구 + 코칭 빈도 + 원클릭 ON/OFF)

무의존성 설치 스크립트를 실행하면 Skill, `plugin.json`(`9.2.0`), **V9.2 네이티브 Antigravity 사이드 패널 및 좌측 사이드바 MCP App**(`mcp_config.json` + 순수 표준 라이브러리 `mcp_app_server.py` + 단일 파일 오프라인 **펼침형 프롬프트 마도서** `ui/mcp_app.html`: `composer`, `dna`, `atlas`, FSRS `quiz` 뷰, 72종 비주얼 아트보드, 동적 `visual_spec`, 코칭 빈도, 오프라인 `speechSynthesis` TTS, 원클릭 채팅 전송), 간결한 상시 규칙(`rules/AGENTS.md`: 설치 스크립트 절대 경로 자동 해석), 루트 메타데이터 전용 핸드셰이크 & 블라인드 스폿 Hook(`hooks.json`), SVG 로고를 `~/.gemini/config/plugins/speak-to-learn/`에 깔끔하게 패키징합니다:

```bash
python3 -B scripts/install_plugin.py --clean-standalone
```

- Antigravity **우측 사이드 패널 `+` 메뉴** 또는 **좌측 사이드바**에서 **Speak to Learn**을 바로 열 수 있으며, **Customizations / Plugins** 화면에서 언제든 원클릭으로 켜고 끌 수 있습니다(비활성화 시 MCP App·Skill·규칙·Hook이 함께 꺼집니다).
- 선택 옵션: `--scope workspace`(`.agents/plugins/speak-to-learn/`), `--no-mcp`(네이티브 사이드 패널 MCP App 제외), `--no-hooks`(Hook 제외), `--no-rules`, `--status`, `--uninstall`.

#### 방법 B — 크로스플랫폼 독립 Skill (Claude Code / Cursor / Codex / OpenCode / Antigravity 독립 모드)

`speak-to-learn-prompt-skill/` 폴더 전체를 사용하는 AI 에이전트의 스킬 디렉터리에 복사하거나 심볼릭 링크로 연결하세요:

- **Antigravity (독립 Skill)**:
  - 전역: `~/.agents/skills/speak-to-learn-prompt-skill/`
  - 프로젝트별: `<your-project>/.agents/skills/speak-to-learn-prompt-skill/`
- **Claude Code**:
  - 전역: `~/.claude/skills/speak-to-learn-prompt-skill/`
  - 프로젝트별: `<your-project>/.claude/skills/speak-to-learn-prompt-skill/`
- **Cursor / Codex / 범용 Agent Skills**:
  - 표준 프로젝트 경로: `<your-project>/.agents/skills/speak-to-learn-prompt-skill/`
  - 또는 각 도구의 스킬 폴더(예: `~/.codex/skills/speak-to-learn-prompt-skill/`, `<your-project>/.cursor/skills/speak-to-learn-prompt-skill/`).
  - **전역 설치 경로 안내**: 전역 폴더(예: `~/.agents/skills/speak-to-learn-prompt-skill/` 또는 `~/.claude/skills/speak-to-learn-prompt-skill/`)에 설치한 뒤 다른 작업 디렉터리에서 실행할 때는 `scripts/...` 대신 `<skill-dir>/scripts/...`(`SKILL.md`가 위치한 폴더)을 사용하세요.

### 3. 6개 언어 비주얼 컴패니언 실행 (선택)

**macOS / Linux:**

```bash
python3 scripts/serve_ui.py --open
```

**Windows (PowerShell):**

```powershell
python scripts/serve_ui.py --open
```

브라우저에서 `http://127.0.0.1:8765/`가 자동으로 열립니다(`8765` 포트가 사용 중이면 `--strict-port`를 지정하지 않는 한 연속 포트를 자동 탐색하며, IPv6 `[::1]` 동일 출처 요청도 바로 지원되고 `--obsidian-config <path>`로 설정 파일 지정 및 `--host 0.0.0.0`으로 선택적 LAN 개방이 가능합니다). `GET /` 응답에는 엄격한 `Content-Security-Policy` 및 `X-Frame-Options: DENY` 보안 헤더가 적용됩니다. 저장된 용어가 0개여도 **인터랙티브 데모 갤러리 (30+1)**, **구어체 역검색 파인더**, 또는 데모 미리보기 모드로 바로 들어가 `EN`, `廣東話`, `简体中文`, `日本語`, `한국어`, `Español` UI를 자유롭게 체험할 수 있습니다.

### 4. 첫 번째 용어 수동으로 기록해 보기 (선택)

```bash
python scripts/log_vocab.py add \
  --term "RAG" \
  --term-local "검색 증강 생성" \
  --lang "ko" \
  --category "AI Architecture" \
  --spoken "AI가 마음대로 지어내지 말고 내가 준 문서부터 찾아보고 답해줘" \
  --explanation "질문과 관련된 문서 조각을 먼저 검색한 뒤 그 내용을 근거로 답변을 생성해 환각을 줄이는 기법." \
  --prompt-upgrade "관련 문서를 먼저 검색해 출처를 인용하는 RAG 워크플로우로 구현해 줘." \
  --demo-type "rag" \
  --tags "ai,rag"
```

---

## 라이브 음성 / 에이전트 연결 확인 (`doctor` 및 선택형 하트비트 Hook)

Antigravity Live Voice는 **2계층 음성 흐름**으로 동작합니다. 빠른 음성 토커가 응답을 받고, 코딩이나 Skill이 필요한 요청은 `<skills>`를 로드한 하위 **Host Agent**로 전달됩니다. 대화 도중에 만든 Windows 정션이나 심볼릭 링크는 이미 열린 세션에 즉시 반영되지 않으므로, 설치 후에는 **새 대화를 시작**하거나 `~/.gemini/config/skills.json`에 등록해야 `SKILL.md`가 정상 인식됩니다.

1. **읽기 전용 연결 진단 `doctor` 실행** (또는 웹 플레이그라운드 상단의 **에이전트 상태 배지 / 연결 진단 모달**과 **3D 데스크톱 마스코트**의 실시간 배지 확인):
   ```bash
   python scripts/log_vocab.py doctor
   ```
2. **한 문장으로 실시간 음성 연결 테스트** — 아래 **음성 핸드셰이크 테스트 문장**을 에이전트에게 그대로 말해 보세요:
   > "지금 제가 어떤 AI Agent와 어떤 Model에 말하고 있고, `speak-to-learn-prompt-skill`의 Voice Mode가 연결되어 있나요?"
   에이전트가 호스트 Agent·Model 이름과 Voice/Chat 모드를 한국어로 답하고 `log_vocab.py ping`을 실행해 웹 UI 배지와 3D 마스코트에 초록불(`🟢`)을 켭니다.
3. **선택형 자동 하트비트 Hook (완전 옵트인)**:
   - [../templates/antigravity-hooks.json](../templates/antigravity-hooks.json)을 `~/.gemini/config/hooks.json`에 적용하면(무의존성 Python 표준 라이브러리 [../scripts/agent_hook.py](../scripts/agent_hook.py) 사용) `SessionStart`, `PreInvocation`, `Stop`마다 메타데이터 하트비트를 자동 전송합니다(용어 기록 시 `--agent`/`--model`/`--mode` 전달도 지원).
   - **프라이버시 보장**: **마이크 접근 제로, 오디오 녹음 제로, 키로깅 제로, 원본 프롬프트 텍스트 저장 제로** — `~/.speak-to-learn/session.json`에는 메타데이터(`agent`, `model`, `mode`, 해시 처리된 `session_id`, 타임스탬프)만 기록되며, Antigravity `SessionStart`에서도 기한 도래/미숙달 용어 ID와 표준 영문명만(원본 발화·PII 제로) 전달해 자연스러운 복습을 돕습니다.

---

## 데이터 저장 및 Obsidian 연동

개인 학습 기록이 오픈소스 저장소에 실수로 커밋되지 않도록, 모든 용어 파일은 기본적으로 프로젝트 폴더 외부에 저장됩니다:

- **기본 디렉터리**: `~/.speak-to-learn/`
  - `~/.speak-to-learn/vocab.json`
  - `~/.speak-to-learn/glossary.md`
- **Obsidian Vault에 바로 동기화**: `SPEAK_TO_LEARN_DATA_DIR` 환경 변수를 설정하세요:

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

명령 실행 시 `--data-dir`, `--json-path`, `--md-path`, `--template` 옵션으로 경로를 직접 지정할 수도 있습니다.

---

## CLI 및 로컬 REST API 레퍼런스

### `scripts/log_vocab.py`

```bash
python scripts/log_vocab.py add --term "..." --term-local "..." --lang "ko" --spoken "..." --explanation "..." [--good-prompt]
python scripts/log_vocab.py batch --file - < entries.json
python scripts/log_vocab.py list --category "Prompting" --mastered false [--kind upgrade|good-prompt] --json
python scripts/log_vocab.py toggle-mastered --id rag
python scripts/log_vocab.py delete --id rag
python scripts/log_vocab.py render
python scripts/log_vocab.py watch [--once] [--interval 1.5] [--lang <code>]
python scripts/log_vocab.py obsidian-vaults [--json]
python scripts/log_vocab.py obsidian-prefs [--auto-sync true|false] [--vault-dir <path>] [--folder Speak-to-Learn] [--lang <code>] [--json]
python scripts/log_vocab.py export-obsidian [--vault-dir <path>] [--folder Speak-to-Learn] [--id <id>] [--lang <code>] [--include-starter-pack]
python scripts/log_vocab.py recipe-add --term "..." --spoken "..." --prompt "..." [--domain "Prompting"]
python scripts/log_vocab.py recipe-list [--json] [--domain "Prompting"]
python scripts/log_vocab.py recipe-delete --id <id>
```

> **Windows PowerShell 5.1 UTF-8 표준 입력 안내**(`batch --file -`로 한글/비ASCII 입력 시):
> ```powershell
> $OutputEncoding = [System.Text.UTF8Encoding]::new($false)
> @'
> [{"term": "RAG", "term_local": "검색 증강 생성", "lang": "ko", "category": "AI Architecture", "demo_type": "rag", "spoken": "답하기 전에 내 문서부터 찾아보고 대답해 줘", "explanation": "외부 문서를 먼저 검색해 프롬프트 컨텍스트에 넣어 환각을 줄입니다."}]
> '@ | python scripts/log_vocab.py batch --file -
> ```

- `watch`: 에이전트 옆 라이브 프롬프트 코치 — `vocab.json`이 바뀔 때마다 최근 기록된 용어의 "원래 구어체 ➔ 업그레이드 프롬프트 ➔ Obsidian 힌트"를 출력합니다(`--once`는 한 번만 출력; 대기 화면과 코치 카드는 6개 언어로 자동 현지화되며 `--lang en|zh-HK|zh-CN|ja|ko|es`로 지정할 수도 있습니다).
- `obsidian-vaults`: 로컬에서 감지된 Obsidian Vault 목록을 출력합니다.
- `obsidian-prefs`: 선택형 로컬 Obsidian 자동 동기화 설정(`obsidian_prefs.json`, 기본 비활성, 네트워크 `0`)을 조회하거나 켜서 새 용어/승리 프롬프트를 지정 Vault로 자동 동기화합니다.
- `export-obsidian`: 무플러그인 액티브 리콜 내보내기 — 용어마다 노트 1개(도메인 태그를 `UI / Visual` ➔ `speak-to-learn/ui-visual`처럼 깔끔하게 정규화하고 `spoken_cue`/`next_prompt`/`tldr` YAML 속성이 포함된 3초 말하기 카드, 여백 없는 프레임리스 compact `/embed` 데모, 접이식 전체 템플릿, 나란한 Before/After 비교표, 빨강/초록 `Mermaid` 경로, 응용 시나리오＋빈칸 채우기 드릴, Combo 연결 링크 포함)와 6개 언어 `Speak-to-Learn MOC.md`, 읽기 편한 `Speak-to-Learn Board.canvas`, 플래시카드형 `Speak-to-Learn.base`를 `<vault>/<folder>`에 작성합니다. `--vault-dir`를 생략하면 감지된 첫 번째 열린 Vault를 사용하고, `--id`는 단일 용어만, `--lang`으로 노트 언어를 지정하며, `--include-starter-pack`은 공식+커뮤니티 프롬프트 레시피 18개도 함께 작성합니다(기록이 0개여도 사용 가능).

- `--lang`은 `en`, `zh-HK`, `zh-CN`, `ja`, `ko`, `es`를 지원합니다.
- `--term-local`은 현지화된 용어명을 저장합니다(하위 호환성을 위해 `--term-zh`도 계속 지원됩니다).

### `scripts/desktop_sprite.py` (V9.2 KuroCat+ 키로거 제로 컴패니언 — 무설치 WPF HUD & Tk 폴백)

```bash
# Windows (콘솔 창 없음 — desktop_companion_wpf.ps1 네이티브 WPF HUD 기본 사용):
pythonw scripts/desktop_sprite.py [--engine auto|wpf|tk] [--theme spatial|swiss|storybook-day|storybook-night] [--lang <code>] [--start-paused] [--start-hidden] [--auto-hide-sec 25] [--sprite pixelcat|<id>] [--list-sprites]

# macOS / Linux (업그레이드된 Tkinter 자동 폴백; Linux에 tkinter가 없다면 sudo apt install python3-tk):
python3 scripts/desktop_sprite.py [--theme spatial|swiss|storybook-day|storybook-night] [--lang <code>] [--start-paused] [--auto-hide-sec 25] [--sprite pixelcat|<id>] [--list-sprites]
```

- **KuroCat+ 키로거 제로 WPF HUD + 업그레이드된 Tk 폴백**: Windows(`--engine auto|wpf|tk`)에서는 [`../scripts/desktop_companion_wpf.ps1`](../scripts/desktop_companion_wpf.ps1)을 통해 Win32 **클릭 투과 잠금**(`WS_EX_TRANSPARENT`, 트레이/클릭으로 언제든 해제), **3탭 우클릭 메뉴**(`Look` / `Learn` / `System`, `Review Due (N)` 바로가기 포함), 3모드 컴팩트 버블(**코치** · **5초 리콜 퀴즈**(**Again `[1]` / Good `[2]` / Easy `[3]`** FSRS 평가 & **골드 포일** 테두리) · **빠른 분야 나침반** 원클릭 AI 매핑 프롬프트 복사), **S/M/L** 크기 조절, **엣지 피크(Edge Peek)**, 키보드 단축키, **Storybook Day/Night** · **Spatial Liquid Glass** · **Swiss Monochrome Lab** 테마, 읽기 쉬운 모델명을 제공하며 macOS/Linux에서는 업그레이드된 Tkinter로 자동 전환됩니다.
- 로컬 상태(`vocab.json`/일시정지/세션)만으로 전환되는 **4상태 픽셀 학자 고양이**(`assets/sprites/pixelcat/{idle,think,eureka,sleep}.png`) **+ 38종의 입체 조형 3D 투명 `.png` 캐릭터**(`128×128` RGBA, 이모지 스티커 없음, 커스텀 `.png`/`.gif` 지원)와 **41개 6개 언어 내장 개념**(첫 실행 시 OS 언어 자동 감지, `--lang en|zh-HK|zh-CN|ja|ko|es` 재정의 가능), 원클릭 **일시정지/재개(`⏸` / `▶`)**, **자동 숨김**을 제공합니다(활성 감시 기본 `0.35s` 주기, 일시정지 시 디스크 확인 `0`회). `--start-hidden` 및 트레이 숨기기는 **Windows 전용**입니다. **0% 키 후킹**, 마이크·네트워크·외부 폰트/URL·OS 시작 등록이 전혀 없습니다.

### `scripts/serve_ui.py` REST API 엔드포인트

| Method | Endpoint | 설명 |
| --- | --- | --- |
| `GET` | `/` | 단일 파일 오프라인 비주얼 컴패니언 UI 제공 (엄격한 `Content-Security-Policy` 및 `X-Frame-Options: DENY` 포함) |
| `GET` | `/embed` | Obsidian 노트 내 `iframe`용 읽기 전용 단일 데모 임베드 모드(`?demo=<id>&lang=<code>&theme=auto|dark|light&compact=1`) 제공 (`/`는 계속 `X-Frame-Options: DENY`로 보호) |
| `GET` | `/api/health` | 서버 상태, 스키마 버전 및 등록 용어 수 확인 |
| `GET` | `/api/session` | 실시간/대기 에이전트 세션 상태 및 연결 진단(Connection Doctor) 메타데이터 반환 |
| `POST` | `/api/session/ping` | 메타데이터 전용 에이전트 하트비트(`agent`, `model`, `mode`; `Origin` 검증) 기록 |
| `GET` | `/api/events` | 실시간 Server-Sent Events 스트림 (API·파일 변경 후 `< 200ms` 내 즉시 갱신) |
| `GET` | `/api/vocab` | 전체 용어 JSON 스토어, `custom_recipes`, 저장 경로·지원 데모 메타데이터 반환 (`sse: true`) |
| `GET` | `/api/atlas` | **12개 산업 용어 아틀라스**와 `domain-jargon.md` 검색 (`?q=...&group=...&lang=...`) + 원클릭 AI 매핑 프롬프트 반환 |
| `GET` | `/api/dna` | **7도메인 Prompt DNA** 점수, 상위 3개 블라인드 스폿, `due_count`, `gold_foil_count`, 숙달률 반환 |
| `GET` / `POST` / `DELETE` | `/api/combos` (`/<id>`) | 로컬 **스펠 컴포저** 콤보(`<data_dir>/combos.json`) 조회/저장/삭제 (`Origin` 검증) |
| `POST` | `/api/compose` | 용어/레시피/아틀라스 ID 2~3개 + 목표를 복합 파워 프롬프트로 합성 |
| `POST` | `/api/srs/review` | **SM-2/FSRS** 평가(`again` / `good` / `easy`) 기록 및 복습 일정/`gold_foil` 갱신 |
| `POST` | `/api/vocab` | 용어 신규 추가 또는 중복 카운트 누적 (JSON + Markdown 동기화; 알 수 없는 키는 `400` 반환) |
| `PATCH` | `/api/vocab/<id>` | `mastered` 상태 토글 또는 명시적 설정 (`true` / `false`; 알 수 없는 키는 `400` 반환) |
| `DELETE` | `/api/vocab/<id>` | ID로 항목 삭제 및 `glossary.md` 다시 렌더링 |
| `GET` | `/api/custom-recipes` | 로컬 `<data_dir>/custom_recipes.json` 커스텀 프롬프트 레시피 목록 조회 |
| `POST` | `/api/custom-recipes` | 로컬 커스텀 프롬프트 레시피 저장/갱신 (알 수 없는 키 `400`, `Origin` 검증) |
| `DELETE` | `/api/custom-recipes/<id>` | 로컬 커스텀 레시피 삭제 (미존재 시 `404`, `Origin` 검증) |
| `GET` | `/api/obsidian/vaults` | 로컬에서 감지된 Obsidian Vault 목록 |
| `GET` / `POST` | `/api/obsidian/prefs` | 선택형 로컬 Obsidian 자동 동기화 설정 조회/변경 (`auto_sync`, `vault_path`, `folder`, `include_starter_pack`, `lang`; 기본 비활성) |
| `POST` | `/api/obsidian/export` | 인터랙티브 노트와 MOC/Canvas/Base(선택 시 스타터 레시피 18개 또는 단일 `note` 포함)를 Obsidian Vault로 내보내기 (알 수 없는 키 `400` 반환) |
| `GET` | `/api/export/markdown` | 최신 렌더링된 `glossary.md` 다운로드 |

- 주요 선택 플래그: `--obsidian-config <path>`, `--host 0.0.0.0`(선택적 LAN 액세스), `--strict-port`, `--no-open`(`http://127.0.0.1` 및 IPv6 `http://[::1]` 동일 출처 요청 지원).

---

## 프로젝트 구조 및 소스 투명성

일반 사용자는 **`pip`나 `npm` 설치가 전혀 필요 없으며** 사전 빌드된 오프라인 단일 파일 `ui/mcp_app.html`과 `ui/index.html`을 그대로 사용합니다. MCP App 프런트엔드 소스를 감사하거나 수정하려는 기여자는 [`../mcp-app-src/`](../mcp-app-src/)에서 확인하고 `cd mcp-app-src && npm install && npm run build`로 로컬 재빌드할 수 있습니다.

```text
speak-to-learn-prompt-skill/
├── .github/
│   └── workflows/
│       └── official-handbook-radar.yml # 클라우드 CI 전용 월간 공식 핸드북 레이더 (사용자 기기 통신 제로; 403 PR 폴백)
├── SKILL.md                      # AI Agent Skill 핵심 지침 및 4단계 워크플로우
├── assets/
│   ├── demo.gif                  # 음성 기록·visual_spec·미니 데모·Obsidian 동기화 애니메이션 데모
│   ├── logo.svg                  # Antigravity 플러그인 카드용 정사각형 투명 SVG 로고
│   └── sprites/                  # 기본 탑재 입체 조형 3D 투명 .png 마스코트 38종 (128x128 RGBA)
│       └── pixelcat/             # 4상태 픽셀 학자 고양이 투명 PNG (idle, think, eureka, sleep)
├── mcp-app-src/                  # ui/mcp_app.html 투명 오픈소스 프런트엔드 소스 (선택적 로컬 빌드; 런타임 의존성 0)
│   ├── app.mjs                   # ES 모듈 소스 (72종 비주얼 아트보드·동적 visual_spec·코칭 빈도·6개 언어 UI)
│   ├── build.mjs                 # 이식 가능한 상대 경로 단일 파일 오프라인 번들러 -> ../ui/mcp_app.html
│   └── package.json              # 개발 전용 빌드 설정 (node_modules는 gitignore 처리됨)
├── plugin/
│   ├── plugin.json               # 네이티브 Antigravity 플러그인 매니페스트 (V9.2.0 매니페스트·로고·프롬프트 3개)
│   ├── mcp_config.json           # 네이티브 Antigravity MCP App 설정 (사이드 패널 + 사이드바 진입점)
│   ├── hooks.json                # 루트 메타데이터 전용 라이프사이클·빈도 & 블라인드 스폿 Hook (마이크·원문 미수집)
│   └── rules/
│       └── AGENTS.md             # 플러그인 활성화 시 동작하는 초경량 상시 코칭 규칙 (log_prompt_term 우선)
├── docs/
│   ├── README.zh-HK.md           # 廣東話 / 繁體中文 문서
│   ├── README.zh-CN.md           # 简体中文 문서
│   ├── README.ja.md              # 日本語 문서
│   ├── README.ko.md              # 한국어 문서
│   └── README.es.md              # Español 문서
├── references/
│   ├── domain-jargon.md          # 다국어 구어체 ➔ 표준 용어 및 demo_type 매핑 표 (119 용어)
│   ├── field-atlas-directory.json # 12개 산업 / 36개 용어 아틀라스 ("전문 용어를 어디서 찾을까", 0 외부 URL)
│   ├── human-to-pro-prompts.md   # 일상 말투 ➔ 공식 AI & 커뮤니티 레시피집 (24종)
│   ├── obsidian-playbooks.json   # 6개 언어 액티브 리콜 Obsidian 노트 UI 문자열·콤보·개념 플레이북
│   ├── official-radar-state.json # 클라우드 전용 공식 핸드북 레이더 CI 기준 상태 매니페스트
│   ├── real-world-vague-speech.md # 글로벌 포럼·YouTube "설명하기 힘든 표현" 역검색 사전 (37개 패턴)
│   ├── sprite-i18n.json          # 모듈화 6개 언어 데스크톱 컴패니언 문구·41개 개념 (0 외부 URL)
│   └── starter-recipes-i18n.json # 모듈화 6개 언어 스타터 레시피 데이터 (0 외부 URL)
├── examples/
│   ├── voice-sessions.md         # 6개 언어 음성 대화 전체 시연 (일상 말투 ➔ 프로 프롬프트 ➔ 미니 데모)
│   └── sample-vocab.json         # 7대 도메인·6개 언어를 아우르는 가져오기용 샘플 용어집
├── scripts/
│   ├── check_official_docs.py    # 클라우드 CI·관리자 전용 공식 문서 변경 감지기 (허용 목록 HTTPS)
│   ├── agent_hook.py             # 무의존성 Python 표준 라이브러리 메타데이터 하트비트·빈도 & SessionStart Hook
│   ├── desktop_companion_wpf.ps1 # 순수 ASCII 무설치 Windows WPF KuroCat+ HUD (투과 잠금·3탭·0 후킹)
│   ├── desktop_sprite.py         # KuroCat+ 데스크톱 컴패니언 (4상태 픽셀 고양이 + 38종 3D PNG·로컬 전용)
│   ├── install_plugin.py         # 무의존성 Antigravity 플러그인 패키저·경로 해석·설치 및 상태 점검 스크립트
│   ├── log_vocab.py              # 용어·FSRS·스펠 합성·DNA·아틀라스·커스텀 레시피 CLI
│   ├── mcp_app_server.py         # 무의존성 Python 표준 라이브러리 MCP App stdio 서버 (V9.2 마도서·log_prompt_term·코칭 빈도)
│   └── serve_ui.py               # 무의존성 로컬 HTTP + SSE 서버 및 REST API (/api/compose, /api/dna, /api/srs/review, /api/atlas)
├── templates/
│   ├── antigravity-hooks.json    # 완전 옵트인 Antigravity 메타데이터 전용 Hook 템플릿
│   └── glossary-template.md      # Obsidian 친화형 Markdown 용어집 템플릿
├── ui/
│   ├── index.html                # 단일 파일 오프라인 6개 언어 워크벤치 (V9.2 마도서·visual_spec·합성·DNA·FSRS·아틀라스)
│   └── mcp_app.html              # 사전 빌드 단일 파일 오프라인 V9.2 펼침형 마도서 MCP App (mcp-app-src/에서 생성)
├── tests/
│   └── test_log_vocab.py         # 단위 테스트, CLI 서브프로세스, MCP stdio 및 HTTP 통합 테스트
├── .gitignore
├── CONTRIBUTING.md               # 레시피, 용어 매핑, 미니 데모, mcp-app-src 및 다국어 문서 기여 가이드
├── LICENSE                       # MIT License
└── README.md                     # 영어 기본 문서
```

---

## 테스트 실행

```bash
python -B -m unittest discover -s tests -v
```

---

## 기여하기 (Contributing)

다양한 언어의 일상 표현과 새로운 미니 데모 기여를 환영합니다! 전체 절차와 체크리스트는 [../CONTRIBUTING.md](../CONTRIBUTING.md)를 확인하세요:

1. **구어체 매핑 및 프롬프트 레시피 추가**: [../references/domain-jargon.md](../references/domain-jargon.md) 또는 [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md)를 수정해 여러 언어의 자연스러운 일상 표현을 추가하세요.
2. **새로운 미니 데모 추가**: `scripts/log_vocab.py`(`SUPPORTED_DEMO_TYPES` / `DEMO_ALIASES`)에 ID를 등록하고 `ui/index.html`(`DEMO_CATALOG` / `DEMO_REGISTRY`)에 렌더러를 구현한 뒤 `SKILL.md`, `references/domain-jargon.md`, `tests/test_log_vocab.py`를 업데이트하세요.
3. **다국어 문서 개선**: `docs/` 내 번역 개선이나 예시 보강 PR을 언제든 환영합니다.

---

## 라이선스 (License)

이 프로젝트는 [MIT License](../LICENSE)에 따라 배포됩니다.
