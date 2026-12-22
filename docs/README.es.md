[English](../README.md) | [廣東話 (繁體中文)](./README.zh-HK.md) | [简体中文](./README.zh-CN.md) | [日本語](./README.ja.md) | [한국어](./README.ko.md) | [Español](./README.es.md)

![Zero Dependencies](https://img.shields.io/badge/Zero_Dependencies-Pure_Stdlib-10b981?style=flat-square) ![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776ab?style=flat-square&logo=python&logoColor=white) ![6 Languages](https://img.shields.io/badge/Languages-6-6366f1?style=flat-square) ![30+1 Demos](https://img.shields.io/badge/Interactive_Demos-30%2B1-f59e0b?style=flat-square) [![MIT License](https://img.shields.io/badge/License-MIT-0ea5e9?style=flat-square)](../LICENSE)

# Speak to Learn Prompt Skill (`speak-to-learn-prompt-skill`)

> **Aprende mientras hablas + Grimorio V9.2 (Learn-as-You-Speak + Prompt Grimoire)** — Una Skill de código abierto y MCP App nativa para Antigravity sin dependencias que traduce el habla cotidiana en 6 idiomas en **prompts profesionales oficiales y rescates de comunidad** (basados en manuales de **Google Antigravity**, **Anthropic Claude**, **OpenAI**, **Google Gemini**, bibliotecas de GitHub y foros reales) más terminología canónica de IA, UI/UX e ingeniería — acompañada de **30+1 Mini Demos interactivos**, **72 bocetos visuales propios + motor dinámico `demo_config.visual_spec` para conceptos nuevos**, **Spell Composer y Combos**, **Radar Prompt DNA de 7 dominios**, **SM-2/FSRS de 5s con Sello Gold Foil**, **Atlas de 12 Industrias y 36 Términos**, **herramienta MCP nativa `log_prompt_term` + Cadencia de Coaching (`smart`/`every`/`quiet`)**, **TTS offline con `speechSynthesis`** y el compañero opcional **KuroCat+ sin keylogger**.

![Speak to Learn Demo](../assets/demo.gif)

---

## Sin navegador — Coach de prompts en línea justo debajo de cada respuesta de la IA

Abre tu agente de IA (Antigravity, Claude Code, Cursor, Codex) y simplemente habla. Cuando tu frase usa una metáfora cotidiana, la respuesta termina con una tarjeta de coaching fácil de escanear, mientras el término se registra en silencio en segundo plano. Sin servidor, sin pestaña de navegador, sin configuración:

```markdown
---
🎯 **La próxima vez di esto (Next Time Say This)**
- **Dijiste:** *"espera a que deje de escribir antes de buscar"*
- **Di esto:** `Aplica un debounce de 400ms al buscador para que espere a que deje de escribir.`
- **Término desbloqueado:** **Debounce** → pruébalo en el Mini Demo `debounce`
```

### Tres modos sin fricción

| Modo | Qué obtienes | Configuración |
| --- | --- | --- |
| **1. Coach de prompts en línea** *(por defecto)* | Coaching en modo dual dentro de Antigravity, Claude Code, Cursor y Codex: tarjeta `🎯 Next Time Say This` (o elogio `🌟 Good Prompt Win`) + registro silencioso mediante la herramienta MCP nativa `log_prompt_term` (o CLI), con **Cadencia de Coaching** (`smart` / `every` / `quiet`) para evitar fatiga. | Ninguna: instala la Skill y habla |
| **2. Compañero en vivo junto al agente** *(opcional)* | **Compañero KuroCat+ V9.2 sin keylogger** (`pythonw scripts/desktop_sprite.py` en Windows; `python3 scripts/desktop_sprite.py` en macOS/Linux; HUD nativo WPF sin `pip` en Windows con `--engine auto|wpf|tk`, **Bloqueo Click-Through**, **Menú de 3 pestañas**, **Gato Píxel de 4 estados** + **38** mascotas 3D `.png`, burbuja Coach / Quiz FSRS 5s + **Gold Foil** / Brújula de Industrias, tamaño S/M/L, Edge Peek, `0%` hooks de teclado, temas **Storybook Day/Night** y **Spatial / Swiss**, **41** conceptos localizados y bandeja solo en Windows), coach en terminal (`watch`), **Grimorio Abierto V9.2** de Antigravity (vistas `composer`, `dna`, `atlas` y `quiz` FSRS + **72 bocetos visuales** + motor dinámico `visual_spec` + insignia transparente de idioma offline para términos propios + TTS offline) y el Workbench web en 6 idiomas (`serve_ui.py --open`) con **30+1 Mini Demos**, **Atlas de 12 Industrias / 36 Términos** y **Buscador Inverso**. | Un comando |
| **3. Importación a Obsidian en 1 clic** | Detecta tus bóvedas locales de Obsidian (o sincroniza automáticamente en local con `obsidian-prefs --auto-sync`, desactivado por defecto) y escribe notas de recuerdo activo sin plugins (tarjeta Speak-It de 3 segundos con propiedades `spoken_cue`/`next_prompt`/`tldr`, demo `/embed` compacto sin marco, plantilla completa plegable, tabla Before/After lado a lado, rutas `Mermaid` rojo/verde, escenario de transferencia + ejercicio de completar huecos, enlaces Combo), `Speak-to-Learn MOC.md` en 6 idiomas, tablero legible `Speak-to-Learn Board.canvas`, base Flashcards `Speak-to-Learn.base` y **18 recetas oficiales + de comunidad**, mediante `export-obsidian`, el Sprite 3D, el modal web **Importar a Obsidian** o exportación individual / `obsidian://new`. | Un comando o un clic |

### Matriz de soporte de plataformas y clientes de IA

| Capacidad | Windows | macOS / Linux | Antigravity | Claude Code / Cursor / Codex |
| --- | --- | --- | --- | --- |
| **Coach de prompts en línea + `SKILL.md`** | Completo | Completo | Completo (Plugin o Skill) | Completo (Skill independiente) |
| **Workbench web offline en 6 idiomas (`serve_ui.py`)** | Completo | Completo | Completo | Completo |
| **Exportación a Obsidian en 1 clic (`.md` / `.canvas` / `.base`)** | Completo | Completo | Completo | Completo |
| **MCP App nativa en Panel Lateral + herramienta `log_prompt_term`** | Completo | Completo | Completo (Plugin nativo) | Respaldo CLI (`log_vocab.py`) |
| **Compañero KuroCat+ (`desktop_sprite.py`)** | HUD WPF nativo + Click-Through + Bandeja | Tkinter mejorado *(sin Click-Through WPF ni bandeja de Windows; Linux puede requerir `python3-tk`)* | Completo | Completo |

```bash
pythonw scripts/desktop_sprite.py                                  # Modo 2 (Windows; python3 en macOS/Linux): Sprite 3D
python scripts/log_vocab.py watch                                  # Modo 2: coach en vivo junto al agente
python scripts/log_vocab.py export-obsidian --include-starter-pack # Modo 3: importar notas + 18 recetas
```

---

## 🔒 Garantía de Privacidad y Cero Telemetría (Sin micrófono · Sin escucha · Sin arranque del SO)

Diseñado para auditarse línea por línea antes de ejecutarse:

1. **Cero captura de micrófono, audio, teclado o pantalla**: Ni la Skill, ni `log_vocab.py watch`, ni `desktop_sprite.py` acceden jamás a micrófonos, flujos de audio, ganchos de teclado o píxeles de pantalla. El Sprite y el modo `watch` solo ejecutan `stat()` y leen marcas de tiempo locales de `~/.speak-to-learn/vocab.json`; cualquier dictado por voz ocurre únicamente en tu propio cliente de IA.
2. **Cero conexiones salientes ni telemetría**: `ui/index.html` es un archivo offline único con **0 URLs externas `http(s)://`** (solo URIs locales opcionales `obsidian://new`). `scripts/serve_ui.py` escucha exclusivamente en `127.0.0.1` con guardas de `Host`, `Origin` y exportación local.
3. **Cero persistencia en el arranque del sistema y bandeja sin ganchos**: Nunca escribe en el Registro de Windows (`Run`), macOS LaunchAgents ni trabajos cron — solo se ejecuta cuando tú lo lanzas; el modo **Ocultar en bandeja del sistema (`--start-hidden`)** usa únicamente un icono estándar `ctypes` del área de notificación (`Shell_NotifyIconW`, **0 ganchos de teclado/ratón**, 0 micrófono), junto con **Pausa / Reanudar en 1 clic (`⏸` / `▶`, `--start-paused`)**, **Auto-Ocultado (`--auto-hide-sec`)** y la etiqueta visible `🔒 Local vocab.json only · No Mic / No Network / Never Auto-Starts`.

---

## Filosofía y Visión ("Por qué lo construimos")

**Las grandes ideas no deberían frenarse por culpa de la jerga técnica.** Millones de creadores no técnicos, *indie makers*, diseñadores y PMs de todo el mundo ya saben *qué* quieren lograr con una IA; simplemente lo describen con habla cotidiana:

- *"Haz que la tarjeta parezca vidrio esmerilado semitransparente para que se vea un poco el fondo."*
- *"No busques en cada tecla que pulso; espera medio segundo después de que deje de escribir."*
- *"Dale dos o tres ejemplos para que deje de ignorar mi formato."*

Creamos **Learn-as-You-Speak + Visual Companion** para que nunca tengas que pausar tu trabajo creativo para estudiar un manual. Cuando las frases son vagas, la IA adivina y produce diseños inestables o formatos rotos. Dominar **1 o 2 términos técnicos exactos por conversación** cambia todo:

1. **Prompts 10× más precisos**: Nombrar el concepto canónico (`Glassmorphism`, `Debounce`, `Few-Shot Prompting`) entrega a la IA una especificación inequívoca desde el primer intento.
2. **Fluidez global entre equipos**: Creadores no técnicos y equipos multilingües adquieren el mismo vocabulario preciso que usan ingenieros y diseñadores en todo el mundo.
3. **Retención visual sin fricción**: El agente resuelve tu tarea primero, traduce tu habla cotidiana en prompts profesionales y términos canónicos, y te deja **jugar con 30+1 Mini Demos interactivos** para recordarlo visualmente.

### Del habla cotidiana al vocabulario profesional (ejemplos multilingües)

| Habla cotidiana (ejemplos multilingües) | Término canónico | `demo_type` | Prompt mejorado (Pro) |
| --- | --- | --- | --- |
| **Español:** *"Al guardar, muestra un aviso pequeño que desaparezca solo sin bloquear la pantalla"* | **Toast Notification** | `toast-notification` | `Use a non-blocking auto-dismissing toast notification for save feedback.` |
| **EN:** *"Give it 2–3 examples so it copies my exact format"* | **Few-Shot Prompting** | `few-shot-prompting` | `Use few-shot prompting with 3 examples matching this exact schema.` |
| **廣東話:** *"半透明磨砂玻璃咁，透到少少後面啲色"* | **Glassmorphism** | `glassmorphism` | `Style the card with glassmorphism using backdrop-filter blur and a subtle border.` |
| **简体中文:** *"加载的时候先显示几条闪动的灰色占位条，别一直转圈"* | **Skeleton Screen** | `skeleton-screen` | `Replace the spinner with a shimmer skeleton screen matching the card layout.` |
| **日本語:** *"1文字ごとに検索せず、入力が止まって少し待ってから実行して"* | **Debounce** | `debounce` | `Apply a 400ms debounce to the search input handler.` |
| **한국어:** *"AI가 마음대로 지어내지 말고 내가 준 문서부터 찾아보고 답해줘"* | **RAG (Retrieval-Augmented Generation)** | `rag` | `Implement a RAG workflow that retrieves matching chunks and cites sources.` |

---

## Características principales

- **Del habla cotidiana al Playbook oficial y de comunidad**: Traduce peticiones habladas informales y frustraciones reales de *vibe coding* en prompts estructurados respaldados por manuales oficiales de **Google Antigravity**, **Anthropic Claude**, **OpenAI** y **Google Gemini**, repositorios líderes en GitHub (`dair-ai/Prompt-Engineering-Guide`, `f/prompts.chat`, `danielmiessler/fabric`, `x1xhlol/system-prompts-and-models-of-ai-tools`) y hallazgos reales de foros — consulta [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) y [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md).
- **V9.2 Grimorio de Prompts y Superpoderes Personales**:
  - **72 bocetos visuales propios + Motor dinámico `demo_config.visual_spec`**: Cada concepto integrado muestra una maqueta visual real y cualquier término nuevo registrado con `demo_config.visual_spec` (`ui-card`, `layout-grid`, `flow-diagram`, `slider-lab`, `metric-compare`) genera al instante una tarjeta visual interactiva tanto en la MCP App nativa como en la UI web sin tocar código.
  - **Herramienta MCP nativa `log_prompt_term` y Cadencia de Coaching**: Permite registrar conceptos desde Antigravity en JSON estructurado sin fallos de escape de shell ni rutas cruzadas; incluye selector de cadencia (`smart` por defecto / `every` / `quiet`) en Ajustes e insignia honesta `Personalizado offline (<idioma>)` para términos propios sin traducción offline.
  - **Spell Composer y Combos (`view: "composer"`)**: Combina 2–3 cartas de tu Grimorio o un Combo inicial en 1 clic (`safe-refactor-trio`, `anti-slop-ui-pack`, `truth-seeker-review`, `cinematic-visual-kit`) + una meta breve para compilar un prompt compuesto (`POST /api/compose`, `GET/POST/DELETE /api/combos`, MCP `app_compose_spell` / `app_save_combo` / `app_delete_combo`, guardado localmente en `combos.json`).
  - **Radar Prompt DNA de 7 Dominios y Memoria entre Sesiones (`view: "dna"`)**: Un radar SVG heptagonal en línea (`GET /api/dna`) muestra los dominios más débiles y los 3 principales puntos ciegos pendientes. En `SessionStart`, `agent_hook.py` añade **solo metadatos** (IDs y nombres canónicos pendientes, cero texto hablado crudo y cero PII) para reforzarlos de forma natural entre sesiones.
  - **Repetición Espaciada SM-2/FSRS sin dependencias y Gold Foil Mítico**: Califica los repasos de 5s con **Again `[1]` / Good `[2]` / Easy `[3]`** en el Grimorio MCP App, la UI web y la burbuja WPF de KuroCat+ (`POST /api/srs/review`, MCP `app_review_srs`). Los aciertos constantes desbloquean el borde y sello metálico **Gold Foil**.
  - **Pronunciación Offline `speechSynthesis` TTS**: Botón de altavoz en cartas del Grimorio, respuestas del Quiz de 5s y términos del Atlas usando `window.speechSynthesis` nativo del navegador (sin micrófono ni red externa; omisión segura si no está disponible).
- **Grimorio Abierto Pixel Storybook y Atlas de 12 Industrias (36 Términos de Muestra)**: Colecciona prompts pro dentro de un **Grimorio de libro abierto** a doble página (pestañas de marcapáginas de colores, nivel RPG y barra de XP píxel, tarjetas coleccionadas/fijadas/dominadas y temas `storybook-day` pergamino cálido y `storybook-night` biblioteca nocturna) y explora el **Atlas de 12 Industrias y 36 Términos** (`references/field-atlas-directory.json` en los grupos `tech`, `creative` y `pro`: dónde encontrar términos profesionales con glosarios gratuitos de referencia, guardado en 1 clic y prompt **AI Field-Mapper** en 1 clic vía `GET /api/atlas` o MCP `view: "atlas"`).
- **Cero dependencias de terceros y Sistema Multitema**: Python 3.9+ puro (solo biblioteca estándar) + HTML/CSS/JS offline en un único archivo (sin `npm install`, `pip install`, fuentes externas ni CDNs). El Workbench web, el Grimorio MCP App y el compañero KuroCat+ permiten alternar entre **Storybook Day / Night**, **Spatial Liquid Glass** (vidrio oscuro translúcido + teal aurora) y **Swiss Monochrome Lab** (blanco preciso + cobalto eléctrico) — más **Storybook Minimal** en el Grimorio nativo MCP App.
- **Tarea primero, coaching en modo dual**: Completa primero tu código, diseño o prompt, registra temprano en silencio y añade al final una tarjeta compacta `🎯 Next Time Say This` — redactada en **tu idioma hablado natural** con el término técnico, comando slash o etiqueta XML integrado — o un elogio **`🌟 Good Prompt Win`** (`--good-prompt` / `--kind good-prompt`) para guardar tus mejores prompts como patrones reutilizables.
- **7 dominios canónicos, 30+1 Mini Demos interactivos y Buscador Inverso Coloquial**: Busca *"¿cómo se llama cuando..."* en 6 idiomas (p. ej., *"diseño morado genérico"*, *"la página salta al pulsar"*, *"10.000 filas congeladas"*), prueba paletas `Cmd+K`, saltos CLS y listas virtualizadas.
- **Compañero visual en 6 idiomas + Garantía de idioma global**: Cambia al instante entre `EN`, `廣東話`, `简体中文`, `日本語`, `한국어` y `Español` — tanto en el chat como en los **30 demos interactivos**, **18 recetas iniciales** (+ recetas personalizadas), **Buscador Inverso Coloquial**, **41 conceptos del Sprite 3D** y exportaciones/URIs de Obsidian, las explicaciones y prompts `Next Time Say This` coinciden estrictamente con tu idioma elegido (cero mezcla de otros idiomas), con botón **`[Ver original]` (`[Show original]`)** y resumen garantizado en conversaciones por voz.
- **Reconexión automática SSE, auto-sync opcional en Obsidian y extensibilidad local**: La interfaz web recibe **Server-Sent Events (`GET /api/events`)** en `< 200ms` con reconexión automática (`1s/2s/4s`, `0` red externa) y el Sprite 3D vigila cada **`0.35s`** (`0` lecturas en disco al pausar); ofrece **auto-sync local opcional a Obsidian** (`obsidian_prefs.json`, apagado por defecto, cero red); cualquier modelo futuro puede guardar nuevos patrones en `~/.speak-to-learn/custom_recipes.json` (`recipe-add` CLI + creador en la UI), mientras un **flujo CI mensual en la nube** (`.github/workflows/official-handbook-radar.yml`) vigila cambios de manuales oficiales sin telemetría ni red en el equipo del usuario.
- **Deduplicación entre conversaciones**: Volver a encontrar un concepto incrementa su contador, conserva tus frases cotidianas anteriores con marca temporal y gestiona el estado `mastered`.
- **Listo para Obsidian y privado por defecto**: Guarda tus notas fuera del repositorio Git en `~/.speak-to-learn/` y sincroniza de forma atómica `vocab.json` y `glossary.md`.

---

## Habla cotidiana ➔ Playbook oficial de Prompts y Antigravity

La mayoría de los usuarios hablan a la IA con lenguaje cotidiano natural: *"deja de darme la razón en todo y dime qué falla"*, *"no me rompas otros archivos cuando tocas un botón"*, *"dame solo JSON limpio sin rodeos"*. Además de registrar términos de UI/UX e ingeniería, `speak-to-learn-prompt-skill` consulta **119 mapeos multilingües**, **37 expresiones reales de foros** y **24 recetas** (incluidas 18 recetas del paquete inicial: 12 oficiales + 6 rescates de comunidad) en [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) y [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md):

- **4 Manuales Oficiales de Prompts**:
  - **Google Antigravity**: Comandos slash nativos (`/plan`, `/goal`, `/grill-me`, `/compact`, `/learn`, `/schedule`), Skills, Rules, Subagents y Workflows.
  - **Anthropic Claude**: Etiquetas XML (`<instructions>`, `<document>`), prompts de sistema, ejemplos few-shot, *assistant prefilling*, pensamiento en *scratchpad* y *prompt chaining*.
  - **OpenAI**: Delimitadores claros, jerarquía System/Developer, directivas afirmativas, *Structured Outputs* estrictos, razonamiento / Chain-of-Thought y fundamentación (*grounding*).
  - **Google Gemini**: Marco PTCF (*Persona – Task – Context – Format*), *grounding* multimodal, ajuste de `temperature`/`top-p` y refinamiento iterativo correctivo.
- **4 Bibliotecas Líderes de Prompt Engineering en GitHub**:
  - `dair-ai/Prompt-Engineering-Guide` — Chain-of-Thought, Tree of Thoughts, Self-Consistency, ReAct, Reflexion, PAL, Meta-Prompting y Generated Knowledge.
  - `f/prompts.chat` — Plantillas curadas de roles y personas expertas.
  - `danielmiessler/fabric` — Patrones modulares y reutilizables de propósito único para extracción, síntesis y crítica.
  - `x1xhlol/system-prompts-and-models-of-ai-tools` — Estructura real de system prompts en herramientas agénticas de programación y límites de uso de herramientas.

| Habla cotidiana de voz | Técnica oficial / Biblioteca | Mejora Pro Prompt / Antigravity |
| --- | --- | --- |
| *"No te lances a escribir código todavía; hazme preguntas y traza un plan paso a paso."* | **Google Antigravity** (`/grill-me`, `/plan`) | Ejecuta `/grill-me` para alinear decisiones y luego `/plan` antes de implementar. |
| *"Separa mis instrucciones del artículo que pegué para que no se mezclen ni se filtren."* | **Anthropic Claude** (Etiquetas XML) | Envuelve el contenido externo en `<document>...</document>` aparte de `<instructions>`. |
| *"Deja de añadir saludos largos y devuélveme siempre JSON válido según mi esquema."* | **OpenAI** (Structured Outputs + Directivas afirmativas) | Solicita exclusivamente un objeto JSON válido conforme al esquema, sin preámbulo. |
| *"Indica claramente qué rol asume, cuál es la tarea, el contexto y el formato final."* | **Google Gemini** (Marco PTCF) | Define explícitamente **Persona**, **Task**, **Context** y **Format**. |
| *"Haz que explore varias opciones, se autoverifique o aplique un patrón modular reutilizable."* | **Bibliotecas GitHub** (`dair-ai/Prompt-Engineering-Guide`, `f/prompts.chat`, `danielmiessler/fabric`, `x1xhlol/system-prompts-and-models-of-ai-tools`) | Combina Tree-of-Thoughts / ReAct, plantillas de persona y patrones modulares de sistema. |

👉 Consulta las 24 recetas y comparativas en [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) y las 37 expresiones reales del diccionario de quejas de comunidad en [../references/real-world-vague-speech.md](../references/real-world-vague-speech.md).

---

## Arquitectura Learn-as-You-Speak

```text
  Hablas con naturalidad en cualquier idioma (EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español)
  "Hazlo con efecto vidrio esmerilado y espera medio segundo al dejar de escribir antes de buscar"
                │
                ▼
  AI Agent (guiado por SKILL.md + domain-jargon.md + human-to-pro-prompts.md + real-world-vague-speech.md)
  ├─ 1. Traduce el habla cotidiana a patrones oficiales/comunidad y resuelve tu tarea primero
  ├─ 2. Extrae 0–2 términos de alto impacto y los asigna a uno de los 31 demo_type IDs (30 + 1)
  ├─ 3. Registra en silencio vía herramienta MCP `log_prompt_term` (o respaldo CLI `log_vocab.py add`):
  │       ├──► ~/.speak-to-learn/vocab.json   (JSON estructurado, deduplicado + visual_spec + estado FSRS)
  │       └──► ~/.speak-to-learn/glossary.md  (Glosario Markdown listo para Obsidian)
  └─ 4. Añade la tarjeta `🎯 Next Time Say This` respetando la Cadencia (`smart`/`every`/`quiet`)
                │
                ▼
  Grimorio Abierto V9.2 (MCP App nativa + UI Web en 6 idiomas) · Compañero KuroCat+ (`0.35s` vigilancia local)
  └─ Push SSE `< 200ms` (respaldo 4s) · Alterna EN / 廣東話 / 简体中文 / 日本語 / 한국어 / Español
     72 bocetos visuales + visual_spec dinámico · Spell Composer y 4 Combos · Radar DNA de 7 Dominios
     Quiz FSRS 5s + Gold Foil · Atlas de 12 Industrias · 30+1 Mini Demos · Sincronización Obsidian en 1 clic
```

---

## Tutorial práctico de 5 minutos (5-Minute Hands-On Tutorial)

Recorre todo el circuito de **Learn-as-You-Speak + Visual Companion** de principio a fin en menos de cinco minutos:

1. **Minuto 1 — Inicia una sesión natural de voz o habla coloquial**
   Pide a tu agente de IA (Antigravity, Claude Code, Cursor o Codex) con tus propias palabras:
   > *"Crea una caja de búsqueda con aspecto de vidrio esmerilado que espere medio segundo al dejar de escribir antes de buscar y devuelva JSON limpio."*
   El agente entrega primero tu código funcional aplicando las técnicas oficiales de [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) y añade un resumen compacto de 2–4 líneas al final.
2. **Minuto 2 — Registro silencioso en JSON y Markdown para Obsidian**
   En segundo plano, `scripts/log_vocab.py` deduplica y guarda `Glassmorphism`, `Debounce` y `Structured Output` en `~/.speak-to-learn/vocab.json` y `~/.speak-to-learn/glossary.md`, manteniendo intacto tu repositorio Git.
3. **Minutos 3–4 — Usa el Buscador Inverso Coloquial y juega con los 30+1 Mini Demos en vivo**
   Inicia el Compañero Visual en tu máquina (o abre el **Sprite 3D de Escritorio** opcional con `pythonw scripts/desktop_sprite.py` en Windows o `python3 scripts/desktop_sprite.py` en macOS/Linux):
   ```bash
   python scripts/serve_ui.py --open
   ```
   Abre `http://127.0.0.1:8765/`, alterna la interfaz entre `EN`, `廣東話`, `简体中文`, `日本語`, `한국어` y `Español`, prueba el **Buscador Inverso Coloquial** (p. ej., *"todo morado"*, *"la página salta"*, *"10.000 filas"*), juega con los **30+1 Mini Demos interactivos** y copia cualquiera de las **18 recetas oficiales y de comunidad**.
4. **Minuto 5 — Sincroniza directamente con Obsidian**
   Apunta `SPEAK_TO_LEARN_DATA_DIR` a una carpeta de tu bóveda de Obsidian:
   ```bash
   export SPEAK_TO_LEARN_DATA_DIR="/path/to/ObsidianVault/AI-Glossary"
   python scripts/serve_ui.py --open
   ```
   ¿Prefieres cero configuración? Detecta tus bóvedas locales e importa tus notas (más las **18 recetas oficiales y de comunidad**) con un solo comando, o pulsa **Importar a Obsidian** en el Playground web:
   ```bash
   python scripts/log_vocab.py export-obsidian --include-starter-pack
   ```
   Cada conversación futura enriquecerá automáticamente tu base de conocimiento personal.

> 👉 ¿Quieres verlo antes en acción? Explora seis sesiones de voz realistas en [../examples/voice-sessions.md](../examples/voice-sessions.md), o importa el glosario de muestra [../examples/sample-vocab.json](../examples/sample-vocab.json) con `python scripts/log_vocab.py batch --file examples/sample-vocab.json`.

---

## Directorio de 7 dominios y 30+1 Mini Demos interactivos

Cada concepto registrado pertenece a uno de los **7 dominios canónicos** y se vincula con uno de los **31 `demo_type` IDs canónicos** (30 Mini Demos interactivos a medida + 1 respaldo universal).

### 1. `Prompting`
*Por qué importa:* Te lleva de chatear por ensayo y error a redactar instrucciones deterministas que controlan el razonamiento, la estructura, la crítica honesta y la aleatoriedad.

| `demo_type` | Concepto | Mini Demo interactivo |
| --- | --- | --- |
| `few-shot-prompting` | Few-Shot Prompting | Cambia entre 0-Shot, 1-Shot y 3-Shot para ver cómo se estabiliza el formato |
| `chain-of-thought` | Chain-of-Thought | Compara respuestas directas frente al razonamiento paso a paso |
| `system-prompt` | System Prompt | Alterna personas y reglas estrictas sobre exactamente la misma entrada |
| `temperature` | Temperature | Desliza entre `0.0–1.2` y observa en vivo las barras de probabilidad de tokens |
| `structured-output` | Structured Output | Alterna entre texto libre, JSON Schema estricto y tabla Markdown |
| `anti-sycophancy` | Anti-Sycophancy (Crítica Red-Team) | Compara elogios complacientes de IA frente a una crítica técnica directa y honesta |

### 2. `AI Architecture`
*Por qué importa:* Explica por qué los modelos olvidan instrucciones iniciales, inventan datos convincentes o necesitan recuperación documental para mantenerse fieles a los hechos.

| `demo_type` | Concepto | Mini Demo interactivo |
| --- | --- | --- |
| `rag` | RAG (Retrieval-Augmented Generation) | Activa o desactiva la recuperación documental con citas frente a respuestas sin respaldo |
| `context-window` | Context Window | Simula el consumo de tokens y observa cómo se pierden instrucciones tempranas al llenarse |
| `hallucination` | Hallucination | Compara la invención segura frente a la verificación con contexto y regla de `"desconocido"` |

### 3. `Agents & Tools`
*Por qué importa:* Te capacita para diseñar flujos agénticos que llaman APIs reales con fiabilidad, limitan el alcance de sus ediciones y se defienden de instrucciones ocultas.

| `demo_type` | Concepto | Mini Demo interactivo |
| --- | --- | --- |
| `tool-calling` | Tool Calling | Compara respuestas en texto plano frente a invocación estructurada de funciones |
| `prompt-injection` | Prompt Injection | Prueba cómo texto externo no confiable intenta secuestrar instrucciones vs. aislamiento |
| `scope-guard` | Scope Guard & Minimal Diff | Compara ediciones descontroladas con `// ...` omitido frente a un diff mínimo acotado |

### 4. `UI / Visual`
*Por qué importa:* Te da vocabulario visual exacto para evitar el diseño genérico morado de IA y lograr interfaces legibles y con intención desde el primer borrador.

| `demo_type` | Concepto | Mini Demo interactivo |
| --- | --- | --- |
| `glassmorphism` | Glassmorphism | Ajusta desenfoque y opacidad en tiempo real sobre fondos de color e inspecciona el CSS |
| `skeleton-screen` | Skeleton Screen | Compara un spinner clásico frente a marcadores tipo skeleton con brillo (con repetición) |
| `hierarchy` | Visual Hierarchy | Alterna texto plano uniforme frente a escala tipográfica, peso y contraste definidos |
| `empty-state` | Empty State | Compara una pantalla vacía confusa frente a una guía útil con botón de acción principal |
| `anti-slop-style` | Anti-AI-Slop y Estética Visual | Cambia en vivo entre AI Slop morado, Minimalismo Suizo, Neo-Brutalismo y Neumorfismo |

### 5. `Layout`
*Por qué importa:* Sustituye pantallas apretadas o que saltan al cargar por estructuras espaciales equilibradas que se adaptan sin esfuerzo entre móvil y escritorio.

| `demo_type` | Concepto | Mini Demo interactivo |
| --- | --- | --- |
| `whitespace` | Whitespace | Arrastra el deslizador de espaciado (`4–24px`) para sentir el paso del caos al respiro visual |
| `bento-grid` | Bento Grid | Alterna entre una lista vertical simple y una cuadrícula asimétrica estilo Bento |
| `sticky-header` | Sticky Header | Desplázate por un visor mini real comparando barra superior `static` vs. `sticky` |
| `responsive-layout` | Responsive Layout | Cambia entre anchos Móvil / Tablet / Escritorio y observa la reorganización de columnas |
| `masonry-vs-grid` | Masonry vs. Grid y CLS | Alterna rejilla uniforme frente a ladrillos tipo Pinterest y simula saltos CLS por carga tardía |

### 6. `Motion & UX`
*Por qué importa:* Reemplaza diálogos intrusivos y clics inertes con retroalimentación táctil natural, paletas rápidas por teclado y flujos fluidos.

| `demo_type` | Concepto | Mini Demo interactivo |
| --- | --- | --- |
| `micro-interaction` | Micro-interaction | Activa o desactiva animaciones elásticas de respuesta al pulsar botones y «me gusta» |
| `toast-notification` | Toast Notification | Compara un aviso Toast no bloqueante que desaparece solo frente a un modal bloqueante |
| `modal-vs-drawer` | Modal vs Drawer | Compara un diálogo modal centrado de confirmación frente a un panel lateral deslizable |
| `command-palette` | Command Palette (`Cmd+K`) y Tooltip/Popover | Prueba un lanzador buscable `Cmd+K` en vivo además de Tooltip (hover) vs. Popover (clic) |

### 7. `Engineering & Perf`
*Por qué importa:* Protege aplicaciones reales contra llamadas redundantes, congelamientos con 10.000 filas, cálculos repetidos y picos de tráfico.

| `demo_type` | Concepto | Mini Demo interactivo |
| --- | --- | --- |
| `debounce` | Debounce | Escribe en vivo o lanza una ráfaga de teclas para comparar llamadas brutas vs. debounced |
| `caching` | Caching | Compara la latencia repetida de un Cache Miss frente a respuestas instantáneas por Cache Hit |
| `rate-limiting` | Rate Limiting | Envía ráfagas rápidas para comparar sobrecarga sin límites frente a protección por cuota (`429`) |
| `virtual-list` | List Virtualization / Windowing | Compara 10.000 nodos DOM bloqueados frente a renderizado por ventana a 60fps |

### Respaldo universal (Universal Fallback)

| `demo_type` | Concepto | Mini Demo interactivo |
| --- | --- | --- |
| `before-after` | *(Cualquier otro término técnico)* | Selector interactivo **Frase original / Comparativa lado a lado / Prompt Pro** (personalizable con `--demo-config`) |

---

## Inicio rápido e instalación global

### 1. Clona el repositorio

```bash
git clone https://github.com/Jermen592/speak-to-learn-prompt-skill.git
cd speak-to-learn-prompt-skill
```

### 2. Instala como Plugin nativo de Antigravity (recomendado) o Skill multiplataforma

Este repositorio es **dual** desde una única fuente de verdad — elige la opción que mejor encaje con tu cliente de IA:

#### Opción A — Plugin nativo de Antigravity (MCP App Grimorio V9.2 + `log_prompt_term` + Cadencia + 1 clic)

Ejecuta el instalador sin dependencias para empaquetar la Skill, `plugin.json` (`9.2.0`), la **MCP App nativa V9.2 para el Panel Lateral y la Barra Lateral de Antigravity** (`mcp_config.json` + servidor `mcp_app_server.py` en biblioteca estándar + **Grimorio Abierto** offline `ui/mcp_app.html` con vistas `composer`, `dna`, `atlas` y `quiz` FSRS, 72 bocetos visuales, `visual_spec` dinámico, Cadencia de Coaching, TTS offline `speechSynthesis` y envío al chat en 1 clic), la regla compacta activa (`rules/AGENTS.md` con ruta absoluta de scripts resuelta automáticamente), el hook de metadatos y puntos ciegos en la raíz (`hooks.json`) y el logo SVG dentro de `~/.gemini/config/plugins/speak-to-learn/`:

```bash
python3 -B scripts/install_plugin.py --clean-standalone
```

- Abre **Speak to Learn** directamente desde el **Panel Lateral (`+`)** o la **Barra Lateral izquierda** de Antigravity, o actívalo/desactívalo en cualquier momento desde **Customizations / Plugins** (al desactivarlo se apagan a la vez la MCP App, la skill, la regla y el hook).
- Opciones: `--scope workspace` (`.agents/plugins/speak-to-learn/`), `--no-mcp` (omitir la MCP App nativa del panel lateral), `--no-hooks` (sin hooks), `--no-rules`, `--status`, `--uninstall`.

#### Opción B — Skill independiente multiplataforma (Claude Code, Cursor, Codex, OpenCode o Antigravity independiente)

Copia o enlaza simbólicamente la carpeta `speak-to-learn-prompt-skill/` en el directorio de skills de tu herramienta:

- **Antigravity (Skill independiente)**:
  - Global: `~/.agents/skills/speak-to-learn-prompt-skill/`
  - Por proyecto: `<your-project>/.agents/skills/speak-to-learn-prompt-skill/`
- **Claude Code**:
  - Global: `~/.claude/skills/speak-to-learn-prompt-skill/`
  - Por proyecto: `<your-project>/.claude/skills/speak-to-learn-prompt-skill/`
- **Cursor / Codex / Carpetas genéricas de Agent Skills**:
  - Ruta estándar abierta por proyecto: `<your-project>/.agents/skills/speak-to-learn-prompt-skill/`
  - O la carpeta específica de tu herramienta (p. ej., `~/.codex/skills/speak-to-learn-prompt-skill/`, `<your-project>/.cursor/skills/speak-to-learn-prompt-skill/`).
  - **Nota de ruta para instalación global**: Si instalaste la skill de forma global (por ejemplo en `~/.agents/skills/speak-to-learn-prompt-skill/` o `~/.claude/skills/speak-to-learn-prompt-skill/`) y ejecutas comandos desde otro proyecto, sustituye `scripts/...` por `<skill-dir>/scripts/...` (la carpeta donde vive `SKILL.md`).

### 3. Inicia el Compañero Visual en 6 idiomas (opcional)

**macOS / Linux:**

```bash
python3 scripts/serve_ui.py --open
```

**Windows (PowerShell):**

```powershell
python scripts/serve_ui.py --open
```

El navegador abrirá automáticamente `http://127.0.0.1:8765/` (si el puerto `8765` está ocupado, probará puertos consecutivos salvo que pases `--strict-port`; soporta peticiones del mismo origen en IPv6 `[::1]`, permite indicar `--obsidian-config <path>` y admite `--host 0.0.0.0` para acceso opcional en LAN). `GET /` incluye cabeceras estrictas `Content-Security-Policy` y `X-Frame-Options: DENY`. Incluso sin términos guardados aún, puedes abrir la **Galería Interactiva de Demos (30+1)**, probar el **Buscador Inverso Coloquial** o cargar el Modo Vista Previa y alternar entre `EN`, `廣東話`, `简体中文`, `日本語`, `한국어` y `Español`.

### 4. Registra tu primer término manualmente (opcional)

```bash
python scripts/log_vocab.py add \
  --term "Toast Notification" \
  --term-local "Notificación Toast" \
  --lang "es" \
  --category "Motion & UX" \
  --spoken "Cuando guarde algo, muestra un aviso pequeño que desaparezca solo sin bloquear la pantalla" \
  --explanation "Aviso flotante ligero en una esquina que confirma una acción y desaparece solo sin interrumpir." \
  --prompt-upgrade "Muestra una toast notification no bloqueante que desaparezca sola al guardar." \
  --demo-type "toast-notification" \
  --tags "ux,notifications"
```

---

## Verificar conexión de voz en vivo / agente (`doctor` y hook opcional)

Antigravity Live Voice funciona con un **flujo de voz en dos capas**: un interlocutor de voz rápido atiende la charla y delega los turnos de código o skills al **Host Agent** subyacente (que carga `<skills>`). Como los enlaces simbólicos o *junctions* en Windows creados en mitad de una sesión no se indexan en el chat ya abierto, **abre una nueva conversación** (o registra la ruta en `~/.gemini/config/skills.json`) tras instalar para que el Host Agent vea `SKILL.md`.

1. **Ejecuta el diagnóstico de solo lectura `doctor`** (o revisa el indicador de agente / modal **Connection Doctor** en el Playground web y la insignia en vivo del **Sprite 3D de Escritorio**):
   ```bash
   python scripts/log_vocab.py doctor
   ```
2. **Prueba tu sesión de voz en una frase** — di esta **Frase de prueba de voz** directamente a tu agente:
   > *"¿Con qué agente de IA y modelo estoy hablando ahora mismo, y está conectado `speak-to-learn-prompt-skill` en modo voz?"*
   El agente responderá con su Host + Modelo + modo Voz/Chat y ejecutará `log_vocab.py ping`, encendiendo en verde (`🟢`) la UI web y el Sprite 3D.
3. **Hook automático opcional (estrictamente opt-in)**:
   - Instala [../templates/antigravity-hooks.json](../templates/antigravity-hooks.json) en `~/.gemini/config/hooks.json` (usa el script sin dependencias de biblioteca estándar Python [../scripts/agent_hook.py](../scripts/agent_hook.py)) para enviar latidos de metadatos en `SessionStart`, `PreInvocation` y `Stop` (y pasar `--agent` / `--model` / `--mode` al registrar).
   - **Garantía de privacidad**: **cero micrófono, cero audio, cero registro de teclas y cero texto sin procesar de tus prompts** — en `~/.speak-to-learn/session.json` solo se guardan metadatos (`agent`, `model`, `mode`, `session_id` anonimizado por hash y marcas de tiempo), y en `SessionStart` de Antigravity solo se inyectan IDs y nombres canónicos en inglés de términos pendientes (cero frases habladas crudas y cero PII) para reforzar puntos ciegos con naturalidad.

---

## Almacenamiento e integración con Obsidian

Para evitar subir notas personales por accidente a un repositorio Git, todos los datos se guardan por defecto fuera del proyecto:

- **Directorio por defecto**: `~/.speak-to-learn/`
  - `~/.speak-to-learn/vocab.json`
  - `~/.speak-to-learn/glossary.md`
- **Sincroniza directo con tu bóveda de Obsidian**: define `SPEAK_TO_LEARN_DATA_DIR`:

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

También puedes indicar `--data-dir`, `--json-path`, `--md-path` o `--template` en cada comando.

---

## Referencia de CLI y REST API local

### `scripts/log_vocab.py`

```bash
python scripts/log_vocab.py add --term "..." --term-local "..." --lang "es" --spoken "..." --explanation "..." [--good-prompt]
python scripts/log_vocab.py batch --file - < entries.json
python scripts/log_vocab.py list --category "Prompting" --mastered false [--kind upgrade|good-prompt] --json
python scripts/log_vocab.py toggle-mastered --id toast-notification
python scripts/log_vocab.py delete --id toast-notification
python scripts/log_vocab.py render
python scripts/log_vocab.py watch [--once] [--interval 1.5] [--lang <code>]
python scripts/log_vocab.py obsidian-vaults [--json]
python scripts/log_vocab.py obsidian-prefs [--auto-sync true|false] [--vault-dir <path>] [--folder Speak-to-Learn] [--lang <code>] [--json]
python scripts/log_vocab.py export-obsidian [--vault-dir <path>] [--folder Speak-to-Learn] [--id <id>] [--lang <code>] [--include-starter-pack]
python scripts/log_vocab.py recipe-add --term "..." --spoken "..." --prompt "..." [--domain "Prompting"]
python scripts/log_vocab.py recipe-list [--json] [--domain "Prompting"]
python scripts/log_vocab.py recipe-delete --id <id>
```

> **Nota de UTF-8 en Windows PowerShell 5.1** (para pasar caracteres no ASCII a `batch --file -`):
> ```powershell
> $OutputEncoding = [System.Text.UTF8Encoding]::new($false)
> @'
> [{"term": "Toast Notification", "term_local": "Notificación Toast", "lang": "es", "category": "Motion & UX", "demo_type": "toast-notification", "spoken": "un aviso pequeño que sale arriba y desaparece solo", "explanation": "Mensaje flotante breve y no bloqueante para confirmar una acción."}]
> '@ | python scripts/log_vocab.py batch --file -
> ```

- `watch`: coach de prompts en vivo junto al agente — imprime la frase original ➔ prompt mejorado ➔ pista de Obsidian del último término cada vez que cambia `vocab.json` (`--once` imprime una sola instantánea; las pantallas de espera y tarjetas se localizan automáticamente en los 6 idiomas o siguen `--lang en|zh-HK|zh-CN|ja|ko|es`).
- `obsidian-vaults`: lista las bóvedas de Obsidian detectadas localmente.
- `obsidian-prefs`: lee o configura la sincronización automática local opcional hacia Obsidian (`obsidian_prefs.json`, desactivada por defecto, cero red) al registrar nuevos términos o aciertos.
- `export-obsidian`: exportación de recuerdo activo sin plugins — escribe una nota por término (normalizando limpiamente las etiquetas de dominio, p. ej., `UI / Visual` ➔ `speak-to-learn/ui-visual`, con tarjeta Speak-It de 3 segundos y propiedades YAML `spoken_cue`/`next_prompt`/`tldr`, demo compacto `/embed` sin marco, plantilla completa plegable, tabla Before/After lado a lado, rutas `Mermaid` rojo/verde, escenario de transferencia + ejercicio de completar huecos y enlaces Combo) junto con `Speak-to-Learn MOC.md` en 6 idiomas, tablero legible `Speak-to-Learn Board.canvas` y base Flashcards `Speak-to-Learn.base` en `<vault>/<folder>`; sin `--vault-dir` usa la primera bóveda abierta detectada, `--id` exporta un solo término, `--lang` fija el idioma y `--include-starter-pack` añade las 18 recetas oficiales y de comunidad (funciona incluso con 0 términos registrados).

- `--lang` admite `en`, `zh-HK`, `zh-CN`, `ja`, `ko`, `es`.
- `--term-local` guarda el término traducido al idioma local (`--term-zh` sigue siendo compatible).

### `scripts/desktop_sprite.py` (Compañero KuroCat+ V9.2 sin keylogger — HUD WPF sin `pip` y Tkinter)

```bash
# Windows (sin ventana de consola — HUD nativo WPF por defecto con desktop_companion_wpf.ps1):
pythonw scripts/desktop_sprite.py [--engine auto|wpf|tk] [--theme spatial|swiss|storybook-day|storybook-night] [--lang <code>] [--start-paused] [--start-hidden] [--auto-hide-sec 25] [--sprite pixelcat|<id>] [--list-sprites]

# macOS / Linux (respaldo automático con Tkinter mejorado; en Linux puede requerir: sudo apt install python3-tk):
python3 scripts/desktop_sprite.py [--theme spatial|swiss|storybook-day|storybook-night] [--lang <code>] [--start-paused] [--auto-hide-sec 25] [--sprite pixelcat|<id>] [--list-sprites]
```

- **HUD KuroCat+ sin keylogger en Windows + Tkinter mejorado**: En Windows (`--engine auto|wpf|tk`), lanza [`../scripts/desktop_companion_wpf.ps1`](../scripts/desktop_companion_wpf.ps1) con **Bloqueo Click-Through** Win32 (`WS_EX_TRANSPARENT`, siempre desbloqueable desde la bandeja o con clic), **Menú contextual de 3 pestañas** (`Look` / `Learn` / `System`, con acceso `Review Due (N)`), burbuja compacta de 3 modos (**Coach**, **Quiz 5s** con calificación FSRS **Again `[1]` / Good `[2]` / Easy `[3]`** y borde **Gold Foil**, y **Brújula Rápida de Industrias** para copiar prompts AI Field-Mapper en 1 clic), tamaños **S/M/L**, **Edge Peek**, atajos de teclado, temas **Storybook Day/Night**, **Spatial Liquid Glass** y **Swiss Monochrome Lab**, y nombres de modelo legibles; en macOS/Linux pasa automáticamente al modo Tkinter mejorado.
- Incluye el **Gato Erudito Píxel de 4 estados** (`assets/sprites/pixelcat/{idle,think,eureka,sleep}.png`, controlado solo por `vocab.json`, pausa y sesión local) **más 38 sprites `.png` 3D escultóricos transparentes** (`128×128` RGBA; cero stickers emoji; admite `.png`/`.gif` propios) con **41** conceptos localizados en 6 idiomas (detecta el idioma del SO al arrancar; `--lang en|zh-HK|zh-CN|ja|ko|es` sigue mandando), **Pausa / Reanudar (`⏸` / `▶`)** y **Auto-Ocultado** (`0.35s` al vigilar, `0` lecturas en disco al pausar). `--start-hidden` y bandeja del sistema son **exclusivos de Windows**. **0% hooks de teclado**, cero micrófono, cero red, cero fuentes/URLs externas, cero arranque automático.

### Endpoints REST API en `scripts/serve_ui.py`

| Método | Ruta | Descripción |
| --- | --- | --- |
| `GET` | `/` | Sirve el Compañero Visual offline en un único archivo (con cabeceras estrictas `Content-Security-Policy` y `X-Frame-Options: DENY`) |
| `GET` | `/embed` | Sirve el modo incrustado de solo lectura para un único demo (`?demo=<id>&lang=<code>&theme=auto|dark|light&compact=1`) en `iframe` de notas de Obsidian (`/` mantiene `X-Frame-Options: DENY`) |
| `GET` | `/api/health` | Estado del servidor, versión de esquema y total de entradas |
| `GET` | `/api/session` | Estado en vivo/inactivo de la sesión del agente y metadatos de Connection Doctor |
| `POST` | `/api/session/ping` | Registra un latido de agente solo de metadatos (`agent`, `model`, `mode`; valida `Origin`) |
| `GET` | `/api/events` | Flujo Server-Sent Events en tiempo real (`update` en `< 200ms` ante cambios en API o disco) |
| `GET` | `/api/vocab` | Devuelve el almacén JSON completo, `custom_recipes` y metadatos de rutas/demos (`sse: true`) |
| `GET` | `/api/atlas` | Busca en el **Atlas de 12 Industrias** y `domain-jargon.md` (`?q=...&group=...&lang=...`) + prompt AI Field-Mapper en 1 clic |
| `GET` | `/api/dna` | Devuelve puntuaciones **Prompt DNA de 7 dominios**, 3 principales puntos ciegos, `due_count`, `gold_foil_count` y % dominado |
| `GET` / `POST` / `DELETE` | `/api/combos` (`/<id>`) | Lista, guarda o elimina combos locales de **Spell Composer** en `<data_dir>/combos.json` (valida `Origin`) |
| `POST` | `/api/compose` | Compila 2–3 IDs de términos/recetas/atlas + una meta en un prompt compuesto localizado |
| `POST` | `/api/srs/review` | Califica una entrada con **SM-2/FSRS** (`again` / `good` / `easy`), actualizando vencimiento y sello `gold_foil` |
| `POST` | `/api/vocab` | Crea o incrementa una entrada (sincroniza JSON + Markdown; validación estricta de claves con `400` ante claves desconocidas) |
| `PATCH` | `/api/vocab/<id>` | Alterna o fija explícitamente `mastered` (`true` / `false`; devuelve `400` ante claves desconocidas) |
| `DELETE` | `/api/vocab/<id>` | Elimina una entrada por ID y regenera `glossary.md` |
| `GET` | `/api/custom-recipes` | Lista las recetas personalizadas locales de `<data_dir>/custom_recipes.json` |
| `POST` | `/api/custom-recipes` | Guarda o actualiza una receta personalizada local (`400` ante claves desconocidas; valida `Origin`) |
| `DELETE` | `/api/custom-recipes/<id>` | Elimina una receta personalizada local (`404` si no existe; valida `Origin`) |
| `GET` | `/api/obsidian/vaults` | Lista las bóvedas de Obsidian detectadas localmente |
| `GET` / `POST` | `/api/obsidian/prefs` | Consulta o actualiza la sincronización automática local opcional hacia Obsidian (`auto_sync`, `vault_path`, `folder`, `include_starter_pack`, `lang`; apagada por defecto) |
| `POST` | `/api/obsidian/export` | Exporta notas interactivas + MOC/Canvas/Base (opcionalmente las 18 recetas de inicio o una `note` individual) a una bóveda de Obsidian (`400` ante claves desconocidas) |
| `GET` | `/api/export/markdown` | Descarga el archivo `glossary.md` actualizado |

- Flags opcionales: `--obsidian-config <path>`, `--host 0.0.0.0` (acceso LAN opcional), `--strict-port`, `--no-open` (admite peticiones del mismo origen en `http://127.0.0.1` e IPv6 `http://[::1]`).

---

## Estructura del proyecto y transparencia de código fuente

Los usuarios finales requieren **cero dependencias `pip` o `npm`** (los archivos offline precompilados `ui/mcp_app.html` y `ui/index.html` funcionan de inmediato). Quienes deseen auditar o modificar la fuente de la MCP App pueden inspeccionar [`../mcp-app-src/`](../mcp-app-src/) y recompilar localmente con `cd mcp-app-src && npm install && npm run build`.

```text
speak-to-learn-prompt-skill/
├── .github/
│   └── workflows/
│       └── official-handbook-radar.yml # Radar CI mensual solo en la nube (0 llamadas de red del usuario; respaldo ante 403)
├── SKILL.md                      # Instrucciones principales de la Skill y flujo en 4 pasos
├── assets/
│   ├── demo.gif                  # Demo animada del registro por voz, visual_spec, Mini Demos y sincronización Obsidian
│   ├── logo.svg                  # Logo SVG cuadrado transparente para la tarjeta de plugin de Antigravity
│   └── sprites/                  # 38 sprites .png 3D escultóricos transparentes (128x128 RGBA)
│       └── pixelcat/             # 4 PNGs del Gato Erudito Píxel (idle, think, eureka, sleep)
├── mcp-app-src/                  # Código fuente abierto de ui/mcp_app.html (recompilación local opcional; 0 deps en ejecución)
│   ├── app.mjs                   # Módulo ES fuente (72 bocetos visuales, visual_spec dinámico, Cadencia, UI en 6 idiomas)
│   ├── build.mjs                 # Empaquetador offline portátil con ruta relativa -> ../ui/mcp_app.html
│   └── package.json              # Dependencias solo de desarrollo (node_modules está en .gitignore)
├── plugin/
│   ├── plugin.json               # Manifiesto nativo del plugin de Antigravity (V9.2.0 manifiesto, logo, 3 prompts)
│   ├── mcp_config.json           # Configuración MCP App nativa de Antigravity (panel lateral y barra lateral)
│   ├── hooks.json                # Hooks de ciclo de vida, cadencia y puntos ciegos solo de metadatos (0 micrófono / 0 texto crudo)
│   └── rules/
│       └── AGENTS.md             # Regla compacta siempre activa (prefiere la herramienta MCP nativa log_prompt_term)
├── docs/
│   ├── README.zh-HK.md           # Documentación en 廣東話 / 繁體中文
│   ├── README.zh-CN.md           # Documentación en 简体中文
│   ├── README.ja.md              # Documentación en 日本語
│   ├── README.ko.md              # Documentación en 한국어
│   └── README.es.md              # Documentación en Español
├── references/
│   ├── domain-jargon.md          # Mapa multilingüe de habla cotidiana ➔ término y demo_type (119 términos)
│   ├── field-atlas-directory.json # Atlas de 12 Industrias y 36 Términos (dónde hallar términos pro, 0 URLs externas)
│   ├── human-to-pro-prompts.md   # Habla cotidiana ➔ playbook oficial y de comunidad (24 recetas)
│   ├── obsidian-playbooks.json   # Textos UI, combos y guías de recuerdo activo en 6 idiomas para Obsidian
│   ├── official-radar-state.json # Manifiesto base del Radar de Manuales Oficiales en CI
│   ├── real-world-vague-speech.md # Frases reales de foros y YouTube "difíciles de describir" (37 rescates)
│   ├── sprite-i18n.json          # Textos modulares en 6 idiomas y 41 conceptos del compañero de escritorio (0 URLs)
│   └── starter-recipes-i18n.json # Recetas iniciales modulares en 6 idiomas (0 URLs)
├── examples/
│   ├── voice-sessions.md         # Sesiones de voz completas en 6 idiomas (habla cotidiana ➔ prompts pro ➔ Mini Demos)
│   └── sample-vocab.json         # Glosario de muestra importable (7 dominios, 6 idiomas)
├── scripts/
│   ├── check_official_docs.py    # Detector de cambios en docs oficiales para CI/mantenedores (HTTPS con lista blanca)
│   ├── agent_hook.py             # Hook de metadatos, cadencia y puntos ciegos SessionStart sin dependencias (stdlib Python)
│   ├── desktop_companion_wpf.ps1 # HUD WPF KuroCat+ en Windows puro ASCII sin pip (Click-Through, 3 pestañas, 0 hooks)
│   ├── desktop_sprite.py         # Compañero KuroCat+ (Gato Píxel 4 estados + 38 PNGs 3D, solo local)
│   ├── install_plugin.py         # Empaquetador, resolvedor de rutas, instalador y verificador de plugin sin dependencias
│   ├── log_vocab.py              # CLI de vocabulario, FSRS, Spell Composer, DNA, Atlas y recetas
│   ├── mcp_app_server.py         # Servidor stdio MCP App en stdlib Python (Grimorio V9.2, log_prompt_term y Cadencia)
│   └── serve_ui.py               # Servidor HTTP + SSE local sin dependencias y REST API (/api/compose, /api/dna, /api/srs/review, /api/atlas)
├── templates/
│   ├── antigravity-hooks.json    # Plantilla estrictamente opt-in de hooks solo de metadatos para Antigravity
│   └── glossary-template.md      # Plantilla Markdown optimizada para Obsidian
├── ui/
│   ├── index.html                # Workbench offline en 6 idiomas (Grimorio V9.2, visual_spec, Composer, DNA, FSRS y Atlas)
│   └── mcp_app.html              # UI offline precompilada V9.2 Grimorio Abierto MCP App (generada desde mcp-app-src/)
├── tests/
│   └── test_log_vocab.py         # Pruebas unitarias, CLI, MCP stdio y de integración HTTP
├── .gitignore
├── CONTRIBUTING.md               # Guía de contribución para recetas, mapeos, demos, mcp-app-src y docs
├── LICENSE                       # MIT License
└── README.md                     # Documentación principal en inglés
```

---

## Ejecutar pruebas

```bash
python -B -m unittest discover -s tests -v
```

---

## Contribuir

¡Las contribuciones en cualquier idioma son muy bienvenidas! Consulta la guía completa y lista de verificación en [../CONTRIBUTING.md](../CONTRIBUTING.md):

1. **Añadir mapeos coloquiales y recetas de prompts**: Edita [../references/domain-jargon.md](../references/domain-jargon.md) o [../references/human-to-pro-prompts.md](../references/human-to-pro-prompts.md) para añadir expresiones cotidianas de tu idioma.
2. **Añadir un nuevo Mini Demo interactivo**: Registra el ID en `scripts/log_vocab.py` (`SUPPORTED_DEMO_TYPES` / `DEMO_ALIASES`), implementa el renderizador en `ui/index.html` (`DEMO_CATALOG` / `DEMO_REGISTRY`), y actualiza `SKILL.md`, `references/domain-jargon.md` y `tests/test_log_vocab.py`.
3. **Mejorar la documentación multilingüe**: Envía mejoras o ejemplos a cualquiera de las traducciones en `docs/`.

---

## Licencia

Distribuido bajo la [Licencia MIT](../LICENSE).
