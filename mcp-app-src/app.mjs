import {
  App,
  applyDocumentTheme,
  applyHostStyleVariables,
} from "@modelcontextprotocol/ext-apps/app-with-deps";

const I18N = {
  en: {
    brandSub: "Open-Book Grimoire",
    tabGrimoire: "Grimoire",
    tabAtlas: "Field Atlas",
    tabQuiz: "5s Trial",
    tabVocab: "Vocab",
    tabRecipes: "Recipes",
    tabObsidian: "Obsidian",
    coverOpen: "Open Book",
    coverClose: "Cover",
    coverKicker: "VOL. 09 · INTERACTIVE GRIMOIRE",
    coverTitle: "Speak to Learn",
    coverSub: "OPEN-BOOK PROMPT GRIMOIRE",
    coverCta: "Open the Grimoire (Enter)",
    coverNote: "Speak naturally in any chat. Every upgraded concept unlocks a collectible card inside your local storybook.",
    pauseMotion: "Pause Motion",
    playMotion: "Play Motion",
    settingsTitle: "Grimoire Settings",
    themeLabel: "Reading Theme",
    cadenceLabel: "Coaching Cadence",
    cadenceSmart: "Smart",
    cadenceEvery: "Every Turn",
    cadenceQuiet: "Quiet (Log Only)",
    customLangBadge: "Custom offline",
    themeAuto: "Auto",
    themeStoryDay: "Parchment Day",
    themeStoryNight: "Midnight Tome",
    themeStoryMin: "Minimal Paper",
    themeSpatial: "Spatial Glass",
    themeSwiss: "Swiss Light",
    spriteBtn: "Desktop Sprite",
    privacySummary: "100% local · Zero microphone · Zero keylogger · Zero external network calls",
    lvPrefix: "LV.",
    lvTitle1: "Apprentice",
    lvTitle2: "Wordsmith",
    lvTitle3: "Prompt Alchemist",
    lvTitle4: "Grimoire Master",
    statCollected: "Collected",
    statPinned: "Pinned",
    statMastered: "Mastered",
    albumPageLeft: "P. 01 · Spell Collection",
    albumPageRight: "P. 02 · Spell Page",
    mysteryPageRight: "P. 02 · Mystery Mission",
    filterAll: "All",
    filterCollected: "Collected",
    filterLocked: "Mystery ???",
    filterPinned: "Pinned",
    filterTodo: "To Learn",
    filterDone: "Mastered",
    filterWins: "Wins",
    mysteryLabel: "MYSTERY SPELL",
    mysteryTitle: "??? Undiscovered Pro Term",
    mysteryCueHint: "Unlock clue — say something like this naturally, or collect now:",
    mysteryCollect: "Unlock & Collect (+60 XP)",
    albumTip: "Tip: Click dashed ??? cards to unlock starter pro terms directly into your grimoire.",
    badgeUpgrade: "Upgraded Spell",
    badgeWin: "Good Prompt Win",
    youSaid: "Story Cue · You said",
    proPrompt: "1-Line Pro Prompt",
    whyWorks: "Field Note · Why it works",
    whereMore: "Where to find more terms",
    copy: "Copy",
    copied: "Copied",
    sendChat: "Use in Chat",
    attachCtx: "Attach",
    pinBtn: "Pin",
    pinnedBtn: "Pinned",
    markMastered: "Mastered",
    unmasteredBtn: "Mark Learned",
    obsidianOne: "Obsidian",
    miniLabTitle: "Interactive Micro-Lab",
    prevCard: "Prev",
    nextCard: "Next",
    atlasPageLeft: "P. 03 · 12-Industry Finder",
    atlasPageRight: "P. 04 · Field Handbook",
    atlasBadge: "12 Industries",
    atlasSearchPh: "Search vague speech: rim light, cramped, contract...",
    atlasGroupAll: "All Fields",
    atlasGroupTech: "Tech & AI",
    atlasGroupCreative: "Creative",
    atlasGroupPro: "Business & Life",
    atlasCuesLabel: "How people usually say it",
    atlasTermsLabel: "Gateway Pro Terms",
    atlasWhereLabel: "Free Authoritative Glossaries (Zero Auto-Network)",
    atlasCollectBtn: "Collect",
    atlasCollectedBtn: "In Grimoire",
    atlasJargonHits: "Extra matches from domain-jargon.md",
    atlasMapperLabel: "AI Field-Mapper Prompt",
    atlasSendMapper: "Ask AI to Map Field",
    atlasCopyMapper: "Copy Mapper Prompt",
    atlasNoMatch: "Not in the offline 12-field pack yet — send the AI Field-Mapper prompt on the right!",
    quizPageLeft: "P. 05 · Trial Mentor",
    quizPageRight: "P. 06 · Recall Card",
    quizMentorTitle: "5-Second Active Recall",
    quizMentorDesc: "Read the everyday cue, recall the pro term for 3 seconds, then press Space to reveal.",
    quizPromptLabel: "What is the pro term & prompt for this?",
    quizFlip: "Flip to Reveal (Space)",
    quizGotIt: "Got It · Mastered (1)",
    quizAgain: "Practice Again (2)",
    quizEmpty: "Collect at least 1 card in Grimoire or Field Atlas to start 5-second trials.",
    quizAllDone: "All collected terms mastered — reviewing the full deck.",
    searchPlaceholder: "Search terms, spoken cues, tags...",
    recipesSearch: "Filter 18+ official & custom recipes...",
    addRecipeToggle: "+ Custom Recipe",
    recipeTermPh: "Concept name (e.g. Vertical Slice)",
    recipeSpokenPh: "Everyday spoken cue...",
    recipePromptPh: "Copy-paste 1-line pro prompt...",
    saveRecipe: "Save Recipe",
    deleteBtn: "Delete",
    obsTitle: "1-Click Local Obsidian Sync",
    obsVaultLabel: "Detected Local Vault",
    obsNoVault: "No Obsidian vault auto-detected — enter a local folder path below:",
    obsCustomPathPh: "Local Obsidian vault folder path...",
    obsFolderLabel: "Subfolder inside vault",
    obsIncludeStarter: "Include 18 official + community prompt recipes",
    obsExportBtn: "Sync Notes to Obsidian Now",
    obsAutoSync: "Opt-in local auto-sync on every new term (off by default, 0 network)",
    statusSent: "Sent to conversation",
    statusSentFallback: "Copied prompt (chat send unavailable here)",
    statusAttached: "Attached as context pill for your next message",
    statusExported: "Synced to Obsidian",
    statusSprite: "Desktop Sprite launched",
    statusSaved: "Saved",
    statusCollected: "Collected into your Grimoire! +60 XP",
    statusPinned: "Updated pin",
    demoSpoken: "Spoken",
    demoSplit: "Split",
    demoPro: "Pro",
    demoBlur: "Blur",
    demoAlpha: "Opacity",
    demoTemp: "Temperature",
    demoPad: "Whitespace",
    demoBurst: "Simulate Fast Typing",
    demoRawCalls: "Raw calls",
    demoDebouncedCalls: "Debounced",
    demoYesMan: "Yes-Man",
    demoRedTeam: "Red-Team",
    demoGrounded: "RAG Grounded",
    demoUngrounded: "Guessing",
    demoProse: "Prose",
    demoJson: "JSON",
    demoTable: "Table",
    tabComposer: "Composer",
    tabDna: "DNA",
    composerLeft: "P. 02A · Pick Spells & Combos",
    composerRight: "P. 02B · Compiled Power Prompt",
    composerGoalLabel: "Short Goal",
    composerGoalPh: "e.g. Refactor checkout API without touching unrelated files...",
    composerSelectedLabel: "Selected terms",
    composerPickHint: "Pick 2–3 collected cards or load a Starter Combo:",
    composerStarterLabel: "Starter Combos",
    composerCustomLabel: "Saved Combos",
    composerCompileBtn: "Compile Power Prompt",
    composerSaveNamePh: "Combo name (e.g. My Ship Checklist)",
    composerSaveBtn: "Save Combo",
    composerCompiledLabel: "Composite Power Prompt",
    composerEmptyCompiled: "Select terms and enter a goal to compile your Composite Power Prompt.",
    dnaLeft: "P. 02C · 7-Axis Prompt DNA",
    dnaRight: "P. 02D · Blind-Spot Radar",
    dnaWeakest: "Weakest Domains",
    dnaBlindSpots: "Top 3 Cross-Session Blind Spots",
    dnaNoBlindSpots: "No overdue or unmastered blind spots — awesome streak!",
    dnaDueLabel: "Due Now",
    dnaGoldLabel: "Gold Foil",
    dnaPracticeBtn: "Practice Now",
    fsrsAgain: "Again (1)",
    fsrsGood: "Good (2)",
    fsrsEasy: "Easy (3)",
    goldFoilBadge: "GOLD FOIL",
    dueBadgeText: "DUE",
    ttsBtn: "TTS",
    statusComboSaved: "Combo saved",
    statusComboDeleted: "Combo deleted",
    statusSrsGold: "GOLD FOIL unlocked!",
    statusSrsSaved: "Review scheduled",
    statusComposed: "Power Prompt compiled",
    statusTtsUnavailable: "Speech unavailable in this view",
    selectedCount: "selected",
    loadBtn: "Load",
    termsUnit: "terms",
    streakLabel: "STREAK",
    zeroResults: "0 results",
    customBadge: "Custom",
    officialBadge: "Official",
    localBadge: "LOCAL",
    repsLabel: "reps",
    beforeLabel: "Before",
    afterLabel: "After",
    demoCtxUsage: "Context Usage",
    demoPrecise: "precise",
    demoCreative: "creative",
    demoWild: "wild",
    demoWsTitle: "Clean Visual Breathing Room",
    demoRedQuote: "Critical flaws: 1) No auth check on write endpoint; 2) Unbounded query stalls above 10k rows.",
    demoYesQuote: "Great idea! This looks super clean and ready to ship!",
    demoRagGroundedQuote: "[Source: policy.md#L18] Refunds are eligible within 30 days of purchase.",
    demoRagGuessQuote: "Refunds are usually allowed for 60 or 90 days depending on plan. (Unverified guess)",
    demoStructProseQuote: "Sure! Here are some thoughts about your data in free-form paragraphs...",
    demoStructTableQuote: "| Field | Value |\n| --- | --- |\n| Format | Strict Table |",
    volLabel: "VOL. 09",
    showOriginal: "Show original",
    showLocalized: "Show localized",
    visualRefTitle: "Visual Reference",
    uiPreviewTitle: "UI Design Preview",
    pronounceAria: "Pronounce",
    newStamp: "NEW!",
    previewBtn: "Preview",
    hidePreviewBtn: "Hide Preview",
    composerVisualStripTitle: "Combo Visual Blueprint",
    privacyGuarantees: "Privacy & Local Guarantees",
    privacyShort: "Privacy",
    langAria: "Language",
    sectionsAria: "Grimoire Sections",
    dnaRadarAria: "7-Axis Prompt DNA Radar",
    defaultFieldSubject: "this field",
    visDesktop: "Desktop",
    visTablet: "Tablet",
    visMobile: "Mobile",
    visSkeleton: "Skeleton",
    visLoaded: "Loaded",
    visFlat: "Flat Text",
    visHierarchy: "Clear Hierarchy",
    visBlankVoid: "Blank Void",
    visGuidedEmpty: "Guided CTA",
    visAiSlop: "AI Slop Cliché",
    visCrafted: "Crafted Editorial",
    visUniformGrid: "Uniform Grid",
    visMasonry: "Masonry",
    visTop: "At Top",
    visScrolled: "Scrolled",
    visDrawer: "Split / Drawer",
    visModal: "Blocking Modal",
    visBuried: "CTA Buried",
    visAboveFold: "Above Fold",
    visTriggerToast: "Trigger Toast",
    visToastSaved: "Draft saved · Undo",
    visAdvanced: "Advanced",
    visClsJump: "CLS Jump",
    visClsLocked: "Reserved Slot",
    visOptimistic: "0ms Optimistic",
    visBlockingWait: "Spinner Wait",
    visTapLike: "Bookmark",
    toastNewCardPrefix: "✨ New interactive UI card: ",
    visModeBuiltinUi: "Built-in UI Mockup",
    visModeAiCustom: "AI Custom UI Preview",
    visModeBlueprint: "Visual Blueprint",
    visBeforePlain: "Before (Plain)",
    visAfterStyled: "After (Styled)",
    visPlainWireframe: "Unstyled Default",
    visBentoHero: "2×1 Hero Proof",
    visBentoHeroSub: "99.4% Recall · +60 XP",
    visBentoKpi: "1×1 KPI",
    visBentoGap: "16px gap",
    visBentoStreak: "Streak",
    visBentoActivity: "Activity Spark",
    visSkelReady: "Prompt Ready",
    visSkelZeroCls: "0ms layout jump · CLS 0.00",
    visHierTitle: "Deploy Checkout v2.4",
    visHierSub: "2 surgical files · 0 breaking migrations",
    visHierCta: "Ship Release",
    visHierFlatActions: "[Cancel] [Docs] [Logs] [Ship Release]",
    visEmptyTitle: "No Saved Recipes Yet",
    visEmptySub: "Turn any spoken fix into a 1-click template.",
    visEmptyCta: "+ Create First Recipe",
    visEmptyVoid: "No data (0 rows)",
    visEdTitle: "Latency P99 · Hairline Grid",
    visEdSub: "Neutral surface · 1 deliberate accent",
    visSlopTitle: "✨ Supercharge AI Magic Rocket ✨",
    visSlopSub: "Glowing purple gradient + 3 cliché pills",
    visCardPin: "Pin",
    visCardTall: "Tall note",
    visCardMid: "Mid",
    visCardItem: "Card",
    visStickyNav: "📌 Sticky Nav",
    visStickySec1: "§ 01 · Hero Overview",
    visStickySec2: "§ 02 · Quickstart",
    visStickySec4: "§ 04 · API Endpoints (visible under pinned bar)",
    visStickySec5: "§ 05 · Rate Limits & Retries",
    visRespTile: "Tile",
    visSplitMain: "Main List",
    visSplitItem: "• Item #101 (stays readable)",
    visSplitInsp: "Inspector",
    visSplitDetail: "Live side detail",
    visSplitModalWarn: "⚠ Blocking Modal hides context",
    visFoldValueProp: "Clear Value Prop + Proof",
    visFoldStartFree: "Start Free",
    visFoldVisible: "▲ 100vh FOLD LINE — CTA VISIBLE",
    visFoldStockBanner: "[Oversized decorative stock banner]",
    visFoldBuried: "▼ 100vh FOLD — CTA BURIED BELOW",
    visToastNonBlocking: "Non-blocking feedback",
    visCmdPh: "Type a command...",
    visCmd1: "> Refactor Selection",
    visCmd2: "> Run Unit Tests",
    visCmd3: "> Switch Theme",
    visDiscExport: "Export Notes",
    visDiscSubfolder: "Subfolder",
    visDiscYaml: "Frontmatter: YAML",
    visClsReserved: "aspect-ratio: 16/9 reserved · CLS 0.00",
    visClsPayStable: "Confirm Pay (Never Jumps)",
    visClsLateBanner: "⚠ Late Banner Pushed Button Down! (CLS 0.34)",
    visClsPayShifted: "Confirm Pay (Shifted!)",
    visOptInstant: "Instant UI + bg sync ✓",
    visOptWaiting: "⏳ Waiting 1200ms RTT...",
    visMicroSpring: "★ Tactile 140ms Spring",
  },
  "zh-HK": {
    brandSub: "開書咒語收集冊",
    tabGrimoire: "咒語收集",
    tabAtlas: "搵詞圖鑑",
    tabQuiz: "5秒試煉",
    tabVocab: "詞庫",
    tabRecipes: "配方庫",
    tabObsidian: "Obsidian",
    coverOpen: "翻開繪本",
    coverClose: "封面",
    coverKicker: "VOL. 09 · 互動繪本收集冊",
    coverTitle: "語音魔法咒語繪本",
    coverSub: "SPEAK TO LEARN · GRIMOIRE",
    coverCta: "翻開故事書 (Enter)",
    coverNote: "平時用口語傾偈，每次升級出更準確嘅專業表達，就會自動解鎖一張咒語卡儲入呢本繪本。",
    pauseMotion: "暫停動畫",
    playMotion: "開啟動畫",
    settingsTitle: "繪本設定",
    themeLabel: "閱讀主題",
    cadenceLabel: "教學頻率",
    cadenceSmart: "智能節奏",
    cadenceEvery: "每輪提示",
    cadenceQuiet: "靜默只記錄",
    customLangBadge: "自訂原語·離線",
    themeAuto: "跟系統",
    themeStoryDay: "暖羊皮紙",
    themeStoryNight: "深夜書房",
    themeStoryMin: "簡約白紙",
    themeSpatial: "液態玻璃",
    themeSwiss: "瑞士純白",
    spriteBtn: "桌面小精靈",
    privacySummary: "100% 本機運作 · 零咪高風 · 零鍵盤側錄 · 零自動聯網",
    lvPrefix: "LV.",
    lvTitle1: "學徒",
    lvTitle2: "詞匠",
    lvTitle3: "語言鍊金師",
    lvTitle4: "咒語大師",
    statCollected: "已收錄",
    statPinned: "釘選",
    statMastered: "熟記",
    albumPageLeft: "P. 01 · 咒語卡收集冊",
    albumPageRight: "P. 02 · 咒語單頁",
    mysteryPageRight: "P. 02 · 待解鎖任務",
    filterAll: "全部",
    filterCollected: "已收錄",
    filterLocked: "神秘 ???",
    filterPinned: "常用釘選",
    filterTodo: "待溫習",
    filterDone: "已學識",
    filterWins: "高光金句",
    mysteryLabel: "待解鎖專業咒語",
    mysteryTitle: "??? 未知專業術語卡",
    mysteryCueHint: "解鎖線索 · 平時講出類似口語就會收錄，或者即時手動解鎖：",
    mysteryCollect: "立即解鎖收入繪本 (+60 XP)",
    albumTip: "提示：撳虛線問號卡可以直接解鎖入門必學專業咒語！",
    badgeUpgrade: "下次可以咁講",
    badgeWin: "呢句講得好！",
    youSaid: "故事開場 · 你講過",
    proPrompt: "一行專業咒語",
    whyWorks: "圖鑑註解 · 點解有用",
    whereMore: "邊度搵更多呢行專業詞？",
    copy: "複製",
    copied: "已複製",
    sendChat: "直接發送",
    attachCtx: "附加下句",
    pinBtn: "釘選",
    pinnedBtn: "已釘選",
    markMastered: "已熟記",
    unmasteredBtn: "標記熟記",
    obsidianOne: "Obsidian",
    miniLabTitle: "即時互動實物示範",
    prevCard: "上一張",
    nextCard: "下一張",
    atlasPageLeft: "P. 03 · 12 界別搵詞指引",
    atlasPageRight: "P. 04 · 界別查詞手冊",
    atlasBadge: "12 界別離線圖鑑",
    atlasSearchPh: "打模糊口語：輪廓光、太逼、合約、防抖...",
    atlasGroupAll: "全部界別",
    atlasGroupTech: "科技與 AI",
    atlasGroupCreative: "創作設計",
    atlasGroupPro: "商業與生活",
    atlasCuesLabel: "普通人平時點形容？",
    atlasTermsLabel: "必學入門專業詞",
    atlasWhereLabel: "公認免費權威詞典出處（零自動聯網）",
    atlasCollectBtn: "收錄",
    atlasCollectedBtn: "已收錄",
    atlasJargonHits: "domain-jargon.md 額外匹配",
    atlasMapperLabel: "問 AI 拆詞咒語",
    atlasSendMapper: "直接問 AI 拆詞",
    atlasCopyMapper: "複製拆詞咒語",
    atlasNoMatch: "離線 12 界別未直接收錄——右邊可以直接用 AI 拆詞咒語！",
    quizPageLeft: "P. 05 · 試煉導師",
    quizPageRight: "P. 06 · 抽考牌面",
    quizMentorTitle: "5 秒主動回憶翻牌試煉",
    quizMentorDesc: "睇住日常口語諗 3 秒，按 Space 或撳掣揭曉答案。",
    quizPromptLabel: "呢句口語對應邊個專業術語同 Prompt？",
    quizFlip: "翻牌揭曉 (Space)",
    quizGotIt: "記住咗 · 已熟記 (1)",
    quizAgain: "再溫一次 (2)",
    quizEmpty: "喺收集冊或搵詞圖鑑收錄最少 1 張卡，就可以開始試煉。",
    quizAllDone: "全部術語已熟記 — 進入全詞庫複習。",
    searchPlaceholder: "搜尋術語、口語原句、標籤...",
    recipesSearch: "篩選 18+ 官方及自訂配方...",
    addRecipeToggle: "+ 新增自訂配方",
    recipeTermPh: "術語名稱（例：Vertical Slice）",
    recipeSpokenPh: "日常口語講法...",
    recipePromptPh: "一行即用專業指令...",
    saveRecipe: "儲存配方",
    deleteBtn: "刪除",
    obsTitle: "一鍵同步本機 Obsidian",
    obsVaultLabel: "偵測到嘅本機 Vault",
    obsNoVault: "未自動偵測到 Obsidian Vault，可直接輸入本機資料夾路徑：",
    obsCustomPathPh: "輸入本機 Obsidian Vault 路徑...",
    obsFolderLabel: "Vault 內子資料夾",
    obsIncludeStarter: "同時匯入 18 個官方＋社群實戰配方",
    obsExportBtn: "立即同步筆記到 Obsidian",
    obsAutoSync: "自願啟用本機自動同步（預設關閉、零聯網）",
    statusSent: "已發送到對話",
    statusSentFallback: "已複製咒語（目前環境不支援直接發送）",
    statusAttached: "已附加做下句上下文膠囊",
    statusExported: "已同步到 Obsidian",
    statusSprite: "已啟動桌面小精靈",
    statusSaved: "已儲存",
    statusCollected: "已收入繪本！+60 XP",
    statusPinned: "已更新釘選",
    demoSpoken: "口語",
    demoSplit: "對比",
    demoPro: "專業版",
    demoBlur: "模糊度",
    demoAlpha: "透明度",
    demoTemp: "隨機溫度",
    demoPad: "留白間距",
    demoBurst: "模擬快速打字",
    demoRawCalls: "直接觸發",
    demoDebouncedCalls: "防抖後",
    demoYesMan: "盲目吹捧",
    demoRedTeam: "紅隊嚴審",
    demoGrounded: "RAG 查證",
    demoUngrounded: "憑空估計",
    demoProse: "純文字",
    demoJson: "JSON",
    demoTable: "表格",
    tabComposer: "咒語合成",
    tabDna: "DNA雷達",
    composerLeft: "P. 02A · 揀咒語同連招",
    composerRight: "P. 02B · 合成終極咒語",
    composerGoalLabel: "今次目標",
    composerGoalPh: "例：重構結帳 API，唔好掂其他無關檔案...",
    composerSelectedLabel: "已揀術語",
    composerPickHint: "揀 2–3 張已收錄咒語卡，或直接套用官方連招：",
    composerStarterLabel: "精選連招包",
    composerCustomLabel: "我嘅自訂連招",
    composerCompileBtn: "合成終極咒語",
    composerSaveNamePh: "連招名稱（例：安全重構包）",
    composerSaveBtn: "儲存連招",
    composerCompiledLabel: "合成版專業指令",
    composerEmptyCompiled: "揀好術語並輸入目標，撳掣即合成最強組合指令。",
    dnaLeft: "P. 02C · 七維 Prompt DNA",
    dnaRight: "P. 02D · 盲點雷達圖",
    dnaWeakest: "最弱領域",
    dnaBlindSpots: "跨對話 3 大待補盲點",
    dnaNoBlindSpots: "暫無到期或未熟記盲點，繼續保持！",
    dnaDueLabel: "待複習",
    dnaGoldLabel: "金箔卡",
    dnaPracticeBtn: "即刻抽考",
    fsrsAgain: "忘記 (1)",
    fsrsGood: "記得 (2)",
    fsrsEasy: "超熟 (3)",
    goldFoilBadge: "金箔神卡",
    dueBadgeText: "到期",
    ttsBtn: "讀音",
    statusComboSaved: "已儲存連招",
    statusComboDeleted: "已刪除連招",
    statusSrsGold: "解鎖金箔神卡！",
    statusSrsSaved: "已排程下次複習",
    statusComposed: "已合成終極咒語",
    statusTtsUnavailable: "目前環境不支援語音朗讀",
    selectedCount: "已揀",
    loadBtn: "載入",
    termsUnit: "個術語",
    streakLabel: "連勝",
    zeroResults: "0 個結果",
    customBadge: "自訂",
    officialBadge: "官方",
    localBadge: "本機",
    repsLabel: "複習",
    beforeLabel: "升級前",
    afterLabel: "升級後",
    demoCtxUsage: "上下文用量",
    demoPrecise: "精準",
    demoCreative: "創意",
    demoWild: "發散",
    demoWsTitle: "清晰舒適嘅留白呼吸感",
    demoRedQuote: "致命問題：1) 寫入接口欠缺權限檢查；2) 無上限查詢超過 1 萬筆會卡死。",
    demoYesQuote: "好主意！成個方案好乾淨，即刻可以出街！",
    demoRagGroundedQuote: "【出處：policy.md#L18】購買後 30 日內符合全額退款資格。",
    demoRagGuessQuote: "退款通常好似係 60 或者 90 日，視乎計劃而定。（未查證猜測）",
    demoStructProseQuote: "好呀！以下係我對呢批資料嘅一啲自由段落感想……",
    demoStructTableQuote: "| 欄位 | 數值 |\n| --- | --- |\n| 格式 | 嚴格表格 |",
    volLabel: "VOL. 09",
    showOriginal: "顯示原文",
    showLocalized: "顯示譯文",
    visualRefTitle: "視覺圖解參考",
    uiPreviewTitle: "UI 設計互動預覽",
    pronounceAria: "朗讀發音",
    newStamp: "新收錄！",
    previewBtn: "預覽",
    hidePreviewBtn: "收起預覽",
    composerVisualStripTitle: "連招視覺圖解",
    privacyGuarantees: "私隱與本機安全承諾",
    privacyShort: "私隱保障",
    langAria: "介面語言",
    sectionsAria: "繪本分頁",
    dnaRadarAria: "七維 Prompt DNA 雷達圖",
    defaultFieldSubject: "呢個界別",
    visDesktop: "桌面版",
    visTablet: "平板",
    visMobile: "手機版",
    visSkeleton: "骨架屏",
    visLoaded: "已載入",
    visFlat: "無層級",
    visHierarchy: "清晰層級",
    visBlankVoid: "死寂空白",
    visGuidedEmpty: "引導按鈕",
    visAiSlop: "AI 廉價紫光",
    visCrafted: "克制專業版",
    visUniformGrid: "整齊網格",
    visMasonry: "瀑布流",
    visTop: "頁面頂部",
    visScrolled: "向下捲動",
    visDrawer: "側欄雙窗",
    visModal: "遮擋彈窗",
    visBuried: "重點沉底",
    visAboveFold: "首屏見重點",
    visTriggerToast: "彈出提示",
    visToastSaved: "草稿已儲存 · 復原",
    visAdvanced: "進階設定",
    visClsJump: "版面亂跳",
    visClsLocked: "預留空間",
    visOptimistic: "0ms 樂觀更新",
    visBlockingWait: "轉圈苦等",
    visTapLike: "收藏互動",
    toastNewCardPrefix: "✨ 新互動 UI 卡片：",
    visModeBuiltinUi: "內置 UI 示範",
    visModeAiCustom: "AI 動態訂製 UI 預覽",
    visModeBlueprint: "視覺參考藍圖",
    visBeforePlain: "升級前（素顏版）",
    visAfterStyled: "升級後（設計版）",
    visPlainWireframe: "未套用設計預設框",
    visBentoHero: "2×1 主視覺重點卡",
    visBentoHeroSub: "99.4% 記憶率 · +60 XP",
    visBentoKpi: "1×1 指標格",
    visBentoGap: "16px 間距",
    visBentoStreak: "連勝",
    visBentoActivity: "活躍走勢",
    visSkelReady: "內容載入完成",
    visSkelZeroCls: "零畫面跳動 · CLS 0.00",
    visHierTitle: "發佈結帳模組 v2.4",
    visHierSub: "精準改動 2 個檔案 · 零破壞性變更",
    visHierCta: "立即發佈",
    visHierFlatActions: "[取消] [文件] [日誌] [立即發佈]",
    visEmptyTitle: "尚未儲存任何配方",
    visEmptySub: "將日常口語修正一鍵變成常用專業範本。",
    visEmptyCta: "+ 建立第一個配方",
    visEmptyVoid: "無資料（0 筆）",
    visEdTitle: "延遲 P99 · 極細線專業排版",
    visEdSub: "克制中性底色 · 單一重點強調色",
    visSlopTitle: "✨ 終極 AI 魔法火箭一鍵爆升 ✨",
    visSlopSub: "俗套螢光紫漸變 + 3 粒濫用膠囊標籤",
    visCardPin: "釘選",
    visCardTall: "長內容卡",
    visCardMid: "中段",
    visCardItem: "卡片",
    visStickyNav: "📌 置頂導覽列",
    visStickySec1: "§ 01 · 首屏總覽",
    visStickySec2: "§ 02 · 快速上手",
    visStickySec4: "§ 04 · API 端點（置頂列下依然清晰可見）",
    visStickySec5: "§ 05 · 速率限制與重試",
    visRespTile: "區塊",
    visSplitMain: "主列表",
    visSplitItem: "• 項目 #101（保持清晰可讀）",
    visSplitInsp: "側邊詳情欄",
    visSplitDetail: "即時對照詳情",
    visSplitModalWarn: "⚠ 遮擋式彈窗遮住背後內容",
    visFoldValueProp: "清晰核心價值 ＋ 實證",
    visFoldStartFree: "免費開始",
    visFoldVisible: "▲ 100vh 首屏折線 — 主按鈕一眼可見",
    visFoldStockBanner: "［過大純裝飾罐頭橫幅圖］",
    visFoldBuried: "▼ 100vh 折線 — 行動按鈕沉咗落底",
    visToastNonBlocking: "不打斷操作輕量提示",
    visCmdPh: "輸入指令...",
    visCmd1: "> 重構所選程式碼",
    visCmd2: "> 執行單元測試",
    visCmd3: "> 切換閱讀主題",
    visDiscExport: "匯出筆記",
    visDiscSubfolder: "子資料夾",
    visDiscYaml: "屬性標頭：YAML",
    visClsReserved: "已預留 16/9 比例空間 · CLS 0.00",
    visClsPayStable: "確認付款（位置穩固唔亂跳）",
    visClsLateBanner: "⚠ 遲載入橫幅將按鈕推走！(CLS 0.34)",
    visClsPayShifted: "確認付款（移咗位！）",
    visOptInstant: "即時更新畫面 ＋ 背景同步 ✓",
    visOptWaiting: "⏳ 等待 1200ms 網絡回應...",
    visMicroSpring: "★ 140ms 彈性按壓回饋",
  },
  "zh-CN": {
    brandSub: "开书咒语收集册",
    tabGrimoire: "咒语收集",
    tabAtlas: "找词图鉴",
    tabQuiz: "5秒试炼",
    tabVocab: "词库",
    tabRecipes: "配方库",
    tabObsidian: "Obsidian",
    coverOpen: "翻开绘本",
    coverClose: "封面",
    coverKicker: "VOL. 09 · 互动绘本收集册",
    coverTitle: "语音魔法咒语绘本",
    coverSub: "SPEAK TO LEARN · GRIMOIRE",
    coverCta: "翻开故事书 (Enter)",
    coverNote: "平时用口语交流，每次升级出更精准的专业表达，都会自动解锁一张咒语卡收入这本绘本。",
    pauseMotion: "暂停动画",
    playMotion: "开启动画",
    settingsTitle: "绘本设置",
    themeLabel: "阅读主题",
    cadenceLabel: "教学频率",
    cadenceSmart: "智能节奏",
    cadenceEvery: "每轮提示",
    cadenceQuiet: "静默仅记录",
    customLangBadge: "自定义原语·离线",
    themeAuto: "跟随系统",
    themeStoryDay: "暖羊皮纸",
    themeStoryNight: "深夜书房",
    themeStoryMin: "简约白纸",
    themeSpatial: "液态玻璃",
    themeSwiss: "瑞士纯白",
    spriteBtn: "桌面小精灵",
    privacySummary: "100% 本地运行 · 零麦克风 · 零键盘侧录 · 零自动联网",
    lvPrefix: "LV.",
    lvTitle1: "学徒",
    lvTitle2: "词匠",
    lvTitle3: "语言炼金师",
    lvTitle4: "咒语大师",
    statCollected: "已收录",
    statPinned: "钉选",
    statMastered: "熟记",
    albumPageLeft: "P. 01 · 咒语卡收集册",
    albumPageRight: "P. 02 · 咒语单页",
    mysteryPageRight: "P. 02 · 待解锁任务",
    filterAll: "全部",
    filterCollected: "已收录",
    filterLocked: "神秘 ???",
    filterPinned: "常用钉选",
    filterTodo: "待复习",
    filterDone: "已掌握",
    filterWins: "高光金句",
    mysteryLabel: "待解锁专业咒语",
    mysteryTitle: "??? 未知专业术语卡",
    mysteryCueHint: "解锁线索 · 平时说出类似口语即会收录，也可立即手动解锁：",
    mysteryCollect: "立即解锁收入绘本 (+60 XP)",
    albumTip: "提示：点击虚线问号卡可直接解锁入门必学专业咒语！",
    badgeUpgrade: "下次可以这样说",
    badgeWin: "高光好提问！",
    youSaid: "故事开场 · 你说过",
    proPrompt: "一行专业咒语",
    whyWorks: "图鉴注解 · 为什么有效",
    whereMore: "去哪里找更多该行业专业词？",
    copy: "复制",
    copied: "已复制",
    sendChat: "直接发送",
    attachCtx: "附加下句",
    pinBtn: "钉选",
    pinnedBtn: "已钉选",
    markMastered: "已熟记",
    unmasteredBtn: "标记熟记",
    obsidianOne: "Obsidian",
    miniLabTitle: "交互式微实验演示",
    prevCard: "上一张",
    nextCard: "下一张",
    atlasPageLeft: "P. 03 · 12 行业找词指引",
    atlasPageRight: "P. 04 · 行业查词手册",
    atlasBadge: "12 行业离线图鉴",
    atlasSearchPh: "输入模糊口语：轮廓光、太挤、合同、防抖...",
    atlasGroupAll: "全部行业",
    atlasGroupTech: "科技与 AI",
    atlasGroupCreative: "创作设计",
    atlasGroupPro: "商业与生活",
    atlasCuesLabel: "普通人平时怎么形容？",
    atlasTermsLabel: "必学入门专业词",
    atlasWhereLabel: "公认免费权威词典出处（零自动联网）",
    atlasCollectBtn: "收录",
    atlasCollectedBtn: "已收录",
    atlasJargonHits: "domain-jargon.md 额外匹配",
    atlasMapperLabel: "问 AI 拆词咒语",
    atlasSendMapper: "直接问 AI 拆词",
    atlasCopyMapper: "复制拆词咒语",
    atlasNoMatch: "离线 12 行业暂未收录——右侧可直接使用 AI 拆词咒语！",
    quizPageLeft: "P. 05 · 试炼导师",
    quizPageRight: "P. 06 · 抽考牌面",
    quizMentorTitle: "5 秒主动回忆翻牌试炼",
    quizMentorDesc: "看着日常口语思考 3 秒，按 Space 或点击揭晓答案。",
    quizPromptLabel: "这句口语对应什么专业术语和提示词？",
    quizFlip: "翻牌揭晓 (Space)",
    quizGotIt: "记住了 · 已熟记 (1)",
    quizAgain: "再练一次 (2)",
    quizEmpty: "在收集册或找词图鉴收录至少 1 张卡即可开始试炼。",
    quizAllDone: "全部术语已掌握 — 正在复习完整词库。",
    searchPlaceholder: "搜索术语、口语原句、标签...",
    recipesSearch: "筛选 18+ 官方与自定义配方...",
    addRecipeToggle: "+ 新增自定义配方",
    recipeTermPh: "术语名称（如 Vertical Slice）",
    recipeSpokenPh: "日常口语表达...",
    recipePromptPh: "一行即用专业提示词...",
    saveRecipe: "保存配方",
    deleteBtn: "删除",
    obsTitle: "一键同步本地 Obsidian",
    obsVaultLabel: "检测到的本地仓库",
    obsNoVault: "未自动检测到 Obsidian 仓库，请在下方输入本地目录路径：",
    obsCustomPathPh: "本地 Obsidian 仓库路径...",
    obsFolderLabel: "仓库内子目录",
    obsIncludeStarter: "同时导入 18 套官方与社区实战配方",
    obsExportBtn: "立即同步笔记到 Obsidian",
    obsAutoSync: "自愿开启本地自动同步（默认关闭、零联网）",
    statusSent: "已发送到对话",
    statusSentFallback: "已复制咒语（当前环境不支持直接发送）",
    statusAttached: "已附加为下一句上下文胶囊",
    statusExported: "已同步到 Obsidian",
    statusSprite: "已启动桌面小精灵",
    statusSaved: "已保存",
    statusCollected: "已收入绘本！+60 XP",
    statusPinned: "已更新钉选",
    demoSpoken: "口语",
    demoSplit: "对比",
    demoPro: "专业版",
    demoBlur: "模糊度",
    demoAlpha: "透明度",
    demoTemp: "温度",
    demoPad: "留白间距",
    demoBurst: "模拟连续输入",
    demoRawCalls: "原始请求",
    demoDebouncedCalls: "防抖后",
    demoYesMan: "一味附和",
    demoRedTeam: "红队严审",
    demoGrounded: "RAG 检索",
    demoUngrounded: "凭空猜测",
    demoProse: "散文",
    demoJson: "JSON",
    demoTable: "表格",
    tabComposer: "咒语合成",
    tabDna: "DNA雷达",
    composerLeft: "P. 02A · 选咒语与连招",
    composerRight: "P. 02B · 合成组合咒语",
    composerGoalLabel: "本次目标",
    composerGoalPh: "例：重构结账 API，不要动其他无关文件...",
    composerSelectedLabel: "已选术语",
    composerPickHint: "选 2–3 张已收录卡，或一键套用精选连招：",
    composerStarterLabel: "精选连招包",
    composerCustomLabel: "自定义连招",
    composerCompileBtn: "合成组合咒语",
    composerSaveNamePh: "连招名称（如：安全重构包）",
    composerSaveBtn: "保存连招",
    composerCompiledLabel: "合成版专业指令",
    composerEmptyCompiled: "选择术语并填写目标，点击即可合成组合提示词。",
    dnaLeft: "P. 02C · 七维 Prompt DNA",
    dnaRight: "P. 02D · 盲点雷达图",
    dnaWeakest: "薄弱领域",
    dnaBlindSpots: "跨会话 3 大待补盲点",
    dnaNoBlindSpots: "暂无到期或未掌握盲点，继续保持！",
    dnaDueLabel: "待复习",
    dnaGoldLabel: "金箔卡",
    dnaPracticeBtn: "立即抽考",
    fsrsAgain: "忘记 (1)",
    fsrsGood: "记得 (2)",
    fsrsEasy: "超熟 (3)",
    goldFoilBadge: "金箔神卡",
    dueBadgeText: "到期",
    ttsBtn: "读音",
    statusComboSaved: "已保存连招",
    statusComboDeleted: "已删除连招",
    statusSrsGold: "解锁金箔神卡！",
    statusSrsSaved: "已安排下次复习",
    statusComposed: "已合成组合咒语",
    statusTtsUnavailable: "当前环境不支持语音朗读",
    selectedCount: "已选",
    loadBtn: "加载",
    termsUnit: "个术语",
    streakLabel: "连胜",
    zeroResults: "0 个结果",
    customBadge: "自定义",
    officialBadge: "官方",
    localBadge: "本地",
    repsLabel: "复习",
    beforeLabel: "升级前",
    afterLabel: "升级后",
    demoCtxUsage: "上下文占用",
    demoPrecise: "精准",
    demoCreative: "创意",
    demoWild: "发散",
    demoWsTitle: "清爽舒适的留白呼吸空间",
    demoRedQuote: "致命问题：1) 写入接口缺少鉴权检查；2) 无上限查询超过 1 万行会卡顿。",
    demoYesQuote: "好主意！这个方案非常干净，随时可以上线！",
    demoRagGroundedQuote: "【来源：policy.md#L18】购买后 30 天内符合退款条件。",
    demoRagGuessQuote: "退款通常大概是 60 或 90 天，视套餐而定。（未经核实猜测）",
    demoStructProseQuote: "好的！以下是我对这批数据的一些自由段落分析……",
    demoStructTableQuote: "| 字段 | 数值 |\n| --- | --- |\n| 格式 | 严格表格 |",
    volLabel: "VOL. 09",
    showOriginal: "查看原文",
    showLocalized: "显示译文",
    visualRefTitle: "视觉图解参考",
    uiPreviewTitle: "UI 设计交互预览",
    pronounceAria: "朗读发音",
    newStamp: "新收录！",
    previewBtn: "预览",
    hidePreviewBtn: "收起预览",
    composerVisualStripTitle: "连招视觉图解",
    privacyGuarantees: "隐私与本地安全承诺",
    privacyShort: "隐私保障",
    langAria: "界面语言",
    sectionsAria: "绘本分页",
    dnaRadarAria: "七维 Prompt DNA 雷达图",
    defaultFieldSubject: "这个领域",
    visDesktop: "桌面端",
    visTablet: "平板",
    visMobile: "移动端",
    visSkeleton: "骨架屏",
    visLoaded: "已加载",
    visFlat: "无层级",
    visHierarchy: "清晰层级",
    visBlankVoid: "空白页面",
    visGuidedEmpty: "引导按钮",
    visAiSlop: "AI 廉价模板",
    visCrafted: "克制专业风",
    visUniformGrid: "整齐网格",
    visMasonry: "瀑布流",
    visTop: "页面顶部",
    visScrolled: "向下滚动",
    visDrawer: "侧栏分屏",
    visModal: "遮挡弹窗",
    visBuried: "重点沉底",
    visAboveFold: "首屏见重点",
    visTriggerToast: "触发提示",
    visToastSaved: "草稿已保存 · 撤销",
    visAdvanced: "高级选项",
    visClsJump: "布局跳动",
    visClsLocked: "预留槽位",
    visOptimistic: "0ms 乐观更新",
    visBlockingWait: "转圈等待",
    visTapLike: "收藏交互",
    toastNewCardPrefix: "✨ 新互动 UI 卡片：",
    visModeBuiltinUi: "内置 UI 示范",
    visModeAiCustom: "AI 动态定制 UI 预览",
    visModeBlueprint: "视觉参考蓝图",
    visBeforePlain: "升级前（朴素版）",
    visAfterStyled: "升级后（设计版）",
    visPlainWireframe: "未套用设计默认框",
    visBentoHero: "2×1 主视觉重点卡",
    visBentoHeroSub: "99.4% 记忆率 · +60 XP",
    visBentoKpi: "1×1 指标格",
    visBentoGap: "16px 间距",
    visBentoStreak: "连胜",
    visBentoActivity: "活跃趋势",
    visSkelReady: "内容加载完成",
    visSkelZeroCls: "零画面跳动 · CLS 0.00",
    visHierTitle: "发布结账模块 v2.4",
    visHierSub: "精准改动 2 个文件 · 零破坏性变更",
    visHierCta: "立即发布",
    visHierFlatActions: "[取消] [文档] [日志] [立即发布]",
    visEmptyTitle: "尚未保存任何配方",
    visEmptySub: "将日常口语修正一键变成常用专业模板。",
    visEmptyCta: "+ 创建第一个配方",
    visEmptyVoid: "无数据（0 行）",
    visEdTitle: "延迟 P99 · 极细线专业排版",
    visEdSub: "克制中性底色 · 单一重点强调色",
    visSlopTitle: "✨ 终极 AI 魔法火箭一键飙升 ✨",
    visSlopSub: "俗套荧光紫渐变 + 3 个滥用胶囊标签",
    visCardPin: "钉选",
    visCardTall: "长内容卡",
    visCardMid: "中段",
    visCardItem: "卡片",
    visStickyNav: "📌 吸顶导航栏",
    visStickySec1: "§ 01 · 首屏总览",
    visStickySec2: "§ 02 · 快速上手",
    visStickySec4: "§ 04 · API 端点（吸顶栏下依然清晰可见）",
    visStickySec5: "§ 05 · 速率限制与重试",
    visRespTile: "区块",
    visSplitMain: "主列表",
    visSplitItem: "• 项目 #101（保持清晰可读）",
    visSplitInsp: "侧边详情栏",
    visSplitDetail: "实时对照详情",
    visSplitModalWarn: "⚠ 遮挡式弹窗挡住背景上下文",
    visFoldValueProp: "清晰核心价值 ＋ 实证",
    visFoldStartFree: "免费开始",
    visFoldVisible: "▲ 100vh 首屏折线 — 主按钮一眼可见",
    visFoldStockBanner: "［过大纯装饰图库横幅］",
    visFoldBuried: "▼ 100vh 折线 — 行动按钮被埋在下方",
    visToastNonBlocking: "不打断操作轻量提示",
    visCmdPh: "输入命令...",
    visCmd1: "> 重构所选代码",
    visCmd2: "> 运行单元测试",
    visCmd3: "> 切换阅读主题",
    visDiscExport: "导出笔记",
    visDiscSubfolder: "子文件夹",
    visDiscYaml: "属性标头：YAML",
    visClsReserved: "已预留 16/9 比例空间 · CLS 0.00",
    visClsPayStable: "确认付款（位置稳固不跳动）",
    visClsLateBanner: "⚠ 延迟横幅把按钮挤下去了！(CLS 0.34)",
    visClsPayShifted: "确认付款（被挤移位！）",
    visOptInstant: "即时更新界面 ＋ 后台同步 ✓",
    visOptWaiting: "⏳ 等待 1200ms 网络响应...",
    visMicroSpring: "★ 140ms 弹性按压反馈",
  },
  ja: {
    brandSub: "開く魔導書コレクション",
    tabGrimoire: "収集冊",
    tabAtlas: "用語図鑑",
    tabQuiz: "5秒試練",
    tabVocab: "単語帳",
    tabRecipes: "レシピ",
    tabObsidian: "Obsidian",
    coverOpen: "本を開く",
    coverClose: "表紙",
    coverKicker: "VOL. 09 · インタラクティブ魔導書",
    coverTitle: "Speak to Learn",
    coverSub: "OPEN-BOOK PROMPT GRIMOIRE",
    coverCta: "魔導書を開く (Enter)",
    coverNote: "普段の言葉で話すたび、プロの言い回しカードがこの絵本にアンロックされます。",
    pauseMotion: "動き停止",
    playMotion: "動き再生",
    settingsTitle: "絵本設定",
    themeLabel: "読書テーマ",
    cadenceLabel: "コーチ頻度",
    cadenceSmart: "スマート",
    cadenceEvery: "毎回表示",
    cadenceQuiet: "静かに記録",
    customLangBadge: "カスタム原文",
    themeAuto: "自動",
    themeStoryDay: "羊皮紙(昼)",
    themeStoryNight: "深夜書斎",
    themeStoryMin: "ミニマル紙",
    themeSpatial: "ガラス",
    themeSwiss: "スイス白",
    spriteBtn: "デスクトップ精霊",
    privacySummary: "100% ローカル · マイク不使用 · キーロガーゼロ · 自動通信ゼロ",
    lvPrefix: "LV.",
    lvTitle1: "見習い",
    lvTitle2: "言葉職人",
    lvTitle3: "錬金術師",
    lvTitle4: "魔導書マスター",
    statCollected: "収集",
    statPinned: "ピン",
    statMastered: "習得",
    albumPageLeft: "P. 01 · スペル収集冊",
    albumPageRight: "P. 02 · スペルページ",
    mysteryPageRight: "P. 02 · 未解放ミッション",
    filterAll: "すべて",
    filterCollected: "収集済",
    filterLocked: "未解放 ???",
    filterPinned: "ピン留め",
    filterTodo: "未習得",
    filterDone: "習得済",
    filterWins: "好例",
    mysteryLabel: "未解放スペル",
    mysteryTitle: "??? 未知の専門用語",
    mysteryCueHint: "解放ヒント — 似た表現を話すか、今すぐ収集：",
    mysteryCollect: "アンロックして収集 (+60 XP)",
    albumTip: "ヒント：点線の ??? カードを押すと入門プロ用語をすぐ収集できます。",
    badgeUpgrade: "次はこの言い方で",
    badgeWin: "ナイスプロンプト！",
    youSaid: "あなたの日常表現",
    proPrompt: "1行プロ版プロンプト",
    whyWorks: "図鑑ノート · 効果の理由",
    whereMore: "さらに専門用語を探す場所",
    copy: "コピー",
    copied: "コピー済",
    sendChat: "チャット送信",
    attachCtx: "添付",
    pinBtn: "ピン",
    pinnedBtn: "ピン済",
    markMastered: "習得済",
    unmasteredBtn: "習得にする",
    obsidianOne: "Obsidian",
    miniLabTitle: "インタラクティブ・ミニデモ",
    prevCard: "前へ",
    nextCard: "次へ",
    atlasPageLeft: "P. 03 · 12分野インデックス",
    atlasPageRight: "P. 04 · 分野別ハンドブック",
    atlasBadge: "12分野オフライン図鑑",
    atlasSearchPh: "あいまいな言葉で検索: リムライト、詰まってる、契約...",
    atlasGroupAll: "すべて",
    atlasGroupTech: "テック・AI",
    atlasGroupCreative: "制作・デザイン",
    atlasGroupPro: "ビジネス・生活",
    atlasCuesLabel: "よくある日常表現",
    atlasTermsLabel: "入門プロ用語",
    atlasWhereLabel: "無料・権威ある用語集（自動通信ゼロ）",
    atlasCollectBtn: "収集",
    atlasCollectedBtn: "収集済",
    atlasJargonHits: "domain-jargon.md 追加一致",
    atlasMapperLabel: "AI用語マッパープロンプト",
    atlasSendMapper: "AIに用語分解を頼む",
    atlasCopyMapper: "プロンプトをコピー",
    atlasNoMatch: "オフライン12分野に未収録 — 右のAI用語マッパーを使えます！",
    quizPageLeft: "P. 05 · 試練メンター",
    quizPageRight: "P. 06 · 暗記カード",
    quizMentorTitle: "5秒アクティブリコール",
    quizMentorDesc: "日常表現を見て3秒考え、Spaceで答えを確認しましょう。",
    quizPromptLabel: "この日常表現のプロ用語とプロンプトは？",
    quizFlip: "答えを見る (Space)",
    quizGotIt: "覚えた · 習得済 (1)",
    quizAgain: "もう一度 (2)",
    quizEmpty: "1枚以上収集すると5秒試練が始まります。",
    quizAllDone: "全用語を習得済 — 全件レビュー中。",
    searchPlaceholder: "用語・話し言葉・タグを検索...",
    recipesSearch: "18種以上の公式＆カスタムレシピを検索...",
    addRecipeToggle: "+ カスタム追加",
    recipeTermPh: "用語名",
    recipeSpokenPh: "普段の言い方...",
    recipePromptPh: "コピー用1行プロンプト...",
    saveRecipe: "保存",
    deleteBtn: "削除",
    obsTitle: "ワンクリック Obsidian 同期",
    obsVaultLabel: "検出されたローカル Vault",
    obsNoVault: "Vault が見つかりません。ローカルパスを入力してください：",
    obsCustomPathPh: "ローカル Obsidian Vault パス...",
    obsFolderLabel: "保存先サブフォルダ",
    obsIncludeStarter: "公式・コミュニティレシピ18種も含める",
    obsExportBtn: "今すぐ Obsidian へ同期",
    obsAutoSync: "新規記録時のローカル自動同期（デフォルトOFF・通信ゼロ）",
    statusSent: "チャットに送信しました",
    statusSentFallback: "コピーしました（直接送信は非対応環境）",
    statusAttached: "次のメッセージに添付しました",
    statusExported: "Obsidian に同期しました",
    statusSprite: "デスクトップ精霊を起動しました",
    statusSaved: "保存しました",
    statusCollected: "魔導書に収集しました！+60 XP",
    statusPinned: "ピンを更新しました",
    demoSpoken: "日常語",
    demoSplit: "比較",
    demoPro: "プロ版",
    demoBlur: "ぼかし",
    demoAlpha: "不透明度",
    demoTemp: "温度",
    demoPad: "余白",
    demoBurst: "連続入力テスト",
    demoRawCalls: "通常呼出",
    demoDebouncedCalls: "Debounce後",
    demoYesMan: "迎合",
    demoRedTeam: "厳格レビュー",
    demoGrounded: "RAG根拠あり",
    demoUngrounded: "推測",
    demoProse: "文章",
    demoJson: "JSON",
    demoTable: "表形式",
    tabComposer: "合成",
    tabDna: "DNA",
    composerLeft: "P. 02A · スペル＆コンボ選択",
    composerRight: "P. 02B · 合成パワープロンプト",
    composerGoalLabel: "今回のゴール",
    composerGoalPh: "例：無関係なファイルを触らずAPIをリファクタ...",
    composerSelectedLabel: "選択中の用語",
    composerPickHint: "カードを2〜3枚選ぶか、公式コンボを適用：",
    composerStarterLabel: "公式コンボ",
    composerCustomLabel: "保存済みコンボ",
    composerCompileBtn: "プロンプトを合成",
    composerSaveNamePh: "コンボ名",
    composerSaveBtn: "コンボ保存",
    composerCompiledLabel: "合成プロンプト",
    composerEmptyCompiled: "用語とゴールを選ぶと合成プロンプトがここに表示されます。",
    dnaLeft: "P. 02C · 7軸プロンプト DNA",
    dnaRight: "P. 02D · 弱点レーダー",
    dnaWeakest: "強化したい領域",
    dnaBlindSpots: "セッション横断の弱点 Top 3",
    dnaNoBlindSpots: "期限切れ・未習得の弱点はありません！",
    dnaDueLabel: "復習待ち",
    dnaGoldLabel: "金箔カード",
    dnaPracticeBtn: "今すぐ復習",
    fsrsAgain: "もう一度 (1)",
    fsrsGood: "覚えた (2)",
    fsrsEasy: "完璧 (3)",
    goldFoilBadge: "GOLD FOIL",
    dueBadgeText: "期限",
    ttsBtn: "発音",
    statusComboSaved: "コンボを保存しました",
    statusComboDeleted: "コンボを削除しました",
    statusSrsGold: "金箔カードを解放！",
    statusSrsSaved: "復習スケジュール更新",
    statusComposed: "合成プロンプトを作成しました",
    statusTtsUnavailable: "音声合成は非対応です",
    selectedCount: "選択中",
    loadBtn: "読込",
    termsUnit: "用語",
    streakLabel: "連続",
    zeroResults: "0 件",
    customBadge: "カスタム",
    officialBadge: "公式",
    localBadge: "ローカル",
    repsLabel: "復習",
    beforeLabel: "改善前",
    afterLabel: "改善後",
    demoCtxUsage: "コンテキスト使用率",
    demoPrecise: "正確",
    demoCreative: "創造的",
    demoWild: "奔放",
    demoWsTitle: "心地よい視覚的な余白スペース",
    demoRedQuote: "重大な欠陥: 1) 書込APIに認証チェックなし 2) 無制限クエリが1万行超で停止。",
    demoYesQuote: "素晴らしいアイデアです！とても綺麗ですぐ公開できます！",
    demoRagGroundedQuote: "［出典: policy.md#L18］購入後30日以内であれば返金対象です。",
    demoRagGuessQuote: "返金はプランにより通常60日か90日程度です。（未検証の推測）",
    demoStructProseQuote: "はい！データについての自由形式の感想をいくつかまとめました…",
    demoStructTableQuote: "| 項目 | 値 |\n| --- | --- |\n| 形式 | 厳密テーブル |",
    volLabel: "VOL. 09",
    showOriginal: "原文を表示",
    showLocalized: "翻訳を表示",
    visualRefTitle: "ビジュアル図解",
    uiPreviewTitle: "UIデザインプレビュー",
    pronounceAria: "発音する",
    newStamp: "NEW!",
    previewBtn: "プレビュー",
    hidePreviewBtn: "プレビューを隠す",
    composerVisualStripTitle: "コンボ図解プレビュー",
    privacyGuarantees: "プライバシーとローカル保証",
    privacyShort: "プライバシー",
    langAria: "言語",
    sectionsAria: "魔導書セクション",
    dnaRadarAria: "7軸プロンプトDNAレーダー",
    defaultFieldSubject: "この分野",
    visDesktop: "PC表示",
    visTablet: "タブレット",
    visMobile: "スマホ",
    visSkeleton: "スケルトン",
    visLoaded: "読込完了",
    visFlat: "平坦な文字",
    visHierarchy: "明確な階層",
    visBlankVoid: "空白のみ",
    visGuidedEmpty: "案内CTA",
    visAiSlop: "AI量産テンプレ",
    visCrafted: "洗練デザイン",
    visUniformGrid: "均等グリッド",
    visMasonry: "メイソンリー",
    visTop: "先頭",
    visScrolled: "スクロール後",
    visDrawer: "ドロワー",
    visModal: "モーダル",
    visBuried: "CTA埋没",
    visAboveFold: "ファーストビュー",
    visTriggerToast: "トースト通知",
    visToastSaved: "下書き保存 · 元に戻す",
    visAdvanced: "詳細設定",
    visClsJump: "位置ズレ",
    visClsLocked: "領域確保",
    visOptimistic: "0ms 即時反映",
    visBlockingWait: "待機スピナー",
    visTapLike: "ブックマーク",
    toastNewCardPrefix: "✨ 新しいインタラクティブ UI カード：",
    visModeBuiltinUi: "内蔵 UI モック",
    visModeAiCustom: "AI カスタム UI プレビュー",
    visModeBlueprint: "ビジュアル設計図",
    visBeforePlain: "改善前（プレーン）",
    visAfterStyled: "改善後（スタイル適用）",
    visPlainWireframe: "未装飾デフォルト",
    visBentoHero: "2×1 ヒーロー実績",
    visBentoHeroSub: "定着率 99.4% · +60 XP",
    visBentoKpi: "1×1 指標",
    visBentoGap: "16px 余白",
    visBentoStreak: "連続記録",
    visBentoActivity: "アクティビティ推移",
    visSkelReady: "読み込み完了",
    visSkelZeroCls: "ガタつきゼロ · CLS 0.00",
    visHierTitle: "決済モジュール v2.4 を公開",
    visHierSub: "変更2ファイル · 破壊的変更ゼロ",
    visHierCta: "今すぐ公開",
    visHierFlatActions: "[キャンセル] [資料] [ログ] [公開]",
    visEmptyTitle: "保存されたレシピはまだありません",
    visEmptySub: "普段の言い換えをワンクリック定型文に保存。",
    visEmptyCta: "+ 最初のレシピを作成",
    visEmptyVoid: "データなし (0件)",
    visEdTitle: "遅延 P99 · ヘアライングリッド",
    visEdSub: "落ち着いた背景 · 厳選アクセント1色",
    visSlopTitle: "✨ 超魔法AIロケットで爆速革命 ✨",
    visSlopSub: "派手な紫グラデ＋量産型バッジ3個",
    visCardPin: "ピン",
    visCardTall: "長文メモ",
    visCardMid: "中サイズ",
    visCardItem: "カード",
    visStickyNav: "📌 固定ナビバー",
    visStickySec1: "§ 01 · 概要トップ",
    visStickySec2: "§ 02 · クイックスタート",
    visStickySec4: "§ 04 · API一覧（固定バー下で常に操作可能）",
    visStickySec5: "§ 05 · レート制限と再試行",
    visRespTile: "タイル",
    visSplitMain: "メイン一覧",
    visSplitItem: "• 項目 #101（一覧が見えたまま）",
    visSplitInsp: "詳細ドロワー",
    visSplitDetail: "横並びで詳細確認",
    visSplitModalWarn: "⚠ モーダルが背景の文脈を隠す",
    visFoldValueProp: "明確な価値提案 ＋ 実績",
    visFoldStartFree: "無料で始める",
    visFoldVisible: "▲ 100vh 境界線 — CTAがすぐ見える",
    visFoldStockBanner: "［大きすぎる装飾用バナー画像］",
    visFoldBuried: "▼ 100vh 境界線 — CTAが下に埋没",
    visToastNonBlocking: "操作を妨げない通知",
    visCmdPh: "コマンドを入力...",
    visCmd1: "> 選択範囲をリファクタ",
    visCmd2: "> 単体テストを実行",
    visCmd3: "> テーマを切り替え",
    visDiscExport: "ノート書き出し",
    visDiscSubfolder: "サブフォルダ",
    visDiscYaml: "フロントマター: YAML",
    visClsReserved: "16/9 領域を事前確保 · CLS 0.00",
    visClsPayStable: "支払いを確定（位置ズレなし）",
    visClsLateBanner: "⚠ 遅延バナーでボタンが押し下げられた！(CLS 0.34)",
    visClsPayShifted: "支払いを確定（ズレた！）",
    visOptInstant: "即時UI反映 ＋ 裏で同期 ✓",
    visOptWaiting: "⏳ 通信1200ms待機中...",
    visMicroSpring: "★ 140ms 心地よいバネ反応",
  },
  ko: {
    brandSub: "오픈북 마도서 도감",
    tabGrimoire: "마도서",
    tabAtlas: "분야 도감",
    tabQuiz: "5초 시험",
    tabVocab: "단어장",
    tabRecipes: "레시피",
    tabObsidian: "Obsidian",
    coverOpen: "책 열기",
    coverClose: "표지",
    coverKicker: "VOL. 09 · 인터랙티브 마도서",
    coverTitle: "Speak to Learn",
    coverSub: "OPEN-BOOK PROMPT GRIMOIRE",
    coverCta: "마도서 열기 (Enter)",
    coverNote: "평소 말투로 대화할 때마다 업그레이드된 프로 프롬프트 카드가 이 그림책에 수집됩니다.",
    pauseMotion: "모션 일시정지",
    playMotion: "모션 재생",
    settingsTitle: "도감 설정",
    themeLabel: "읽기 테마",
    cadenceLabel: "코칭 빈도",
    cadenceSmart: "스마트",
    cadenceEvery: "매 턴 표시",
    cadenceQuiet: "조용히 기록",
    customLangBadge: "사용자 원문",
    themeAuto: "자동",
    themeStoryDay: "양피지 낮",
    themeStoryNight: "심야 서재",
    themeStoryMin: "미니멀 종이",
    themeSpatial: "글래스",
    themeSwiss: "스위스",
    spriteBtn: "데스크톱 스프라이트",
    privacySummary: "100% 로컬 · 마이크 미사용 · 키로거 없음 · 자동 통신 제로",
    lvPrefix: "LV.",
    lvTitle1: "수련생",
    lvTitle2: "어휘 장인",
    lvTitle3: "연금술사",
    lvTitle4: "마도서 마스터",
    statCollected: "수집",
    statPinned: "고정",
    statMastered: "완료",
    albumPageLeft: "P. 01 · 주문 수집 앨범",
    albumPageRight: "P. 02 · 주문 상세 페이지",
    mysteryPageRight: "P. 02 · 미해금 미션",
    filterAll: "전체",
    filterCollected: "수집됨",
    filterLocked: "미해금 ???",
    filterPinned: "고정됨",
    filterTodo: "미완료",
    filterDone: "완료",
    filterWins: "베스트",
    mysteryLabel: "미해금 주문",
    mysteryTitle: "??? 미발견 전문 용어",
    mysteryCueHint: "해금 단서 — 비슷한 말을 하거나 지금 바로 수집:",
    mysteryCollect: "해금 및 수집 (+60 XP)",
    albumTip: "팁: 점선 ??? 카드를 누르면 입문용 전문 용어를 바로 수집할 수 있습니다.",
    badgeUpgrade: "업그레이드 주문",
    badgeWin: "훌륭한 프롬프트!",
    youSaid: "내가 한 말",
    proPrompt: "한 줄 프로 프롬프트",
    whyWorks: "도감 노트 · 핵심 이유",
    whereMore: "더 많은 전문 용어를 찾는 곳",
    copy: "복사",
    copied: "복사됨",
    sendChat: "채팅 전송",
    attachCtx: "첨부",
    pinBtn: "고정",
    pinnedBtn: "고정됨",
    markMastered: "학습 완료",
    unmasteredBtn: "완료 표시",
    obsidianOne: "Obsidian",
    miniLabTitle: "인터랙티브 미니 데모",
    prevCard: "이전",
    nextCard: "다음",
    atlasPageLeft: "P. 03 · 12개 분야 검색",
    atlasPageRight: "P. 04 · 분야 핸드북",
    atlasBadge: "12개 분야 오프라인",
    atlasSearchPh: "모호한 표현 검색: 림라이트, 답답함, 계약...",
    atlasGroupAll: "전체 분야",
    atlasGroupTech: "테크 & AI",
    atlasGroupCreative: "크리에이티브",
    atlasGroupPro: "비즈니스 & 라이프",
    atlasCuesLabel: "보통 이렇게 말해요",
    atlasTermsLabel: "핵심 입문 용어",
    atlasWhereLabel: "무료 권위 용어집 (자동 통신 없음)",
    atlasCollectBtn: "수집",
    atlasCollectedBtn: "수집됨",
    atlasJargonHits: "domain-jargon.md 추가 결과",
    atlasMapperLabel: "AI 분야 용어 매퍼 프롬프트",
    atlasSendMapper: "AI에게 용어 매핑 요청",
    atlasCopyMapper: "프롬프트 복사",
    atlasNoMatch: "오프라인 12개 분야에 없음 — 오른쪽 AI 매퍼 프롬프트를 보내보세요!",
    quizPageLeft: "P. 05 · 시험 멘토",
    quizPageRight: "P. 06 · 회상 카드",
    quizMentorTitle: "5초 능동 회상 시험",
    quizMentorDesc: "일상 표현을 보고 3초 떠올린 뒤 Space로 정답을 확인하세요.",
    quizPromptLabel: "이 표현의 전문 용어와 프로 프롬프트는?",
    quizFlip: "정답 보기 (Space)",
    quizGotIt: "기억함 · 완료 (1)",
    quizAgain: "다시 복습 (2)",
    quizEmpty: "1장 이상 수집하면 5초 시험을 시작할 수 있습니다.",
    quizAllDone: "모든 용어를 마스터했습니다 — 전체 복습 중.",
    searchPlaceholder: "용어, 구어체 표현, 태그 검색...",
    recipesSearch: "18개 이상 공식 및 커스텀 레시피 필터...",
    addRecipeToggle: "+ 커스텀 레시피",
    recipeTermPh: "개념 이름",
    recipeSpokenPh: "일상적인 표현...",
    recipePromptPh: "바로 쓰는 한 줄 프롬프트...",
    saveRecipe: "저장",
    deleteBtn: "삭제",
    obsTitle: "원클릭 로컬 Obsidian 동기화",
    obsVaultLabel: "감지된 로컬 Vault",
    obsNoVault: "자동 감지된 Vault가 없습니다. 아래에 경로를 입력하세요:",
    obsCustomPathPh: "로컬 Obsidian Vault 경로...",
    obsFolderLabel: "Vault 내 하위 폴더",
    obsIncludeStarter: "공식 + 커뮤니티 레시피 18종 포함",
    obsExportBtn: "지금 Obsidian으로 동기화",
    obsAutoSync: "새 항목 기록 시 로컬 자동 동기화 (기본 꺼짐 · 네트워크 0)",
    statusSent: "대화로 전송했습니다",
    statusSentFallback: "복사됨 (이 환경에서는 직접 전송 불가)",
    statusAttached: "다음 메시지 컨텍스트로 첨부했습니다",
    statusExported: "Obsidian 동기화 완료",
    statusSprite: "데스크톱 스프라이트 실행됨",
    statusSaved: "저장됨",
    statusCollected: "마도서에 수집되었습니다! +60 XP",
    statusPinned: "고정 상태가 변경됨",
    demoSpoken: "일상어",
    demoSplit: "비교",
    demoPro: "프로",
    demoBlur: "블러",
    demoAlpha: "불투명도",
    demoTemp: "온도",
    demoPad: "여백",
    demoBurst: "빠른 입력 시뮬레이션",
    demoRawCalls: "원본 호출",
    demoDebouncedCalls: "디바운스 후",
    demoYesMan: "칭찬 위주",
    demoRedTeam: "레드팀 검증",
    demoGrounded: "RAG 근거",
    demoUngrounded: "추측",
    demoProse: "문장",
    demoJson: "JSON",
    demoTable: "표",
    tabComposer: "조합기",
    tabDna: "DNA",
    composerLeft: "P. 02A · 주문 & 콤보 선택",
    composerRight: "P. 02B · 조합 파워 프롬프트",
    composerGoalLabel: "목표",
    composerGoalPh: "예: 무관한 파일은 건드리지 않고 API 리팩토링...",
    composerSelectedLabel: "선택한 용어",
    composerPickHint: "카드 2~3개를 선택하거나 스타터 콤보를 불러오세요:",
    composerStarterLabel: "스타터 콤보",
    composerCustomLabel: "저장된 콤보",
    composerCompileBtn: "프롬프트 조합하기",
    composerSaveNamePh: "콤보 이름",
    composerSaveBtn: "콤보 저장",
    composerCompiledLabel: "조합된 파워 프롬프트",
    composerEmptyCompiled: "용어와 목표를 입력하면 조합 프롬프트가 생성됩니다.",
    dnaLeft: "P. 02C · 7축 프롬프트 DNA",
    dnaRight: "P. 02D · 블라인드 스팟",
    dnaWeakest: "취약 영역",
    dnaBlindSpots: "세션 간 핵심 약점 Top 3",
    dnaNoBlindSpots: "복습이 필요한 약점이 없습니다!",
    dnaDueLabel: "복습 예정",
    dnaGoldLabel: "골드 포일",
    dnaPracticeBtn: "바로 퀴즈",
    fsrsAgain: "다시 (1)",
    fsrsGood: "기억함 (2)",
    fsrsEasy: "완벽 (3)",
    goldFoilBadge: "GOLD FOIL",
    dueBadgeText: "예정",
    ttsBtn: "발음",
    statusComboSaved: "콤보 저장됨",
    statusComboDeleted: "콤보 삭제됨",
    statusSrsGold: "골드 포일 해금!",
    statusSrsSaved: "복습 일정이 업데이트됨",
    statusComposed: "파워 프롬프트 생성됨",
    statusTtsUnavailable: "음성 합성을 사용할 수 없습니다",
    selectedCount: "선택됨",
    loadBtn: "불러오기",
    termsUnit: "개 용어",
    streakLabel: "연속",
    zeroResults: "결과 0건",
    customBadge: "커스텀",
    officialBadge: "공식",
    localBadge: "로컬",
    repsLabel: "복습",
    beforeLabel: "개선 전",
    afterLabel: "개선 후",
    demoCtxUsage: "컨텍스트 사용량",
    demoPrecise: "정확",
    demoCreative: "창의",
    demoWild: "발산",
    demoWsTitle: "시원하고 정돈된 여백 공간",
    demoRedQuote: "치명적 결함: 1) 쓰기 API 권한 검증 누락; 2) 무제한 쿼리가 1만 행 초과 시 지연됨.",
    demoYesQuote: "좋은 생각입니다! 아주 깔끔해서 바로 배포해도 되겠어요!",
    demoRagGroundedQuote: "[출처: policy.md#L18] 구매 후 30일 이내 환불 가능합니다.",
    demoRagGuessQuote: "환불은 보통 요금제에 따라 60~90일 정도입니다. (미검증 추측)",
    demoStructProseQuote: "물론이죠! 데이터에 대한 생각을 자유로운 문단으로 적어볼게요...",
    demoStructTableQuote: "| 항목 | 값 |\n| --- | --- |\n| 형식 | 엄격한 표 |",
    volLabel: "VOL. 09",
    showOriginal: "원문 보기",
    showLocalized: "번역 보기",
    visualRefTitle: "비주얼 레퍼런스",
    uiPreviewTitle: "UI 디자인 프리뷰",
    pronounceAria: "발음 듣기",
    newStamp: "신규!",
    previewBtn: "미리보기",
    hidePreviewBtn: "미리보기 숨기기",
    composerVisualStripTitle: "콤보 비주얼 프리뷰",
    privacyGuarantees: "개인정보 및 로컬 보장",
    privacyShort: "개인정보",
    langAria: "언어",
    sectionsAria: "마도서 섹션",
    dnaRadarAria: "7축 프롬프트 DNA 레이더",
    defaultFieldSubject: "이 분야",
    visDesktop: "데스크톱",
    visTablet: "태블릿",
    visMobile: "모바일",
    visSkeleton: "스켈레톤",
    visLoaded: "로드됨",
    visFlat: "평면 텍스트",
    visHierarchy: "명확한 위계",
    visBlankVoid: "빈 화면",
    visGuidedEmpty: "가이드 CTA",
    visAiSlop: "AI 양산형",
    visCrafted: "정제된 UI",
    visUniformGrid: "균일 그리드",
    visMasonry: "메이슨리",
    visTop: "상단",
    visScrolled: "스크롤 후",
    visDrawer: "분할 / 드로어",
    visModal: "차단 모달",
    visBuried: "CTA 묻힘",
    visAboveFold: "첫 화면 노출",
    visTriggerToast: "토스트 실행",
    visToastSaved: "초안 저장됨 · 실행 취소",
    visAdvanced: "고급 설정",
    visClsJump: "레이아웃 밀림",
    visClsLocked: "영역 고정",
    visOptimistic: "0ms 낙관적 UI",
    visBlockingWait: "로딩 대기",
    visTapLike: "북마크",
    toastNewCardPrefix: "✨ 새 인터랙티브 UI 카드: ",
    visModeBuiltinUi: "내장 UI 목업",
    visModeAiCustom: "AI 맞춤 UI 프리뷰",
    visModeBlueprint: "비주얼 블루프린트",
    visBeforePlain: "적용 전 (기본)",
    visAfterStyled: "적용 후 (스타일)",
    visPlainWireframe: "기본 무스타일",
    visBentoHero: "2×1 히어로 핵심 카드",
    visBentoHeroSub: "기억률 99.4% · +60 XP",
    visBentoKpi: "1×1 지표",
    visBentoGap: "16px 간격",
    visBentoStreak: "연속 달성",
    visBentoActivity: "활동 추이",
    visSkelReady: "콘텐츠 준비 완료",
    visSkelZeroCls: "레이아웃 흔들림 0 · CLS 0.00",
    visHierTitle: "결제 모듈 v2.4 배포",
    visHierSub: "파일 2개 정밀 수정 · 호환성 파괴 0",
    visHierCta: "릴리스 배포",
    visHierFlatActions: "[취소] [문서] [로그] [배포]",
    visEmptyTitle: "저장된 레시피가 아직 없습니다",
    visEmptySub: "자주 쓰는 교정 문장을 원클릭 템플릿으로 만드세요.",
    visEmptyCta: "+ 첫 레시피 만들기",
    visEmptyVoid: "데이터 없음 (0행)",
    visEdTitle: "지연 P99 · 헤어라인 그리드",
    visEdSub: "차분한 중성 배경 · 절제된 포인트 색상 1개",
    visSlopTitle: "✨ 초강력 AI 매직 로켓 부스터 ✨",
    visSlopSub: "촌스러운 보라색 그라데이션 + 상투적 배지 3개",
    visCardPin: "핀",
    visCardTall: "긴 메모",
    visCardMid: "중간",
    visCardItem: "카드",
    visStickyNav: "📌 상단 고정 내비",
    visStickySec1: "§ 01 · 상단 개요",
    visStickySec2: "§ 02 · 빠른 시작",
    visStickySec4: "§ 04 · API 엔드포인트 (고정 바 아래 유지)",
    visStickySec5: "§ 05 · 속도 제한 및 재시도",
    visRespTile: "타일",
    visSplitMain: "메인 목록",
    visSplitItem: "• 항목 #101 (맥락 유지됨)",
    visSplitInsp: "상세 패널",
    visSplitDetail: "실시간 측면 상세",
    visSplitModalWarn: "⚠ 차단 모달이 배경 맥락을 가림",
    visFoldValueProp: "명확한 핵심 가치 + 근거",
    visFoldStartFree: "무료 시작",
    visFoldVisible: "▲ 100vh 첫 화면 경계 — CTA 즉시 노출",
    visFoldStockBanner: "[지나치게 큰 장식용 배너 이미지]",
    visFoldBuried: "▼ 100vh 경계 — CTA가 아래에 묻힘",
    visToastNonBlocking: "작업 방해 없는 알림",
    visCmdPh: "명령어 입력...",
    visCmd1: "> 선택 영역 리팩토링",
    visCmd2: "> 단위 테스트 실행",
    visCmd3: "> 테마 전환",
    visDiscExport: "노트 내보내기",
    visDiscSubfolder: "하위 폴더",
    visDiscYaml: "프론트매터: YAML",
    visClsReserved: "16/9 비율 영역 고정 · CLS 0.00",
    visClsPayStable: "결제 확인 (위치 고정)",
    visClsLateBanner: "⚠ 늦게 뜬 배너가 버튼을 밀어냄! (CLS 0.34)",
    visClsPayShifted: "결제 확인 (밀림!)",
    visOptInstant: "즉시 UI 반영 + 백그라운드 동기화 ✓",
    visOptWaiting: "⏳ 1200ms 응답 대기 중...",
    visMicroSpring: "★ 140ms 탄성 피드백",
  },
  es: {
    brandSub: "Grimorio Abierto",
    tabGrimoire: "Grimorio",
    tabAtlas: "Atlas",
    tabQuiz: "Quiz 5s",
    tabVocab: "Glosario",
    tabRecipes: "Recetas",
    tabObsidian: "Obsidian",
    coverOpen: "Abrir libro",
    coverClose: "Portada",
    coverKicker: "VOL. 09 · GRIMORIO INTERACTIVO",
    coverTitle: "Speak to Learn",
    coverSub: "OPEN-BOOK PROMPT GRIMOIRE",
    coverCta: "Abrir el grimorio (Enter)",
    coverNote: "Habla con naturalidad. Cada mejora profesional desbloquea una carta coleccionable en tu libro local.",
    pauseMotion: "Pausar anim.",
    playMotion: "Activar anim.",
    settingsTitle: "Ajustes del Grimorio",
    themeLabel: "Tema de lectura",
    cadenceLabel: "Frecuencia del Coach",
    cadenceSmart: "Inteligente",
    cadenceEvery: "Cada turno",
    cadenceQuiet: "Silencioso",
    customLangBadge: "Original local",
    themeAuto: "Auto",
    themeStoryDay: "Pergamino Día",
    themeStoryNight: "Biblioteca Noche",
    themeStoryMin: "Papel Mínimo",
    themeSpatial: "Glass",
    themeSwiss: "Swiss",
    spriteBtn: "Sprite de escritorio",
    privacySummary: "100% local · Cero micrófono · Cero keylogger · Cero red automática",
    lvPrefix: "NV.",
    lvTitle1: "Aprendiz",
    lvTitle2: "Orfebre",
    lvTitle3: "Alquimista",
    lvTitle4: "Maestro",
    statCollected: "Colección",
    statPinned: "Fijadas",
    statMastered: "Dominadas",
    albumPageLeft: "P. 01 · Álbum de Hechizos",
    albumPageRight: "P. 02 · Página de Hechizo",
    mysteryPageRight: "P. 02 · Misión Misteriosa",
    filterAll: "Todas",
    filterCollected: "Colección",
    filterLocked: "Misterio ???",
    filterPinned: "Fijadas",
    filterTodo: "Por aprender",
    filterDone: "Dominadas",
    filterWins: "Aciertos",
    mysteryLabel: "HECHIZO MISTERIOSO",
    mysteryTitle: "??? Término Pro por descubrir",
    mysteryCueHint: "Pista — di algo parecido o desbloquéalo ahora:",
    mysteryCollect: "Desbloquear y guardar (+60 XP)",
    albumTip: "Consejo: Pulsa cartas ??? para coleccionar términos clave al instante.",
    badgeUpgrade: "Hechizo mejorado",
    badgeWin: "¡Buen Prompt!",
    youSaid: "Pista · Dijiste",
    proPrompt: "Prompt Pro en 1 línea",
    whyWorks: "Nota · Por qué funciona",
    whereMore: "Dónde encontrar más términos",
    copy: "Copiar",
    copied: "Copiado",
    sendChat: "Usar en chat",
    attachCtx: "Adjuntar",
    pinBtn: "Fijar",
    pinnedBtn: "Fijada",
    markMastered: "Dominado",
    unmasteredBtn: "Marcar aprendido",
    obsidianOne: "Obsidian",
    miniLabTitle: "Micro-Demo Interactivo",
    prevCard: "Ant.",
    nextCard: "Sig.",
    atlasPageLeft: "P. 03 · Buscador 12 Industrias",
    atlasPageRight: "P. 04 · Manual de Campo",
    atlasBadge: "12 Industrias",
    atlasSearchPh: "Busca frases vagas: luz borde, apretado, contrato...",
    atlasGroupAll: "Todas",
    atlasGroupTech: "Tech e IA",
    atlasGroupCreative: "Creatividad",
    atlasGroupPro: "Negocios y Vida",
    atlasCuesLabel: "Cómo se dice normalmente",
    atlasTermsLabel: "Términos clave",
    atlasWhereLabel: "Glosarios gratuitos de referencia (cero red auto)",
    atlasCollectBtn: "Guardar",
    atlasCollectedBtn: "Guardado",
    atlasJargonHits: "Coincidencias extra en domain-jargon.md",
    atlasMapperLabel: "Prompt para mapear el sector con IA",
    atlasSendMapper: "Pedir mapa a la IA",
    atlasCopyMapper: "Copiar prompt",
    atlasNoMatch: "Aún no está en el atlas offline — usa el prompt de la derecha.",
    quizPageLeft: "P. 05 · Mentor",
    quizPageRight: "P. 06 · Carta de repaso",
    quizMentorTitle: "Recuerdo activo en 5s",
    quizMentorDesc: "Lee la pista cotidiana 3 segundos y pulsa Space para revelar.",
    quizPromptLabel: "¿Cuál es el término y prompt profesional?",
    quizFlip: "Revelar respuesta (Space)",
    quizGotIt: "Lo sé · Dominado (1)",
    quizAgain: "Repasar luego (2)",
    quizEmpty: "Colecciona al menos 1 carta para empezar el quiz de 5 segundos.",
    quizAllDone: "Todo dominado — repasando el mazo completo.",
    searchPlaceholder: "Buscar términos, frases cotidianas, etiquetas...",
    recipesSearch: "Filtrar 18+ recetas oficiales y propias...",
    addRecipeToggle: "+ Receta propia",
    recipeTermPh: "Nombre del concepto",
    recipeSpokenPh: "Cómo lo dices normalmente...",
    recipePromptPh: "Prompt profesional en 1 línea...",
    saveRecipe: "Guardar",
    deleteBtn: "Borrar",
    obsTitle: "Sincronización local con Obsidian",
    obsVaultLabel: "Vault local detectado",
    obsNoVault: "No se detectó un Vault automáticamente; escribe la ruta local:",
    obsCustomPathPh: "Ruta local del Vault de Obsidian...",
    obsFolderLabel: "Subcarpeta dentro del Vault",
    obsIncludeStarter: "Incluir las 18 recetas oficiales y de comunidad",
    obsExportBtn: "Sincronizar notas a Obsidian",
    obsAutoSync: "Autosincronización local opcional (apagada por defecto, 0 red)",
    statusSent: "Enviado a la conversación",
    statusSentFallback: "Prompt copiado (envío directo no disponible)",
    statusAttached: "Adjuntado al próximo mensaje",
    statusExported: "Sincronizado con Obsidian",
    statusSprite: "Sprite iniciado",
    statusSaved: "Guardado",
    statusCollected: "¡Guardado en tu grimorio! +60 XP",
    statusPinned: "Fijado actualizado",
    demoSpoken: "Cotidiano",
    demoSplit: "Comparar",
    demoPro: "Pro",
    demoBlur: "Desenfoque",
    demoAlpha: "Opacidad",
    demoTemp: "Temperatura",
    demoPad: "Espaciado",
    demoBurst: "Simular escritura rápida",
    demoRawCalls: "Sin filtro",
    demoDebouncedCalls: "Con debounce",
    demoYesMan: "Adulador",
    demoRedTeam: "Crítica dura",
    demoGrounded: "RAG con fuentes",
    demoUngrounded: "Sin fuentes",
    demoProse: "Texto",
    demoJson: "JSON",
    demoTable: "Tabla",
    tabComposer: "Compositor",
    tabDna: "ADN",
    composerLeft: "P. 02A · Elige hechizos y combos",
    composerRight: "P. 02B · Prompt compuesto",
    composerGoalLabel: "Objetivo corto",
    composerGoalPh: "Ej.: Refactorizar la API sin tocar archivos ajenos...",
    composerSelectedLabel: "Términos seleccionados",
    composerPickHint: "Elige 2–3 cartas o carga un combo inicial:",
    composerStarterLabel: "Combos iniciales",
    composerCustomLabel: "Combos guardados",
    composerCompileBtn: "Compilar Prompt Pro",
    composerSaveNamePh: "Nombre del combo",
    composerSaveBtn: "Guardar combo",
    composerCompiledLabel: "Prompt compuesto",
    composerEmptyCompiled: "Elige términos y un objetivo para compilar tu prompt.",
    dnaLeft: "P. 02C · ADN de 7 ejes",
    dnaRight: "P. 02D · Puntos ciegos",
    dnaWeakest: "Dominios más débiles",
    dnaBlindSpots: "Top 3 puntos ciegos entre sesiones",
    dnaNoBlindSpots: "¡Sin pendientes ni puntos ciegos ahora mismo!",
    dnaDueLabel: "Pendientes",
    dnaGoldLabel: "Dorada",
    dnaPracticeBtn: "Practicar",
    fsrsAgain: "Otra vez (1)",
    fsrsGood: "Bien (2)",
    fsrsEasy: "Fácil (3)",
    goldFoilBadge: "GOLD FOIL",
    dueBadgeText: "PEND",
    ttsBtn: "TTS",
    statusComboSaved: "Combo guardado",
    statusComboDeleted: "Combo eliminado",
    statusSrsGold: "¡Carta GOLD FOIL desbloqueada!",
    statusSrsSaved: "Repaso programado",
    statusComposed: "Prompt compilado",
    statusTtsUnavailable: "Voz no disponible aquí",
    selectedCount: "seleccionados",
    loadBtn: "Cargar",
    termsUnit: "términos",
    streakLabel: "RACHA",
    zeroResults: "0 resultados",
    customBadge: "Propio",
    officialBadge: "Oficial",
    localBadge: "LOCAL",
    repsLabel: "repasos",
    beforeLabel: "Antes",
    afterLabel: "Después",
    demoCtxUsage: "Uso de contexto",
    demoPrecise: "preciso",
    demoCreative: "creativo",
    demoWild: "libre",
    demoWsTitle: "Espacio visual limpio y respirable",
    demoRedQuote: "Fallos críticos: 1) Sin control de auth al escribir; 2) Consulta sin límite bloquea tras 10k filas.",
    demoYesQuote: "¡Gran idea! Se ve impecable y listo para publicar.",
    demoRagGroundedQuote: "[Fuente: policy.md#L18] Los reembolsos aplican dentro de los 30 días de compra.",
    demoRagGuessQuote: "Los reembolsos suelen ser de 60 o 90 días según el plan. (Suposición sin fuente)",
    demoStructProseQuote: "¡Claro! Aquí tienes algunas ideas sobre tus datos en párrafos libres...",
    demoStructTableQuote: "| Campo | Valor |\n| --- | --- |\n| Formato | Tabla estricta |",
    volLabel: "VOL. 09",
    showOriginal: "Ver original",
    showLocalized: "Ver traducido",
    visualRefTitle: "Referencia Visual",
    uiPreviewTitle: "Vista Previa de UI",
    pronounceAria: "Pronunciar",
    newStamp: "¡NUEVO!",
    previewBtn: "Vista previa",
    hidePreviewBtn: "Ocultar vista",
    composerVisualStripTitle: "Esquema Visual del Combo",
    privacyGuarantees: "Privacidad y Garantías Locales",
    privacyShort: "Privacidad",
    langAria: "Idioma",
    sectionsAria: "Secciones del Grimorio",
    dnaRadarAria: "Radar ADN de Prompts de 7 ejes",
    defaultFieldSubject: "este campo",
    visDesktop: "Escritorio",
    visTablet: "Tablet",
    visMobile: "Móvil",
    visSkeleton: "Skeleton",
    visLoaded: "Cargado",
    visFlat: "Texto plano",
    visHierarchy: "Jerarquía clara",
    visBlankVoid: "Vacío",
    visGuidedEmpty: "CTA guiado",
    visAiSlop: "Cliché IA",
    visCrafted: "UI Editorial",
    visUniformGrid: "Cuadrícula",
    visMasonry: "Masonry",
    visTop: "Arriba",
    visScrolled: "Desplazado",
    visDrawer: "Panel lateral",
    visModal: "Modal bloqueo",
    visBuried: "CTA oculto",
    visAboveFold: "Sobre pliegue",
    visTriggerToast: "Lanzar Toast",
    visToastSaved: "Guardado · Deshacer",
    visAdvanced: "Avanzado",
    visClsJump: "Salto CLS",
    visClsLocked: "Espacio fijo",
    visOptimistic: "0ms Optimista",
    visBlockingWait: "Espera lenta",
    visTapLike: "Marcador",
    toastNewCardPrefix: "✨ Nueva tarjeta UI interactiva: ",
    visModeBuiltinUi: "Mockup UI Integrado",
    visModeAiCustom: "Vista UI Personalizada IA",
    visModeBlueprint: "Plano Visual",
    visBeforePlain: "Antes (Plano)",
    visAfterStyled: "Después (Estilizado)",
    visPlainWireframe: "Sin estilo base",
    visBentoHero: "2×1 Bloque Principal",
    visBentoHeroSub: "99.4% Retención · +60 XP",
    visBentoKpi: "1×1 Métrica",
    visBentoGap: "16px margen",
    visBentoStreak: "Racha",
    visBentoActivity: "Actividad",
    visSkelReady: "Contenido listo",
    visSkelZeroCls: "0 saltos visuales · CLS 0.00",
    visHierTitle: "Desplegar Checkout v2.4",
    visHierSub: "2 archivos precisos · 0 cambios rotos",
    visHierCta: "Publicar ahora",
    visHierFlatActions: "[Cancelar] [Docs] [Logs] [Publicar]",
    visEmptyTitle: "Aún no hay recetas guardadas",
    visEmptySub: "Convierte cualquier mejora oral en plantilla a 1 clic.",
    visEmptyCta: "+ Crear primera receta",
    visEmptyVoid: "Sin datos (0 filas)",
    visEdTitle: "Latencia P99 · Rejilla fina",
    visEdSub: "Superficie neutra · 1 acento preciso",
    visSlopTitle: "✨ Cohete Mágico IA Ultra Pro ✨",
    visSlopSub: "Degradado púrpura chillón + 3 etiquetas cliché",
    visCardPin: "Nota",
    visCardTall: "Nota alta",
    visCardMid: "Media",
    visCardItem: "Tarjeta",
    visStickyNav: "📌 Barra fija",
    visStickySec1: "§ 01 · Resumen inicial",
    visStickySec2: "§ 02 · Inicio rápido",
    visStickySec4: "§ 04 · Endpoints API (visible bajo barra fija)",
    visStickySec5: "§ 05 · Límites y reintentos",
    visRespTile: "Bloque",
    visSplitMain: "Lista principal",
    visSplitItem: "• Ítem #101 (sigue legible)",
    visSplitInsp: "Inspector",
    visSplitDetail: "Detalle lateral en vivo",
    visSplitModalWarn: "⚠ El modal bloquea y oculta el contexto",
    visFoldValueProp: "Propuesta de valor clara + Prueba",
    visFoldStartFree: "Empezar gratis",
    visFoldVisible: "▲ LÍNEA 100vh — CTA VISIBLE",
    visFoldStockBanner: "[Banner decorativo gigante sin valor]",
    visFoldBuried: "▼ LÍNEA 100vh — CTA OCULTO ABAJO",
    visToastNonBlocking: "Aviso sin bloqueo",
    visCmdPh: "Escribe un comando...",
    visCmd1: "> Refactorizar selección",
    visCmd2: "> Ejecutar tests",
    visCmd3: "> Cambiar tema",
    visDiscExport: "Exportar notas",
    visDiscSubfolder: "Subcarpeta",
    visDiscYaml: "Metadatos: YAML",
    visClsReserved: "Espacio 16/9 reservado · CLS 0.00",
    visClsPayStable: "Confirmar pago (Sin saltos)",
    visClsLateBanner: "⚠ ¡Banner tardío empujó el botón! (CLS 0.34)",
    visClsPayShifted: "Confirmar pago (¡Movido!)",
    visOptInstant: "UI al instante + sync fondo ✓",
    visOptWaiting: "⏳ Esperando 1200ms...",
    visMicroSpring: "★ Rebote táctil 140ms",
  },
};

const LANG_OPTIONS = [
  ["en", "EN"],
  ["zh-HK", "廣東話"],
  ["zh-CN", "简体"],
  ["ja", "日本語"],
  ["ko", "한국어"],
  ["es", "ES"],
];

const VALID_THEMES = ["auto", "storybook-day", "storybook-night", "storybook-minimal", "spatial", "swiss"];
const VALID_TABS = ["coach", "composer", "dna", "atlas", "quiz", "vocab", "recipes", "obsidian"];

// Pixel Relic Icons (16x16 crispEdges SVG)
const RELIC_SVGS = {
  ui: '<svg class="pixel-art" width="26" height="26" viewBox="0 0 16 16" aria-hidden="true"><rect x="2" y="2" width="12" height="12" fill="#0F766E"/><rect x="3" y="3" width="10" height="4" fill="#FAF4E6"/><rect x="3" y="8" width="4" height="5" fill="#DFB152"/><rect x="8" y="8" width="5" height="5" fill="#5EEAD4"/></svg>',
  photo: '<svg class="pixel-art" width="26" height="26" viewBox="0 0 16 16" aria-hidden="true"><rect x="2" y="5" width="12" height="8" fill="#232838"/><rect x="5" y="3" width="6" height="2" fill="#DFB152"/><rect x="6" y="7" width="4" height="4" fill="#5EEAD4"/><rect x="7" y="8" width="2" height="2" fill="#FFF6DE"/><rect x="11" y="6" width="2" height="1" fill="#F59E6C"/></svg>',
  shield: '<svg class="pixel-art" width="26" height="26" viewBox="0 0 16 16" aria-hidden="true"><rect x="3" y="2" width="10" height="8" fill="#B84A24"/><rect x="4" y="10" width="8" height="2" fill="#B84A24"/><rect x="6" y="12" width="4" height="2" fill="#B84A24"/><rect x="5" y="4" width="6" height="5" fill="#DFB152"/><rect x="7" y="5" width="2" height="3" fill="#FAF4E6"/></svg>',
  json: '<svg class="pixel-art" width="26" height="26" viewBox="0 0 16 16" aria-hidden="true"><rect x="2" y="2" width="12" height="12" fill="#1F2433"/><rect x="4" y="4" width="2" height="8" fill="#5EEAD4"/><rect x="10" y="4" width="2" height="8" fill="#5EEAD4"/><rect x="7" y="6" width="2" height="1" fill="#DFB152"/><rect x="7" y="9" width="2" height="1" fill="#F59E6C"/></svg>',
  sword: '<svg class="pixel-art" width="26" height="26" viewBox="0 0 16 16" aria-hidden="true"><rect x="10" y="2" width="3" height="3" fill="#DFB152"/><rect x="8" y="4" width="3" height="3" fill="#5EEAD4"/><rect x="6" y="6" width="3" height="3" fill="#FAF4E6"/><rect x="3" y="9" width="4" height="2" fill="#B84A24"/><rect x="2" y="11" width="3" height="3" fill="#5B3120"/></svg>',
  coin: '<svg class="pixel-art" width="26" height="26" viewBox="0 0 16 16" aria-hidden="true"><rect x="4" y="2" width="8" height="12" fill="#C28212"/><rect x="2" y="4" width="12" height="8" fill="#DFB152"/><rect x="6" y="4" width="4" height="8" fill="#FFF6DE"/><rect x="7" y="6" width="2" height="4" fill="#C28212"/></svg>',
  star: '<svg class="pixel-art" width="26" height="26" viewBox="0 0 16 16" aria-hidden="true"><rect x="7" y="1" width="2" height="14" fill="#DFB152"/><rect x="1" y="7" width="14" height="2" fill="#DFB152"/><rect x="4" y="4" width="8" height="8" fill="#F2C96B"/><rect x="6" y="6" width="4" height="4" fill="#FFF6DE"/></svg>',
  scale: '<svg class="pixel-art" width="26" height="26" viewBox="0 0 16 16" aria-hidden="true"><rect x="7" y="2" width="2" height="11" fill="#DFB152"/><rect x="3" y="4" width="10" height="2" fill="#DFB152"/><rect x="2" y="6" width="4" height="3" fill="#5EEAD4"/><rect x="10" y="6" width="4" height="3" fill="#F59E6C"/><rect x="4" y="12" width="8" height="2" fill="#5B3120"/></svg>',
  lock: '<svg class="pixel-art" width="26" height="26" viewBox="0 0 16 16" aria-hidden="true"><rect x="5" y="2" width="6" height="5" fill="none" stroke="#6E6256" stroke-width="2"/><rect x="3" y="6" width="10" height="8" fill="#6E6256"/><rect x="7" y="9" width="2" height="3" fill="#FAF4E6"/></svg>',
};

const CAT_SVG = `<svg class="pixel-art anim-idle" width="84" height="84" viewBox="0 0 24 24" aria-hidden="true">
  <rect x="4" y="4" width="3" height="4" fill="#232838"/><rect x="5" y="5" width="1" height="2" fill="#F4A5AE"/>
  <rect x="17" y="4" width="3" height="4" fill="#232838"/><rect x="18" y="5" width="1" height="2" fill="#F4A5AE"/>
  <rect x="5" y="7" width="14" height="11" fill="#232838"/><rect x="6" y="8" width="12" height="9" fill="#323A52"/>
  <rect x="8" y="14" width="8" height="4" fill="#FBF5E8"/>
  <rect x="6" y="10" width="5" height="3" fill="#DFB152"/><rect x="7" y="11" width="3" height="1" fill="#0F766E"/>
  <rect x="11" y="11" width="2" height="1" fill="#DFB152"/>
  <rect x="13" y="10" width="5" height="3" fill="#DFB152"/><rect x="14" y="11" width="3" height="1" fill="#0F766E"/>
  <rect x="6" y="13" width="1" height="1" fill="#F4A5AE"/><rect x="17" y="13" width="1" height="1" fill="#F4A5AE"/>
  <rect x="6" y="17" width="12" height="5" fill="#B84A24"/><rect x="7" y="18" width="4" height="3" fill="#FAF4E6"/>
  <rect x="13" y="18" width="4" height="3" fill="#FAF4E6"/><rect x="11" y="18" width="2" height="3" fill="#5B3120"/>
</svg>`;

const BRAND_SVG = `<svg class="pixel-art" width="20" height="20" viewBox="0 0 16 16" aria-hidden="true">
  <rect x="2" y="2" width="12" height="12" fill="#DFB152"/>
  <rect x="3" y="3" width="10" height="10" fill="#FAF4E6"/>
  <rect x="2" y="2" width="2" height="12" fill="#B84A24"/>
  <rect x="5" y="5" width="6" height="1" fill="#221E1A"/>
  <rect x="5" y="7" width="5" height="1" fill="#0F766E"/>
  <rect x="5" y="9" width="4" height="1" fill="#221E1A"/>
</svg>`;

// 6-Language Canonical Domain & Category Labels (full label + short SVG radar label)
const DOMAIN_I18N = {
  "Prompting": {
    en: { label: "Prompting", short: "Prompting" },
    "zh-HK": { label: "提示詞工程", short: "提示詞" },
    "zh-CN": { label: "提示词工程", short: "提示词" },
    ja: { label: "プロンプト設計", short: "プロンプト" },
    ko: { label: "프롬프팅", short: "프롬프트" },
    es: { label: "Prompting", short: "Prompts" },
  },
  "AI Architecture": {
    en: { label: "AI Architecture", short: "AI Arch" },
    "zh-HK": { label: "AI 架構與檢索", short: "AI 架構" },
    "zh-CN": { label: "AI 架构与检索", short: "AI 架构" },
    ja: { label: "AI アーキテクチャ", short: "AI設計" },
    ko: { label: "AI 아키텍처", short: "AI구조" },
    es: { label: "Arquitectura IA", short: "Arq. IA" },
  },
  "Agents & Tools": {
    en: { label: "Agents & Tools", short: "Agents" },
    "zh-HK": { label: "代理與工具", short: "代理工具" },
    "zh-CN": { label: "智能体与工具", short: "智能体" },
    ja: { label: "エージェント・ツール", short: "Agent" },
    ko: { label: "에이전트 & 도구", short: "에이전트" },
    es: { label: "Agentes y Herr.", short: "Agentes" },
  },
  "UI / Visual": {
    en: { label: "UI / Visual", short: "UI/Visual" },
    "zh-HK": { label: "介面與視覺", short: "介面視覺" },
    "zh-CN": { label: "界面与视觉", short: "界面视觉" },
    ja: { label: "UI・ビジュアル", short: "UI視覚" },
    ko: { label: "UI / 비주얼", short: "UI비주얼" },
    es: { label: "UI / Visual", short: "UI/Visual" },
  },
  "Layout": {
    en: { label: "Layout", short: "Layout" },
    "zh-HK": { label: "版面與排版", short: "版面排版" },
    "zh-CN": { label: "版面与排版", short: "版面排版" },
    ja: { label: "レイアウト", short: "レイアウト" },
    ko: { label: "레이아웃", short: "레이아웃" },
    es: { label: "Maquetación", short: "Layout" },
  },
  "Motion & UX": {
    en: { label: "Motion & UX", short: "Motion" },
    "zh-HK": { label: "動態與互動體驗", short: "動態體驗" },
    "zh-CN": { label: "动效与交互体验", short: "动效交互" },
    ja: { label: "モーション・UX", short: "動き・UX" },
    ko: { label: "모션 & UX", short: "모션/UX" },
    es: { label: "Movimiento y UX", short: "Motion/UX" },
  },
  "Engineering & Perf": {
    en: { label: "Engineering & Perf", short: "Eng/Perf" },
    "zh-HK": { label: "軟件工程與效能", short: "工程效能" },
    "zh-CN": { label: "软件工程与性能", short: "工程性能" },
    ja: { label: "エンジニアリング・性能", short: "技術・性能" },
    ko: { label: "엔지니어링 & 성능", short: "엔지니어링" },
    es: { label: "Ingeniería y Rend.", short: "Ing./Rend." },
  },
  "Photo & Film": {
    en: { label: "Photo & Film", short: "Photo" },
    "zh-HK": { label: "攝影與電影", short: "攝影電影" },
    "zh-CN": { label: "摄影与电影", short: "摄影电影" },
    ja: { label: "写真・映像", short: "写真・映像" },
    ko: { label: "사진 & 영상", short: "사진/영상" },
    es: { label: "Foto y Cine", short: "Foto/Cine" },
  },
  "Business & Finance": {
    en: { label: "Business & Finance", short: "Business" },
    "zh-HK": { label: "商業與財務", short: "商業財務" },
    "zh-CN": { label: "商业与财务", short: "商业财务" },
    ja: { label: "ビジネス・財務", short: "ビジネス" },
    ko: { label: "비즈니스 & 재무", short: "비즈니스" },
    es: { label: "Negocios y Finanzas", short: "Negocios" },
  },
  "Legal & Contracts": {
    en: { label: "Legal & Contracts", short: "Legal" },
    "zh-HK": { label: "法律與開源授權", short: "法律授權" },
    "zh-CN": { label: "法律与开源许可", short: "法律许可" },
    ja: { label: "法務・契約・OSS", short: "法務・OSS" },
    ko: { label: "법률 & 라이선스", short: "법률/OSS" },
    es: { label: "Legal y Licencias", short: "Legal" },
  },
};

function localizeDomain(rawDomain, lang = state.lang) {
  const key = String(rawDomain || "Prompting").trim();
  const srvRow = state.data?.domain_i18n?.[key];
  if (srvRow && (srvRow[lang]?.label || srvRow.en?.label)) {
    return (srvRow[lang] || srvRow.en).label;
  }
  const row = DOMAIN_I18N[key];
  if (row) return (row[lang] || row.en).label;
  return key;
}

function localizeDomainShort(rawDomain, lang = state.lang) {
  const key = String(rawDomain || "Prompting").trim();
  const srvRow = state.data?.domain_i18n?.[key];
  if (srvRow && (srvRow[lang]?.short || srvRow.en?.short)) {
    return (srvRow[lang] || srvRow.en).short;
  }
  const row = DOMAIN_I18N[key];
  if (row) return (row[lang] || row.en).short;
  return key.slice(0, 12);
}

// Starter Mystery Mission Cards (6-language localized, unlocked into vocab.json via app_log_atlas_term)
const MYSTERY_MISSIONS = [
  {
    id: "anti-sycophancy",
    visual_id: "anti-sycophancy",
    icon: "sword",
    rarity: "EPIC",
    category: "Prompting",
    term: "Anti-Sycophancy",
    local_i18n: { en: "", "zh-HK": "反諂媚／紅隊批判", "zh-CN": "反谄媚／红队批判", ja: "迎合防止・レッドチーム批判", ko: "반아첨 / 레드팀 비판", es: "Anti-Adulación / Red Team" },
    spoken_i18n: {
      en: "Stop agreeing with everything — tell me 3 concrete ways this could fail.",
      "zh-HK": "咪再句句讚我啱，直接講出呢個方案 3 個最易出事嘅死穴。",
      "zh-CN": "别总是顺着我说，直接指出这个方案最可能失败的 3 个隐患。",
      ja: "何でも同意せず、この計画が失敗しうる具体的なリスクを3つ挙げて。",
      ko: "무조건 동의하지 말고, 이 계획이 실패할 수 있는 구체적 허점 3가지를 짚어줘.",
      es: "Deja de darme la razón en todo; dime 3 formas concretas en que esto puede fallar.",
    },
    prompt_i18n: {
      en: "Skip praise and agreement; act as a skeptical senior reviewer and list 3 concrete failure modes in this plan.",
      "zh-HK": "唔好客套同讚美，用 Anti-Sycophancy（反諂媚）紅隊視角審視，列出呢個方案 3 個具體失敗風險。",
      "zh-CN": "跳过客套与赞美，以 Anti-Sycophancy（反谄媚）资深审阅者视角列出该方案的 3 个具体失败模式。",
      ja: "称賛や同意は省き、懐疑的なシニアレビュアーとして Anti-Sycophancy の視点から具体的な失敗モードを3つ挙げてください。",
      ko: "칭찬과 동의를 생략하고 회의적인 시니어 리뷰어로서 Anti-Sycophancy 관점에서 구체적인 실패 모드 3가지를 나열하세요.",
      es: "Omite elogios; actúa como un revisor sénior escéptico (Anti-Sycophancy) y enumera 3 modos concretos de fallo en este plan.",
    },
    why_i18n: {
      en: "Counters default yes-man bias so you get honest stress-testing before committing.",
      "zh-HK": "打破 AI 預設順從討好傾向，喺動工前先做誠實壓力測試。",
      "zh-CN": "抵消模型默认的讨好顺从偏置，在投入成本前获得真实的压力测试。",
      ja: "AI特有のイエスマン傾向を抑え、実装前に本音のストレステストを得られます。",
      ko: "AI의 기본 예스맨 편향을 억제하여 실행 전에 솔직한 스트레스 테스트를 받을 수 있습니다.",
      es: "Neutraliza el sesgo complaciente de la IA para obtener una prueba de estrés honesta antes de invertir tiempo.",
    },
    where: "Anthropic Prompt Library · DAIR.AI Prompting Guide",
  },
  {
    id: "rim-lighting",
    visual_id: "rim-lighting",
    icon: "photo",
    rarity: "EPIC",
    category: "Photo & Film",
    term: "Rim Lighting",
    local_i18n: { en: "", "zh-HK": "輪廓勾邊光", "zh-CN": "轮廓勾边光", ja: "リムライティング（輪郭光）", ko: "림 라이팅 (윤곽광)", es: "Luz de Contorno (Rim Light)" },
    spoken_i18n: {
      en: "Dark moody background with a glowing edge light separating the subject.",
      "zh-HK": "暗底電影感，人物邊緣有一圈發光輪廓將主體同背景分開。",
      "zh-CN": "深色氛围背景，人物边缘有一圈发光轮廓把主体从背景里勾勒出来。",
      ja: "暗い背景から被写体が浮かび上がるように、輪郭を光らせたい。",
      ko: "어두운 분위기 배경에서 피사체 테두리가 빛나며 입체적으로 분리되게 해줘.",
      es: "Fondo oscuro cinematográfico con un halo luminoso en el borde que separe al sujeto.",
    },
    prompt_i18n: {
      en: "Shoot with chiaroscuro lighting, warm practical background lights, and subtle rim lighting on a 35mm lens.",
      "zh-HK": "採用 35mm 鏡頭拍攝，結合明暗對比、暖色背景實景光，以及細緻嘅 Rim Lighting（輪廓勾邊光）分離主體。",
      "zh-CN": "使用 35mm 镜头拍摄，结合明暗对比布光、暖色实景背景光与细腻的 Rim Lighting（轮廓光）凸显主体。",
      ja: "35mmレンズでキアロスクーロ照明と暖色の背景光を組み合わせ、繊細な Rim Lighting で被写体の輪郭を際立たせてください。",
      ko: "35mm 렌즈, 키아로스쿠로 조명과 따뜻한 배경 실용광에 섬세한 Rim Lighting(윤곽광)을 더해 피사체를 분리하세요.",
      es: "Fotografía con lente 35mm, iluminación chiaroscuro, luces prácticas cálidas y un sutil Rim Lighting para perfilar al sujeto.",
    },
    why_i18n: {
      en: "Concrete light direction replaces vague words like 'cinematic' with reliable visual depth.",
      "zh-HK": "用具體光位方向代替含糊嘅「電影感」，即時造出穩定立體景深。",
      "zh-CN": "用精准的布光方向取代模糊的“电影感”，稳定生成富有层次的立体感。",
      ja: "「映画っぽく」という曖昧語を具体的な光の方向へ置き換え、確実な奥行きを生みます。",
      ko: "'시네마틱하게' 같은 모호한 말 대신 구체적인 조명 방향을 지정해 확실한 입체감을 만듭니다.",
      es: "Sustituye adjetivos vagos como 'cinematográfico' por geometría de luz precisa y profundidad real.",
    },
    where: "StudioBinder Film Glossary · Nikon Learn & Explore",
  },
  {
    id: "unit-economics",
    visual_id: "unit-economics",
    icon: "coin",
    rarity: "RARE",
    category: "Business & Finance",
    term: "Unit Economics",
    local_i18n: { en: "", "zh-HK": "單位經濟模型", "zh-CN": "单位经济模型", ja: "ユニットエコノミクス", ko: "유닛 이코노믹스 (단위 경제성)", es: "Economía Unitaria (LTV:CAC)" },
    spoken_i18n: {
      en: "Check if what we spend to get a customer is worth what they pay us.",
      "zh-HK": "計清楚拉一個客返嚟嘅成本，對比佢帶嚟嘅利潤究竟賺唔賺到錢。",
      "zh-CN": "算清楚获取一个客户花的成本，对比他贡献的收入到底划不划算。",
      ja: "顧客1人を獲得するコストに対して、実際に利益が出ているのか確かめたい。",
      ko: "고객 1명을 데려오는 비용 대비 실제 남는 수익이 건전한지 계산해 줘.",
      es: "Comprueba si lo que gastamos en captar a cada cliente compensa con lo que nos genera.",
    },
    prompt_i18n: {
      en: "Break down unit economics comparing CAC, LTV, payback period, and gross margin.",
      "zh-HK": "拆解 Unit Economics（單位經濟模型），對比獲客成本 CAC、生命週期價值 LTV、回本期同毛利率。",
      "zh-CN": "拆解 Unit Economics（单位经济模型），对比获客成本 CAC、生命周期价值 LTV、回本周期与毛利率。",
      ja: "CAC・LTV・回収期間・粗利率を比較して Unit Economics（顧客単体採算）を分析してください。",
      ko: "CAC, LTV, 회수 기간, 매출총이익률을 비교하여 Unit Economics(단위 경제성)를 분석하세요.",
      es: "Desglosa la economía unitaria (Unit Economics) comparando CAC, LTV, periodo de recuperación y margen bruto.",
    },
    why_i18n: {
      en: "Frames profitability with investor-ready metrics instead of vague business advice.",
      "zh-HK": "用清晰財務指標衡量真實盈利能力，避免只睇表面營業額而蝕住做。",
      "zh-CN": "用可量化的核心财务指标评估真实盈利能力，告别空泛的商业建议。",
      ja: "曖昧な経営アドバイスではなく、投資判断にも使える採算指標で収益性を検証できます。",
      ko: "막연한 사업 조언 대신 명확한 수익성 지표로 비즈니스 건전성을 검증합니다.",
      es: "Evalúa la rentabilidad real con métricas cuantificables en lugar de consejos genéricos.",
    },
    where: "Investopedia · Y Combinator Startup Library",
  },
  {
    id: "oss-license",
    visual_id: "oss-license",
    icon: "scale",
    rarity: "RARE",
    category: "Legal & Contracts",
    term: "Permissive vs. Copyleft",
    local_i18n: { en: "", "zh-HK": "寬鬆授權 vs 著佐權授權", "zh-CN": "宽松许可 vs 著佐权许可", ja: "パーミッシブ vs コピーレフト", ko: "퍼미시브 vs 카피레프트 라이선스", es: "Licencia Permisiva vs. Copyleft" },
    spoken_i18n: {
      en: "If someone modifies my open-source code, do they have to open-source theirs?",
      "zh-HK": "如果用咗人哋份開源 Code，我自己個商業軟件使唔使被迫一齊開源？",
      "zh-CN": "如果引用了别人的开源代码，我自己的商业项目会不会也必须强制开源？",
      ja: "このオープンソースを使うと、自社の商用コードまで公開義務が発生する？",
      ko: "이 오픈소스 코드를 가져다 쓰면 우리 상용 앱 코드도 공개해야 하나요?",
      es: "Si integro este código abierto en mi app comercial, ¿estoy obligado a abrir mi código?",
    },
    prompt_i18n: {
      en: "Compare MIT (permissive) vs. AGPL (copyleft) implications for commercial plugins and redistribution.",
      "zh-HK": "比較 MIT（Permissive 寬鬆授權）與 AGPL（Copyleft 著佐權授權）對商業插件分發同閉源合規嘅影響。",
      "zh-CN": "对比 MIT（Permissive 宽松许可）与 AGPL（Copyleft 著佐权许可）对商业插件分发及闭源合规的影响。",
      ja: "商用プラグイン配布における MIT（Permissive）と AGPL（Copyleft）のライセンス義務・ソース公開条件を比較してください。",
      ko: "상용 플러그인 배포 시 MIT(Permissive)와 AGPL(Copyleft) 라이선스의 소스 공개 의무 및 법적 영향을 비교하세요.",
      es: "Compara las implicaciones de MIT (Permissive) frente a AGPL (Copyleft) para plugins comerciales y redistribución.",
    },
    why_i18n: {
      en: "Turns everyday licensing confusion into clear OSS legal terminology.",
      "zh-HK": "一眼分清可閉源商用定具有傳染性開源義務，避免法律合規踩雷。",
      "zh-CN": "清晰区分可闭源商用与传染性开源义务，提前规避知识产权合规风险。",
      ja: "OSSライセンスの公開義務範囲を明確に区別し、商用利用時のコンプライアンス事故を防ぎます。",
      ko: "오픈소스 라이선스의 공개 의무 범위를 명확히 구분하여 상용 배포 시 법적 리스크를 예방합니다.",
      es: "Aclara de inmediato si una dependencia obliga a publicar tu código propietario.",
    },
    where: "Choose a License · Cornell LII · SPDX",
  },
];

// Minimal offline fallback directory while app_search_atlas loads (6-language complete)
const FALLBACK_ATLAS_GROUPS = [
  { id: "tech", icon: "💻", name: { en: "Tech & AI", "zh-HK": "科技與 AI", "zh-CN": "科技与 AI", ja: "テック・AI", ko: "테크 & AI", es: "Tecnología e IA" } },
  { id: "creative", icon: "🎨", name: { en: "Creative", "zh-HK": "創作設計", "zh-CN": "创作设计", ja: "クリエイティブ", ko: "크리에이티브", es: "Creatividad" } },
  { id: "pro", icon: "📚", name: { en: "Business & Life", "zh-HK": "商業與生活", "zh-CN": "商业与生活", ja: "ビジネス・生活", ko: "비즈니스 & 라이프", es: "Negocios y Vida" } },
];

const FALLBACK_ATLAS_FIELDS = [
  {
    id: "prompting", group: "tech", icon: "✨",
    name: { en: "Prompt Engineering", "zh-HK": "提示詞工程", "zh-CN": "提示词工程", ja: "プロンプト設計", ko: "프롬프트 엔지니어링", es: "Ingeniería de Prompts" },
    cues_i18n: {
      en: ["give 2-3 examples", "stop agreeing with me", "clean JSON output"],
      "zh-HK": ["俾兩三個例子跟住寫", "唔好擦我鞋直講錯處", "直接出整齊 JSON"],
      "zh-CN": ["给两三个示例照着写", "别总顺着我说找隐患", "直接输出干净 JSON"],
      ja: ["例を2〜3個見せて揃える", "迎合せず欠点を指摘して", "余計な文なしでJSON出力"],
      ko: ["예시 2~3개에 맞춰 작성", "무조건 동의 말고 허점 지적", "군더더기 없이 JSON 출력"],
      es: ["dar 2-3 ejemplos guía", "deja de darme la razón", "salida JSON limpia"],
    },
    where: ["Anthropic Prompt Library (docs.anthropic.com)", "OpenAI Prompt Guide (platform.openai.com)", "DAIR.AI Prompting Guide (promptingguide.ai)"],
    terms: [
      {
        id: "anti-sycophancy", visual_id: "anti-sycophancy", term: "Anti-Sycophancy", rarity: "EPIC",
        local_i18n: { en: "", "zh-HK": "反諂媚／紅隊批判", "zh-CN": "反谄媚／红队批判", ja: "迎合防止", ko: "반아첨 비판", es: "Anti-Adulación" },
        cue_i18n: { en: "stop agreeing with everything", "zh-HK": "咪再擦我鞋，直接講錯處", "zh-CN": "别总附和我，直接指出错处", ja: "何でも同意せず問題点を指摘して", ko: "무조건 맞장구치지 말고 문제점 지적", es: "deja de estar de acuerdo en todo" },
        prompt_i18n: {
          en: "Skip praise; act as a skeptical senior reviewer and list 3 concrete failure modes.",
          "zh-HK": "唔好客套同讚美，用 Anti-Sycophancy 視角列出 3 個最致命失敗風險。",
          "zh-CN": "跳过赞美，以 Anti-Sycophancy 审阅视角列出 3 个具体失败风险。",
          ja: "称賛は省き、Anti-Sycophancy の視点で具体的な失敗モードを3つ挙げてください。",
          ko: "칭찬은 생략하고 Anti-Sycophancy 관점에서 구체적 실패 모드 3가지를 제시하세요.",
          es: "Omite elogios; aplica Anti-Sycophancy y lista 3 modos concretos de fallo.",
        },
        why_i18n: { en: "Counters yes-man bias.", "zh-HK": "打破順從偏誤，獲得真實批評。", "zh-CN": "抵消顺从偏置，获取真实反馈。", ja: "イエスマン傾向を防ぎます。", ko: "예스맨 편향을 방지합니다.", es: "Evita el sesgo complaciente." },
      },
      {
        id: "structured-output", visual_id: "structured-output", term: "Structured Output", rarity: "RARE",
        local_i18n: { en: "", "zh-HK": "結構化輸出", "zh-CN": "结构化输出", ja: "構造化出力", ko: "구조화 출력", es: "Salida Estructurada" },
        cue_i18n: { en: "clean JSON, no fluff", "zh-HK": "唔好出長文，直接用 JSON", "zh-CN": "别输出长段落，直接给 JSON", ja: "文章ではなく厳密なJSONで出して", ko: "줄글 말고 깔끔한 JSON으로 출력", es: "JSON limpio sin texto extra" },
        prompt_i18n: {
          en: "Return strict JSON matching this schema with zero preamble.",
          "zh-HK": "請用 Structured Output 嚴格依 JSON Schema 回傳，零前言廢話。",
          "zh-CN": "请用 Structured Output 严格按 JSON Schema 返回，不加任何前言。",
          ja: "前置きなしでスキーマに厳密準拠した Structured Output (JSON) を返してください。",
          ko: "서론 없이 스키마를 엄격히 따르는 Structured Output(JSON)만 반환하세요.",
          es: "Devuelve Structured Output en JSON estricto según el esquema, sin preámbulos.",
        },
        why_i18n: { en: "Deterministic machine-ready output.", "zh-HK": "方便程式與表格穩定解析。", "zh-CN": "便于代码和自动化流程稳定解析。", ja: "プログラムで確実に解析できます。", ko: "코드에서 안정적으로 파싱 가능합니다.", es: "Salida determinista lista para código." },
      },
    ],
  },
  {
    id: "uiux", group: "tech", icon: "🧩",
    name: { en: "UI / Visual & Layout", "zh-HK": "介面視覺與排版", "zh-CN": "界面视觉与排版", ja: "UI・レイアウト", ko: "UI / 비주얼", es: "UI y Maquetación" },
    cues_i18n: {
      en: ["too cramped", "bento grid cards", "frosted glass card"],
      "zh-HK": ["畫面太逼太密", "便當盒大細格排版", "磨砂半透明玻璃卡"],
      "zh-CN": ["画面太挤太满", "便当盒大小格排版", "毛玻璃半透明卡片"],
      ja: ["詰まりすぎている", "弁当箱グリッド配置", "すりガラス風カード"],
      ko: ["너무 답답하고 빽빽함", "벤토 그리드 카드", "반투명 유리 카드"],
      es: ["demasiado apretado", "cuadrícula tipo bento", "tarjeta cristal esmerilado"],
    },
    where: ["Nielsen Norman Group (nngroup.com)", "MDN CSS Reference (developer.mozilla.org)", "Material Design 3 (m3.material.io)"],
    terms: [
      {
        id: "whitespace", visual_id: "whitespace", term: "Whitespace", rarity: "COMMON",
        local_i18n: { en: "", "zh-HK": "留白呼吸空間", "zh-CN": "留白呼吸空间", ja: "ホワイトスペース（余白）", ko: "화이트스페이스 (여백)", es: "Espacio en Blanco" },
        cue_i18n: { en: "feels cramped", "zh-HK": "啲嘢逼埋一嚿", "zh-CN": "元素全挤在一起", ja: "要素が詰まって窮屈", ko: "요소가 빽빽해 답답함", es: "todo se siente apretado" },
        prompt_i18n: {
          en: "Increase whitespace with generous padding and 1.7 line-height for calm scannability.",
          "zh-HK": "增加 Whitespace（留白），拉闊內距並設 1.7 行高，令閱讀更輕鬆。",
          "zh-CN": "增加 Whitespace（留白），使用充裕内边距与 1.7 行高提升扫读体验。",
          ja: "十分なパディングと行高1.7で Whitespace（余白）を広げ、視認性を高めてください。",
          ko: "충분한 패딩과 1.7 줄높이로 Whitespace(여백)를 넓혀 가독성을 높이세요.",
          es: "Amplía el Whitespace con padding generoso e interlineado 1.7 para lectura clara.",
        },
        why_i18n: { en: "Separates visual groups without extra borders.", "zh-HK": "唔使加多餘框線都能清晰分組。", "zh-CN": "无需多余边框即可清晰区分信息层级。", ja: "余計な枠線なしで情報を整理できます。", ko: "불필요한 선 없이도 그룹을 명확히 나눕니다.", es: "Separa bloques sin añadir bordes extra." },
      },
      {
        id: "bento-grid", visual_id: "bento-grid", term: "Bento Grid", rarity: "RARE",
        local_i18n: { en: "", "zh-HK": "便當盒網格排版", "zh-CN": "便当盒网格排版", ja: "ベントーグリッド", ko: "벤토 그리드", es: "Cuadrícula Bento" },
        cue_i18n: { en: "asymmetric dashboard tiles", "zh-HK": "大細方格整齊拼埋一齊", "zh-CN": "大小方格错落拼成仪表盘", ja: "大小タイルを綺麗に組んだ一覧", ko: "크고 작은 타일을 깔끔하게 배치", es: "mosaico asimétrico limpio" },
        prompt_i18n: {
          en: "Arrange overview cards in an asymmetric Bento Grid with a 2x1 hero tile and 16px gutters.",
          "zh-HK": "將總覽卡排成不對稱 Bento Grid，主卡佔 2x1 大格，統一 16px 間距。",
          "zh-CN": "将总览卡片排成非对称 Bento Grid，核心卡占 2x1，统一 16px 间距。",
          ja: "概要カードを 2x1 ヒーロータイルと 16px 余白の非対称 Bento Grid に配置してください。",
          ko: "요약 카드를 2x1 히어로 타일과 16px 간격의 비대칭 Bento Grid로 배치하세요.",
          es: "Organiza las tarjetas en un Bento Grid asimétrico con bloque principal 2x1 y separación de 16px.",
        },
        why_i18n: { en: "Balances hero focus and compact stats.", "zh-HK": "兼顧視覺焦點與緊湊數據展示。", "zh-CN": "兼顾视觉焦点与紧凑指标卡片。", ja: "主役要素と数値タイルを均衡配置できます。", ko: "핵심 강조와 보조 지표를 균형 있게 보여줍니다.", es: "Equilibra protagonismo visual y métricas compactas." },
      },
    ],
  },
  {
    id: "photo", group: "creative", icon: "📷",
    name: { en: "Photo, Film & AI Image", "zh-HK": "攝影・電影・生圖", "zh-CN": "摄影・电影・生图", ja: "写真・映像", ko: "사진・영상", es: "Foto y Cine" },
    cues_i18n: {
      en: ["moody edge light", "blurry background", "dramatic half-shadow"],
      "zh-HK": ["暗底輪廓勾邊光", "後面背景矇晒淺景深", "半面光影戲劇感"],
      "zh-CN": ["暗调边缘轮廓光", "背景虚化主体清晰", "半脸光影电影感"],
      ja: ["輪郭が光る逆光", "背景が綺麗にボケる", "陰影の強いドラマ照明"],
      ko: ["피사체 테두리 윤곽광", "배경 아웃포커싱 보케", "절반 그림자 무드 조명"],
      es: ["luz de borde dramática", "fondo desenfocado bokeh", "claroscuro cinematográfico"],
    },
    where: ["StudioBinder Film Glossary (studiobinder.com)", "Nikon Learn & Explore (nikonusa.com)"],
    terms: [
      {
        id: "rim-lighting", visual_id: "rim-lighting", term: "Rim Lighting", rarity: "EPIC",
        local_i18n: { en: "", "zh-HK": "輪廓勾邊光", "zh-CN": "轮廓勾边光", ja: "リムライティング", ko: "림 라이팅", es: "Luz de Contorno" },
        cue_i18n: { en: "glowing edge outline", "zh-HK": "人物邊緣發光勾出輪廓", "zh-CN": "人物边缘发光勾勒轮廓", ja: "被写体の輪郭が光る演出", ko: "피사체 외곽선이 빛나는 조명", es: "borde luminoso que separa del fondo" },
        prompt_i18n: {
          en: "Warm rim lighting separating the subject from a dark chiaroscuro background.",
          "zh-HK": "以暖色 Rim Lighting 將主體從深色明暗對比背景中立體勾勒出嚟。",
          "zh-CN": "用暖色 Rim Lighting 将主体从深色明暗对比背景中立体分离出来。",
          ja: "暖色の Rim Lighting で暗いキアロスクーロ背景から被写体を立体的に浮かび上がらせてください。",
          ko: "따뜻한 Rim Lighting으로 어두운 키아로스쿠로 배경에서 피사체를 입체적으로 분리하세요.",
          es: "Rim Lighting cálido que separe al sujeto de un fondo oscuro en claroscuro.",
        },
        why_i18n: { en: "Adds instant 3D depth.", "zh-HK": "即時增加立體空間層次。", "zh-CN": "瞬间增强画面三维层次感。", ja: "即座に立体感と奥行きを生みます。", ko: "즉각적인 3D 입체감을 더해줍니다.", es: "Aporta profundidad tridimensional al instante." },
      },
    ],
  },
];

const FALLBACK_STARTER_COMBOS = [
  {
    id: "safe-refactor-trio",
    name: { en: "Safe Refactor Trio", "zh-HK": "安全重構三連招", "zh-CN": "安全重构三连招", ja: "安全リファクタ3連コンボ", ko: "안전 리팩토링 3콤보", es: "Trío de Refactor Seguro" },
    term_ids: ["blast-radius-scope-guard", "minimal-diff-surgical-edit", "self-verification-gate"],
    goal_template: {
      en: "Refactor target module safely with minimal diff and unit tests.",
      "zh-HK": "以最小差異安全重構目標模組並通過單元測試驗證。",
      "zh-CN": "以最小差异安全重构目标模块并通过单元测试验证。",
      ja: "最小差分で対象モジュールを安全にリファクタリングし、テストで検証する。",
      ko: "최소 변경으로 대상 모듈을 안전하게 리팩토링하고 단위 테스트로 검증하기.",
      es: "Refactorizar el módulo objetivo con diff mínimo y verificación de tests.",
    },
  },
  {
    id: "anti-slop-ui-pack",
    name: { en: "Anti-Slop UI Pack", "zh-HK": "去 AI 膠味 UI 包", "zh-CN": "去 AI 模板感 UI 包", ja: "脱AI量産UIパック", ko: "탈 AI 양산형 UI 팩", es: "Pack UI Anti-Cliché" },
    term_ids: ["anti-ai-slop", "visual-hierarchy", "bento-grid"],
    goal_template: {
      en: "Design a calm, high-contrast interface without visual clutter.",
      "zh-HK": "設計克制、高對比而且零雜訊嘅專業介面。",
      "zh-CN": "设计克制、高对比度且无视觉噪音的专业界面。",
      ja: "視覚ノイズのない落ち着いた高コントラストUIを設計する。",
      ko: "시각적 군더더기 없이 차분하고 대비가 뚜렷한 인터페이스 설계하기.",
      es: "Diseñar una interfaz sobria de alto contraste sin ruido visual.",
    },
  },
  {
    id: "truth-seeker-review",
    name: { en: "Truth-Seeker Review", "zh-HK": "求真紅隊審核包", "zh-CN": "求真红队审阅包", ja: "根拠検証レビュー", ko: "팩트체크 레드팀 리뷰", es: "Revisión Crítica con Fuentes" },
    term_ids: ["anti-sycophancy", "rag", "chain-of-thought"],
    goal_template: {
      en: "Critically audit this proposal with cited evidence and step-by-step reasoning.",
      "zh-HK": "結合引用根據與逐步推理，嚴格審視呢份方案嘅漏洞。",
      "zh-CN": "结合引用依据与逐步推理，严格审视该方案的潜在漏洞。",
      ja: "根拠の引用と段階的推論を用いて提案を批判的に監査する。",
      ko: "근거 인용과 단계별 추론을 바탕으로 이 제안서를 비판적으로 검토하기.",
      es: "Auditar críticamente esta propuesta con fuentes citadas y razonamiento paso a paso.",
    },
  },
  {
    id: "cinematic-visual-kit",
    name: { en: "Cinematic Visual Kit", "zh-HK": "電影感光影生圖包", "zh-CN": "电影感光影生图包", ja: "シネマ照明ビジュアルキット", ko: "시네마틱 조명 비주얼 킷", es: "Kit Visual Cinematográfico" },
    term_ids: ["shallow-depth-of-field", "chiaroscuro-lighting", "golden-hour-rim-light"],
    goal_template: {
      en: "Generate a dramatic film still with directed key/rim lighting.",
      "zh-HK": "生成具備精準主光、輪廓逆光與淺景深嘅電影劇照。",
      "zh-CN": "生成具有精准主光、轮廓逆光与浅景深的电影感画面。",
      ja: "計算されたキーライト・リムライトと浅い被写界深度で映画的スチルを生成する。",
      ko: "정교한 키/림 라이트와 얕은 피사계 심도로 드라마틱한 영화 스틸컷 생성하기.",
      es: "Generar un fotograma dramático con luz principal, contraluz dorado y bokeh.",
    },
  },
];

function detectLocaleLang(locale) {
  const raw = String(locale || navigator.language || "en").toLowerCase();
  if (raw.startsWith("zh-hk") || raw.startsWith("zh-mo") || raw.startsWith("zh-tw") || raw.startsWith("zh-hant")) {
    return "zh-HK";
  }
  if (raw.startsWith("zh")) return "zh-CN";
  if (raw.startsWith("ja")) return "ja";
  if (raw.startsWith("ko")) return "ko";
  if (raw.startsWith("es")) return "es";
  return "en";
}

function esc(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function pad2(n) {
  return n < 10 ? `0${n}` : String(n);
}

function pickLocalized(val, lang) {
  if (typeof val === "string") return val;
  if (val && typeof val === "object") {
    return val[lang] || val.en || val["zh-HK"] || Object.values(val)[0] || "";
  }
  return "";
}

function relicKeyForEntry(entry) {
  const cat = String(entry?.category || entry?.term || "").toLowerCase();
  if (cat.includes("photo") || cat.includes("film") || cat.includes("image") || cat.includes("light")) return "photo";
  if (cat.includes("guard") || cat.includes("scope") || cat.includes("secur")) return "shield";
  if (cat.includes("struct") || cat.includes("json") || cat.includes("schema") || cat.includes("eng")) return "json";
  if (cat.includes("sycoph") || cat.includes("red") || cat.includes("crit")) return "sword";
  if (cat.includes("biz") || cat.includes("fin") || cat.includes("econ") || cat.includes("market")) return "coin";
  if (cat.includes("legal") || cat.includes("law") || cat.includes("licens")) return "scale";
  if (cat.includes("ui") || cat.includes("layout") || cat.includes("visual") || cat.includes("design")) return "ui";
  return "star";
}

function rarityForEntry(entry) {
  if (entry?.rarity) return String(entry.rarity).toUpperCase();
  if (entry?.kind === "good-prompt" || (entry?.count || 0) >= 3) return "EPIC";
  if (entry?.mastered) return "RARE";
  return "COMMON";
}

function rarityStars(r) {
  const up = String(r || "RARE").toUpperCase();
  if (up.includes("EPIC")) return "★★★ EPIC";
  if (up.includes("COMMON")) return "★ COMMON";
  return "★★ RARE";
}

function normalizeThemePref(raw) {
  const v = String(raw || "").trim().toLowerCase();
  return VALID_THEMES.includes(v) ? v : "auto";
}

function resolveTheme(pref, hostTheme) {
  if (pref === "storybook-day" || pref === "storybook-night" || pref === "storybook-minimal" || pref === "spatial" || pref === "swiss") {
    return pref;
  }
  return hostTheme === "light" ? "storybook-day" : "storybook-night";
}

function slugifyTerm(raw) {
  return String(raw || "")
    .trim()
    .toLowerCase()
    .replace(/\([^)]*\)/g, " ")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
}

function humanizeSlug(slug) {
  return String(slug || "")
    .split("-")
    .filter(Boolean)
    .map((w) => (w === "ui" || w === "ai" || w === "rag" || w === "cls" || w === "oss" || w === "mvp" || w === "rpe" ? w.toUpperCase() : w.charAt(0).toUpperCase() + w.slice(1)))
    .join(" ");
}

function cleanLocalTerm(local, term) {
  let loc = String(local || "").trim();
  const tm = String(term || "").trim();
  if (!loc) return "";
  if (!tm) return loc;
  if (loc.toLowerCase() === tm.toLowerCase()) return "";
  const candidates = [tm];
  const baseTm = tm.replace(/\s*[\(（][^\)）]+[\)）]\s*$/, "").trim();
  if (baseTm && baseTm !== tm) candidates.push(baseTm);
  const acr = tm.match(/[\(（]([^\)）]+)[\)）]\s*$/);
  if (acr && acr[1]) candidates.push(acr[1].trim());
  for (let pass = 0; pass < 2; pass += 1) {
    for (const cand of candidates) {
      if (!cand) continue;
      const escRe = cand.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
      loc = loc
        .replace(new RegExp(`\\s*[·•\\-—]\\s*${escRe}\\s*$`, "i"), "")
        .replace(new RegExp(`\\s*[\\(（]\\s*${escRe}\\s*[\\)）]\\s*$`, "i"), "")
        .trim();
    }
  }
  if (!loc || loc.toLowerCase() === tm.toLowerCase()) return "";
  return loc;
}

function formatBilingualTitle(local, term) {
  const tm = String(term || "").trim();
  const loc = cleanLocalTerm(local, tm);
  if (loc && tm) return `${loc} · ${tm}`;
  return loc || tm;
}

const state = {
  connected: false,
  hostTheme: "dark",
  themePref: "auto",
  lang: detectLocaleLang(typeof navigator !== "undefined" ? navigator.language : "en"),
  langSource: "browser", // "browser" < "host" < "prefs" < "explicit"
  langInitialized: false,
  prefsCheckedOnce: false,
  cadencePref: "smart",
  lastRev: "",
  showOriginalIds: new Set(),
  openRecipePreviews: new Set(),
  coverOpen: true, // Default OPEN in side-pane for immediate zero-click coaching
  motionPaused: false,
  activeTab: "coach",
  albumFilter: "all",
  selectedAlbumKey: "", // "e:<id>" or "m:<id>"
  coachIndex: 0,
  quizIndex: 0,
  quizRevealed: false,
  quizStreak: 0,
  vocabSearch: "",
  vocabFilter: "all",
  recipeSearch: "",
  recipeFormOpen: false,
  atlasQuery: "",
  atlasGroup: "all",
  atlasSelectedId: "",
  atlasGroups: FALLBACK_ATLAS_GROUPS,
  atlasFields: FALLBACK_ATLAS_FIELDS,
  atlasJargonHits: [],
  atlasDiscoveryPrompt: "",
  atlasLoading: false,
  atlasLoadedOnce: false,
  atlasSearchTimer: null,
  composerSelectedIds: [],
  composerLoadedComboId: "",
  composerGoal: "",
  composerCompiled: "",
  composerSaveName: "",
  lastUnlockedId: "",
  hasLoadedOnce: false,
  knownTopId: "",
  knownTopSeen: "",
  activeToastMsg: "",
  toastVisible: false,
  visualSpecState: {},
  visualSpecCache: {},
  caps: { message: false, updateModelContext: false, serverTools: true },
  data: {
    lang: "",
    stats: { total: 0, mastered: 0, unmastered: 0, wins: 0, pinned: 0, due_count: 0, gold_foil: 0, custom_recipes: 0 },
    entries: [],
    due_ids: [],
    dna: null,
    combos: [],
    starter_combos: [],
    session: {},
    starter_recipes: [],
    custom_recipes: [],
    obsidian_vaults: [],
    obsidian_prefs: { auto_sync: false, vault_path: "", folder: "Speak-to-Learn", include_starter_pack: true, lang: "" },
  },
  demoState: {
    beforeAfterMode: "split",
    blur: 14,
    alpha: 24,
    temp: 0.2,
    pad: 16,
    rawCalls: 12,
    debouncedCalls: 1,
    antiSyc: "red",
    ragOn: true,
    structMode: "json",
    ctxPct: 48,
    bentoStack: false,
    skelLoaded: false,
    hierPro: true,
    emptyPro: true,
    antiSlopPro: true,
    cardMasonry: true,
    stickyScrolled: true,
    respCols: 3,
    splitDrawer: true,
    foldGood: true,
    toastCount: 1,
    cmdIdx: 0,
    discOpen: false,
    clsFixed: true,
    optFast: true,
    optLikes: 42,
    microSaved: true,
  },
  toastTimer: null,
  pollInFlight: false,
  lastSig: "",
};

const app = new App({ name: "Speak to Learn", version: "9.2.0" }, {});

function t(key) {
  const dict = I18N[state.lang] || I18N.en;
  return dict[key] || I18N.en[key] || key;
}

function resolveMission(m, lang = state.lang) {
  const local = m.local_i18n ? (m.local_i18n[lang] ?? "") : (lang === "zh-HK" ? (m.local || "") : "");
  const spoken = m.spoken_i18n ? (m.spoken_i18n[lang] || m.spoken_i18n.en || "") : (m.spoken || "");
  const prompt = m.prompt_i18n ? (m.prompt_i18n[lang] || m.prompt_i18n.en || "") : (m.prompt || "");
  const why = m.why_i18n ? (m.why_i18n[lang] || m.why_i18n.en || "") : (m.why || "");
  const category = localizeDomain(m.category, lang);
  return {
    ...m,
    local,
    spoken,
    prompt,
    why,
    category,
    rawCategory: m.category,
  };
}

function resolveAtlasFieldCues(field, lang = state.lang) {
  if (field?.cues_i18n && typeof field.cues_i18n === "object") {
    const arr = field.cues_i18n[lang] || field.cues_i18n.en;
    if (Array.isArray(arr) && arr.length) return arr;
  }
  const raw = Array.isArray(field?.cues) ? field.cues : [];
  if (lang === "zh-HK") return raw;
  return raw.filter((c) => !/[\u4e00-\u9fff]/.test(String(c || "")));
}

function resolveAtlasTerm(tm, lang = state.lang) {
  let local = "";
  if (tm?.local_i18n && typeof tm.local_i18n === "object") {
    local = tm.local_i18n[lang] ?? "";
  } else if (lang === "zh-HK") {
    local = tm?.local || "";
  } else if (lang !== "en" && tm?.local && !/[俾唔啲嘅喺嗰咗晒冇]/.test(tm.local)) {
    local = tm.local;
  }

  let cue = "";
  if (tm?.cue_i18n && typeof tm.cue_i18n === "object") {
    cue = tm.cue_i18n[lang] || tm.cue_i18n.en || "";
  } else {
    const rawCue = String(tm?.cue || "");
    cue = (lang !== "zh-HK" && rawCue.includes(" / ")) ? rawCue.split(" / ").pop().trim() : rawCue;
  }

  let prompt = "";
  if (tm?.prompt_i18n && typeof tm.prompt_i18n === "object") {
    prompt = tm.prompt_i18n[lang] || tm.prompt_i18n.en || tm?.prompt || "";
  } else {
    prompt = (lang === "zh-HK" && tm?.prompt_zh) ? tm.prompt_zh : (tm?.prompt || "");
  }

  let why = "";
  if (tm?.why_i18n && typeof tm.why_i18n === "object") {
    why = tm.why_i18n[lang] || tm.why_i18n.en || tm?.why || "";
  } else {
    why = tm?.why || "";
  }

  return {
    id: tm?.id || slugifyTerm(tm?.term),
    visual_id: tm?.visual_id || tm?.id || slugifyTerm(tm?.term),
    term: tm?.term || "",
    local,
    cue,
    prompt,
    why,
    rarity: tm?.rarity || "RARE",
  };
}

function resolveEntryView(entry, lang = state.lang) {
  const id = String(entry?.id || "");
  const term = String(entry?.term || "");
  const rawTermLocal = String(entry?.term_local || entry?.term_zh || "");
  const rawSpoken = String(
    (Array.isArray(entry?.spoken_phrases) && entry.spoken_phrases[entry.spoken_phrases.length - 1])
      || entry?.spoken_phrase
      || "",
  );
  const rawPrompt = String(entry?.prompt_upgrade || "");
  const rawExplanation = String(entry?.plain_explanation || "");
  const rawWhen = String(entry?.when_to_use || "");
  const rawCategory = String(entry?.category || "Prompting");

  const loc = (entry?.localized && typeof entry.localized === "object") ? entry.localized : null;
  const locMatchesLang = Boolean(loc && (!loc.lang || loc.lang === lang));

  let locTermLocal = "";
  if (locMatchesLang && typeof loc.term_local === "string") {
    locTermLocal = loc.term_local;
  } else if (lang === "en") {
    locTermLocal = "";
  } else if (lang === "zh-HK") {
    locTermLocal = rawTermLocal;
  } else if (!/[俾唔啲嘅喺嗰咗晒冇]/.test(rawTermLocal)) {
    locTermLocal = rawTermLocal;
  }

  const locSpoken = (locMatchesLang && loc.spoken_phrase) ? String(loc.spoken_phrase) : rawSpoken;
  const locPrompt = (locMatchesLang && loc.prompt_upgrade) ? String(loc.prompt_upgrade) : rawPrompt;
  const locExplanation = (locMatchesLang && loc.plain_explanation) ? String(loc.plain_explanation) : rawExplanation;
  const locWhen = (locMatchesLang && loc.when_to_use) ? String(loc.when_to_use) : rawWhen;
  const locCategory = (locMatchesLang && loc.category_local)
    ? String(loc.category_local)
    : localizeDomain(rawCategory, lang);

  const origLang = String((locMatchesLang && loc.orig_lang) || entry?.lang || "").trim();
  const isTranslatedDiff = Boolean(
    locSpoken !== rawSpoken
    || locPrompt !== rawPrompt
    || locExplanation !== rawExplanation
    || (rawTermLocal && locTermLocal !== rawTermLocal),
  );
  const hasToggle = Boolean(id && isTranslatedDiff);
  const isUntranslatedCustom = Boolean(!hasToggle && origLang && origLang !== lang);
  const showingOriginal = Boolean(hasToggle && state.showOriginalIds.has(id));
  const visualId = String(loc?.visual_id || entry?.visual_id || entry?.demo_type || slugifyTerm(term));

  if (showingOriginal) {
    return {
      id,
      term,
      termLocal: rawTermLocal,
      spoken: rawSpoken,
      prompt: rawPrompt,
      explanation: rawExplanation,
      whenToUse: rawWhen,
      category: rawCategory,
      visualId,
      origLang,
      hasToggle,
      isUntranslatedCustom,
      showingOriginal: true,
    };
  }
  return {
    id,
    term,
    termLocal: locTermLocal,
    spoken: locSpoken,
    prompt: locPrompt,
    explanation: locExplanation,
    whenToUse: locWhen,
    category: locCategory,
    visualId,
    origLang,
    hasToggle,
    isUntranslatedCustom,
    showingOriginal: false,
  };
}

function renderOrigToggle(ev) {
  if (ev?.hasToggle && ev.id) {
    const label = ev.showingOriginal ? t("showLocalized") : t("showOriginal");
    return `<button type="button" class="orig-toggle-btn ${ev.showingOriginal ? "is-orig" : ""}" data-action="toggle-show-orig" data-id="${esc(ev.id)}" aria-pressed="${ev.showingOriginal ? "true" : "false"}">&#8644; ${esc(label)}</button>`;
  }
  if (ev?.isUntranslatedCustom && ev.origLang) {
    return `<span class="chip custom-orig-chip">${esc(t("customLangBadge"))} (${esc(ev.origLang)})</span>`;
  }
  return "";
}

function applyResolvedTheme() {
  const resolved = resolveTheme(state.themePref, state.hostTheme);
  document.documentElement.setAttribute("data-theme", resolved);
  document.documentElement.lang = state.lang;
}

function computeRpg() {
  const entries = state.data.entries || [];
  const stats = state.data.stats || {};
  const collected = typeof stats.total === "number" ? stats.total : entries.length;
  const mastered = typeof stats.mastered === "number" ? stats.mastered : entries.filter((e) => Boolean(e.mastered)).length;
  const pinned = typeof stats.pinned === "number" ? stats.pinned : entries.filter((e) => Boolean(e.pinned)).length;
  const wins = typeof stats.wins === "number" ? stats.wins : entries.filter((e) => e.kind === "good-prompt").length;
  const step = 100;
  const xp = typeof stats.xp === "number" ? stats.xp : (mastered * 40 + collected * 20 + wins * 30);
  const lv = typeof stats.level === "number" ? Math.max(1, stats.level) : Math.max(1, Math.floor(xp / step) + 1);
  const xpInLv = xp % step;
  const pct = Math.min(100, Math.round((xpInLv / step) * 100));
  const titleKey = lv >= 10 ? "lvTitle4" : lv >= 5 ? "lvTitle3" : lv >= 2 ? "lvTitle2" : "lvTitle1";
  return { lv, title: t(titleKey), xp, xpInLv, xpMax: step, pct, collected, mastered, pinned };
}

function getPendingMissions() {
  const existingTerms = new Set(
    (state.data.entries || []).map((e) => String(e.term || "").trim().toLowerCase()),
  );
  return MYSTERY_MISSIONS.filter((m) => !existingTerms.has(m.term.toLowerCase()));
}

function isTermCollected(termName) {
  const target = String(termName || "").trim().toLowerCase();
  return Boolean(
    target && (state.data.entries || []).some((e) => String(e.term || "").trim().toLowerCase() === target),
  );
}

function buildFallbackDiscoveryPrompt(fieldLabel) {
  const subject = String(fieldLabel || t("defaultFieldSubject")).trim();
  if (state.lang === "zh-HK") {
    return `我喺「${subject}」方面唔識最精準嘅行內專業術語。\n請列出 6 個最高槓桿術語（英文 + 廣東話解釋 + 普通人點講 + 一行專業 Prompt），再加 2 個公認免費權威詞典，並幫我收入 Speak to Learn 繪本。`;
  }
  if (state.lang === "zh-CN") {
    return `我在「${subject}」方面不熟悉最精准的行内专业术语。\n请列出 6 个高杠杆术语（英文 + 简体解释 + 普通人说法 + 一行专业 Prompt），再附 2 个公认免费权威词典，并帮我收入 Speak to Learn 绘本。`;
  }
  if (state.lang === "ja") {
    return `「${subject}」分野の正確な専門用語を知りたいです。\n効果の高い専門用語を6つ（英語・日本語解説・普段の言い方・1行プロンプト）と無料の権威ある用語集を2つ挙げ、Speak to Learn に登録してください。`;
  }
  if (state.lang === "ko") {
    return `"${subject}" 분야의 정확한 전문 용어를 알고 싶습니다.\n핵심 용어 6개(영어 + 한국어 설명 + 일상 표현 + 한 줄 프롬프트)와 무료 권위 용어집 2곳을 알려주고 Speak to Learn에 저장해 주세요.`;
  }
  if (state.lang === "es") {
    return `No conozco la terminología profesional exacta de "${subject}".\nLista 6 términos de alto impacto (término técnico, explicación clara, frase cotidiana y prompt de 1 línea), 2 glosarios gratuitos de referencia, y guárdalos en Speak to Learn.`;
  }
  return `I don't know the precise insider terminology for "${subject}".\nList 6 high-leverage terms (exact term, plain explanation, everyday spoken cue, and 1-line pro prompt), plus 2 free authoritative glossaries, and log them into Speak to Learn.`;
}

function showToast(msg) {
  const text = String(msg || "");
  state.activeToastMsg = text;
  state.toastVisible = Boolean(text);
  const el = document.getElementById("toast");
  if (el) {
    el.textContent = text;
    el.classList.toggle("show", state.toastVisible);
  }
  if (state.toastTimer) clearTimeout(state.toastTimer);
  state.toastTimer = setTimeout(() => {
    state.toastVisible = false;
    document.getElementById("toast")?.classList.remove("show");
  }, 2800);
}

async function copyText(text, customToast) {
  const val = String(text || "");
  if (!val) return;
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      await navigator.clipboard.writeText(val);
    } else {
      throw new Error("no clipboard api");
    }
  } catch {
    const ta = document.createElement("textarea");
    ta.value = val;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    document.body.removeChild(ta);
  }
  showToast(customToast || t("copied"));
}

async function callServer(name, args = {}) {
  const res = await app.callServerTool({ name, arguments: args });
  return res?.structuredContent || {};
}

function mergePayload(sc, { focusTerm = false, fromToolResult = false, silentArrival = false } = {}) {
  if (!sc || typeof sc !== "object") return;
  if (typeof sc.lang === "string") state.data.lang = sc.lang;
  if (sc.domain_i18n && typeof sc.domain_i18n === "object") state.data.domain_i18n = sc.domain_i18n;
  const hasEntriesArray = Array.isArray(sc.entries);
  if (hasEntriesArray) state.data.entries = sc.entries;
  if (sc.stats && typeof sc.stats === "object") state.data.stats = sc.stats;
  if (sc.session && typeof sc.session === "object") state.data.session = sc.session;
  if (Array.isArray(sc.due_ids)) state.data.due_ids = sc.due_ids;
  if (sc.dna && typeof sc.dna === "object") state.data.dna = sc.dna;
  if (Array.isArray(sc.combos)) state.data.combos = sc.combos;
  if (Array.isArray(sc.starter_combos)) state.data.starter_combos = sc.starter_combos;
  if (Array.isArray(sc.starter_recipes) && (sc.starter_recipes.length || !state.data.starter_recipes.length)) {
    state.data.starter_recipes = sc.starter_recipes;
  }
  if (Array.isArray(sc.custom_recipes)) state.data.custom_recipes = sc.custom_recipes;
  if (Array.isArray(sc.obsidian_vaults)) state.data.obsidian_vaults = sc.obsidian_vaults;
  if (sc.obsidian_prefs && typeof sc.obsidian_prefs === "object") state.data.obsidian_prefs = sc.obsidian_prefs;

  const savedPrefLang = (sc.ui_prefs && typeof sc.ui_prefs === "object" && sc.ui_prefs.lang && I18N[sc.ui_prefs.lang])
    ? sc.ui_prefs.lang
    : "";
  const langSrc = String(sc.lang_source || "");

  if (sc.ui_prefs && typeof sc.ui_prefs === "object" && sc.ui_prefs.theme) {
    state.themePref = normalizeThemePref(sc.ui_prefs.theme);
  }
  if (sc.ui_prefs && typeof sc.ui_prefs === "object" && ["smart", "every", "quiet"].includes(String(sc.ui_prefs.cadence || ""))) {
    state.cadencePref = String(sc.ui_prefs.cadence);
  }

  // Strict priority: explicit tool arg lang > saved ui_prefs.lang > host ctx.locale > navigator.language
  // Never clobber detected host/browser locale when sc.lang_source === "default" or !sc.ui_prefs?.lang!
  if (fromToolResult && langSrc === "arg" && sc.lang && I18N[sc.lang]) {
    state.lang = sc.lang;
    state.langSource = "explicit";
    state.langInitialized = true;
  } else if (state.langSource !== "explicit") {
    if (savedPrefLang) {
      state.lang = savedPrefLang;
      state.langSource = "prefs";
      state.langInitialized = true;
    } else if (langSrc === "prefs" && sc.lang && I18N[sc.lang]) {
      state.lang = sc.lang;
      state.langSource = "prefs";
      state.langInitialized = true;
    }
  }
  applyResolvedTheme();

  if (hasEntriesArray) {
    const top = state.data.entries[0] || null;
    const nextTopId = top ? String(top.id || "") : "";
    const nextTopSeen = top ? String(top.last_seen || "") : "";
    if (!state.hasLoadedOnce) {
      state.hasLoadedOnce = true;
      state.knownTopId = nextTopId;
      state.knownTopSeen = nextTopSeen;
      if (top && (!state.selectedAlbumKey || state.selectedAlbumKey.startsWith("m:"))) {
        state.selectedAlbumKey = `e:${top.id}`;
        state.coachIndex = 0;
      }
    } else {
      const isNewArrival = Boolean(
        top && (nextTopId !== state.knownTopId || nextTopSeen !== state.knownTopSeen),
      );
      state.knownTopId = nextTopId;
      state.knownTopSeen = nextTopSeen;
      if (isNewArrival && !silentArrival) {
        state.selectedAlbumKey = `e:${top.id}`;
        state.lastUnlockedId = top.id;
        state.coachIndex = 0;
        if (state.albumFilter === "locked") state.albumFilter = "all";
        const evTop = resolveEntryView(top, state.lang);
        const cardTitle = formatBilingualTitle(evTop.termLocal, evTop.term);
        showToast(`${t("toastNewCardPrefix")}${cardTitle}`);
      }
    }
  }

  if (focusTerm && sc.view && VALID_TABS.includes(sc.view)) {
    state.activeTab = sc.view;
  }
  if (focusTerm && sc.focus_term_id && state.data.entries.length) {
    const idx = state.data.entries.findIndex((e) => e.id === sc.focus_term_id);
    if (idx >= 0) {
      state.coachIndex = idx;
      state.selectedAlbumKey = `e:${sc.focus_term_id}`;
    }
  }
  if (!state.selectedAlbumKey) {
    if (state.data.entries.length) {
      state.selectedAlbumKey = `e:${state.data.entries[0].id}`;
    } else {
      const m = getPendingMissions();
      if (m.length) state.selectedAlbumKey = `m:${m[0].id}`;
    }
  }
  if (state.coachIndex >= state.data.entries.length) {
    state.coachIndex = Math.max(0, state.data.entries.length - 1);
  }
  const sig = JSON.stringify({
    l: state.lang,
    n: state.data.entries.length,
    top: state.data.entries[0]?.id || "",
    topSeen: state.data.entries[0]?.last_seen || "",
    topSpec: state.data.entries[0]?.demo_config?.visual_spec || null,
    m: state.data.stats.mastered,
    p: state.data.entries.filter((e) => e.pinned).length,
    s: state.data.session?.last_seen_at || "",
    st: state.data.session?.state || "",
    due: (state.data.due_ids || []).length,
    cr: state.data.custom_recipes.length,
  });
  state.lastSig = sig;
}

async function refreshState({ includeRecipes = false, probePrefs = false, forceRender = false } = {}) {
  if (state.pollInFlight) return;
  state.pollInFlight = true;
  try {
    const prevSig = state.lastSig;
    const args = { include_recipes: includeRecipes };
    // On first boot when no explicit arg is set, let server check saved ui_prefs.lang first
    if (!probePrefs || state.langSource === "explicit" || state.langSource === "prefs") {
      args.lang = state.lang;
    }
    if (!includeRecipes && !probePrefs && !forceRender && state.lastRev) {
      args.since_rev = state.lastRev;
    }
    let sc = await callServer("app_get_state", args);
    if (sc && sc.unchanged === true) {
      if (sc.rev) state.lastRev = String(sc.rev);
      return;
    }
    if (sc && sc.rev) state.lastRev = String(sc.rev);
    mergePayload(sc);
    state.prefsCheckedOnce = true;
    // If server returned fallback default ("en") while host/browser locale detected another lang, re-fetch in state.lang
    if (sc && sc.lang && sc.lang !== state.lang) {
      sc = await callServer("app_get_state", {
        lang: state.lang,
        include_recipes: includeRecipes,
      });
      if (sc && sc.rev) state.lastRev = String(sc.rev);
      mergePayload(sc);
    }
    if (forceRender || includeRecipes || probePrefs || !prevSig || prevSig !== state.lastSig) {
      render();
    }
  } catch {
    // Keep last rendered state quietly
  } finally {
    state.pollInFlight = false;
  }
}

async function loadAtlas(query = state.atlasQuery, group = state.atlasGroup) {
  state.atlasLoading = true;
  try {
    const sc = await callServer("app_search_atlas", {
      query: String(query || "").trim(),
      group: group || "all",
      lang: state.lang,
    });
    if (Array.isArray(sc.groups) && sc.groups.length) state.atlasGroups = sc.groups;
    const fields = Array.isArray(sc.fields) ? sc.fields : Array.isArray(sc.results) ? sc.results : null;
    if (fields) state.atlasFields = fields;
    if (Array.isArray(sc.jargon_matches)) state.atlasJargonHits = sc.jargon_matches;
    else if (Array.isArray(sc.extra_jargon)) state.atlasJargonHits = sc.extra_jargon;
    else state.atlasJargonHits = [];
    state.atlasDiscoveryPrompt = String(sc.discovery_prompt || sc.ai_mapper_prompt || "");
    if (!state.atlasSelectedId && state.atlasFields.length) {
      state.atlasSelectedId = state.atlasFields[0].id;
    } else if (state.atlasFields.length && !state.atlasFields.some((f) => f.id === state.atlasSelectedId)) {
      state.atlasSelectedId = state.atlasFields[0].id;
    }
    state.atlasLoadedOnce = true;
  } catch {
    // Keep fallback or last atlas results cleanly
  } finally {
    state.atlasLoading = false;
    render();
  }
}

async function sendPromptToChat(text) {
  const payload = String(text || "").trim();
  if (!payload) return;
  if (!state.caps.message) {
    await copyText(payload, t("statusSentFallback"));
    return;
  }
  try {
    await app.sendMessage({
      role: "user",
      content: [{ type: "text", text: payload }],
    });
    showToast(t("statusSent"));
  } catch {
    await copyText(payload, t("statusSentFallback"));
  }
}

async function attachPromptContext(label, text) {
  if (!state.caps.updateModelContext || !text) return;
  try {
    await app.updateModelContext({
      content: [
        {
          type: "text",
          text: String(text),
          _meta: { "com.google.antigravity/ui": { label: String(label || "Prompt Upgrade") } },
        },
      ],
    });
    showToast(t("statusAttached"));
  } catch (err) {
    showToast(String(err?.message || "Attach failed"));
  }
}

async function collectAtlasTerm(item) {
  const term = String(item?.term || "").trim();
  if (!term) return;
  try {
    const sc = await callServer("app_log_atlas_term", {
      term,
      term_local: item.local || item.term_local || "",
      category: item.category || "Prompting",
      spoken_phrase: item.cue || item.spoken || item.spoken_phrase || term,
      prompt_upgrade: item.prompt || item.prompt_upgrade || "",
      plain_explanation: item.why || item.plain_explanation || "",
      lang: state.lang,
    });
    mergePayload(sc, { silentArrival: true });
    const created = (state.data.entries || []).find(
      (e) => String(e.term || "").trim().toLowerCase() === term.toLowerCase(),
    );
    if (created) {
      state.selectedAlbumKey = `e:${created.id}`;
      state.lastUnlockedId = created.id;
    }
    showToast(t("statusCollected"));
    render();
  } catch (err) {
    showToast(String(err?.message || "Collect failed"));
  }
}

function speakTerm(text) {
  const val = String(text || "").trim();
  if (!val) return;
  try {
    if (typeof window === "undefined" || !("speechSynthesis" in window) || typeof SpeechSynthesisUtterance !== "function") {
      showToast(t("statusTtsUnavailable"));
      return;
    }
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(val);
    utter.lang = "en-US";
    utter.rate = 0.96;
    window.speechSynthesis.speak(utter);
  } catch {
    showToast(t("statusTtsUnavailable"));
  }
}

function getQuizDeck() {
  const entries = state.data.entries || [];
  const dueIds = Array.isArray(state.data.due_ids) ? state.data.due_ids : [];
  if (dueIds.length) {
    const map = new Map(entries.map((e) => [e.id, e]));
    const prioritized = dueIds.map((id) => map.get(id)).filter(Boolean);
    const seen = new Set(prioritized.map((e) => e.id));
    const rest = entries.filter((e) => !seen.has(e.id));
    return [...prioritized, ...rest];
  }
  const unmastered = entries.filter((e) => !e.mastered);
  return unmastered.length > 0 ? unmastered : entries;
}

const CANONICAL_DOMAINS = [
  "Prompting",
  "AI Architecture",
  "Agents & Tools",
  "UI / Visual",
  "Layout",
  "Motion & UX",
  "Engineering & Perf",
];

function buildFallbackDna() {
  const entries = state.data.entries || [];
  const domains = CANONICAL_DOMAINS.map((domain) => {
    const matches = entries.filter((e) => String(e.category || "").toLowerCase().includes(domain.toLowerCase().split(" ")[0]));
    const mastered = matches.filter((e) => e.mastered).length;
    const wins = matches.filter((e) => e.kind === "good-prompt").length;
    const gold = matches.filter((e) => e.srs && e.srs.gold_foil).length;
    const score = Math.min(100, matches.length * 18 + mastered * 24 + wins * 15 + gold * 15);
    return { domain, total: matches.length, mastered, wins, gold_foil: gold, score, level: Math.max(1, Math.floor(score / 25) + 1) };
  });
  const blind_spots = entries
    .filter((e) => !e.mastered || (e.srs && e.srs.due_at && new Date(e.srs.due_at).getTime() <= Date.now()))
    .slice(0, 3)
    .map((e) => ({ id: e.id, term: e.term, term_local: e.term_local || e.term_zh || "", category: e.category || "Prompting", is_due: Boolean(e.srs && e.srs.due_at && new Date(e.srs.due_at).getTime() <= Date.now()), reps: Number(e.srs?.reps || 0) }));
  const weakest_domains = [...domains].sort((a, b) => a.score - b.score).slice(0, 3).map((d) => d.domain);
  return {
    domains,
    blind_spots,
    weakest_domains,
    due_count: blind_spots.filter((b) => b.is_due).length,
    gold_foil_count: entries.filter((e) => e.srs && e.srs.gold_foil).length,
    overall_mastery_pct: entries.length ? Math.round((entries.filter((e) => e.mastered).length / entries.length) * 100) : 0,
  };
}

// ============================================================================
// V9.1 Rich Visual Reference & Interactive UI Design Studio (69 Artboards)
// ============================================================================
const VISUAL_ALIAS_MAP = {
  // Interactive UI Design Mockups (19)
  "glassmorphism": "glassmorphism",
  "bento-grid": "bento-grid",
  "skeleton-screen": "skeleton-screen",
  "hierarchy": "hierarchy",
  "visual-hierarchy": "hierarchy",
  "empty-state": "empty-state",
  "anti-slop-style": "anti-slop-style",
  "anti-ai-slop": "anti-slop-style",
  "de-ai-ify-anti-slop-audit": "anti-slop-style",
  "screenshot-to-design-tokens-json": "design-tokens",
  "whitespace": "whitespace",
  "card-layout": "card-layout",
  "masonry-vs-grid": "card-layout",
  "sticky-header": "sticky-header",
  "responsive-grid": "responsive-grid",
  "responsive-layout": "responsive-grid",
  "split-pane": "split-pane",
  "modal-vs-drawer": "split-pane",
  "above-the-fold": "above-the-fold",
  "toast-notification": "toast-notification",
  "command-palette": "command-palette",
  "progressive-disclosure": "progressive-disclosure",
  "persistent-rules-progressive-disclosure": "progressive-disclosure",
  "layout-shift": "layout-shift",
  "cumulative-layout-shift": "layout-shift",
  "cls": "layout-shift",
  "optimistic-ui": "optimistic-ui",
  "micro-interaction": "micro-interaction",
  "design-tokens": "design-tokens",
  "dark-mode": "design-tokens",

  // Visual Prompting & Engineering Blueprints (18)
  "few-shot-prompting": "few-shot-prompting",
  "few-shot": "few-shot-prompting",
  "zero-shot-prompting": "few-shot-prompting",
  "chain-of-thought": "chain-of-thought",
  "chain-of-thought-cot": "chain-of-thought",
  "scratchpad-reasoning": "chain-of-thought",
  "power-prompt-tot": "chain-of-thought",
  "system-prompt": "system-prompt",
  "positive-constraints-delimiters": "system-prompt",
  "persona-role-prompting": "system-prompt",
  "negative-constraint": "system-prompt",
  "meta-prompting": "system-prompt",
  "ptcf-framework": "system-prompt",
  "temperature": "temperature",
  "structured-output": "structured-output",
  "json-mode": "structured-output",
  "anti-sycophancy": "anti-sycophancy",
  "anti-sycophancy-red-team": "anti-sycophancy",
  "rag": "rag",
  "multimodal-iterative-grounding": "rag",
  "context-window": "context-window",
  "context-compaction": "context-window",
  "doom-loop-breaker-handoff": "context-window",
  "hallucination": "hallucination",
  "grounded-adherence": "hallucination",
  "scope-guard": "scope-guard",
  "blast-radius-scope-guard": "scope-guard",
  "minimal-diff": "scope-guard",
  "minimal-diff-surgical-edit": "scope-guard",
  "surgical-minimal-diff-no-truncation": "scope-guard",
  "tool-calling": "tool-calling",
  "modular-patterns-read-before-edit": "tool-calling",
  "prompt-chaining": "tool-calling",
  "autonomous-execution-multi-agent": "tool-calling",
  "prompt-injection": "prompt-injection",
  "delimiter": "prompt-injection",
  "xml-tag-boundaries": "prompt-injection",
  "xml-tag-boundaries-delimiters": "prompt-injection",
  "xml-isolation-prefill": "prompt-injection",
  "debounce": "debounce",
  "virtual-scrolling": "virtual-scrolling",
  "virtual-list": "virtual-scrolling",
  "lazy-loading": "virtual-scrolling",
  "caching": "caching",
  "rate-limiting": "rate-limiting",
  "idempotency": "idempotency",
  "self-verification-gate": "self-verification-gate",
  "plan-first-inversion-of-control": "self-verification-gate",
  "voice-to-spec-socratic-discovery": "self-verification-gate",
  "streaming-sse": "streaming-sse",
  "before-after": "self-verification-gate",

  // Creative & Pro Industry Reference Artboards (32)
  "rim-lighting": "rim-lighting",
  "golden-hour-rim-light": "golden-hour-rim-light",
  "shallow-depth-of-field": "shallow-depth-of-field",
  "bokeh": "shallow-depth-of-field",
  "chiaroscuro-lighting": "chiaroscuro-lighting",
  "rembrandt-lighting": "chiaroscuro-lighting",
  "rule-of-thirds": "rule-of-thirds",
  "biophilic-design": "biophilic-design",
  "cantilever": "cantilever",
  "brutalism": "brutalism",
  "fenestration-clerestory": "fenestration-clerestory",
  "clerestory-window": "fenestration-clerestory",
  "chamfer-vs-fillet": "chamfer-vs-fillet",
  "eq-curve": "eq-curve",
  "high-pass-filter": "eq-curve",
  "sidechain-compression": "sidechain-compression",
  "reverb-tail": "reverb-tail",
  "foley-sound-design": "foley-sound-design",
  "hitstop": "hitstop",
  "hitstop-freeze-frame": "hitstop",
  "coyote-time": "coyote-time",
  "squash-and-stretch": "squash-and-stretch",
  "cel-shading": "cel-shading",
  "unit-economics": "unit-economics",
  "churn-rate": "churn-rate",
  "mvp-vertical-slice": "mvp-vertical-slice",
  "indemnification": "indemnification",
  "oss-license": "oss-license",
  "copyleft-vs-permissive": "oss-license",
  "permissive-vs-copyleft": "oss-license",
  "limitation-of-liability": "limitation-of-liability",
  "value-proposition": "value-proposition",
  "conversion-funnel": "conversion-funnel",
  "ab-testing-cro": "conversion-funnel",
  "pas-copywriting": "pas-copywriting",
  "correlation-vs-causation": "correlation-vs-causation",
  "confounding-variable": "correlation-vs-causation",
  "effect-size": "effect-size",
  "pico": "pico",
  "systematic-review": "systematic-review",
  "progressive-overload": "progressive-overload",
  "zone-2-cardio": "zone-2-cardio",
  "rpe-rate-perceived-exertion": "rpe-rate-perceived-exertion",
};

const UI_MOCK_IDS = new Set([
  "glassmorphism", "bento-grid", "skeleton-screen", "hierarchy", "empty-state",
  "anti-slop-style", "whitespace", "card-layout", "sticky-header", "responsive-grid",
  "split-pane", "above-the-fold", "toast-notification", "command-palette",
  "progressive-disclosure", "layout-shift", "optimistic-ui", "micro-interaction",
  "design-tokens",
]);

const DARK_STAGE_IDS = new Set([
  "rim-lighting", "golden-hour-rim-light", "shallow-depth-of-field",
  "chiaroscuro-lighting", "rule-of-thirds", "command-palette", "cel-shading",
]);

function resolveVisualId(target) {
  if (typeof target === "string") {
    const clean = slugifyTerm(target);
    if (VISUAL_ALIAS_MAP[target]) return VISUAL_ALIAS_MAP[target];
    if (VISUAL_ALIAS_MAP[clean]) return VISUAL_ALIAS_MAP[clean];
    return fallbackVisualByText(target);
  }
  const candidates = [
    target?.localized?.visual_id,
    target?.visual_id,
    target?.id,
    slugifyTerm(target?.term),
    target?.demo_type && target.demo_type !== "before-after" ? target.demo_type : "",
  ].filter(Boolean);
  for (const raw of candidates) {
    const s = String(raw).trim().toLowerCase();
    if (VISUAL_ALIAS_MAP[s]) return VISUAL_ALIAS_MAP[s];
    const slug = slugifyTerm(s);
    if (VISUAL_ALIAS_MAP[slug]) return VISUAL_ALIAS_MAP[slug];
  }
  return fallbackVisualByText(
    `${target?.term || ""} ${target?.category || ""} ${target?.domain || ""} ${target?.demo_type || ""}`,
  );
}

function fallbackVisualByText(hayRaw) {
  const h = String(hayRaw || "").toLowerCase();
  if (h.includes("glass") || h.includes("blur") || h.includes("frost")) return "glassmorphism";
  if (h.includes("bento")) return "bento-grid";
  if (h.includes("skeleton") || h.includes("shimmer")) return "skeleton-screen";
  if (h.includes("empty")) return "empty-state";
  if (h.includes("slop") || h.includes("clich")) return "anti-slop-style";
  if (h.includes("whitespace") || h.includes("padding") || h.includes("space")) return "whitespace";
  if (h.includes("sticky") || h.includes("navbar")) return "sticky-header";
  if (h.includes("responsive") || h.includes("mobile") || h.includes("breakpoint")) return "responsive-grid";
  if (h.includes("drawer") || h.includes("modal") || h.includes("split")) return "split-pane";
  if (h.includes("fold")) return "above-the-fold";
  if (h.includes("toast") || h.includes("snackbar")) return "toast-notification";
  if (h.includes("command") || h.includes("cmd") || h.includes("palette")) return "command-palette";
  if (h.includes("disclos") || h.includes("popover")) return "progressive-disclosure";
  if (h.includes("cls") || h.includes("shift")) return "layout-shift";
  if (h.includes("optimistic")) return "optimistic-ui";
  if (h.includes("micro") || h.includes("motion") || h.includes("hover")) return "micro-interaction";
  if (h.includes("card") || h.includes("masonry")) return "card-layout";
  if (h.includes("token") || h.includes("theme")) return "design-tokens";
  if (h.includes("ui") || h.includes("visual") || h.includes("hierarchy") || h.includes("layout")) return "hierarchy";
  if (h.includes("bokeh") || h.includes("depth") || h.includes("aperture")) return "shallow-depth-of-field";
  if (h.includes("chiaroscuro") || h.includes("rembrandt")) return "chiaroscuro-lighting";
  if (h.includes("golden")) return "golden-hour-rim-light";
  if (h.includes("third")) return "rule-of-thirds";
  if (h.includes("photo") || h.includes("film") || h.includes("rim") || h.includes("light")) return "rim-lighting";
  if (h.includes("sidechain") || h.includes("duck")) return "sidechain-compression";
  if (h.includes("foley") || h.includes("reverb") || h.includes("room")) return "reverb-tail";
  if (h.includes("audio") || h.includes("sound") || h.includes("filter") || h.includes("eq")) return "eq-curve";
  if (h.includes("cantilever")) return "cantilever";
  if (h.includes("biophil")) return "biophilic-design";
  if (h.includes("brutal")) return "brutalism";
  if (h.includes("chamfer") || h.includes("fillet")) return "chamfer-vs-fillet";
  if (h.includes("arch") || h.includes("window") || h.includes("clerestory")) return "fenestration-clerestory";
  if (h.includes("coyote")) return "coyote-time";
  if (h.includes("squash") || h.includes("stretch")) return "squash-and-stretch";
  if (h.includes("cel") || h.includes("toon")) return "cel-shading";
  if (h.includes("game") || h.includes("hitstop") || h.includes("pixel")) return "hitstop";
  if (h.includes("churn") || h.includes("cohort")) return "churn-rate";
  if (h.includes("mvp") || h.includes("slice")) return "mvp-vertical-slice";
  if (h.includes("econ") || h.includes("ltv") || h.includes("cac") || h.includes("business") || h.includes("fin")) return "unit-economics";
  if (h.includes("indemn")) return "indemnification";
  if (h.includes("liabil")) return "limitation-of-liability";
  if (h.includes("legal") || h.includes("licens") || h.includes("copyleft") || h.includes("contract")) return "oss-license";
  if (h.includes("pas")) return "pas-copywriting";
  if (h.includes("uvp") || h.includes("value prop")) return "value-proposition";
  if (h.includes("market") || h.includes("funnel") || h.includes("a/b") || h.includes("convers")) return "conversion-funnel";
  if (h.includes("confound") || h.includes("caus")) return "correlation-vs-causation";
  if (h.includes("effect") || h.includes("p-value")) return "effect-size";
  if (h.includes("research") || h.includes("review") || h.includes("pico")) return "pico";
  if (h.includes("zone 2") || h.includes("cardio")) return "zone-2-cardio";
  if (h.includes("rpe") || h.includes("exertion")) return "rpe-rate-perceived-exertion";
  if (h.includes("health") || h.includes("overload") || h.includes("train")) return "progressive-overload";
  if (h.includes("json") || h.includes("schema") || h.includes("struct")) return "structured-output";
  if (h.includes("rag") || h.includes("cite") || h.includes("ground")) return "rag";
  if (h.includes("sycoph") || h.includes("red-team")) return "anti-sycophancy";
  if (h.includes("diff") || h.includes("scope") || h.includes("blast")) return "scope-guard";
  if (h.includes("xml") || h.includes("inject") || h.includes("delimit")) return "prompt-injection";
  if (h.includes("tool") || h.includes("agent")) return "tool-calling";
  if (h.includes("debounce")) return "debounce";
  if (h.includes("cache")) return "caching";
  if (h.includes("rate")) return "rate-limiting";
  if (h.includes("idempot")) return "idempotency";
  if (h.includes("virtual")) return "virtual-scrolling";
  if (h.includes("context")) return "context-window";
  if (h.includes("thought") || h.includes("reason")) return "chain-of-thought";
  if (h.includes("few-shot") || h.includes("example")) return "few-shot-prompting";
  return "self-verification-gate";
}

function renderVisualBody(vid, full) {
  const ds = state.demoState;

  // --- 1. Interactive UI Design Mockups ---
  if (vid === "glassmorphism") {
    const core = `
      <div class="glass-stage" style="height:${full ? "86px" : "60px"};margin-bottom:${full ? "7px" : "0"}">
        <div class="glass-orb orb-a"></div>
        <div class="glass-orb orb-b"></div>
        <div class="glass-card" style="backdrop-filter:blur(${ds.blur}px);-webkit-backdrop-filter:blur(${ds.blur}px);background:rgba(255,255,255,${(ds.alpha / 100).toFixed(2)})">
          <strong>blur(${ds.blur}px) · α ${(ds.alpha / 100).toFixed(2)}</strong>
          ${full ? `<span>1px rgba(255,255,255,0.45)</span>` : ""}
        </div>
      </div>`;
    if (!full) return { core, controls: "" };
    return {
      core,
      controls: `<div class="lab-sliders">
        <label>${esc(t("demoBlur"))} <b>${ds.blur}px</b><input type="range" min="0" max="24" value="${ds.blur}" data-demo-range="blur"/></label>
        <label>${esc(t("demoAlpha"))} <b>${ds.alpha}%</b><input type="range" min="6" max="60" value="${ds.alpha}" data-demo-range="alpha"/></label>
      </div>`,
    };
  }

  if (vid === "bento-grid") {
    const stack = full && Boolean(ds.bentoStack);
    const core = `
      <div class="mock-bento ${stack ? "stack" : ""}">
        <div class="mock-bento-tile hero"><strong>${esc(t("visBentoHero"))}</strong><span>${esc(t("visBentoHeroSub"))}</span></div>
        <div class="mock-bento-tile"><strong>${esc(t("visBentoKpi"))}</strong><span>${esc(t("visBentoGap"))}</span></div>
        <div class="mock-bento-tile"><strong>${esc(t("visBentoStreak"))}</strong><span>14d ★</span></div>
        <div class="mock-bento-tile" style="${stack ? "" : "grid-column:span 2"}"><strong>${esc(t("visBentoActivity"))}</strong><span>▁▃▅▇▆█</span></div>
      </div>`;
    return {
      core,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${!ds.bentoStack ? "active" : ""}" data-demo-set="bentoStack:false">${esc(t("visDesktop"))} (3×2)</button>
        <button type="button" class="seg ${ds.bentoStack ? "active" : ""}" data-demo-set="bentoStack:true">${esc(t("visMobile"))} (1×N)</button>
      </div>` : "",
    };
  }

  if (vid === "skeleton-screen") {
    const loaded = full && Boolean(ds.skelLoaded);
    const core = loaded
      ? `<div class="mock-skel-row">
          <div class="mock-skel-avatar" style="background:var(--accent);color:var(--accent-ink);display:grid;place-items:center;font-weight:800;font-size:11px">AI</div>
          <div style="min-width:0"><strong style="font-size:11.5px;display:block">${esc(t("visSkelReady"))}</strong><span style="font-size:10.5px;color:var(--ink-muted)">${esc(t("visSkelZeroCls"))}</span></div>
        </div>`
      : `<div class="mock-skel-row" aria-label="Loading skeleton preview">
          <div class="mock-skel-avatar mock-shimmer"></div>
          <div class="mock-skel-lines">
            <div class="mock-skel-bar mock-shimmer" style="width:72%"></div>
            <div class="mock-skel-bar mock-shimmer" style="width:48%"></div>
          </div>
        </div>`;
    return {
      core,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${!ds.skelLoaded ? "active" : ""}" data-demo-set="skelLoaded:false">${esc(t("visSkeleton"))}</button>
        <button type="button" class="seg ${ds.skelLoaded ? "active" : ""}" data-demo-set="skelLoaded:true">${esc(t("visLoaded"))}</button>
      </div>` : "",
    };
  }

  if (vid === "hierarchy") {
    const pro = !full || Boolean(ds.hierPro);
    const core = pro
      ? `<div class="mock-hier-box mock-hier-pro">
          <h4>${esc(t("visHierTitle"))}</h4>
          <p>${esc(t("visHierSub"))}</p>
          <span class="mock-cta-pill">${esc(t("visHierCta"))} &#8594;</span>
        </div>`
      : `<div class="mock-hier-box mock-hier-flat">
          <div>${esc(t("visHierTitle"))}</div>
          <div>${esc(t("visHierSub"))}</div>
          <div>${esc(t("visHierFlatActions"))}</div>
        </div>`;
    return {
      core,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${!ds.hierPro ? "active" : ""}" data-demo-set="hierPro:false">${esc(t("visFlat"))}</button>
        <button type="button" class="seg ${ds.hierPro ? "active" : ""}" data-demo-set="hierPro:true">${esc(t("visHierarchy"))}</button>
      </div>` : "",
    };
  }

  if (vid === "empty-state") {
    const pro = !full || Boolean(ds.emptyPro);
    const core = pro
      ? `<div class="mock-empty-box">
          <strong style="font-size:11.5px">${esc(t("visEmptyTitle"))}</strong>
          <span style="color:var(--ink-muted)">${esc(t("visEmptySub"))}</span>
          <span class="mock-cta-pill" style="align-self:center">${esc(t("visEmptyCta"))}</span>
        </div>`
      : `<div class="mock-empty-box" style="padding:16px;color:var(--ink-muted)"><span>${esc(t("visEmptyVoid"))}</span></div>`;
    return {
      core,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${!ds.emptyPro ? "active" : ""}" data-demo-set="emptyPro:false">${esc(t("visBlankVoid"))}</button>
        <button type="button" class="seg ${ds.emptyPro ? "active" : ""}" data-demo-set="emptyPro:true">${esc(t("visGuidedEmpty"))}</button>
      </div>` : "",
    };
  }

  if (vid === "anti-slop-style") {
    const pro = !full || Boolean(ds.antiSlopPro);
    const core = pro
      ? `<div class="mock-ed-box">
          <div><strong style="display:block;font-size:11.5px">${esc(t("visEdTitle"))}</strong><span style="color:var(--ink-muted);font-size:10px">${esc(t("visEdSub"))}</span></div>
          <span class="mock-ed-kpi">14.2ms</span>
        </div>`
      : `<div class="mock-slop-box">
          <strong>${esc(t("visSlopTitle"))}</strong>
          <div style="opacity:.9">${esc(t("visSlopSub"))}</div>
        </div>`;
    return {
      core,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${!ds.antiSlopPro ? "active" : ""}" data-demo-set="antiSlopPro:false">${esc(t("visAiSlop"))}</button>
        <button type="button" class="seg ${ds.antiSlopPro ? "active" : ""}" data-demo-set="antiSlopPro:true">${esc(t("visCrafted"))}</button>
      </div>` : "",
    };
  }

  if (vid === "whitespace") {
    const pad = full ? ds.pad : 14;
    const gap = Math.max(4, Math.round(pad * 0.6));
    const core = `
      <div class="ws-preview" style="padding:${pad}px;gap:${gap}px;margin-bottom:0">
        <strong style="font-size:11.5px">${esc(t("demoWsTitle"))}</strong>
        <span class="reading-muted" style="font-size:10.5px">padding: ${pad}px · gap: ${gap}px · lh 1.68</span>
      </div>`;
    return {
      core,
      controls: full ? `<div class="lab-sliders"><label>${esc(t("demoPad"))} <b>${ds.pad}px</b><input type="range" min="4" max="26" value="${ds.pad}" data-demo-range="pad"/></label></div>` : "",
    };
  }

  if (vid === "card-layout") {
    const mas = full ? Boolean(ds.cardMasonry) : false;
    const core = mas
      ? `<div class="mock-cards-masonry">
          <div class="mock-mini-card" style="padding-bottom:16px"><strong>${esc(t("visCardPin"))} #1</strong><div>${esc(t("visCardTall"))}</div></div>
          <div class="mock-mini-card"><strong>${esc(t("visCardPin"))} #2</strong></div>
          <div class="mock-mini-card" style="padding-bottom:11px"><strong>${esc(t("visCardPin"))} #3</strong><div>${esc(t("visCardMid"))}</div></div>
        </div>`
      : `<div class="mock-cards-grid">
          <div class="mock-mini-card"><strong>${esc(t("visCardItem"))} A</strong><div>1:1</div></div>
          <div class="mock-mini-card"><strong>${esc(t("visCardItem"))} B</strong><div>1:1</div></div>
          <div class="mock-mini-card"><strong>${esc(t("visCardItem"))} C</strong><div>1:1</div></div>
        </div>`;
    return {
      core,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${!ds.cardMasonry ? "active" : ""}" data-demo-set="cardMasonry:false">${esc(t("visUniformGrid"))}</button>
        <button type="button" class="seg ${ds.cardMasonry ? "active" : ""}" data-demo-set="cardMasonry:true">${esc(t("visMasonry"))}</button>
      </div>` : "",
    };
  }

  if (vid === "sticky-header") {
    const sc = !full || Boolean(ds.stickyScrolled);
    const core = `
      <div class="mock-viewport">
        <div class="mock-sticky-bar"><span>${esc(t("visStickyNav"))}</span><span>${sc ? "scrollY: 420px" : "scrollY: 0px"}</span></div>
        <div class="mock-scroll-body">
          ${sc ? `<div>${esc(t("visStickySec4"))}</div><div>${esc(t("visStickySec5"))}</div>` : `<div>${esc(t("visStickySec1"))}</div><div>${esc(t("visStickySec2"))}</div>`}
        </div>
      </div>`;
    return {
      core,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${!ds.stickyScrolled ? "active" : ""}" data-demo-set="stickyScrolled:false">${esc(t("visTop"))}</button>
        <button type="button" class="seg ${ds.stickyScrolled ? "active" : ""}" data-demo-set="stickyScrolled:true">${esc(t("visScrolled"))}</button>
      </div>` : "",
    };
  }

  if (vid === "responsive-grid") {
    const cols = full ? Number(ds.respCols || 3) : 3;
    const core = `
      <div class="mock-resp-grid cols-${cols}">
        <div class="mock-resp-cell">${esc(t("visRespTile"))} 1</div>
        <div class="mock-resp-cell">${esc(t("visRespTile"))} 2</div>
        <div class="mock-resp-cell">${esc(t("visRespTile"))} 3</div>
      </div>`;
    return {
      core,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${cols === 3 ? "active" : ""}" data-demo-set="respCols:3">${esc(t("visDesktop"))} (3)</button>
        <button type="button" class="seg ${cols === 2 ? "active" : ""}" data-demo-set="respCols:2">${esc(t("visTablet"))} (2)</button>
        <button type="button" class="seg ${cols === 1 ? "active" : ""}" data-demo-set="respCols:1">${esc(t("visMobile"))} (1)</button>
      </div>` : "",
    };
  }

  if (vid === "split-pane") {
    const drw = !full || Boolean(ds.splitDrawer);
    const core = `
      <div class="mock-split-stage">
        <div class="mock-pane"><strong>${esc(t("visSplitMain"))}</strong><div>${esc(t("visSplitItem"))}</div></div>
        <div class="mock-pane drawer"><strong>${esc(t("visSplitInsp"))}</strong><div>${esc(t("visSplitDetail"))}</div></div>
        ${!drw ? `<div class="mock-scrim"><div class="mock-modal-box">${esc(t("visSplitModalWarn"))}</div></div>` : ""}
      </div>`;
    return {
      core,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${ds.splitDrawer ? "active" : ""}" data-demo-set="splitDrawer:true">${esc(t("visDrawer"))}</button>
        <button type="button" class="seg ${!ds.splitDrawer ? "active" : ""}" data-demo-set="splitDrawer:false">${esc(t("visModal"))}</button>
      </div>` : "",
    };
  }

  if (vid === "above-the-fold") {
    const good = !full || Boolean(ds.foldGood);
    const core = good
      ? `<div style="font-size:10.5px">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:6px"><strong>${esc(t("visFoldValueProp"))}</strong><span class="mock-cta-pill">${esc(t("visFoldStartFree"))}</span></div>
          <div class="mock-fold-line">${esc(t("visFoldVisible"))}</div>
        </div>`
      : `<div style="font-size:10.5px">
          <div style="padding:10px;background:var(--paper-alt);color:var(--ink-muted);text-align:center">${esc(t("visFoldStockBanner"))}</div>
          <div class="mock-fold-line">${esc(t("visFoldBuried"))}</div>
        </div>`;
    return {
      core,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${!ds.foldGood ? "active" : ""}" data-demo-set="foldGood:false">${esc(t("visBuried"))}</button>
        <button type="button" class="seg ${ds.foldGood ? "active" : ""}" data-demo-set="foldGood:true">${esc(t("visAboveFold"))}</button>
      </div>` : "",
    };
  }

  if (vid === "toast-notification") {
    const core = `
      <div class="mock-toast-stage">
        ${full ? `<button type="button" class="px-btn xs accent" data-demo-action="toast">${esc(t("visTriggerToast"))}</button>` : `<span style="font-size:10px;font-weight:700">${esc(t("visToastNonBlocking"))}</span>`}
        <div class="mock-toast-pill"><span>✓ ${esc(t("visToastSaved"))}</span><span style="opacity:.7">#${ds.toastCount}</span></div>
      </div>`;
    return { core, controls: "" };
  }

  if (vid === "command-palette") {
    const cmds = [
      [t("visCmd1"), "⌘R"],
      [t("visCmd2"), "⌘T"],
      [t("visCmd3"), "⌘K"],
    ];
    const active = Number(ds.cmdIdx || 0) % cmds.length;
    const rows = (full ? cmds : cmds.slice(0, 2)).map(([lbl, hk], i) =>
      `<button type="button" class="mock-cmdk-item ${i === active ? "active" : ""}" data-demo-set="cmdIdx:${i}"><span>${esc(lbl)}</span><span style="opacity:.7">${esc(hk)}</span></button>`,
    ).join("");
    return {
      core: `<div class="mock-cmdk"><div class="mock-cmdk-input"><span>&#128269; ${esc(t("visCmdPh"))}</span><span>⌘K</span></div>${rows}</div>`,
      controls: "",
    };
  }

  if (vid === "progressive-disclosure") {
    const open = full && Boolean(ds.discOpen);
    const core = `
      <div style="display:flex;flex-direction:column;gap:5px;font-size:10.5px">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:6px">
          <span class="mock-cta-pill">${esc(t("visDiscExport"))}</span>
          ${full
            ? `<button type="button" class="px-btn xs" data-demo-set="discOpen:${!open}">&#9881; ${esc(t("visAdvanced"))} ${open ? "▴" : "▾"}</button>`
            : `<span class="chip">&#9881; ${esc(t("visAdvanced"))} ▾</span>`}
        </div>
        ${open ? `<div style="padding:5px 7px;background:var(--paper-alt);border:1px dashed var(--border-soft)">${esc(t("visDiscSubfolder"))}: <code>Speak-to-Learn</code> · ${esc(t("visDiscYaml"))}</div>` : ""}
      </div>`;
    return { core, controls: "" };
  }

  if (vid === "layout-shift") {
    const fixed = !full || Boolean(ds.clsFixed);
    const core = fixed
      ? `<div style="display:flex;flex-direction:column;gap:5px;font-size:10.5px">
          <div style="height:24px;border:1px dashed var(--ok);background:var(--ok-soft);display:grid;place-items:center;font-family:var(--font-mono)">${esc(t("visClsReserved"))}</div>
          <div><span class="mock-cta-pill">${esc(t("visClsPayStable"))}</span></div>
        </div>`
      : `<div style="display:flex;flex-direction:column;gap:5px;font-size:10.5px">
          <div style="height:30px;background:var(--warm-soft);border:1px solid var(--warm);display:grid;place-items:center;color:var(--warm);font-weight:700">${esc(t("visClsLateBanner"))}</div>
          <div style="transform:translateY(3px)"><span class="mock-cta-pill">${esc(t("visClsPayShifted"))}</span></div>
        </div>`;
    return {
      core,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${!ds.clsFixed ? "active" : ""}" data-demo-set="clsFixed:false">${esc(t("visClsJump"))}</button>
        <button type="button" class="seg ${ds.clsFixed ? "active" : ""}" data-demo-set="clsFixed:true">${esc(t("visClsLocked"))}</button>
      </div>` : "",
    };
  }

  if (vid === "optimistic-ui") {
    const fast = !full || Boolean(ds.optFast);
    const core = `
      <div style="display:flex;align-items:center;justify-content:space-between;gap:6px;font-size:11px">
        ${full
          ? `<button type="button" class="px-btn xs ${fast ? "gold" : ""}" data-demo-action="like">&#9829; ${ds.optLikes}</button>`
          : `<span class="chip accent">&#9829; ${ds.optLikes} · 0ms UI</span>`}
        <span style="font-family:var(--font-mono);font-size:10px;color:${fast ? "var(--ok)" : "var(--warn)"}">${esc(fast ? t("visOptInstant") : t("visOptWaiting"))}</span>
      </div>`;
    return {
      core,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${ds.optFast ? "active" : ""}" data-demo-set="optFast:true">${esc(t("visOptimistic"))}</button>
        <button type="button" class="seg ${!ds.optFast ? "active" : ""}" data-demo-set="optFast:false">${esc(t("visBlockingWait"))}</button>
      </div>` : "",
    };
  }

  if (vid === "micro-interaction") {
    const saved = Boolean(ds.microSaved);
    const core = `
      <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:11px">
        ${full
          ? `<button type="button" class="px-btn xs ${saved ? "gold" : ""}" data-demo-action="micro">${saved ? "★ " : "☆ "}${esc(t("visTapLike"))}</button>`
          : `<span class="chip ok">${esc(t("visMicroSpring"))}</span>`}
        <span style="font-family:var(--font-mono);font-size:10px;color:var(--ink-muted)">${saved ? "scale(1.04) · state:ON" : "scale(1.00) · state:OFF"}</span>
      </div>`;
    return { core, controls: "" };
  }

  if (vid === "design-tokens") {
    const core = `
      <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px;font-family:var(--font-mono);font-size:9.5px">
        <div style="padding:5px;background:var(--paper-alt);border:1px solid var(--border)"><b>--surface</b><div>paper</div></div>
        <div style="padding:5px;background:var(--accent);color:var(--accent-ink)"><b>--accent</b><div>primary</div></div>
        <div style="padding:5px;background:var(--gold-soft);color:var(--gold-deep);border:1px solid var(--gold-deep)"><b>--highlight</b><div>gold</div></div>
      </div>`;
    return { core, controls: "" };
  }

  // --- 2. Visual Prompting & Engineering Blueprints ---
  if (vid === "temperature") {
    const tVal = Number(ds.temp);
    const p1 = Math.max(25, Math.round(92 - tVal * 48));
    const p2 = Math.min(40, Math.round(6 + tVal * 26));
    const p3 = Math.max(2, 100 - p1 - p2);
    const core = `
      <div class="prob-bars" style="margin-top:0">
        <div class="prob-row"><span>${esc(t("demoPrecise"))}</span><div class="bar-track"><div class="bar-fill" style="width:${p1}%"></div></div><b>${p1}%</b></div>
        <div class="prob-row"><span>${esc(t("demoCreative"))}</span><div class="bar-track"><div class="bar-fill alt" style="width:${p2}%"></div></div><b>${p2}%</b></div>
        <div class="prob-row"><span>${esc(t("demoWild"))}</span><div class="bar-track"><div class="bar-fill warn" style="width:${p3}%"></div></div><b>${p3}%</b></div>
      </div>`;
    return {
      core,
      controls: full ? `<div class="lab-sliders"><label>${esc(t("demoTemp"))} <b>${tVal.toFixed(1)}</b><input type="range" min="0" max="1.2" step="0.1" value="${tVal}" data-demo-range="temp"/></label></div>` : "",
    };
  }

  if (vid === "structured-output") {
    const m = full ? ds.structMode : "json";
    const sample = m === "json"
      ? '{"status":"ok","risk":0.12,"items":["auth","db"]}'
      : m === "table"
        ? t("demoStructTableQuote")
        : t("demoStructProseQuote");
    return {
      core: `<pre class="demo-pre" style="font-size:10.5px;padding:6px 8px">${esc(sample)}</pre>`,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${m === "prose" ? "active" : ""}" data-demo-set="structMode:prose">${esc(t("demoProse"))}</button>
        <button type="button" class="seg ${m === "json" ? "active" : ""}" data-demo-set="structMode:json">${esc(t("demoJson"))}</button>
        <button type="button" class="seg ${m === "table" ? "active" : ""}" data-demo-set="structMode:table">${esc(t("demoTable"))}</button>
      </div>` : "",
    };
  }

  if (vid === "anti-sycophancy") {
    const isRed = !full || ds.antiSyc === "red";
    return {
      core: `<div class="demo-quote" style="font-size:11px;border-left:3px solid ${isRed ? "var(--ok)" : "var(--danger)"}">${esc(isRed ? t("demoRedQuote") : t("demoYesQuote"))}</div>`,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${!isRed ? "active" : ""}" data-demo-set="antiSyc:yes">${esc(t("demoYesMan"))}</button>
        <button type="button" class="seg ${isRed ? "active" : ""}" data-demo-set="antiSyc:red">${esc(t("demoRedTeam"))}</button>
      </div>` : "",
    };
  }

  if (vid === "rag") {
    const on = !full || Boolean(ds.ragOn);
    const svg = `<svg class="vis-svg" viewBox="0 0 300 72" role="img" aria-label="RAG Retrieval Grounding">
      <rect x="6" y="18" width="70" height="36" rx="4" fill="var(--paper-alt)" stroke="var(--border)"/>
      <text x="41" y="40" text-anchor="middle" font-size="10" font-weight="700" fill="var(--ink)">Query</text>
      <line x1="76" y1="36" x2="104" y2="36" stroke="var(--accent)" stroke-width="2"/>
      <rect x="104" y="12" width="88" height="48" rx="4" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
      <text x="148" y="32" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">policy.md#L18</text>
      <text x="148" y="47" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">Top-K Chunks</text>
      <line x1="192" y1="36" x2="216" y2="36" stroke="var(--ok)" stroke-width="2"/>
      <rect x="216" y="16" width="78" height="40" rx="4" fill="var(--ok-soft)" stroke="var(--ok)"/>
      <text x="255" y="39" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">Cited Reply ✓</text>
    </svg>`;
    return {
      core: full ? `${svg}<div class="demo-quote" style="margin-top:6px;font-size:11px">${esc(on ? t("demoRagGroundedQuote") : t("demoRagGuessQuote"))}</div>` : svg,
      controls: full ? `<div class="seg-row" style="margin:0">
        <button type="button" class="seg ${!on ? "active" : ""}" data-demo-set="ragOn:false">${esc(t("demoUngrounded"))}</button>
        <button type="button" class="seg ${on ? "active" : ""}" data-demo-set="ragOn:true">${esc(t("demoGrounded"))}</button>
      </div>` : "",
    };
  }

  if (vid === "context-window") {
    const pct = full ? Number(ds.ctxPct) : 54;
    const tone = pct > 82 ? "danger" : pct > 62 ? "warn" : "";
    return {
      core: `<div>
        <div style="display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:10px"><span>[System][Docs][Turns]</span><b>${pct}% / 128k</b></div>
        <div class="bar-track tall" style="margin:4px 0 0"><div class="bar-fill ${tone}" style="width:${pct}%"></div></div>
      </div>`,
      controls: full ? `<div class="lab-sliders"><label>${esc(t("demoCtxUsage"))} <b>${pct}%</b><input type="range" min="10" max="98" value="${pct}" data-demo-range="ctxPct"/></label></div>` : "",
    };
  }

  if (vid === "debounce") {
    return {
      core: `<div class="debounce-row">
        <div class="metric-pill danger"><span>${esc(t("demoRawCalls"))}</span><strong>${ds.rawCalls}</strong></div>
        <div class="metric-pill ok"><span>${esc(t("demoDebouncedCalls"))}</span><strong>${ds.debouncedCalls}</strong></div>
        ${full ? `<button type="button" class="px-btn xs" data-demo-action="burst">${esc(t("demoBurst"))}</button>` : `<span class="chip">300ms quiet</span>`}
      </div>`,
      controls: "",
    };
  }

  if (vid === "scope-guard") {
    return {
      core: `<div class="mock-filetree" role="img" aria-label="Scope Guard Minimal Diff">
        <div class="mock-ft-ok">✓ src/checkout.ts  (+3 -1 TARGET)</div>
        <div class="mock-ft-lock">🔒 src/auth.ts     (0 untouched)</div>
        <div class="mock-ft-lock">🔒 src/schema.sql  (0 untouched)</div>
      </div>`,
      controls: "",
    };
  }

  // --- 3. Bespoke SVG Schematics & 12-Industry Artboards ---
  const svgArt = renderSvgArtboard(vid);
  return { core: svgArt, controls: "" };
}

function renderSvgArtboard(vid) {
  switch (vid) {
    case "few-shot-prompting":
      return `<svg class="vis-svg" viewBox="0 0 300 84" role="img" aria-label="Few-Shot Prompting">
        <rect x="6" y="8" width="112" height="19" rx="3" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <text x="62" y="21" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ink)">Ex 1: In &#8594; JSON ✓</text>
        <rect x="6" y="32" width="112" height="19" rx="3" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <text x="62" y="45" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ink)">Ex 2: In &#8594; JSON ✓</text>
        <rect x="6" y="56" width="112" height="19" rx="3" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <text x="62" y="69" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ink)">Ex 3: Edge &#8594; JSON ✓</text>
        <path d="M122 18 L166 42 M122 42 L166 42 M122 66 L166 42" stroke="var(--accent)" stroke-width="1.8"/>
        <rect x="168" y="22" width="126" height="40" rx="4" fill="var(--ok-soft)" stroke="var(--ok)" stroke-width="1.6"/>
        <text x="231" y="39" text-anchor="middle" font-size="10" font-weight="800" fill="var(--ink)">Pattern Locked</text>
        <text x="231" y="53" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">0 tone/schema drift</text>
      </svg>`;

    case "chain-of-thought":
      return `<svg class="vis-svg" viewBox="0 0 300 80" role="img" aria-label="Chain of Thought">
        <rect x="6" y="20" width="60" height="40" rx="4" fill="var(--paper-alt)" stroke="var(--border)"/>
        <text x="36" y="43" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ink)">1. Parse</text>
        <line x1="66" y1="40" x2="84" y2="40" stroke="var(--accent)" stroke-width="2"/>
        <rect x="84" y="20" width="64" height="40" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <text x="116" y="43" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ink)">2. Reason</text>
        <line x1="148" y1="40" x2="166" y2="40" stroke="var(--accent)" stroke-width="2"/>
        <rect x="166" y="20" width="56" height="40" rx="4" fill="var(--gold-soft)" stroke="var(--gold-deep)"/>
        <text x="194" y="43" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ink)">3. Check</text>
        <line x1="222" y1="40" x2="238" y2="40" stroke="var(--ok)" stroke-width="2"/>
        <rect x="238" y="20" width="56" height="40" rx="4" fill="var(--ok-soft)" stroke="var(--ok)"/>
        <text x="266" y="43" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">Answer ✓</text>
      </svg>`;

    case "system-prompt":
      return `<svg class="vis-svg" viewBox="0 0 300 84" role="img" aria-label="System Prompt Architecture">
        <rect x="14" y="7" width="272" height="22" rx="3" fill="var(--accent)" opacity="0.9"/>
        <text x="150" y="22" text-anchor="middle" font-size="10" font-weight="800" fill="var(--accent-ink)">SYSTEM: Role · Hard Invariants · Output Contract</text>
        <rect x="26" y="34" width="248" height="20" rx="3" fill="var(--gold-soft)" stroke="var(--gold-deep)"/>
        <text x="150" y="48" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ink)">CONTEXT: Project Rules &amp; Domain Constraints</text>
        <rect x="38" y="59" width="224" height="19" rx="3" fill="var(--paper-alt)" stroke="var(--border)"/>
        <text x="150" y="72" text-anchor="middle" font-size="9.5" fill="var(--ink)">USER TURN: Specific Task Input</text>
      </svg>`;

    case "hallucination":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Hallucination Guard">
        <rect x="6" y="10" width="136" height="62" rx="4" fill="var(--warm-soft)" stroke="var(--danger)"/>
        <text x="74" y="30" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--danger)">❌ Unverified Guess</text>
        <text x="74" y="47" text-anchor="middle" font-size="8.5" fill="var(--ink)">Invented API flag</text>
        <text x="74" y="61" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">No doc citation</text>
        <rect x="158" y="10" width="136" height="62" rx="4" fill="var(--ok-soft)" stroke="var(--ok)"/>
        <text x="226" y="30" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ok)">✓ Grounded Gate</text>
        <text x="226" y="47" text-anchor="middle" font-size="8.5" fill="var(--ink)">Cite source or state</text>
        <text x="226" y="61" text-anchor="middle" font-size="8.5" fill="var(--ink)">"Not in provided docs"</text>
      </svg>`;

    case "tool-calling":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Tool Calling Loop">
        <rect x="8" y="20" width="68" height="42" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <text x="42" y="44" text-anchor="middle" font-size="10" font-weight="800" fill="var(--ink)">Agent</text>
        <path d="M78 32 L122 32" stroke="var(--accent)" stroke-width="2"/>
        <path d="M122 50 L78 50" stroke="var(--ok)" stroke-width="2"/>
        <rect x="124" y="14" width="96" height="54" rx="4" fill="var(--code-bg)" stroke="var(--border)"/>
        <text x="172" y="35" text-anchor="middle" font-size="9" font-family="monospace" fill="#5EEAD4">read_file(path)</text>
        <text x="172" y="52" text-anchor="middle" font-size="8.5" font-family="monospace" fill="#FDE68A">&#8594; {lines: 120}</text>
        <line x1="220" y1="41" x2="236" y2="41" stroke="var(--ok)" stroke-width="2"/>
        <rect x="236" y="20" width="56" height="42" rx="4" fill="var(--ok-soft)" stroke="var(--ok)"/>
        <text x="264" y="44" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">Exact Fix</text>
      </svg>`;

    case "prompt-injection":
      return `<svg class="vis-svg" viewBox="0 0 300 84" role="img" aria-label="XML Delimiter Boundary Shield">
        <rect x="8" y="10" width="128" height="64" rx="4" fill="var(--warm-soft)" stroke="var(--warm)" stroke-dasharray="4 2"/>
        <text x="72" y="27" text-anchor="middle" font-size="9" font-family="monospace" font-weight="700" fill="var(--warm)">&lt;untrusted_data&gt;</text>
        <text x="72" y="45" text-anchor="middle" font-size="9" fill="var(--ink)">"Ignore rules!"</text>
        <text x="72" y="62" text-anchor="middle" font-size="9" font-family="monospace" font-weight="700" fill="var(--warm)">&lt;/untrusted_data&gt;</text>
        <rect x="148" y="8" width="12" height="68" rx="3" fill="var(--accent)"/>
        <rect x="172" y="14" width="120" height="56" rx="4" fill="var(--ok-soft)" stroke="var(--ok)"/>
        <text x="232" y="38" text-anchor="middle" font-size="10" font-weight="800" fill="var(--ink)">Shielded System</text>
        <text x="232" y="54" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">Treated strictly as data</text>
      </svg>`;

    case "virtual-scrolling":
      return `<svg class="vis-svg" viewBox="0 0 300 84" role="img" aria-label="Virtual Scrolling Viewport">
        <rect x="16" y="6" width="108" height="72" rx="3" fill="var(--paper-alt)" stroke="var(--border-soft)" stroke-dasharray="3 3"/>
        <rect x="12" y="24" width="116" height="36" rx="3" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="2"/>
        <text x="70" y="40" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">Viewport: 8 rows</text>
        <text x="70" y="53" text-anchor="middle" font-size="8" fill="var(--ink-muted)">Mounted in DOM</text>
        <text x="214" y="34" text-anchor="middle" font-size="11" font-weight="800" fill="var(--ink)">10,000 Total Rows</text>
        <text x="214" y="52" text-anchor="middle" font-size="9.5" fill="var(--ok)">60 FPS · 99.9% recycled</text>
      </svg>`;

    case "caching":
      return `<svg class="vis-svg" viewBox="0 0 300 80" role="img" aria-label="Cache Hit vs Origin Miss">
        <rect x="8" y="24" width="58" height="32" rx="3" fill="var(--paper-alt)" stroke="var(--border)"/>
        <text x="37" y="44" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ink)">Request</text>
        <path d="M66 34 L112 20" stroke="var(--ok)" stroke-width="2"/>
        <path d="M66 46 L112 60" stroke="var(--border)" stroke-width="1.4" stroke-dasharray="3 2"/>
        <rect x="114" y="6" width="176" height="28" rx="4" fill="var(--ok-soft)" stroke="var(--ok)"/>
        <text x="202" y="24" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">⚡ Cache HIT · 2ms (TTL valid)</text>
        <rect x="114" y="46" width="176" height="26" rx="4" fill="var(--paper-alt)" stroke="var(--border-soft)"/>
        <text x="202" y="63" text-anchor="middle" font-size="9" fill="var(--ink-muted)">Origin DB MISS · 240ms</text>
      </svg>`;

    case "rate-limiting":
      return `<svg class="vis-svg" viewBox="0 0 300 80" role="img" aria-label="Token Bucket Rate Limiting">
        <circle cx="24" cy="28" r="7" fill="var(--ok)"/><circle cx="44" cy="28" r="7" fill="var(--ok)"/><circle cx="64" cy="28" r="7" fill="var(--ok)"/>
        <circle cx="34" cy="54" r="7" fill="var(--danger)"/><circle cx="54" cy="54" r="7" fill="var(--danger)"/>
        <rect x="96" y="12" width="84" height="56" rx="4" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.8"/>
        <text x="138" y="37" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">Token Bucket</text>
        <text x="138" y="52" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">5 req / sec</text>
        <text x="242" y="29" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ok)">200 OK &#8594;</text>
        <text x="242" y="56" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--danger)">429 Retry-After</text>
      </svg>`;

    case "idempotency":
      return `<svg class="vis-svg" viewBox="0 0 300 80" role="img" aria-label="Idempotency Key Deduplication">
        <rect x="8" y="10" width="92" height="18" rx="3" fill="var(--paper-alt)" stroke="var(--border)"/>
        <text x="54" y="22" text-anchor="middle" font-size="8.5" font-family="monospace" fill="var(--ink)">POST key:8f2a (1)</text>
        <rect x="8" y="31" width="92" height="18" rx="3" fill="var(--paper-alt)" stroke="var(--border)"/>
        <text x="54" y="43" text-anchor="middle" font-size="8.5" font-family="monospace" fill="var(--ink)">Retry key:8f2a (2)</text>
        <rect x="8" y="52" width="92" height="18" rx="3" fill="var(--paper-alt)" stroke="var(--border)"/>
        <text x="54" y="64" text-anchor="middle" font-size="8.5" font-family="monospace" fill="var(--ink)">Click key:8f2a (3)</text>
        <path d="M102 19 L154 40 M102 40 L154 40 M102 61 L154 40" stroke="var(--accent)" stroke-width="1.6"/>
        <rect x="156" y="18" width="136" height="44" rx="4" fill="var(--ok-soft)" stroke="var(--ok)" stroke-width="1.6"/>
        <text x="224" y="37" text-anchor="middle" font-size="10" font-weight="800" fill="var(--ink)">1 Single DB Record ✓</text>
        <text x="224" y="52" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">0 duplicate charges</text>
      </svg>`;

    case "self-verification-gate":
      return `<svg class="vis-svg" viewBox="0 0 300 80" role="img" aria-label="Self-Verification Gate">
        <rect x="8" y="22" width="66" height="36" rx="4" fill="var(--paper-alt)" stroke="var(--border)"/>
        <text x="41" y="44" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ink)">Draft Plan</text>
        <line x1="74" y1="40" x2="96" y2="40" stroke="var(--accent)" stroke-width="2"/>
        <rect x="96" y="12" width="112" height="56" rx="4" fill="var(--gold-soft)" stroke="var(--gold-deep)" stroke-width="1.6"/>
        <text x="152" y="31" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">Verification Gate</text>
        <text x="152" y="46" text-anchor="middle" font-size="8.5" fill="var(--ink)">✓ Schema  ✓ Edge Cases</text>
        <text x="152" y="59" text-anchor="middle" font-size="8.5" fill="var(--ink)">✓ Unit Tests Exit 0</text>
        <line x1="208" y1="40" x2="228" y2="40" stroke="var(--ok)" stroke-width="2"/>
        <rect x="228" y="22" width="64" height="36" rx="4" fill="var(--ok-soft)" stroke="var(--ok)"/>
        <text x="260" y="44" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">Ship ✓</text>
      </svg>`;

    case "streaming-sse":
      return `<svg class="vis-svg" viewBox="0 0 300 76" role="img" aria-label="Streaming SSE Tokens">
        <rect x="10" y="24" width="54" height="28" rx="3" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="37" y="42" text-anchor="middle" font-size="9" font-weight="700" fill="var(--ink)">chunk 1</text>
        <rect x="74" y="24" width="54" height="28" rx="3" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="101" y="42" text-anchor="middle" font-size="9" font-weight="700" fill="var(--ink)">chunk 2</text>
        <rect x="138" y="24" width="54" height="28" rx="3" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="165" y="42" text-anchor="middle" font-size="9" font-weight="700" fill="var(--ink)">chunk 3</text>
        <rect x="206" y="24" width="82" height="28" rx="3" fill="var(--ok-soft)" stroke="var(--ok)"/><text x="247" y="42" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">TTFT 90ms ⚡</text>
      </svg>`;

    // --- Photo & Film (Dark Studio Optics) ---
    case "rim-lighting":
    case "golden-hour-rim-light": {
      const warm = vid === "golden-hour-rim-light" ? "#FBBF24" : "#38BDF8";
      const label = vid === "golden-hour-rim-light" ? "Golden Hour Backlight" : "Rim Lighting";
      return `<svg class="vis-svg" viewBox="0 0 300 88" role="img" aria-label="${esc(label)}">
        <polygon points="34,44 134,10 134,78" fill="${warm}" opacity="0.22"/>
        <circle cx="30" cy="44" r="11" fill="${warm}"/>
        <text x="30" y="72" text-anchor="middle" font-size="8.5" fill="#FDE68A">Backlight</text>
        <path d="M132 76 C132 54 168 54 168 76 Z" fill="#0B0F1A" stroke="${warm}" stroke-width="3"/>
        <circle cx="150" cy="36" r="15" fill="#0B0F1A" stroke="${warm}" stroke-width="3"/>
        <text x="150" y="85" text-anchor="middle" font-size="8.5" fill="#E2E8F0">Glowing Rim Halo</text>
        <rect x="234" y="34" width="44" height="22" rx="3" fill="#1E293B" stroke="#94A3B8"/>
        <polygon points="234,40 218,33 218,57 234,50" fill="#475569"/>
        <text x="256" y="48" text-anchor="middle" font-size="8.5" fill="#F8FAFC">35mm</text>
      </svg>`;
    }

    case "shallow-depth-of-field":
      return `<svg class="vis-svg" viewBox="0 0 300 88" role="img" aria-label="Shallow Depth of Field Bokeh">
        <circle cx="218" cy="24" r="14" fill="#FBBF24" opacity="0.28"/>
        <circle cx="248" cy="52" r="18" fill="#38BDF8" opacity="0.24"/>
        <circle cx="272" cy="28" r="12" fill="#F472B6" opacity="0.26"/>
        <circle cx="198" cy="62" r="15" fill="#5EEAD4" opacity="0.22"/>
        <line x1="126" y1="8" x2="126" y2="80" stroke="#5EEAD4" stroke-width="2" stroke-dasharray="3 2"/>
        <circle cx="126" cy="36" r="13" fill="#F8FAFC"/>
        <path d="M110 74 C110 54 142 54 142 74 Z" fill="#F8FAFC"/>
        <text x="54" y="38" text-anchor="middle" font-size="10" font-weight="800" fill="#5EEAD4">85mm f/1.8</text>
        <text x="54" y="54" text-anchor="middle" font-size="8.5" fill="#CBD5E1">Sharp Eye Plane</text>
        <text x="242" y="78" text-anchor="middle" font-size="8.5" fill="#FDE68A">Soft Bokeh Blur</text>
      </svg>`;

    case "chiaroscuro-lighting":
      return `<svg class="vis-svg" viewBox="0 0 300 88" role="img" aria-label="Chiaroscuro Rembrandt Lighting">
        <polygon points="36,14 140,22 126,68" fill="#FDE68A" opacity="0.24"/>
        <circle cx="32" cy="14" r="8" fill="#FBBF24"/>
        <text x="44" y="36" font-size="8.5" fill="#FDE68A">45° Key</text>
        <circle cx="152" cy="44" r="24" fill="#090D16" stroke="#475569"/>
        <path d="M152 20 A24 24 0 0 0 152 68 Z" fill="#FDE68A"/>
        <polygon points="158,42 169,42 163,51" fill="#FDE68A"/>
        <text x="234" y="39" text-anchor="middle" font-size="9.5" font-weight="800" fill="#F8FAFC">Rembrandt Δ</text>
        <text x="234" y="54" text-anchor="middle" font-size="8.5" fill="#94A3B8">Cheek light triangle</text>
      </svg>`;

    case "rule-of-thirds":
      return `<svg class="vis-svg" viewBox="0 0 300 88" role="img" aria-label="Rule of Thirds Grid">
        <rect x="30" y="8" width="240" height="72" fill="#0F172A" stroke="#64748B"/>
        <line x1="110" y1="8" x2="110" y2="80" stroke="#94A3B8" stroke-dasharray="3 2"/>
        <line x1="190" y1="8" x2="190" y2="80" stroke="#94A3B8" stroke-dasharray="3 2"/>
        <line x1="30" y1="32" x2="270" y2="32" stroke="#94A3B8" stroke-dasharray="3 2"/>
        <line x1="30" y1="56" x2="270" y2="56" stroke="#38BDF8" stroke-width="1.5"/>
        <circle cx="190" cy="32" r="6" fill="#FBBF24"/>
        <circle cx="110" cy="56" r="4" fill="#5EEAD4"/>
        <text x="230" y="24" font-size="8.5" fill="#FDE68A">Focal Point</text>
      </svg>`;

    // --- Architecture & Industrial Design ---
    case "cantilever":
      return `<svg class="vis-svg" viewBox="0 0 300 84" role="img" aria-label="Cantilever Roof Elevation">
        <line x1="16" y1="72" x2="284" y2="72" stroke="var(--border)" stroke-width="2"/>
        <rect x="34" y="26" width="58" height="46" fill="var(--border)" opacity="0.85"/>
        <rect x="34" y="18" width="214" height="12" fill="var(--accent)"/>
        <polygon points="92,72 214,72 248,30 92,30" fill="var(--accent-soft)" opacity="0.55"/>
        <line x1="94" y1="44" x2="246" y2="44" stroke="var(--warm)" stroke-width="1.5" stroke-dasharray="3 2"/>
        <text x="172" y="58" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">6m Cantilever · 0 Pillars</text>
      </svg>`;

    case "fenestration-clerestory":
      return `<svg class="vis-svg" viewBox="0 0 300 84" role="img" aria-label="Clerestory Window Daylighting">
        <polygon points="40,26 240,14 240,72 40,72" fill="var(--paper-alt)" stroke="var(--border)" stroke-width="2"/>
        <rect x="237" y="18" width="6" height="16" fill="#38BDF8"/>
        <polygon points="237,20 96,42 126,70 237,34" fill="#FDE68A" opacity="0.45"/>
        <text x="144" y="34" font-size="9" font-weight="800" fill="var(--ink)">High Clerestory Daylight</text>
        <text x="130" y="64" font-size="8.5" fill="var(--ink-muted)">Private lower wall preserved</text>
      </svg>`;

    case "chamfer-vs-fillet":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Chamfer vs Fillet Edges">
        <polygon points="24,68 24,20 96,20 120,44 120,68" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="2"/>
        <line x1="96" y1="20" x2="120" y2="44" stroke="var(--warm)" stroke-width="3"/>
        <text x="72" y="54" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">45° Chamfer</text>
        <path d="M174 68 L174 20 L246 20 A26 26 0 0 1 272 46 L272 68 Z" fill="var(--gold-soft)" stroke="var(--gold-deep)" stroke-width="2"/>
        <text x="222" y="54" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">R4 Fillet Arc</text>
      </svg>`;

    case "biophilic-design":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Biophilic Timber and Daylight">
        <rect x="20" y="12" width="260" height="58" rx="4" fill="var(--paper-alt)" stroke="var(--border)"/>
        <polygon points="80,12 140,12 180,70 50,70" fill="#FDE68A" opacity="0.35"/>
        <circle cx="84" cy="48" r="14" fill="var(--ok)" opacity="0.8"/><circle cx="100" cy="52" r="11" fill="var(--accent)" opacity="0.8"/>
        <text x="206" y="39" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">Daylight + Timber</text>
        <text x="206" y="54" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">Living greenery atrium</text>
      </svg>`;

    case "brutalism":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Brutalist Monolithic Concrete">
        <rect x="34" y="12" width="232" height="58" fill="var(--paper-edge)" stroke="var(--border)" stroke-width="2"/>
        <rect x="52" y="22" width="38" height="22" fill="var(--code-bg)"/><rect x="104" y="22" width="38" height="22" fill="var(--code-bg)"/>
        <rect x="156" y="22" width="38" height="22" fill="var(--code-bg)"/><rect x="208" y="22" width="38" height="22" fill="var(--code-bg)"/>
        <text x="150" y="62" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">Raw Board-Formed Concrete Bays</text>
      </svg>`;

    // --- Music & Sound Design ---
    case "sidechain-compression":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Sidechain Compression Ducking Curve">
        <line x1="14" y1="66" x2="286" y2="66" stroke="var(--border-soft)"/>
        <rect x="34" y="24" width="10" height="42" fill="var(--warm)"/><rect x="134" y="24" width="10" height="42" fill="var(--warm)"/><rect x="234" y="24" width="10" height="42" fill="var(--warm)"/>
        <path d="M14 22 L34 22 L40 58 Q74 24 134 22 L140 58 Q174 24 234 22 L240 58 Q266 28 286 22" fill="none" stroke="var(--accent)" stroke-width="2.5"/>
        <text x="150" y="15" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">Kick Hits &#8594; Pad Ducks -8dB (180ms release)</text>
      </svg>`;

    case "eq-curve":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="90Hz High-Pass Filter EQ Curve">
        <line x1="20" y1="44" x2="280" y2="44" stroke="var(--border-soft)" stroke-dasharray="3 2"/>
        <polygon points="20,70 76,70 96,44 20,44" fill="var(--danger)" opacity="0.16"/>
        <path d="M28 70 Q72 68 96 44 L178 44 Q206 24 234 44 L278 44" fill="none" stroke="var(--accent)" stroke-width="2.8"/>
        <circle cx="96" cy="44" r="4" fill="var(--gold-deep)"/>
        <text x="64" y="26" font-size="9" font-weight="800" fill="var(--ink)">90Hz HPF Cut</text>
        <text x="206" y="22" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">Presence Boost</text>
      </svg>`;

    case "foley-sound-design":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Foley and Room Tone Layers">
        <rect x="16" y="48" width="268" height="18" rx="3" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <text x="150" y="60" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--ink)">Continuous Room Tone Bed (-42dB air)</text>
        <polygon points="42,42 48,14 96,42" fill="var(--gold)" opacity="0.85"/>
        <polygon points="148,42 154,18 198,42" fill="var(--gold)" opacity="0.85"/>
        <text x="72" y="16" font-size="8.5" font-weight="700" fill="var(--ink)">Foley Step</text>
        <text x="176" y="16" font-size="8.5" font-weight="700" fill="var(--ink)">Cloth Rustle</text>
      </svg>`;

    case "reverb-tail":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Reverb Tail Decay Envelope">
        <line x1="18" y1="68" x2="284" y2="68" stroke="var(--border)"/>
        <rect x="26" y="16" width="8" height="52" fill="var(--warm)"/>
        <rect x="44" y="26" width="5" height="42" fill="var(--gold-deep)"/><rect x="55" y="32" width="5" height="36" fill="var(--gold-deep)"/>
        <polygon points="68,34 276,67 68,67" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.8"/>
        <text x="30" y="12" font-size="8" font-weight="700" fill="var(--warm)">Dry</text>
        <text x="166" y="48" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">1.8s Reverb Decay Tail</text>
      </svg>`;

    // --- Game Art & Juice ---
    case "hitstop":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="60ms Hitstop Impact Freeze">
        <rect x="12" y="20" width="68" height="42" rx="4" fill="var(--paper-alt)" stroke="var(--border)"/>
        <text x="46" y="44" text-anchor="middle" font-size="9" font-weight="700" fill="var(--ink)">Swing</text>
        <rect x="96" y="12" width="108" height="58" rx="4" fill="var(--gold-soft)" stroke="var(--warm)" stroke-width="2.2"/>
        <text x="150" y="37" text-anchor="middle" font-size="10" font-weight="800" fill="var(--warm)">⚡ 60ms HITSTOP</text>
        <text x="150" y="53" text-anchor="middle" font-size="8.5" fill="var(--ink)">Freeze + 3px Shake</text>
        <rect x="220" y="20" width="68" height="42" rx="4" fill="var(--paper-alt)" stroke="var(--border)"/>
        <text x="254" y="44" text-anchor="middle" font-size="9" font-weight="700" fill="var(--ink)">Knockback</text>
      </svg>`;

    case "coyote-time":
      return `<svg class="vis-svg" viewBox="0 0 300 84" role="img" aria-label="100ms Coyote Time Ledge Grace">
        <rect x="14" y="54" width="102" height="20" fill="var(--border)"/>
        <rect x="116" y="48" width="54" height="14" rx="3" fill="var(--ok-soft)" stroke="var(--ok)" stroke-dasharray="3 2"/>
        <circle cx="152" cy="40" r="8" fill="var(--gold)" stroke="var(--border)"/>
        <path d="M156 36 Q206 4 256 44" fill="none" stroke="var(--accent)" stroke-width="2.4" stroke-dasharray="4 2"/>
        <text x="143" y="75" text-anchor="middle" font-size="8.5" font-weight="800" fill="var(--ok)">100ms Grace Window ✓</text>
      </svg>`;

    case "squash-and-stretch":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Squash and Stretch Volume Preservation">
        <line x1="16" y1="68" x2="284" y2="68" stroke="var(--border)"/>
        <circle cx="48" cy="52" r="14" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="2"/>
        <ellipse cx="122" cy="30" rx="10" ry="19" fill="var(--gold-soft)" stroke="var(--gold-deep)" stroke-width="2"/>
        <ellipse cx="204" cy="59" rx="20" ry="9" fill="var(--warm-soft)" stroke="var(--warm)" stroke-width="2"/>
        <circle cx="262" cy="52" r="14" fill="var(--ok-soft)" stroke="var(--ok)" stroke-width="2"/>
        <text x="122" y="12" text-anchor="middle" font-size="8" fill="var(--ink-muted)">Stretch</text>
        <text x="204" y="44" text-anchor="middle" font-size="8" fill="var(--ink-muted)">Squash</text>
      </svg>`;

    case "cel-shading":
      return `<svg class="vis-svg" viewBox="0 0 300 86" role="img" aria-label="3-Band Cel Shading">
        <circle cx="92" cy="43" r="27" fill="#0F766E" stroke="#F8FAFC" stroke-width="2.5"/>
        <path d="M74 22 A25 25 0 0 1 114 54 A20 20 0 0 1 74 22 Z" fill="#2DD4BF"/>
        <circle cx="82" cy="31" r="7" fill="#CCFBF1"/>
        <text x="202" y="36" text-anchor="middle" font-size="10" font-weight="800" fill="#F8FAFC">3 Hard Color Bands</text>
        <text x="202" y="53" text-anchor="middle" font-size="8.5" fill="#94A3B8">0 smooth gradient · Crisp ink rim</text>
      </svg>`;

    // --- Business, Legal, Marketing, Research, Health ---
    case "unit-economics":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Unit Economics LTV vs CAC">
        <rect x="24" y="44" width="56" height="24" rx="3" fill="var(--warm-soft)" stroke="var(--warm)"/>
        <text x="52" y="60" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">CAC $120</text>
        <rect x="98" y="14" width="74" height="54" rx="3" fill="var(--ok-soft)" stroke="var(--ok)" stroke-width="1.8"/>
        <text x="135" y="40" text-anchor="middle" font-size="10" font-weight="800" fill="var(--ink)">LTV $540</text>
        <text x="135" y="55" text-anchor="middle" font-size="8.5" fill="var(--ok)">4.5× Ratio ✓</text>
        <text x="236" y="38" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">Payback: 4 mo</text>
        <text x="236" y="54" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">Gross Margin 78%</text>
      </svg>`;

    case "churn-rate":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Cohort Retention vs Churn Curve">
        <line x1="26" y1="68" x2="278" y2="68" stroke="var(--border)"/>
        <line x1="26" y1="14" x2="26" y2="68" stroke="var(--border)"/>
        <path d="M26 18 Q96 34 274 36" fill="none" stroke="var(--ok)" stroke-width="2.5"/>
        <path d="M26 18 Q96 58 274 65" fill="none" stroke="var(--danger)" stroke-width="2" stroke-dasharray="4 2"/>
        <text x="218" y="29" font-size="8.5" font-weight="800" fill="var(--ok)">Healthy Cohort (68%)</text>
        <text x="214" y="60" font-size="8.5" font-weight="700" fill="var(--danger)">High Churn Leak</text>
      </svg>`;

    case "mvp-vertical-slice":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="MVP Vertical Slice">
        <rect x="24" y="14" width="160" height="16" fill="var(--paper-alt)" stroke="var(--border-soft)"/>
        <rect x="24" y="33" width="160" height="16" fill="var(--paper-alt)" stroke="var(--border-soft)"/>
        <rect x="24" y="52" width="160" height="16" fill="var(--paper-alt)" stroke="var(--border-soft)"/>
        <rect x="64" y="10" width="44" height="62" rx="3" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="2.2"/>
        <text x="86" y="44" text-anchor="middle" font-size="8.5" font-weight="800" fill="var(--ink)">SLICE</text>
        <text x="240" y="38" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">1-Week E2E</text>
        <text x="240" y="53" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">UI + API + Proof</text>
      </svg>`;

    case "indemnification":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Indemnification Shield">
        <rect x="10" y="24" width="76" height="34" rx="3" fill="var(--warm-soft)" stroke="var(--danger)"/>
        <text x="48" y="44" text-anchor="middle" font-size="8.5" font-weight="800" fill="var(--danger)">3rd-Party Suit</text>
        <line x1="86" y1="41" x2="118" y2="41" stroke="var(--danger)" stroke-width="2"/>
        <polygon points="150,12 184,24 176,62 150,72 124,62 116,24" fill="var(--gold-soft)" stroke="var(--gold-deep)" stroke-width="2"/>
        <text x="150" y="44" text-anchor="middle" font-size="8.5" font-weight="800" fill="var(--ink)">INDEMNITY</text>
        <rect x="204" y="24" width="84" height="34" rx="3" fill="var(--ok-soft)" stroke="var(--ok)"/>
        <text x="246" y="44" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ok)">You Covered ✓</text>
      </svg>`;

    case "oss-license":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Permissive vs Copyleft License">
        <rect x="8" y="12" width="136" height="58" rx="4" fill="var(--ok-soft)" stroke="var(--ok)"/>
        <text x="76" y="32" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ok)">MIT / Apache-2.0</text>
        <text x="76" y="48" text-anchor="middle" font-size="8.5" fill="var(--ink)">Permissive · Closed</text>
        <text x="76" y="60" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">commercial app OK ✓</text>
        <rect x="156" y="12" width="136" height="58" rx="4" fill="var(--gold-soft)" stroke="var(--gold-deep)"/>
        <text x="224" y="32" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">GPL / AGPL-3.0</text>
        <text x="224" y="48" text-anchor="middle" font-size="8.5" fill="var(--ink)">Strong Copyleft</text>
        <text x="224" y="60" text-anchor="middle" font-size="8.5" fill="var(--warm)">Must share source ⚖</text>
      </svg>`;

    case "limitation-of-liability":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Limitation of Liability Cap">
        <rect x="34" y="36" width="84" height="34" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <line x1="20" y1="36" x2="180" y2="36" stroke="var(--ok)" stroke-width="2.5" stroke-dasharray="5 2"/>
        <text x="76" y="56" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">12m Fees Cap</text>
        <text x="234" y="34" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ok)">Max Exposure Cap</text>
        <text x="234" y="52" text-anchor="middle" font-size="8.5" fill="var(--warm)">Check IP/Data carve-outs</text>
      </svg>`;

    case "value-proposition":
      return `<svg class="vis-svg" viewBox="0 0 300 80" role="img" aria-label="Unique Value Proposition Formula">
        <rect x="8" y="20" width="76" height="40" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="46" y="43" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">Outcome</text>
        <text x="94" y="44" text-anchor="middle" font-size="12" font-weight="800" fill="var(--ink)">+</text>
        <rect x="104" y="20" width="76" height="40" rx="4" fill="var(--gold-soft)" stroke="var(--gold-deep)"/><text x="142" y="43" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">Audience</text>
        <text x="190" y="44" text-anchor="middle" font-size="12" font-weight="800" fill="var(--ink)">−</text>
        <rect x="200" y="20" width="92" height="40" rx="4" fill="var(--ok-soft)" stroke="var(--ok)"/><text x="246" y="43" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">Main Friction</text>
      </svg>`;

    case "conversion-funnel":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="A/B Conversion Funnel">
        <polygon points="18,14 146,14 126,68 38,68" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <line x1="25" y1="32" x2="139" y2="32" stroke="var(--accent)"/><line x1="32" y1="50" x2="132" y2="50" stroke="var(--accent)"/>
        <text x="82" y="26" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--ink)">Visit 100%</text>
        <text x="82" y="44" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--ink)">Activate 38%</text>
        <text x="82" y="63" text-anchor="middle" font-size="8.5" font-weight="800" fill="var(--ink)">Pay 4.1%</text>
        <rect x="166" y="16" width="122" height="22" rx="3" fill="var(--paper-alt)" stroke="var(--border)"/><text x="227" y="30" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">Control A: 2.4% CVR</text>
        <rect x="166" y="44" width="122" height="24" rx="3" fill="var(--ok-soft)" stroke="var(--ok)"/><text x="227" y="59" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ok)">Variant B: 4.1% ★</text>
      </svg>`;

    case "pas-copywriting":
      return `<svg class="vis-svg" viewBox="0 0 300 80" role="img" aria-label="PAS Copywriting Framework">
        <rect x="8" y="18" width="84" height="44" rx="4" fill="var(--warm-soft)" stroke="var(--warm)"/><text x="50" y="38" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">1. Problem</text><text x="50" y="52" text-anchor="middle" font-size="8" fill="var(--ink-muted)">Name real pain</text>
        <rect x="108" y="18" width="84" height="44" rx="4" fill="var(--gold-soft)" stroke="var(--gold-deep)"/><text x="150" y="38" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">2. Agitate</text><text x="150" y="52" text-anchor="middle" font-size="8" fill="var(--ink-muted)">Cost of waiting</text>
        <rect x="208" y="18" width="84" height="44" rx="4" fill="var(--ok-soft)" stroke="var(--ok)"/><text x="250" y="38" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">3. Solution</text><text x="250" y="52" text-anchor="middle" font-size="8" fill="var(--ink-muted)">Crisp relief CTA</text>
      </svg>`;

    case "correlation-vs-causation":
      return `<svg class="vis-svg" viewBox="0 0 300 84" role="img" aria-label="Confounding Variable Causal Graph">
        <rect x="96" y="6" width="108" height="24" rx="4" fill="var(--gold-soft)" stroke="var(--gold-deep)" stroke-width="1.6"/>
        <text x="150" y="22" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">Confounder Z</text>
        <path d="M126 30 L70 54 M174 30 L230 54" stroke="var(--accent)" stroke-width="2"/>
        <rect x="22" y="54" width="88" height="22" rx="3" fill="var(--paper-alt)" stroke="var(--border)"/><text x="66" y="68" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--ink)">Metric X ↑</text>
        <rect x="190" y="54" width="88" height="22" rx="3" fill="var(--paper-alt)" stroke="var(--border)"/><text x="234" y="68" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--ink)">Metric Y ↑</text>
        <line x1="114" y1="65" x2="186" y2="65" stroke="var(--danger)" stroke-dasharray="3 2"/>
        <text x="150" y="62" text-anchor="middle" font-size="9" font-weight="800" fill="var(--danger)">✗ Not Causal</text>
      </svg>`;

    case "effect-size":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="Effect Size Cohen's d Distribution">
        <line x1="18" y1="68" x2="282" y2="68" stroke="var(--border)"/>
        <path d="M30 68 Q78 8 126 68" fill="var(--paper-edge)" stroke="var(--ink-muted)" stroke-width="1.8" opacity="0.7"/>
        <path d="M98 68 Q146 8 194 68" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="2" opacity="0.75"/>
        <line x1="78" y1="22" x2="146" y2="22" stroke="var(--warm)" stroke-width="2"/>
        <text x="112" y="16" text-anchor="middle" font-size="9" font-weight="800" fill="var(--warm)">d = 0.8</text>
        <text x="244" y="42" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">95% CI + Effect</text>
        <text x="244" y="56" text-anchor="middle" font-size="8" fill="var(--ink-muted)">Beyond p &lt; 0.05</text>
      </svg>`;

    case "pico":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="PICO Evidence Matrix">
        <rect x="12" y="10" width="134" height="28" rx="3" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="79" y="28" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">P · Population</text>
        <rect x="154" y="10" width="134" height="28" rx="3" fill="var(--gold-soft)" stroke="var(--gold-deep)"/><text x="221" y="28" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">I · Intervention</text>
        <rect x="12" y="44" width="134" height="28" rx="3" fill="var(--paper-alt)" stroke="var(--border)"/><text x="79" y="62" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">C · Comparison</text>
        <rect x="154" y="44" width="134" height="28" rx="3" fill="var(--ok-soft)" stroke="var(--ok)"/><text x="221" y="62" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">O · Outcome</text>
      </svg>`;

    case "systematic-review":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="PRISMA Systematic Review Funnel">
        <polygon points="18,12 162,12 134,68 46,68" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.6"/>
        <line x1="27" y1="31" x2="153" y2="31" stroke="var(--accent)"/><line x1="37" y1="50" x2="143" y2="50" stroke="var(--accent)"/>
        <text x="90" y="25" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--ink)">1,240 Screened</text>
        <text x="90" y="44" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--ink)">Inclusion Filter</text>
        <text x="90" y="63" text-anchor="middle" font-size="8.5" font-weight="800" fill="var(--ok)">18 Graded Studies</text>
        <text x="230" y="38" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ink)">PRISMA Funnel</text>
        <text x="230" y="53" text-anchor="middle" font-size="8.5" fill="var(--ink-muted)">0 cherry-picking</text>
      </svg>`;

    case "progressive-overload":
      return `<svg class="vis-svg" viewBox="0 0 300 82" role="img" aria-label="6-Week Progressive Overload Staircase">
        <rect x="20" y="52" width="32" height="18" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <rect x="62" y="44" width="32" height="26" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <rect x="104" y="35" width="32" height="35" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <rect x="146" y="26" width="32" height="44" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <rect x="188" y="16" width="32" height="54" fill="var(--accent)" opacity="0.85"/>
        <rect x="234" y="38" width="42" height="32" fill="var(--ok-soft)" stroke="var(--ok)"/>
        <text x="116" y="18" text-anchor="middle" font-size="9" font-weight="800" fill="var(--ink)">+Reps / +2.5kg</text>
        <text x="255" y="32" text-anchor="middle" font-size="8.5" font-weight="800" fill="var(--ok)">Deload</text>
      </svg>`;

    case "zone-2-cardio":
      return `<svg class="vis-svg" viewBox="0 0 300 80" role="img" aria-label="Zone 2 Aerobic Heart Rate">
        <rect x="14" y="26" width="44" height="28" fill="var(--paper-alt)" stroke="var(--border)"/><text x="36" y="44" text-anchor="middle" font-size="9" fill="var(--ink-muted)">Z1</text>
        <rect x="62" y="16" width="84" height="48" rx="4" fill="var(--ok-soft)" stroke="var(--ok)" stroke-width="2.2"/>
        <text x="104" y="37" text-anchor="middle" font-size="10" font-weight="800" fill="var(--ok)">ZONE 2 ★</text>
        <text x="104" y="52" text-anchor="middle" font-size="8" fill="var(--ink)">60–70% · Talk Test</text>
        <rect x="150" y="26" width="44" height="28" fill="var(--gold-soft)" stroke="var(--gold-deep)"/><text x="172" y="44" text-anchor="middle" font-size="9" fill="var(--ink)">Z3</text>
        <rect x="198" y="26" width="42" height="28" fill="var(--warm-soft)" stroke="var(--warm)"/><text x="219" y="44" text-anchor="middle" font-size="9" fill="var(--ink)">Z4</text>
        <rect x="244" y="26" width="42" height="28" fill="var(--warm-soft)" stroke="var(--danger)"/><text x="265" y="44" text-anchor="middle" font-size="9" fill="var(--danger)">Z5</text>
      </svg>`;

    case "rpe-rate-perceived-exertion":
    default:
      return `<svg class="vis-svg" viewBox="0 0 300 80" role="img" aria-label="RPE 7-8 Effort Autoregulation Gauge">
        <rect x="16" y="26" width="144" height="22" rx="3" fill="var(--accent-soft)" stroke="var(--accent)"/>
        <rect x="160" y="18" width="66" height="38" rx="4" fill="var(--ok-soft)" stroke="var(--ok)" stroke-width="2"/>
        <rect x="226" y="26" width="58" height="22" rx="3" fill="var(--warm-soft)" stroke="var(--danger)"/>
        <text x="88" y="41" text-anchor="middle" font-size="8.5" fill="var(--ink)">RPE 1–6 Warm</text>
        <text x="193" y="36" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--ok)">RPE 7–8</text>
        <text x="193" y="49" text-anchor="middle" font-size="8" fill="var(--ink)">2–3 RIR ✓</text>
        <text x="255" y="41" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--danger)">9–10 Max</text>
      </svg>`;
  }
}

// ============================================================================
// V9.2 Dynamic Declarative visual_spec Interactive UI Engine
// ============================================================================
const VS_KINDS = new Set(["ui-card", "layout-grid", "flow-diagram", "slider-lab", "metric-compare"]);
const VS_STYLES = new Set(["neubrutalism", "glass", "editorial", "minimal", "cyber", "storybook"]);
const VS_TONES = new Set(["default", "accent", "ok", "warn", "danger"]);
const VS_PROPS = new Set(["radius", "blur", "gap", "shadow", "opacity"]);
const SAFE_HEX_RE = /^#[0-9a-fA-F]{3,8}$/;

function safeHexColor(val) {
  const s = String(val || "").trim();
  return SAFE_HEX_RE.test(s) ? s : "";
}

function clampNum(val, min, max, fallback) {
  const n = Number(val);
  if (!Number.isFinite(n)) return fallback;
  return Math.max(min, Math.min(max, n));
}

function safeVsTone(val) {
  const k = String(val || "").trim().toLowerCase();
  return VS_TONES.has(k) ? k : "default";
}

function hasDirectBespokeVisual(target) {
  if (!target || typeof target !== "object") return false;
  if (target?.localized?.visual_source === "builtin") return true;
  if (target?.localized?.visual_source === "custom" || target?.localized?.visual_source === "fallback") return false;
  const candidates = [
    target.demo_type && target.demo_type !== "before-after" ? target.demo_type : "",
    target.visual_id && target.visual_id !== "before-after" ? target.visual_id : "",
    target.id && target.id !== "before-after" ? target.id : "",
    slugifyTerm(target.term),
  ].filter(Boolean);
  for (const raw of candidates) {
    const s = String(raw).trim().toLowerCase();
    if (s !== "before-after" && VISUAL_ALIAS_MAP[s]) return true;
    const slug = slugifyTerm(s);
    if (slug && slug !== "before-after" && VISUAL_ALIAS_MAP[slug]) return true;
  }
  return false;
}

function normalizeVsStyle(raw) {
  const s = String(raw || "minimal").trim().toLowerCase();
  if (s === "neobrutalism" || s === "neo-brutalism") return "neubrutalism";
  return VS_STYLES.has(s) ? s : "minimal";
}

function normalizeVisualSpec(rawSpec, fallbackTerm = "") {
  if (!rawSpec || typeof rawSpec !== "object") return null;
  const kind = String(rawSpec.kind || "").trim().toLowerCase();
  if (!VS_KINDS.has(kind)) return null;
  const caption = String(rawSpec.caption || "").slice(0, 160);

  if (kind === "ui-card") {
    const style = normalizeVsStyle(rawSpec.style);
    const title = String(rawSpec.title || fallbackTerm || "UI Component").slice(0, 90);
    const subtitle = String(rawSpec.subtitle || "").slice(0, 150);
    const badge = String(rawSpec.badge || style.toUpperCase()).slice(0, 32);
    const cta = String(rawSpec.cta || "").slice(0, 40);
    const accent = safeHexColor(rawSpec.accent);
    const metrics = (Array.isArray(rawSpec.metrics) ? rawSpec.metrics : [])
      .slice(0, 4)
      .filter((m) => m && typeof m === "object" && (m.label != null || m.value != null))
      .map((m) => ({
        label: String(m.label ?? "").slice(0, 36),
        value: String(m.value ?? "").slice(0, 32),
      }));
    const before_title = String(rawSpec.before_title || title).slice(0, 90);
    const before_subtitle = String(rawSpec.before_subtitle || subtitle).slice(0, 150);
    const before_label = String(rawSpec.before_label || "").slice(0, 36);
    const after_label = String(rawSpec.after_label || "").slice(0, 36);
    return { kind, style, title, subtitle, badge, cta, accent, metrics, before_title, before_subtitle, before_label, after_label, caption };
  }

  if (kind === "layout-grid") {
    const rawBlocks = Array.isArray(rawSpec.blocks) ? rawSpec.blocks : [];
    const blocks = (rawBlocks.length
      ? rawBlocks.slice(0, 8).map((b, idx) => {
          if (typeof b === "string") {
            return { label: b.slice(0, 48), sub: "", span: 1, tone: idx === 0 ? "accent" : "default" };
          }
          return {
            label: String(b?.label || `Block ${idx + 1}`).slice(0, 48),
            sub: String(b?.sub || "").slice(0, 48),
            span: Math.round(clampNum(b?.span, 1, 4, 1)),
            tone: safeVsTone(b?.tone),
          };
        })
      : [
          { label: fallbackTerm || "Hero", sub: "", span: 4, tone: "accent" },
          { label: "Primary", sub: "", span: 2, tone: "default" },
          { label: "Detail", sub: "", span: 2, tone: "ok" },
        ]);
    const maxSpan = blocks.reduce((mx, b) => Math.max(mx, b.span), 1);
    const baseCols = Math.round(clampNum(rawSpec.cols, 2, 4, 4));
    const cols = Math.max(baseCols, Math.min(4, maxSpan));
    return { kind, cols, blocks, caption };
  }

  if (kind === "flow-diagram") {
    const rawNodes = Array.isArray(rawSpec.nodes) ? rawSpec.nodes : [];
    const nodes = (rawNodes.length
      ? rawNodes.slice(0, 6).map((n, idx, arr) => {
          if (typeof n === "string") {
            return {
              label: n.slice(0, 60),
              sub: pad2(idx + 1),
              tone: idx === arr.length - 1 ? "ok" : idx === 0 ? "accent" : "default",
            };
          }
          return {
            label: String(n?.label || `Step ${idx + 1}`).slice(0, 60),
            sub: String(n?.sub ?? "").slice(0, 48),
            tone: safeVsTone(n?.tone),
          };
        })
      : [
          { label: "Input", sub: "01", tone: "accent" },
          { label: fallbackTerm || "Transform", sub: "02", tone: "default" },
          { label: "Output ✓", sub: "03", tone: "ok" },
        ]);
    return { kind, nodes, caption };
  }

  if (kind === "slider-lab") {
    const rawProp = String(rawSpec.prop || "radius").trim().toLowerCase();
    const prop = VS_PROPS.has(rawProp) ? rawProp : "radius";
    const defaultsByProp = {
      radius: { min: 0, max: 28, value: 14, unit: "px", label: "Border Radius" },
      blur: { min: 0, max: 24, value: 12, unit: "px", label: "Backdrop Blur" },
      gap: { min: 2, max: 24, value: 12, unit: "px", label: "Grid Gap" },
      shadow: { min: 0, max: 20, value: 8, unit: "px", label: "Shadow Offset" },
      opacity: { min: 10, max: 100, value: 80, unit: "%", label: "Opacity" },
    };
    const def = defaultsByProp[prop];
    const min = clampNum(rawSpec.min, 0, 500, def.min);
    let max = clampNum(rawSpec.max, 0, 500, def.max);
    if (max <= min) max = min + (def.max - def.min || 10);
    const defaultStep = (max - min) <= 2 ? 0.05 : 1;
    const step = clampNum(rawSpec.step, 0.01, Math.max(1, max - min), defaultStep);
    const value = clampNum(rawSpec.value, min, max, clampNum(def.value, min, max, min));
    const unit = String(rawSpec.unit ?? def.unit).slice(0, 8);
    const param_label = String(rawSpec.param_label || def.label).slice(0, 44);
    const title = String(rawSpec.title || fallbackTerm || def.label).slice(0, 68);
    const subtitle = String(rawSpec.subtitle || "").slice(0, 96);
    const accent = safeHexColor(rawSpec.accent);
    return { kind, prop, min, max, step, value, unit, param_label, title, subtitle, accent, caption };
  }

  if (kind === "metric-compare") {
    const rawBars = Array.isArray(rawSpec.bars) ? rawSpec.bars : [];
    const bars = (rawBars.length
      ? rawBars.slice(0, 5).map((b, idx) => ({
          label: String(b?.label || `Metric ${idx + 1}`).slice(0, 52),
          before_pct: Math.round(clampNum(b?.before_pct, 0, 100, 34)),
          after_pct: Math.round(clampNum(b?.after_pct, 0, 100, 88)),
          before_val: b?.before_val != null ? String(b.before_val).slice(0, 20) : "",
          after_val: b?.after_val != null ? String(b.after_val).slice(0, 20) : "",
          tone: safeVsTone(b?.tone),
        }))
      : [{ label: fallbackTerm || "Quality", before_pct: 32, after_pct: 90, before_val: "", after_val: "", tone: "ok" }]);
    const before_label = String(rawSpec.before_label || "").slice(0, 24);
    const after_label = String(rawSpec.after_label || "").slice(0, 24);
    return { kind, bars, before_label, after_label, caption };
  }

  return null;
}

function extractCustomVisualSpec(target) {
  if (!target || typeof target !== "object") return null;
  const fallbackTerm = String(target.term || "");
  const rawSpec = target?.localized?.visual_spec || target?.demo_config?.visual_spec || target?.visual_spec;
  const normalized = normalizeVisualSpec(rawSpec, fallbackTerm);
  if (normalized) return normalized;

  // Smart steps fallback: brand-new term with NO visual_spec and NOT a bespoke built-in visual, with 2–6 steps
  if (!hasDirectBespokeVisual(target)) {
    const rawSteps = Array.isArray(target?.localized?.steps) && target.localized.steps.length >= 2
      ? target.localized.steps
      : Array.isArray(target?.demo_config?.steps)
        ? target.demo_config.steps
        : [];
    const cleanSteps = rawSteps.map((s) => String(s ?? "").trim()).filter(Boolean).slice(0, 6);
    if (cleanSteps.length >= 2) {
      return normalizeVisualSpec({
        kind: "flow-diagram",
        nodes: cleanSteps.map((stepStr, idx, arr) => ({
          label: stepStr,
          sub: idx === arr.length - 1 ? `${pad2(idx + 1)} ✓` : pad2(idx + 1),
          tone: idx === arr.length - 1 ? "ok" : idx === 0 ? "accent" : "default",
        })),
      }, fallbackTerm);
    }
  }
  return null;
}

function formatSliderVal(val, step) {
  const num = Number(val);
  if (!Number.isFinite(num)) return "0";
  return step < 1 ? num.toFixed(2) : String(Math.round(num));
}

function renderSliderLabStageHtml(spec, curVal) {
  const fmt = formatSliderVal(curVal, spec.step);
  const tokenText = `${spec.prop}: ${fmt}${spec.unit}`;
  const accentStyle = spec.accent ? `--vs-accent:${spec.accent};` : "";

  if (spec.prop === "gap") {
    const gapPx = Math.round(clampNum(curVal, 0, 40, 12));
    const padPx = Math.max(5, Math.round(gapPx * 0.6));
    return `
      <div class="vs-slider-stage" style="${accentStyle}">
        <div class="vs-slider-tiles" style="gap:${gapPx}px;padding:${padPx}px">
          <div class="vs-slider-tile">${esc(t("visRespTile"))} A</div>
          <div class="vs-slider-tile">${esc(t("visRespTile"))} B</div>
          <div class="vs-slider-tile">${esc(fmt)}${esc(spec.unit)}</div>
        </div>
      </div>`;
  }

  if (spec.prop === "blur") {
    const blurPx = clampNum(curVal, 0, 40, 12);
    return `
      <div class="vs-slider-stage is-blur-stage" style="${accentStyle}">
        <span class="vs-orb vs-orb-1"></span>
        <span class="vs-orb vs-orb-2"></span>
        <div class="vs-slider-card" style="backdrop-filter:blur(${blurPx}px);-webkit-backdrop-filter:blur(${blurPx}px);background:rgba(255,255,255,.2);border-color:rgba(255,255,255,.48);color:#FFFFFF;border-radius:10px">
          <div style="min-width:0"><strong style="display:block;font-size:11.5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(spec.title)}</strong>${spec.subtitle ? `<span style="font-size:10px;opacity:.86">${esc(spec.subtitle)}</span>` : ""}</div>
          <span class="vs-slider-token">${esc(tokenText)}</span>
        </div>
      </div>`;
  }

  if (spec.prop === "opacity") {
    const rawRatio = spec.max <= 1 ? curVal : curVal / 100;
    const alpha = clampNum(rawRatio, 0.06, 1, 0.8);
    return `
      <div class="vs-slider-stage is-opacity-stage" style="${accentStyle}">
        <div class="vs-slider-card" style="opacity:${alpha.toFixed(2)};border-radius:8px">
          <div style="min-width:0"><strong style="display:block;font-size:11.5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(spec.title)}</strong>${spec.subtitle ? `<span style="font-size:10px;color:var(--ink-muted)">${esc(spec.subtitle)}</span>` : ""}</div>
          <span class="vs-slider-token">${esc(tokenText)}</span>
        </div>
      </div>`;
  }

  if (spec.prop === "shadow") {
    const sh = Math.round(clampNum(curVal, 0, 36, 8));
    const hard = Math.max(0, Math.round(sh * 0.45));
    const lift = Math.min(4, Math.round(sh * 0.2));
    return `
      <div class="vs-slider-stage" style="${accentStyle}">
        <div class="vs-slider-card" style="box-shadow:${hard}px ${hard}px 0 var(--vs-accent,var(--accent)),0 ${sh}px ${Math.round(sh * 1.4)}px rgba(15,23,42,.26);transform:translateY(-${lift}px)">
          <div style="min-width:0"><strong style="display:block;font-size:11.5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(spec.title)}</strong>${spec.subtitle ? `<span style="font-size:10px;color:var(--ink-muted)">${esc(spec.subtitle)}</span>` : ""}</div>
          <span class="vs-slider-token">${esc(tokenText)}</span>
        </div>
      </div>`;
  }

  // Default prop === "radius"
  const rad = Math.round(clampNum(curVal, 0, 48, 14));
  return `
    <div class="vs-slider-stage" style="${accentStyle}">
      <div class="vs-slider-card" style="border-radius:${rad}px">
        <div style="min-width:0"><strong style="display:block;font-size:11.5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(spec.title)}</strong>${spec.subtitle ? `<span style="font-size:10px;color:var(--ink-muted)">${esc(spec.subtitle)}</span>` : ""}</div>
        <span class="vs-slider-token" style="border-radius:${Math.min(999, Math.round(rad * 0.7))}px">${esc(tokenText)}</span>
      </div>
    </div>`;
}

function renderCustomVisualSpec(spec, specKey, full) {
  const vs = state.visualSpecState[specKey] || {};

  if (spec.kind === "ui-card") {
    const uiMode = full && vs.uiMode === "before" ? "before" : "after";
    const accentAttr = spec.accent ? ` style="--vs-accent:${spec.accent}"` : "";
    const shownMetrics = full ? spec.metrics : spec.metrics.slice(0, 2);
    const core = uiMode === "before"
      ? `<div class="vs-uicard-stage stage-plain">
          <div class="vs-uicard-plain">
            <div class="vs-plain-tag">[${esc(t("visPlainWireframe"))}]</div>
            <div class="vs-plain-title">${esc(spec.before_title)}</div>
            ${spec.before_subtitle ? `<div class="vs-plain-sub">${esc(spec.before_subtitle)}</div>` : ""}
            ${shownMetrics.length ? `<div class="vs-plain-metrics">${shownMetrics.map((m) => `${esc(m.label)}: ${esc(m.value)}`).join(" | ")}</div>` : ""}
            ${spec.cta ? `<div><span class="vs-plain-btn">${esc(spec.cta)}</span></div>` : ""}
          </div>
        </div>`
      : `<div class="vs-uicard-stage stage-${spec.style}"${accentAttr}>
          ${spec.style === "glass" ? `<span class="vs-orb vs-orb-1"></span><span class="vs-orb vs-orb-2"></span>` : ""}
          <div class="vs-uicard vs-style-${spec.style}">
            <div class="vs-uicard-top">
              <span class="vs-uicard-badge">${esc(spec.badge)}</span>
              <span class="vs-uicard-preset">${esc(spec.style)}</span>
            </div>
            <div class="vs-uicard-title">${esc(spec.title)}</div>
            ${spec.subtitle && (full || !shownMetrics.length) ? `<div class="vs-uicard-sub">${esc(spec.subtitle)}</div>` : ""}
            ${shownMetrics.length ? `
              <div class="vs-uicard-metrics">
                ${shownMetrics.map((m) => `<div class="vs-uicard-metric"><span>${esc(m.label)}</span><strong>${esc(m.value)}</strong></div>`).join("")}
              </div>` : ""}
            ${spec.cta ? `<div class="vs-uicard-foot"><span class="vs-uicard-cta">${esc(spec.cta)}</span></div>` : ""}
          </div>
        </div>`;
    const beforeBtnLbl = spec.before_label || t("visBeforePlain");
    const afterBtnLbl = spec.after_label || `${t("visAfterStyled")} · ${spec.style}`;
    const captionHtml = full && spec.caption ? `<div class="vs-caption">${esc(spec.caption)}</div>` : "";
    const controls = full
      ? `<div class="seg-row" style="margin:0">
          <button type="button" class="seg ${uiMode === "before" ? "active" : ""}" data-vs-toggle="${esc(specKey)}:uiMode:before">${esc(beforeBtnLbl)}</button>
          <button type="button" class="seg ${uiMode !== "before" ? "active" : ""}" data-vs-toggle="${esc(specKey)}:uiMode:after">${esc(afterBtnLbl)}</button>
        </div>`
      : "";
    return { core: `${core}${captionHtml}`, controls, tag: `ui-card · ${spec.style}`, isUi: true };
  }

  if (spec.kind === "layout-grid") {
    const isMob = full && vs.gridView === "mobile";
    const blocks = full ? spec.blocks : spec.blocks.slice(0, 4);
    const captionHtml = full && spec.caption ? `<div class="vs-caption">${esc(spec.caption)}</div>` : "";
    const core = isMob
      ? `<div class="vs-lgrid-frame is-mobile">
          <div class="vs-mobile-notch" aria-hidden="true"><span></span></div>
          <div class="vs-lgrid is-mobile">
            ${blocks.map((b) => `
              <div class="vs-lblock vs-tone-${b.tone}">
                <strong>${esc(b.label)}</strong>
                <span>${b.sub ? esc(b.sub) : "1fr"}</span>
              </div>`).join("")}
          </div>
        </div>`
      : `<div class="vs-lgrid-frame">
          <div class="vs-lgrid vs-cols-${spec.cols}">
            ${blocks.map((b) => `
              <div class="vs-lblock vs-span-${Math.min(b.span, spec.cols)} vs-tone-${b.tone}">
                <strong>${esc(b.label)}</strong>
                <span>${b.sub ? esc(b.sub) : `${b.span}/${spec.cols}`}</span>
              </div>`).join("")}
          </div>
        </div>`;
    const controls = full
      ? `<div class="seg-row" style="margin:0">
          <button type="button" class="seg ${!isMob ? "active" : ""}" data-vs-toggle="${esc(specKey)}:gridView:desktop">${esc(t("visDesktop"))} (${spec.cols}-col)</button>
          <button type="button" class="seg ${isMob ? "active" : ""}" data-vs-toggle="${esc(specKey)}:gridView:mobile">${esc(t("visMobile"))} (1-col)</button>
        </div>`
      : "";
    return { core: `${core}${captionHtml}`, controls, tag: "layout-grid", isUi: true };
  }

  if (spec.kind === "flow-diagram") {
    const nodes = full ? spec.nodes : spec.nodes.slice(0, 3);
    const captionHtml = full && spec.caption ? `<div class="vs-caption">${esc(spec.caption)}</div>` : "";
    const core = `
      <div class="vs-flow">
        ${nodes.map((n, idx) => `
          ${idx > 0 ? `<span class="vs-flow-arrow" aria-hidden="true">&#8594;</span>` : ""}
          <div class="vs-flow-node vs-tone-${n.tone}">
            <strong>${esc(n.label)}</strong>
            ${n.sub ? `<span>${esc(n.sub)}</span>` : ""}
          </div>`).join("")}
      </div>${captionHtml}`;
    return { core, controls: "", tag: "flow-diagram", isUi: false };
  }

  if (spec.kind === "slider-lab") {
    state.visualSpecCache[specKey] = spec;
    const curVal = vs.sliderVal !== undefined ? clampNum(vs.sliderVal, spec.min, spec.max, spec.value) : spec.value;
    const fmt = formatSliderVal(curVal, spec.step);
    const captionHtml = full && spec.caption ? `<div class="vs-caption">${esc(spec.caption)}</div>` : "";
    const core = `<div data-vs-slider-stage="${esc(specKey)}">${renderSliderLabStageHtml(spec, curVal)}</div>${captionHtml}`;
    const controls = full
      ? `<div class="lab-sliders">
          <label><span>${esc(spec.param_label)}</span> <b data-vs-readout="${esc(specKey)}">${esc(fmt)}${esc(spec.unit)}</b><input type="range" min="${spec.min}" max="${spec.max}" step="${spec.step}" value="${curVal}" data-vs-range="${esc(specKey)}"/></label>
        </div>`
      : "";
    return { core, controls, tag: `slider-lab · ${spec.prop}`, isUi: true };
  }

  // metric-compare
  const bars = full ? spec.bars : spec.bars.slice(0, 2);
  const bLbl = spec.before_label || t("beforeLabel");
  const aLbl = spec.after_label || t("afterLabel");
  const captionHtml = full && spec.caption ? `<div class="vs-caption">${esc(spec.caption)}</div>` : "";
  const core = `
    <div class="vs-mcomp">
      ${bars.map((b) => `
        <div class="vs-mcomp-row">
          <div class="vs-mcomp-head">
            <strong>${esc(b.label)}</strong>
            <span class="vs-mcomp-nums">
              <span class="is-before">${esc(bLbl)} ${esc(b.before_val || `${b.before_pct}%`)}</span>
              &#8594;
              <span class="is-after">${esc(aLbl)} ${esc(b.after_val || `${b.after_pct}%`)}</span>
            </span>
          </div>
          <div class="vs-mcomp-bars">
            <div class="vs-mcomp-track"><div class="vs-mcomp-fill is-before" style="width:${b.before_pct}%"></div></div>
            <div class="vs-mcomp-track"><div class="vs-mcomp-fill is-after ${b.tone && b.tone !== "default" ? `tone-${b.tone}` : ""}" style="width:${b.after_pct}%"></div></div>
          </div>
        </div>`).join("")}
    </div>${captionHtml}`;
  return { core, controls: "", tag: "metric-compare", isUi: false };
}

function renderVisualReference(target, mode = "full") {
  const full = mode === "full";
  const customSpec = extractCustomVisualSpec(target);

  if (customSpec) {
    const rawKey = typeof target === "object"
      ? (target?.id || slugifyTerm(target?.term) || customSpec.kind)
      : String(target || customSpec.kind);
    const specKey = String(rawKey).replace(/:/g, "-");
    const { core, controls, tag, isUi } = renderCustomVisualSpec(customSpec, specKey, full);
    const headTitle = t(isUi ? "uiPreviewTitle" : "visualRefTitle");
    const modeLabel = t("visModeAiCustom");

    if (!full) {
      return `
        <div class="vis-thumb">
          <div class="vis-thumb-head">
            <span>${esc(headTitle)}</span>
            <span class="vis-source-pill xs is-ai">✦ ${esc(modeLabel)}</span>
          </div>
          ${core}
        </div>`;
    }
    return `
      <div class="vis-studio">
        <div class="vis-studio-head">
          <span>&#9672; ${esc(headTitle)}</span>
          <span class="vis-head-badges">
            <span class="vis-source-pill is-ai">✦ ${esc(modeLabel)}</span>
            <span class="chip accent">${esc(tag)}</span>
          </span>
        </div>
        <div class="vis-canvas">${core}</div>
        ${controls}
      </div>`;
  }

  const vid = resolveVisualId(target);
  const isUiMock = UI_MOCK_IDS.has(vid);
  const darkStage = DARK_STAGE_IDS.has(vid);
  const headTitle = t(isUiMock ? "uiPreviewTitle" : "visualRefTitle");
  const modeLabel = t(isUiMock ? "visModeBuiltinUi" : "visModeBlueprint");
  const modeCls = isUiMock ? "is-ui" : "is-bp";
  const { core, controls } = renderVisualBody(vid, full);

  if (!full) {
    return `
      <div class="vis-thumb ${darkStage ? "dark-stage" : ""}">
        <div class="vis-thumb-head">
          <span>${esc(headTitle)}</span>
          <span class="vis-source-pill xs ${modeCls}">${esc(modeLabel)}</span>
        </div>
        ${core}
      </div>`;
  }

  return `
    <div class="vis-studio">
      <div class="vis-studio-head">
        <span>&#9672; ${esc(headTitle)}</span>
        <span class="vis-head-badges">
          <span class="vis-source-pill ${modeCls}">${esc(modeLabel)}</span>
          <span class="chip accent">${esc(vid)}</span>
        </span>
      </div>
      <div class="vis-canvas ${darkStage ? "dark-stage" : ""}">${core}</div>
      ${controls}
    </div>`;
}

function resolveComposerTermItem(rawId) {
  const id = String(rawId || "").trim();
  const entries = state.data.entries || [];
  const hitEntry = entries.find((e) => e.id === id || slugifyTerm(e.term) === id);
  if (hitEntry) {
    const ev = resolveEntryView(hitEntry);
    return {
      id,
      title: formatBilingualTitle(ev.termLocal, ev.term),
      visualTarget: hitEntry,
    };
  }
  for (const f of state.atlasFields || []) {
    for (const tm of f.terms || []) {
      if (tm.id === id || slugifyTerm(tm.term) === id) {
        const tv = resolveAtlasTerm(tm);
        return {
          id,
          title: formatBilingualTitle(tv.local, tv.term),
          visualTarget: { ...tv, category: f.id },
        };
      }
    }
  }
  for (const r of state.data.starter_recipes || []) {
    if (r.id === id || slugifyTerm(r.term) === id) {
      const hasLocal = r.term_local && r.term_local !== r.term && (state.lang !== "en");
      return {
        id,
        title: hasLocal ? formatBilingualTitle(r.term_local, r.term) : r.term,
        visualTarget: r,
      };
    }
  }
  return {
    id,
    title: humanizeSlug(id),
    visualTarget: { id, visual_id: id, term: humanizeSlug(id) },
  };
}

function renderDnaRadarSvg(domains) {
  const list = (Array.isArray(domains) && domains.length === 7)
    ? domains
    : CANONICAL_DOMAINS.map((d) => ({ domain: d, score: 0 }));
  const cx = 170;
  const cy = 148;
  const R = 90;
  const n = 7;
  const pt = (idx, ratio) => {
    const angle = (-Math.PI / 2) + (idx * 2 * Math.PI) / n;
    return [cx + Math.cos(angle) * R * ratio, cy + Math.sin(angle) * R * ratio];
  };
  const clampScore = (val) => {
    const num = Number(val);
    return Number.isFinite(num) ? Math.max(0, Math.min(100, num)) : 0;
  };
  const ring = (ratio) => list.map((_, i) => pt(i, ratio).map((v) => v.toFixed(1)).join(",")).join(" ");
  const dataPts = list.map((d, i) => pt(i, Math.max(0.08, clampScore(d.score) / 100)));
  const poly = dataPts.map((p) => p.map((v) => v.toFixed(1)).join(",")).join(" ");
  const axisShort = (d) => {
    if (state.data.lang === state.lang && d?.short_label) return String(d.short_label);
    return localizeDomainShort(d?.domain, state.lang);
  };

  return `<svg class="dna-radar-svg" viewBox="0 0 340 296" role="img" aria-label="${esc(t("dnaRadarAria"))}">
    ${[0.25, 0.5, 0.75, 1].map((r) => `<polygon class="dna-grid-ring" points="${ring(r)}"/>`).join("")}
    ${list.map((_, i) => {
      const [x, y] = pt(i, 1);
      return `<line class="dna-grid-spoke" x1="${cx}" y1="${cy}" x2="${x.toFixed(1)}" y2="${y.toFixed(1)}"/>`;
    }).join("")}
    <polygon class="dna-polygon" points="${poly}"/>
    ${dataPts.map(([x, y]) => `<circle class="dna-dot" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="4"/>`).join("")}
    ${list.map((d, i) => {
      const [lx, ly] = pt(i, 1.24);
      const anchor = Math.abs(lx - cx) < 16 ? "middle" : lx > cx ? "start" : "end";
      return `<text class="dna-axis-label" x="${lx.toFixed(1)}" y="${(ly + 4).toFixed(1)}" text-anchor="${anchor}">${esc(axisShort(d))}</text>`;
    }).join("")}
  </svg>`;
}

function renderComposerSpread() {
  const entries = state.data.entries || [];
  const starterCombos = Array.isArray(state.data.starter_combos) && state.data.starter_combos.length
    ? state.data.starter_combos
    : FALLBACK_STARTER_COMBOS;
  const customCombos = Array.isArray(state.data.combos) ? state.data.combos : [];
  const selSet = new Set(state.composerSelectedIds || []);
  const selectedVisualItems = (state.composerSelectedIds || []).slice(0, 6).map((id) => resolveComposerTermItem(id));

  const leftHtml = `
    <div class="book-page page-left">
      <div class="page-header-row">
        <span class="page-num">— ${esc(t("composerLeft"))} —</span>
        <span class="page-tag">${selSet.size} ${esc(t("selectedCount"))}</span>
      </div>
      <div class="field-group">
        <label for="composer-goal">${esc(t("composerGoalLabel"))}</label>
        <input class="field-input" id="composer-goal" value="${esc(state.composerGoal)}" placeholder="${esc(t("composerGoalPh"))}"/>
      </div>
      <div>
        <div class="box-label accent">${esc(t("composerStarterLabel"))}</div>
        <div class="combo-grid">
          ${starterCombos.map((c) => {
            const cName = pickLocalized(c.name, state.lang) || c.id;
            const cGoal = pickLocalized(c.goal_template, state.lang) || "";
            const cIds = Array.isArray(c.term_ids) ? c.term_ids : [];
            return `
            <div class="combo-card">
              <div class="list-head">
                <strong style="font-size:13px">${esc(cName)}</strong>
                <button type="button" class="px-btn xs gold" data-action="load-combo" data-combo-id="${esc(c.id)}" data-ids="${esc(cIds.join(","))}" data-goal="${esc(cGoal)}">${esc(t("composerCompileBtn"))}</button>
              </div>
              <div class="reading-muted" style="font-size:11.5px">${esc(cIds.map((id) => resolveComposerTermItem(id).title).join(" + "))}</div>
            </div>`;
          }).join("")}
        </div>
      </div>
      ${customCombos.length ? `
        <div>
          <div class="box-label" style="color:var(--ink-muted)">${esc(t("composerCustomLabel"))}</div>
          <div class="combo-grid">
            ${customCombos.map((c) => {
              const cName = pickLocalized(c.name, state.lang) || c.id;
              const cGoal = pickLocalized(c.goal_template, state.lang) || "";
              const cIds = Array.isArray(c.term_ids) ? c.term_ids : [];
              return `
              <div class="combo-card">
                <div class="list-head">
                  <strong style="font-size:13px">${esc(cName)}</strong>
                  <div class="action-row">
                    <button type="button" class="px-btn xs accent" data-action="load-combo" data-combo-id="${esc(c.id)}" data-ids="${esc(cIds.join(","))}" data-goal="${esc(cGoal)}">${esc(t("loadBtn"))}</button>
                    <button type="button" class="px-btn xs danger-ghost" data-action="delete-combo" data-id="${esc(c.id)}">${esc(t("deleteBtn"))}</button>
                  </div>
                </div>
              </div>`;
            }).join("")}
          </div>
        </div>` : ""}
      <div>
        <div class="box-label" style="color:var(--ink-muted)">${esc(t("composerPickHint"))}</div>
        <div class="composer-pick-grid">
          ${entries.slice(0, 24).map((e) => {
            const on = selSet.has(e.id);
            const ev = resolveEntryView(e);
            const lbl = formatBilingualTitle(ev.termLocal, ev.term);
            return `<button type="button" class="term-pick-btn ${on ? "selected" : ""}" data-composer-toggle="${esc(e.id)}">${on ? "✓ " : "+ "}${esc(lbl)}</button>`;
          }).join("")}
        </div>
      </div>
    </div>`;

  const rightHtml = `
    <div class="book-page page-right">
      <div class="page-header-row">
        <span class="page-num">— ${esc(t("composerRight"))} —</span>
        <span class="page-tag">${esc(t("composerCompiledLabel"))}</span>
      </div>
      <div class="action-row">
        <button type="button" class="px-btn gold sm" data-action="compile-spell">${esc(t("composerCompileBtn"))}</button>
        <span class="reading-muted" style="font-size:12px">${esc(t("composerSelectedLabel"))}: ${selSet.size}</span>
      </div>
      ${selectedVisualItems.length ? `
        <div>
          <div class="box-label accent">${esc(t("composerVisualStripTitle"))}</div>
          <div class="composer-visual-strip">
            ${selectedVisualItems.map((it) => `
              <div class="composer-vis-card">
                <div class="composer-vis-title">${esc(it.title)}</div>
                ${renderVisualReference(it.visualTarget, "thumb")}
              </div>`).join("")}
          </div>
        </div>` : ""}
      ${state.composerCompiled
        ? `<pre class="compiled-box">${esc(state.composerCompiled)}</pre>
           <div class="action-row">
             <button type="button" class="px-btn primary sm" data-action="copy-text" data-text="${esc(state.composerCompiled)}">${esc(t("copy"))}</button>
             <button type="button" class="px-btn accent sm" data-action="send-chat" data-text="${esc(state.composerCompiled)}">${esc(t("sendChat"))}</button>
             ${state.caps.updateModelContext ? `<button type="button" class="px-btn sm" data-action="attach-ctx" data-label="${esc(t("tabComposer"))}" data-text="${esc(state.composerCompiled)}">${esc(t("attachCtx"))}</button>` : ""}
           </div>`
        : `<div class="empty-card"><p class="reading-muted">${esc(t("composerEmptyCompiled"))}</p></div>`}
      <div class="form-card">
        <input class="field-input" id="combo-save-name" value="${esc(state.composerSaveName)}" placeholder="${esc(t("composerSaveNamePh"))}"/>
        <button type="button" class="px-btn sm" data-action="save-combo">${esc(t("composerSaveBtn"))}</button>
      </div>
    </div>`;

  return `<div class="spine-stitches" aria-hidden="true"></div>${leftHtml}${rightHtml}`;
}

function renderDnaSpread() {
  const dna = state.data.dna || buildFallbackDna();
  const domains = Array.isArray(dna.domains) ? dna.domains : [];
  const blindSpots = Array.isArray(dna.blind_spots) ? dna.blind_spots : [];
  const weakest = Array.isArray(dna.weakest_domains) ? dna.weakest_domains : [];
  const entriesById = new Map((state.data.entries || []).map((e) => [e.id, e]));

  const leftHtml = `
    <div class="book-page page-left">
      <div class="page-header-row">
        <span class="page-num">— ${esc(t("dnaLeft"))} —</span>
        <span class="page-tag">${Number(dna.overall_mastery_pct || 0)}%</span>
      </div>
      <div class="dna-radar-wrap">${renderDnaRadarSvg(domains)}</div>
      <div class="pill-row" style="justify-content:center">
        <span class="chip accent">${esc(t("dnaDueLabel"))}: ${Number(dna.due_count || 0)}</span>
        <span class="gold-foil-seal">★ ${esc(t("dnaGoldLabel"))}: ${Number(dna.gold_foil_count || 0)}</span>
      </div>
      <div style="display:flex;flex-direction:column;gap:6px">
        ${domains.map((d) => {
          const num = Number(d.score);
          const sc = Number.isFinite(num) ? Math.max(0, Math.min(100, num)) : 0;
          const domLabel = (state.data.lang === state.lang && d.domain_local)
            ? d.domain_local
            : localizeDomain(d.domain, state.lang);
          return `
          <div class="domain-meter-row">
            <span style="font-weight:700;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(domLabel)}</span>
            <div class="bar-track"><div class="bar-fill" style="width:${sc}%"></div></div>
            <span class="pixel-font" style="font-size:11px;text-align:right">${sc}%</span>
          </div>`;
        }).join("")}
      </div>
    </div>`;

  const rightHtml = `
    <div class="book-page page-right">
      <div class="page-header-row">
        <span class="page-num">— ${esc(t("dnaRight"))} —</span>
        <span class="page-tag">${blindSpots.length}</span>
      </div>
      ${weakest.length ? `<div><div class="box-label" style="color:var(--ink-muted)">${esc(t("dnaWeakest"))}</div><div class="pill-row">${weakest.map((w) => `<span class="chip">${esc(localizeDomain(w, state.lang))}</span>`).join("")}</div></div>` : ""}
      <div style="display:flex;flex-direction:column;gap:8px">
        <div class="box-label accent">${esc(t("dnaBlindSpots"))}</div>
        ${blindSpots.length
          ? blindSpots.map((b) => {
              const matched = entriesById.get(b.id);
              const ev = matched ? resolveEntryView(matched) : null;
              const termLocal = ev
                ? ev.termLocal
                : (state.data.lang === state.lang ? (b.term_local || "") : "");
              const catLabel = ev
                ? ev.category
                : ((state.data.lang === state.lang && b.category_local) ? b.category_local : localizeDomain(b.category || "Prompting", state.lang));
              return `
              <div class="blind-spot-card">
                <button type="button" class="blind-spot-main" data-action="practice-blind-spot" data-id="${esc(b.id)}">
                  <strong style="display:block;font-size:13.5px">${esc(formatBilingualTitle(termLocal, b.term))}</strong>
                  <span class="reading-muted" style="font-size:12px">${esc(catLabel)} · ${esc(t("repsLabel"))} ${Number(b.reps || 0)}</span>
                </button>
                <div class="blind-spot-actions">
                  ${ev ? renderOrigToggle(ev) : ""}
                  <button type="button" class="px-btn xs gold" data-action="practice-blind-spot" data-id="${esc(b.id)}">${b.is_due ? esc(t("dueBadgeText")) + " · " : ""}${esc(t("dnaPracticeBtn"))}</button>
                </div>
              </div>`;
            }).join("")
          : `<div class="source-box">${esc(t("dnaNoBlindSpots"))}</div>`}
      </div>
    </div>`;

  return `<div class="spine-stitches" aria-hidden="true"></div>${leftHtml}${rightHtml}`;
}

function renderMiniLab(entry, ev = null) {
  const view = ev || resolveEntryView(entry);
  const cfg = entry?.demo_config && typeof entry.demo_config === "object" ? entry.demo_config : {};
  const beforeTxt = view.spoken || cfg.before_text || "";
  const afterTxt = view.prompt || cfg.after_text || "";
  if (!beforeTxt && !afterTxt) return "";
  const mode = state.demoState.beforeAfterMode;
  return `
    <div class="lab-box">
      <div class="lab-head"><span>${esc(t("miniLabTitle"))}</span><span class="chip">${esc(t("beforeLabel"))} / ${esc(t("afterLabel"))}</span></div>
      <div class="seg-row">
        <button type="button" class="seg ${mode === "spoken" ? "active" : ""}" data-demo-set="beforeAfterMode:spoken">${esc(t("demoSpoken"))}</button>
        <button type="button" class="seg ${mode === "split" ? "active" : ""}" data-demo-set="beforeAfterMode:split">${esc(t("demoSplit"))}</button>
        <button type="button" class="seg ${mode === "pro" ? "active" : ""}" data-demo-set="beforeAfterMode:pro">${esc(t("demoPro"))}</button>
      </div>
      <div class="ba-grid ${mode}">
        ${mode !== "pro" ? `<div class="ba-col bad"><small>${esc(t("beforeLabel"))}</small><p>${esc(beforeTxt)}</p></div>` : ""}
        ${mode !== "spoken" ? `<div class="ba-col good"><small>${esc(t("afterLabel"))}</small><p>${esc(afterTxt)}</p></div>` : ""}
      </div>
    </div>`;
}

function getAlbumItems() {
  const entries = state.data.entries || [];
  const missions = getPendingMissions();
  const collectedItems = entries.map((e, idx) => ({
    key: `e:${e.id}`,
    unlocked: true,
    num: `NO.${pad2(idx + 1)}`,
    entry: e,
    pinned: Boolean(e.pinned),
    mastered: Boolean(e.mastered),
    rarity: rarityForEntry(e),
  }));
  const lockedItems = missions.map((m, idx) => ({
    key: `m:${m.id}`,
    unlocked: false,
    num: `NO.${pad2(collectedItems.length + idx + 1)}`,
    mission: m,
    pinned: false,
    mastered: false,
    rarity: m.rarity,
  }));
  return [...collectedItems, ...lockedItems];
}

function renderGrimoireSpread() {
  const allItems = getAlbumItems();
  const collectedCount = allItems.filter((i) => i.unlocked).length;
  const lockedCount = allItems.filter((i) => !i.unlocked).length;
  const pinnedCount = allItems.filter((i) => i.pinned).length;

  const visible = allItems.filter((it) => {
    if (state.albumFilter === "collected") return it.unlocked;
    if (state.albumFilter === "locked") return !it.unlocked;
    if (state.albumFilter === "pinned") return it.pinned;
    return true;
  });

  if (!allItems.some((i) => i.key === state.selectedAlbumKey) && allItems.length) {
    state.selectedAlbumKey = allItems[0].key;
  }
  const activeItem = allItems.find((i) => i.key === state.selectedAlbumKey) || allItems[0] || null;
  const activePos = activeItem ? allItems.findIndex((i) => i.key === activeItem.key) : 0;

  const leftHtml = `
    <div class="book-page page-left">
      <div class="page-header-row">
        <span class="page-num">— ${esc(t("albumPageLeft"))} —</span>
        <span class="page-tag">${collectedCount}/${allItems.length}</span>
      </div>
      <div class="pill-row">
        ${[
          ["all", `${t("filterAll")} (${allItems.length})`],
          ["collected", `${t("filterCollected")} (${collectedCount})`],
          ["locked", `${t("filterLocked")} (${lockedCount})`],
          ["pinned", `★ ${t("filterPinned")} (${pinnedCount})`],
        ]
          .map(
            ([id, lbl]) =>
              `<button type="button" class="px-btn xs ${state.albumFilter === id ? "active" : ""}" data-album-filter="${id}">${esc(lbl)}</button>`,
          )
          .join("")}
      </div>
      <div class="album-grid">
        ${visible
          .map((it) => {
            const sel = activeItem && it.key === activeItem.key ? "selected" : "";
            if (!it.unlocked) {
              const mv = resolveMission(it.mission);
              return `
                <button type="button" class="album-card locked ${sel}" data-album-pick="${esc(it.key)}">
                  <div class="album-meta"><span>${esc(it.num)}</span><span>${esc(rarityStars(it.rarity))}</span></div>
                  <div class="album-body">
                    ${RELIC_SVGS.lock}
                    <div style="min-width:0">
                      <div class="album-title">???</div>
                      <div class="album-sub">${esc(mv.category)}</div>
                    </div>
                  </div>
                </button>`;
            }
            const e = it.entry;
            const ev = resolveEntryView(e);
            const cleanLoc = cleanLocalTerm(ev.termLocal, ev.term);
            const title = cleanLoc || ev.term;
            const relic = RELIC_SVGS[relicKeyForEntry(e)] || RELIC_SVGS.star;
            const isGold = Boolean(e.srs && e.srs.gold_foil);
            return `
              <button type="button" class="album-card ${isGold ? "gold-foil" : ""} ${sel}" data-album-pick="${esc(it.key)}">
                <div class="album-meta">
                  <span>${esc(it.num)}</span>
                  <span>${isGold ? "◆" : ""}${e.pinned ? "★" : ""}${e.mastered ? "✓" : ""}</span>
                </div>
                <div class="album-body">
                  ${relic}
                  <div style="min-width:0">
                    <div class="album-title">${esc(title)}</div>
                    <div class="album-sub">${esc(ev.category)}</div>
                  </div>
                </div>
              </button>`;
          })
          .join("")}
      </div>
      <div class="page-footer">
        <span class="reading-muted" style="font-size:12px">${esc(t("albumTip"))}</span>
      </div>
    </div>`;

  let rightHtml = "";
  if (!activeItem) {
    rightHtml = `<div class="book-page page-right"><div class="empty-card"><h3>${esc(t("mysteryTitle"))}</h3></div></div>`;
  } else if (!activeItem.unlocked) {
    const mv = resolveMission(activeItem.mission);
    rightHtml = `
      <div class="book-page page-right page-flip">
        <div class="page-header-row">
          <span class="page-num">— ${esc(t("mysteryPageRight"))} —</span>
          <span class="rarity-tag">${esc(activeItem.num)} · ${esc(rarityStars(mv.rarity))}</span>
        </div>
        <div class="mystery-stage">
          <div class="relic-frame" style="border-style:dashed">${RELIC_SVGS.lock}</div>
          <span class="chip accent">${esc(mv.category)} · ${esc(t("mysteryLabel"))}</span>
          <h2 class="spell-title">${esc(t("mysteryTitle"))}</h2>
          <div class="spoken-box" style="width:100%;text-align:left">
            <span class="box-label">${esc(t("mysteryCueHint"))}</span>
            <p>"${esc(mv.spoken)}"</p>
          </div>
          <div style="width:100%;text-align:left">${renderVisualReference(mv, "thumb")}</div>
          <p class="reading-muted">${esc(mv.where)}</p>
          <button type="button" class="px-btn gold lg" data-action="collect-mission" data-mission="${esc(mv.id)}">
            ${esc(t("mysteryCollect"))}
          </button>
        </div>
        <div class="page-footer">
          <button type="button" class="px-btn sm" data-action="album-prev" ${activePos <= 0 ? "disabled" : ""}>&#9664; ${esc(t("prevCard"))}</button>
          <span class="page-num">${pad2(activePos + 1)} / ${pad2(allItems.length)}</span>
          <button type="button" class="px-btn sm" data-action="album-next" ${activePos >= allItems.length - 1 ? "disabled" : ""}>${esc(t("nextCard"))} &#9654;</button>
        </div>
      </div>`;
  } else {
    const e = activeItem.entry;
    const ev = resolveEntryView(e);
    const isWin = e.kind === "good-prompt";
    const spoken = ev.spoken;
    const localTitle = ev.termLocal;
    const promptText = ev.prompt;
    const justNew = state.lastUnlockedId && state.lastUnlockedId === e.id;
    const relic = RELIC_SVGS[relicKeyForEntry(e)] || RELIC_SVGS.star;

    const isGold = Boolean(e.srs && e.srs.gold_foil);
    rightHtml = `
      <div class="book-page page-right page-flip">
        <div class="page-header-row">
          <span class="page-num">— ${esc(t("albumPageRight"))} —</span>
          ${isGold ? `<span class="gold-foil-seal">★ ${esc(t("goldFoilBadge"))}</span>` : e.mastered || justNew ? `<span class="ink-stamp ${justNew ? "stamp-new" : ""}">✓ ${esc(justNew ? t("newStamp") : t("markMastered"))}</span>` : `<span class="page-tag">${esc(isWin ? t("badgeWin") : t("badgeUpgrade"))}</span>`}
        </div>
        <div class="spell-hero">
          <div class="relic-frame">${relic}</div>
          <div style="min-width:0;flex:1">
            <div class="spell-kicker">
              <span style="color:var(--gold-deep);font-weight:700">${esc(activeItem.num)}</span>
              <span class="rarity-tag">${esc(rarityStars(activeItem.rarity))}</span>
              <span class="chip">${esc(ev.category)}</span>
              <button type="button" class="tts-btn" data-action="speak-tts" data-text="${esc(ev.term)}" aria-label="${esc(t("pronounceAria"))} ${esc(ev.term)}">&#128266; ${esc(t("ttsBtn"))}</button>
              ${renderOrigToggle(ev)}
            </div>
            <h2 class="spell-title">${esc(formatBilingualTitle(localTitle, ev.term))}</h2>
          </div>
        </div>
        ${spoken ? `<div class="spoken-box"><span class="box-label">${esc(t("youSaid"))}</span><p>"${esc(spoken)}"</p></div>` : ""}
        ${promptText ? `<div class="prompt-box"><span class="box-label accent">${esc(t("proPrompt"))}</span><code>${esc(promptText)}</code></div>` : ""}
        <div class="action-row">
          <button type="button" class="px-btn primary sm" data-action="copy-text" data-text="${esc(promptText)}">${esc(t("copy"))}</button>
          ${promptText ? `<button type="button" class="px-btn accent sm" data-action="send-chat" data-text="${esc(promptText)}">${esc(t("sendChat"))}</button>` : ""}
          ${state.caps.updateModelContext && promptText ? `<button type="button" class="px-btn sm" data-action="attach-ctx" data-label="${esc(ev.term)}" data-text="${esc(promptText)}">${esc(t("attachCtx"))}</button>` : ""}
          <button type="button" class="px-btn sm ${e.pinned ? "gold" : ""}" data-action="toggle-pinned" data-id="${esc(e.id)}">${e.pinned ? "★ " + esc(t("pinnedBtn")) : "☆ " + esc(t("pinBtn"))}</button>
          <button type="button" class="px-btn sm ${e.mastered ? "ok-solid" : ""}" data-action="toggle-mastered" data-id="${esc(e.id)}">${e.mastered ? "✓ " + esc(t("markMastered")) : "○ " + esc(t("unmasteredBtn"))}</button>
          <button type="button" class="px-btn sm" data-action="export-one" data-id="${esc(e.id)}">${esc(t("obsidianOne"))}</button>
        </div>
        ${renderVisualReference(e, "full")}
        ${ev.explanation ? `<p class="reading-copy"><strong>${esc(t("whyWorks"))}:</strong> ${esc(ev.explanation)}</p>` : ""}
        ${renderMiniLab(e, ev)}
        <div class="page-footer">
          <button type="button" class="px-btn sm" data-action="album-prev" ${activePos <= 0 ? "disabled" : ""}>&#9664; ${esc(t("prevCard"))}</button>
          <span class="page-num">${pad2(activePos + 1)} / ${pad2(allItems.length)}</span>
          <button type="button" class="px-btn sm" data-action="album-next" ${activePos >= allItems.length - 1 ? "disabled" : ""}>${esc(t("nextCard"))} &#9654;</button>
        </div>
      </div>`;
    if (justNew) state.lastUnlockedId = "";
  }

  return `<div class="spine-stitches" aria-hidden="true"></div>${leftHtml}${rightHtml}`;
}

function renderAtlasSpread() {
  const fields = state.atlasFields || [];
  const groups = state.atlasGroups || FALLBACK_ATLAS_GROUPS;
  const activeField = fields.find((f) => f.id === state.atlasSelectedId) || fields[0] || null;
  const fieldLabel = state.atlasQuery.trim() && !fields.length
    ? state.atlasQuery.trim()
    : activeField
      ? pickLocalized(activeField.name, state.lang)
      : state.atlasQuery.trim() || t("defaultFieldSubject");
  const mapperPrompt = state.atlasDiscoveryPrompt || buildFallbackDiscoveryPrompt(fieldLabel);

  const leftHtml = `
    <div class="book-page page-left">
      <div class="page-header-row">
        <span class="page-num">— ${esc(t("atlasPageLeft"))} —</span>
        <span class="page-tag">${esc(t("atlasBadge"))}</span>
      </div>
      <input class="search-input" type="search" id="atlas-search" value="${esc(state.atlasQuery)}" placeholder="${esc(t("atlasSearchPh"))}"/>
      <div class="pill-row">
        <button type="button" class="px-btn xs ${state.atlasGroup === "all" ? "active" : ""}" data-atlas-group="all">${esc(t("atlasGroupAll"))}</button>
        ${groups
          .map(
            (g) =>
              `<button type="button" class="px-btn xs ${state.atlasGroup === g.id ? "active" : ""}" data-atlas-group="${esc(g.id)}">${esc(g.icon || "")} ${esc(pickLocalized(g.name, state.lang))}</button>`,
          )
          .join("")}
      </div>
      <div class="atlas-list">
        ${
          fields.length
            ? fields
                .map((f) => {
                  const name = pickLocalized(f.name, state.lang);
                  const count = Array.isArray(f.terms) ? f.terms.length : 0;
                  const active = activeField && f.id === activeField.id ? "active" : "";
                  return `
                    <button type="button" class="atlas-row ${active}" data-atlas-pick="${esc(f.id)}">
                      <span style="min-width:0">
                        <span class="atlas-row-title">${esc(f.icon || "📚")} ${esc(name)}</span>
                        <span class="atlas-row-sub">${count} ${esc(t("termsUnit"))}</span>
                      </span>
                      <span aria-hidden="true">&#9656;</span>
                    </button>`;
                })
                .join("")
            : `<div class="empty-card"><p class="reading-muted">${esc(t("atlasNoMatch"))}</p></div>`
        }
      </div>
      ${
        state.atlasJargonHits.length
          ? `<details class="note-box">
              <summary><span>${esc(t("atlasJargonHits"))} (${state.atlasJargonHits.length})</span><span class="chev">&#9656;</span></summary>
              <div class="note-body">
                ${state.atlasJargonHits
                  .slice(0, 8)
                  .map(
                    (h) => {
                      const hv = resolveAtlasTerm(h, state.lang);
                      return `<div style="padding:5px 0;border-bottom:1px solid var(--border-soft)"><strong>${esc(formatBilingualTitle(hv.local, hv.term))}</strong><div style="font-size:12px">${esc(hv.cue)}</div>${hv.prompt ? `<code class="mini-code">${esc(hv.prompt)}</code>` : ""}</div>`;
                    },
                  )
                  .join("")}
              </div>
            </details>`
          : ""
      }
    </div>`;

  let rightHtml = "";
  if (activeField) {
    const fname = pickLocalized(activeField.name, state.lang);
    const cues = resolveAtlasFieldCues(activeField, state.lang);
    const whereList = Array.isArray(activeField.where) ? activeField.where : [];
    const terms = Array.isArray(activeField.terms) ? activeField.terms : [];

    rightHtml = `
      <div class="book-page page-right page-flip">
        <div class="page-header-row">
          <span class="page-num">— ${esc(t("atlasPageRight"))} —</span>
          <span class="page-tag">${esc(activeField.icon || "")} ${esc(fname)}</span>
        </div>
        ${
          cues.length
            ? `<div>
                <div class="box-label" style="color:var(--ink-muted)">${esc(t("atlasCuesLabel"))}</div>
                <div class="pill-row">${cues.map((c) => `<span class="chip">"${esc(c)}"</span>`).join("")}</div>
              </div>`
            : ""
        }
        <div style="display:flex;flex-direction:column;gap:8px">
          <div class="box-label accent">${esc(t("atlasTermsLabel"))}</div>
          ${terms
            .map((rawTm) => {
              const tv = resolveAtlasTerm(rawTm, state.lang);
              const cleanTvLocal = cleanLocalTerm(tv.local, tv.term);
              const collected = isTermCollected(tv.term);
              const payload = encodeURIComponent(JSON.stringify({
                term: tv.term,
                local: tv.local,
                category: fname,
                cue: tv.cue,
                prompt: tv.prompt,
                why: tv.why,
              }));
              return `
                <div class="atlas-term-card">
                  <div class="list-head">
                    <strong style="font-size:14px">${esc(cleanTvLocal ? `${cleanTvLocal} · ` : "")}<span style="color:var(--accent)">${esc(tv.term)}</span></strong>
                    <span class="rarity-tag">${esc(tv.rarity)}</span>
                  </div>
                  ${tv.cue ? `<div class="reading-muted" style="font-size:12.5px">"${esc(tv.cue)}"</div>` : ""}
                  ${renderVisualReference({ ...tv, category: activeField.id }, "thumb")}
                  <code class="mini-code">${esc(tv.prompt)}</code>
                  ${tv.why ? `<div class="reading-muted" style="font-size:12px">${esc(tv.why)}</div>` : ""}
                  <div class="action-row">
                    <button type="button" class="tts-btn" data-action="speak-tts" data-text="${esc(tv.term)}" aria-label="${esc(t("pronounceAria"))} ${esc(tv.term)}">&#128266; ${esc(t("ttsBtn"))}</button>
                    <button type="button" class="px-btn xs" data-action="copy-text" data-text="${esc(tv.prompt)}">${esc(t("copy"))}</button>
                    <button type="button" class="px-btn xs ${collected ? "ok-solid" : "gold"}" data-action="collect-atlas" data-payload="${payload}">
                      ${collected ? "✓ " + esc(t("atlasCollectedBtn")) : "+ " + esc(t("atlasCollectBtn"))}
                    </button>
                  </div>
                </div>`;
            })
            .join("")}
        </div>
        ${
          whereList.length
            ? `<div class="source-box">
                <strong>${esc(t("atlasWhereLabel"))}:</strong>
                <div style="margin-top:4px">${whereList.map((w) => `<div>• ${esc(w)}</div>`).join("")}</div>
              </div>`
            : ""
        }
        <details class="note-box" open>
          <summary><span>${esc(t("atlasMapperLabel"))}</span><span class="chev">&#9656;</span></summary>
          <div class="note-body" style="display:flex;flex-direction:column;gap:8px">
            <pre class="discovery-pre">${esc(mapperPrompt)}</pre>
            <div class="action-row">
              <button type="button" class="px-btn gold sm" data-action="send-chat" data-text="${esc(mapperPrompt)}">${esc(t("atlasSendMapper"))}</button>
              <button type="button" class="px-btn sm" data-action="copy-text" data-text="${esc(mapperPrompt)}">${esc(t("atlasCopyMapper"))}</button>
            </div>
          </div>
        </details>
      </div>`;
  } else {
    rightHtml = `
      <div class="book-page page-right">
        <div class="page-header-row">
          <span class="page-num">— ${esc(t("atlasPageRight"))} —</span>
          <span class="page-tag">${esc(t("atlasMapperLabel"))}</span>
        </div>
        <pre class="discovery-pre">${esc(mapperPrompt)}</pre>
        <div class="action-row">
          <button type="button" class="px-btn gold sm" data-action="send-chat" data-text="${esc(mapperPrompt)}">${esc(t("atlasSendMapper"))}</button>
          <button type="button" class="px-btn sm" data-action="copy-text" data-text="${esc(mapperPrompt)}">${esc(t("atlasCopyMapper"))}</button>
        </div>
      </div>`;
  }

  return `<div class="spine-stitches" aria-hidden="true"></div>${leftHtml}${rightHtml}`;
}

function renderQuizSpread() {
  const deck = getQuizDeck();
  const leftHtml = `
    <div class="book-page page-left" style="align-items:center;justify-content:center;text-align:center">
      <div class="page-header-row" style="width:100%">
        <span class="page-num">— ${esc(t("quizPageLeft"))} —</span>
        <span class="page-tag">${esc(t("streakLabel"))}: ${state.quizStreak}</span>
      </div>
      ${CAT_SVG}
      <h2 class="spell-title">${esc(t("quizMentorTitle"))}</h2>
      <p class="reading-muted" style="max-width:30ch">${esc(t("quizMentorDesc"))}</p>
    </div>`;

  if (!deck.length) {
    return `<div class="spine-stitches" aria-hidden="true"></div>${leftHtml}
      <div class="book-page page-right"><div class="empty-card"><p class="reading-copy">${esc(t("quizEmpty"))}</p></div></div>`;
  }

  const allMastered = state.data.entries.every((e) => e.mastered);
  const idx = state.quizIndex % deck.length;
  const e = deck[idx];
  const ev = resolveEntryView(e);
  const spoken = ev.spoken || ev.term;
  const titleLine = formatBilingualTitle(ev.termLocal, ev.term);

  const dueCount = Array.isArray(state.data.due_ids) ? state.data.due_ids.length : Number(state.data.stats?.due_count || 0);
  const rightHtml = `
    <div class="book-page page-right">
      <div class="page-header-row">
        <span class="page-num">— ${esc(t("quizPageRight"))} —</span>
        <span class="page-num">${dueCount > 0 ? `${esc(t("dueBadgeText"))}: ${dueCount} · ` : ""}${pad2(idx + 1)} / ${pad2(deck.length)}</span>
      </div>
      ${allMastered && dueCount === 0 ? `<div class="source-box">${esc(t("quizAllDone"))}</div>` : ""}
      <div class="list-head">
        <span class="box-label accent" style="margin:0">${esc(t("quizPromptLabel"))}</span>
        ${renderOrigToggle(ev)}
      </div>
      <div class="quiz-spoken-box">"${esc(spoken)}"</div>
      ${
        !state.quizRevealed
          ? `<button type="button" class="px-btn gold lg full" data-action="quiz-reveal">${esc(t("quizFlip"))}</button>`
          : `<div class="page-flip" style="display:flex;flex-direction:column;gap:10px">
              <div class="list-head">
                <h3 class="spell-title">${esc(titleLine)}</h3>
                <button type="button" class="tts-btn" data-action="speak-tts" data-text="${esc(ev.term)}" aria-label="${esc(t("pronounceAria"))} ${esc(ev.term)}">&#128266; ${esc(t("ttsBtn"))}</button>
              </div>
              ${e.srs && e.srs.gold_foil ? `<span class="gold-foil-seal" style="align-self:flex-start">★ ${esc(t("goldFoilBadge"))}</span>` : ""}
              ${renderVisualReference(e, "thumb")}
              ${ev.prompt ? `<div class="prompt-box"><code>${esc(ev.prompt)}</code></div>` : ""}
              ${ev.explanation ? `<p class="reading-copy">${esc(ev.explanation)}</p>` : ""}
              <div class="fsrs-row">
                <button type="button" class="px-btn fsrs-again sm" data-action="srs-review" data-id="${esc(e.id)}" data-quality="again">${esc(t("fsrsAgain"))}</button>
                <button type="button" class="px-btn fsrs-good sm" data-action="srs-review" data-id="${esc(e.id)}" data-quality="good">${esc(t("fsrsGood"))}</button>
                <button type="button" class="px-btn fsrs-easy sm" data-action="srs-review" data-id="${esc(e.id)}" data-quality="easy">${esc(t("fsrsEasy"))}</button>
              </div>
            </div>`
      }
    </div>`;

  return `<div class="spine-stitches" aria-hidden="true"></div>${leftHtml}${rightHtml}`;
}

function renderVocabPage() {
  const q = state.vocabSearch.trim().toLowerCase();
  const filtered = state.data.entries.filter((e) => {
    if (state.vocabFilter === "todo" && e.mastered) return false;
    if (state.vocabFilter === "done" && !e.mastered) return false;
    if (state.vocabFilter === "wins" && e.kind !== "good-prompt") return false;
    if (state.vocabFilter === "pinned" && !e.pinned) return false;
    if (!q) return true;
    const loc = e.localized || {};
    const hay = [
      e.term, e.term_local, e.term_zh, e.category, e.plain_explanation, e.prompt_upgrade,
      loc.term_local, loc.spoken_phrase, loc.plain_explanation, loc.prompt_upgrade, loc.category_local,
      ...(Array.isArray(e.spoken_phrases) ? e.spoken_phrases : []),
      ...(Array.isArray(e.tags) ? e.tags : []),
    ].join(" ").toLowerCase();
    return hay.includes(q);
  });

  return `
    <div class="book-page">
      <div class="page-header-row">
        <span class="page-num">— ${esc(t("tabVocab"))} —</span>
        <span class="page-tag">${filtered.length} / ${state.data.entries.length}</span>
      </div>
      <input class="search-input" type="search" id="vocab-search" value="${esc(state.vocabSearch)}" placeholder="${esc(t("searchPlaceholder"))}"/>
      <div class="pill-row">
        ${[
          ["all", t("filterAll")],
          ["todo", t("filterTodo")],
          ["done", t("filterDone")],
          ["pinned", "★ " + t("filterPinned")],
          ["wins", t("filterWins")],
        ]
          .map(
            ([k, lbl]) =>
              `<button type="button" class="px-btn xs ${state.vocabFilter === k ? "active" : ""}" data-vocab-filter="${k}">${esc(lbl)}</button>`,
          )
          .join("")}
      </div>
      <div class="list-stack">
        ${
          filtered.length
            ? filtered
                .map((e) => {
                  const ev = resolveEntryView(e);
                  return `
                    <div class="list-card">
                      <div class="list-head">
                        <button type="button" class="link-title" data-action="focus-entry" data-id="${esc(e.id)}">${esc(formatBilingualTitle(ev.termLocal, ev.term))}</button>
                        <div class="action-row">
                          <span class="chip">${esc(ev.category)}</span>
                          ${renderOrigToggle(ev)}
                          <button type="button" class="px-btn xs ${e.pinned ? "gold" : ""}" data-action="toggle-pinned" data-id="${esc(e.id)}" aria-label="${esc(t("pinBtn"))}">${e.pinned ? "★" : "☆"}</button>
                          <button type="button" class="px-btn xs ${e.mastered ? "ok-solid" : ""}" data-action="toggle-mastered" data-id="${esc(e.id)}" aria-label="${esc(t("markMastered"))}">${e.mastered ? "✓" : "○"}</button>
                        </div>
                      </div>
                      ${ev.spoken ? `<div class="list-sub">"${esc(ev.spoken)}"</div>` : ""}
                      <div class="action-row">
                        <button type="button" class="px-btn xs" data-action="copy-text" data-text="${esc(ev.prompt)}">${esc(t("copy"))}</button>
                        ${ev.prompt ? `<button type="button" class="px-btn xs accent" data-action="send-chat" data-text="${esc(ev.prompt)}">${esc(t("sendChat"))}</button>` : ""}
                        <button type="button" class="px-btn xs danger-ghost" data-action="delete-entry" data-id="${esc(e.id)}">${esc(t("deleteBtn"))}</button>
                      </div>
                    </div>`;
                })
                .join("")
            : `<div class="empty-card"><p class="reading-muted">${esc(t("zeroResults"))}</p></div>`
        }
      </div>
    </div>`;
}

function resolveRecipeView(r, lang = state.lang) {
  if (r?.localized && typeof r.localized === "object") {
    const ev = resolveEntryView(r, lang);
    return {
      key: String(r.id || slugifyTerm(r.term)),
      term: ev.term,
      termLocal: ev.termLocal,
      spoken: ev.spoken,
      prompt: ev.prompt,
      category: ev.category,
      ev,
    };
  }
  let termLocal = "";
  if (r?.local_i18n && typeof r.local_i18n === "object") {
    termLocal = r.local_i18n[lang] ?? "";
  } else if (lang !== "en") {
    const rawLocal = String(r?.term_local || "");
    if (lang === "zh-HK" || !/[俾唔啲嘅喺嗰咗晒冇]/.test(rawLocal)) {
      termLocal = rawLocal;
    }
  }
  const spoken = (r?.cue_i18n && r.cue_i18n[lang]) || String(r?.spoken_phrase || "");
  const prompt = (r?.prompt_i18n && r.prompt_i18n[lang]) || String(r?.prompt_upgrade || "");
  const category = (state.data.lang === lang && r?.category_local)
    ? String(r.category_local)
    : localizeDomain(r?.category || r?.domain || "Prompting", lang);
  return {
    key: String(r?.id || slugifyTerm(r?.term)),
    term: String(r?.term || ""),
    termLocal,
    spoken,
    prompt,
    category,
    ev: null,
  };
}

function renderRecipesPage() {
  const q = state.recipeSearch.trim().toLowerCase();
  const customList = (state.data.custom_recipes || []).map((r) => ({ ...r, _custom: true }));
  const starterList = (state.data.starter_recipes || []).map((r) => ({ ...r, _custom: false }));
  const all = [...customList, ...starterList].filter((r) => {
    if (!q) return true;
    const rv = resolveRecipeView(r);
    return [r.term, r.term_local, rv.termLocal, rv.spoken, rv.prompt, rv.category, r.category, r.domain, r.source].join(" ").toLowerCase().includes(q);
  });

  return `
    <div class="book-page">
      <div class="page-header-row">
        <span class="page-num">— ${esc(t("tabRecipes"))} —</span>
        <button type="button" class="px-btn xs gold" data-action="toggle-recipe-form">${esc(t("addRecipeToggle"))}</button>
      </div>
      <input class="search-input" type="search" id="recipe-search" value="${esc(state.recipeSearch)}" placeholder="${esc(t("recipesSearch"))}"/>
      ${
        state.recipeFormOpen
          ? `<div class="form-card">
              <input class="field-input" id="rf-term" placeholder="${esc(t("recipeTermPh"))}"/>
              <input class="field-input" id="rf-spoken" placeholder="${esc(t("recipeSpokenPh"))}"/>
              <textarea class="field-input" id="rf-prompt" rows="2" placeholder="${esc(t("recipePromptPh"))}"></textarea>
              <button type="button" class="px-btn primary sm" data-action="submit-recipe">${esc(t("saveRecipe"))}</button>
            </div>`
          : ""
      }
      <div class="list-stack">
        ${all.length
          ? all
              .map((r) => {
                const rv = resolveRecipeView(r);
                const expanded = state.openRecipePreviews.has(rv.key);
                const srcLabel = r._custom
                  ? t("customBadge")
                  : (!r.source || r.source === "Official" ? t("officialBadge") : r.source);
                return `
                <div class="list-card">
                  <div class="list-head">
                    <strong>${esc(formatBilingualTitle(rv.termLocal, rv.term))}</strong>
                    <div class="action-row">
                      <span class="chip">${esc(rv.category)}</span>
                      <span class="chip accent">${esc(srcLabel)}</span>
                    </div>
                  </div>
                  ${rv.spoken ? `<div class="list-sub">"${esc(rv.spoken)}"</div>` : ""}
                  <div class="recipe-vis-wrap">${renderVisualReference(r, expanded ? "full" : "thumb")}</div>
                  <code class="mini-code">${esc(rv.prompt)}</code>
                  <div class="action-row">
                    <button type="button" class="px-btn xs" data-action="copy-text" data-text="${esc(rv.prompt)}">${esc(t("copy"))}</button>
                    <button type="button" class="px-btn xs accent" data-action="send-chat" data-text="${esc(rv.prompt)}">${esc(t("sendChat"))}</button>
                    ${state.caps.updateModelContext ? `<button type="button" class="px-btn xs" data-action="attach-ctx" data-label="${esc(rv.term)}" data-text="${esc(rv.prompt)}">${esc(t("attachCtx"))}</button>` : ""}
                    <button type="button" class="px-btn xs ${expanded ? "gold" : ""}" data-action="toggle-recipe-preview" data-id="${esc(rv.key)}">${esc(t(expanded ? "hidePreviewBtn" : "previewBtn"))}</button>
                    ${rv.ev ? renderOrigToggle(rv.ev) : ""}
                    ${r._custom ? `<button type="button" class="px-btn xs danger-ghost" data-action="delete-recipe" data-id="${esc(r.id)}">${esc(t("deleteBtn"))}</button>` : ""}
                  </div>
                </div>`;
              })
              .join("")
          : `<div class="empty-card"><p class="reading-muted">${esc(t("zeroResults"))}</p></div>`}
      </div>
    </div>`;
}

function renderObsidianPage() {
  const vaults = state.data.obsidian_vaults || [];
  const prefs = state.data.obsidian_prefs || {};
  const defaultVault = prefs.vault_path || vaults[0]?.path || "";
  const folder = prefs.folder || "Speak-to-Learn";
  const includeStarter = prefs.include_starter_pack !== false;
  const autoSync = Boolean(prefs.auto_sync);

  return `
    <div class="book-page">
      <div class="page-header-row">
        <span class="page-num">— ${esc(t("tabObsidian"))} —</span>
        <span class="chip ok">${esc(t("localBadge"))}</span>
      </div>
      <h2 class="spell-title">${esc(t("obsTitle"))}</h2>
      <div class="field-group">
        <label>${esc(t("obsVaultLabel"))}</label>
        ${
          vaults.length
            ? `<select class="field-input" id="obs-vault-select">
                ${vaults.map((v) => `<option value="${esc(v.path)}" ${v.path === defaultVault ? "selected" : ""}>${esc(v.name || v.path)}</option>`).join("")}
              </select>`
            : `<p class="reading-muted">${esc(t("obsNoVault"))}</p>`
        }
        <input class="field-input" id="obs-vault-input" value="${esc(defaultVault)}" placeholder="${esc(t("obsCustomPathPh"))}"/>
      </div>
      <div class="field-group">
        <label>${esc(t("obsFolderLabel"))}</label>
        <input class="field-input" id="obs-folder-input" value="${esc(folder)}"/>
      </div>
      <label class="check-row"><input type="checkbox" id="obs-starter-chk" ${includeStarter ? "checked" : ""}/><span>${esc(t("obsIncludeStarter"))}</span></label>
      <label class="check-row"><input type="checkbox" id="obs-autosync-chk" ${autoSync ? "checked" : ""}/><span>${esc(t("obsAutoSync"))}</span></label>
      <div class="action-row">
        <button type="button" class="px-btn primary lg flex1" data-action="export-all-obsidian">${esc(t("obsExportBtn"))}</button>
      </div>
      <details class="note-box">
        <summary><span>${esc(t("privacyGuarantees"))}</span><span class="chev">&#9656;</span></summary>
        <div class="note-body">${esc(t("privacySummary"))}</div>
      </details>
    </div>`;
}

function render() {
  const root = document.getElementById("app");
  if (!root) return;

  const sess = state.data.session || {};
  const st = sess.state || "offline";
  const dotCls = st === "live" ? "live" : st === "idle" ? "idle" : "";
  const rpg = computeRpg();

  const activeId = document.activeElement?.id || "";
  const activeSelStart = document.activeElement?.selectionStart;
  const activeSelEnd = document.activeElement?.selectionEnd;

  const isTwoPage = state.activeTab === "coach" || state.activeTab === "composer" || state.activeTab === "dna" || state.activeTab === "atlas" || state.activeTab === "quiz";
  let spreadInner = "";
  if (state.activeTab === "coach") spreadInner = renderGrimoireSpread();
  else if (state.activeTab === "composer") spreadInner = renderComposerSpread();
  else if (state.activeTab === "dna") spreadInner = renderDnaSpread();
  else if (state.activeTab === "atlas") spreadInner = renderAtlasSpread();
  else if (state.activeTab === "quiz") spreadInner = renderQuizSpread();
  else if (state.activeTab === "vocab") spreadInner = renderVocabPage();
  else if (state.activeTab === "recipes") spreadInner = renderRecipesPage();
  else spreadInner = renderObsidianPage();

  const dueCount = Array.isArray(state.data.due_ids) ? state.data.due_ids.length : Number(state.data.stats?.due_count || 0);
  const tabDefs = [
    ["coach", "◆", t("tabGrimoire"), "bm-grimoire", 0],
    ["composer", "✚", t("tabComposer"), "bm-composer", 0],
    ["dna", "◈", t("tabDna"), "bm-dna", 0],
    ["atlas", "▲", t("tabAtlas"), "bm-atlas", 0],
    ["quiz", "★", t("tabQuiz"), "bm-quiz", dueCount],
    ["vocab", "■", `${t("tabVocab")} (${rpg.collected})`, "bm-vocab", 0],
    ["recipes", "●", t("tabRecipes"), "bm-recipes", 0],
    ["obsidian", "◇", t("tabObsidian"), "bm-obsidian", 0],
  ];

  root.innerHTML = `
    <header class="utility-bar">
      <div class="utility-inner">
        <div class="brand">
          ${BRAND_SVG}
          <span class="live-dot ${dotCls}" aria-hidden="true"></span>
          <span class="brand-title">Speak to Learn <span class="brand-badge">V9.2</span></span>
        </div>
        <div class="util-actions">
          <button type="button" class="util-btn" data-action="toggle-cover">${state.coverOpen ? "&#128213; " + esc(t("coverClose")) : "&#128214; " + esc(t("coverOpen"))}</button>
          <select class="util-select" id="lang-select" aria-label="${esc(t("langAria"))}">
            ${LANG_OPTIONS.map(([code, lbl]) => `<option value="${code}" ${code === state.lang ? "selected" : ""}>${esc(lbl)}</option>`).join("")}
          </select>
          <button type="button" class="util-btn hide-xs" data-action="toggle-motion">${state.motionPaused ? "&#9654; " + esc(t("playMotion")) : "&#9208; " + esc(t("pauseMotion"))}</button>
          <button type="button" class="util-btn" popovertarget="book-settings" aria-label="${esc(t("settingsTitle"))}">&#9881;</button>
        </div>
      </div>
    </header>

    <div id="book-settings" class="settings-popover" popover="auto" aria-label="${esc(t("settingsTitle"))}">
      <div class="pop-head">
        <strong class="pixel-font">${esc(t("settingsTitle"))}</strong>
        <button type="button" class="px-btn xs" popovertarget="book-settings" popovertargetaction="hide">&#10005;</button>
      </div>
      <div class="pop-section">
        <span class="pop-label">${esc(t("themeLabel"))}</span>
        <div class="theme-grid">
          ${[
            ["auto", t("themeAuto")],
            ["storybook-day", t("themeStoryDay")],
            ["storybook-night", t("themeStoryNight")],
            ["storybook-minimal", t("themeStoryMin")],
            ["spatial", t("themeSpatial")],
            ["swiss", t("themeSwiss")],
          ]
            .map(
              ([id, lbl]) =>
                `<button type="button" class="px-btn xs ${state.themePref === id ? "active" : ""}" data-theme-pick="${id}">${esc(lbl)}</button>`,
            )
            .join("")}
        </div>
      </div>
      <div class="pop-section">
        <span class="pop-label">${esc(t("cadenceLabel"))}</span>
        <div class="theme-grid">
          ${[
            ["smart", t("cadenceSmart")],
            ["every", t("cadenceEvery")],
            ["quiet", t("cadenceQuiet")],
          ]
            .map(
              ([id, lbl]) =>
                `<button type="button" class="px-btn xs ${state.cadencePref === id ? "active" : ""}" data-cadence-pick="${id}">${esc(lbl)}</button>`,
            )
            .join("")}
        </div>
      </div>
      <div class="pop-section action-row">
        <button type="button" class="px-btn sm flex1" data-action="toggle-motion">${state.motionPaused ? "&#9654; " + esc(t("playMotion")) : "&#9208; " + esc(t("pauseMotion"))}</button>
        <button type="button" class="px-btn sm flex1" data-action="launch-sprite">&#10023; ${esc(t("spriteBtn"))}</button>
      </div>
      <details class="note-box">
        <summary><span>${esc(t("privacyShort"))}</span><span class="chev">&#9656;</span></summary>
        <div class="note-body">${esc(t("privacySummary"))}</div>
      </details>
    </div>

    ${
      !state.coverOpen
        ? `<main class="cover-stage">
            <div id="closed-book-btn" class="closed-book" role="button" tabindex="0" aria-label="${esc(t("coverCta"))}">
              <div class="cover-inner-frame">
                <span class="corner corner-tl"></span><span class="corner corner-tr"></span>
                <span class="corner corner-bl"></span><span class="corner corner-br"></span>
                <div class="cover-kicker">${esc(t("coverKicker"))}</div>
                <div style="display:flex;justify-content:center;margin:10px 0">${CAT_SVG}</div>
                <h1 class="cover-title">${esc(t("coverTitle"))}</h1>
                <p class="cover-sub">${esc(t("coverSub"))}</p>
                <div class="cover-stats">
                  <span>${esc(t("lvPrefix"))}${rpg.lv} ${esc(rpg.title)}</span>
                  <span>•</span>
                  <span>${esc(t("statCollected"))} ${rpg.collected}</span>
                  <span>•</span>
                  <span>${esc(t("statMastered"))} ${rpg.mastered}</span>
                </div>
                <div><span class="px-btn gold lg">${esc(t("coverCta"))}</span></div>
                <p class="cover-note">${esc(t("coverNote"))}</p>
              </div>
            </div>
          </main>`
        : `<main class="book-stage">
            <div class="open-book-shell arriving">
              <nav class="bookmark-rail" role="tablist" aria-label="${esc(t("sectionsAria"))}">
                ${tabDefs
                  .map(
                    ([id, shape, lbl, cls, badge]) =>
                      `<button type="button" role="tab" id="bm-${id}" class="bookmark-tab ${cls}" data-tab="${id}" aria-selected="${state.activeTab === id ? "true" : "false"}" aria-controls="panel-${id}" tabindex="${state.activeTab === id ? "0" : "-1"}"><span class="tab-shape" aria-hidden="true">${shape}</span><span>${esc(lbl)}</span>${badge > 0 ? `<span class="due-badge">${badge}</span>` : ""}</button>`,
                  )
                  .join("")}
              </nav>
              <div class="book-board">
                <div class="rpg-bar">
                  <div class="rpg-left">
                    <span class="rpg-level">${esc(t("lvPrefix"))}${rpg.lv} ${esc(rpg.title)}</span>
                    <div class="xp-wrap">
                      <div class="xp-track"><div class="xp-fill" style="width:${rpg.pct}%"></div></div>
                      <span class="pixel-font" style="font-size:10.5px">${rpg.xpInLv}/${rpg.xpMax} XP</span>
                    </div>
                  </div>
                  <div class="rpg-right">
                    <span class="rpg-stat">${esc(t("statCollected"))} ${rpg.collected}</span>
                    <span class="rpg-stat">★ ${esc(t("statPinned"))} ${rpg.pinned}</span>
                    <span class="rpg-stat">✓ ${esc(t("statMastered"))} ${rpg.mastered}</span>
                  </div>
                </div>
                <div class="paper-pages-frame">
                  <section id="panel-${esc(state.activeTab)}" role="tabpanel" aria-labelledby="bm-${esc(state.activeTab)}" class="book-spread ${isTwoPage ? "two-page" : "single-page"}">
                    ${spreadInner}
                  </section>
                </div>
              </div>
            </div>
          </main>`
    }
    <div id="toast" class="toast ${state.toastVisible ? "show" : ""}" role="status" aria-live="polite">${esc(state.activeToastMsg)}</div>
  `;

  const preserveIds = new Set([
    "vocab-search", "recipe-search", "atlas-search",
    "composer-goal", "combo-save-name",
    "rf-term", "rf-spoken", "rf-prompt",
    "obs-vault-input", "obs-folder-input",
  ]);
  if (activeId && preserveIds.has(activeId)) {
    const el = document.getElementById(activeId);
    if (el) {
      el.focus();
      if (typeof activeSelStart === "number" && typeof activeSelEnd === "number") {
        el.setSelectionRange(activeSelStart, activeSelEnd);
      }
    }
  }
}

document.addEventListener("click", async (ev) => {
  const coverBtn = ev.target.closest("#closed-book-btn");
  if (coverBtn) {
    const delay = state.motionPaused || window.matchMedia?.("(prefers-reduced-motion: reduce)").matches ? 0 : 380;
    coverBtn.classList.add("opening");
    setTimeout(() => {
      state.coverOpen = true;
      render();
    }, delay);
    return;
  }

  const tabBtn = ev.target.closest("[data-tab]");
  if (tabBtn) {
    state.activeTab = tabBtn.dataset.tab;
    state.coverOpen = true;
    state.quizRevealed = false;
    render();
    if (state.activeTab === "recipes" && !state.data.starter_recipes.length) {
      await refreshState({ includeRecipes: true });
    } else if (state.activeTab === "atlas" && !state.atlasLoadedOnce) {
      await loadAtlas(state.atlasQuery, state.atlasGroup);
    }
    return;
  }

  const themePick = ev.target.closest("[data-theme-pick]");
  if (themePick) {
    state.themePref = normalizeThemePref(themePick.dataset.themePick);
    applyResolvedTheme();
    render();
    try {
      await callServer("app_save_ui_prefs", { theme: state.themePref });
    } catch {
      // Ignore if offline preview
    }
    return;
  }

  const cadencePick = ev.target.closest("[data-cadence-pick]");
  if (cadencePick) {
    const nextCad = String(cadencePick.dataset.cadencePick || "smart");
    if (["smart", "every", "quiet"].includes(nextCad)) {
      state.cadencePref = nextCad;
      render();
      try {
        await callServer("app_save_ui_prefs", { cadence: state.cadencePref });
        showToast(t("statusSaved"));
      } catch {
        // Ignore if offline preview
      }
    }
    return;
  }

  const albumFilterBtn = ev.target.closest("[data-album-filter]");
  if (albumFilterBtn) {
    state.albumFilter = albumFilterBtn.dataset.albumFilter;
    render();
    return;
  }

  const albumPick = ev.target.closest("[data-album-pick]");
  if (albumPick) {
    state.selectedAlbumKey = albumPick.dataset.albumPick;
    render();
    return;
  }

  const atlasGroupBtn = ev.target.closest("[data-atlas-group]");
  if (atlasGroupBtn) {
    state.atlasGroup = atlasGroupBtn.dataset.atlasGroup;
    await loadAtlas(state.atlasQuery, state.atlasGroup);
    return;
  }

  const atlasPickBtn = ev.target.closest("[data-atlas-pick]");
  if (atlasPickBtn) {
    state.atlasSelectedId = atlasPickBtn.dataset.atlasPick;
    render();
    return;
  }

  const composerToggle = ev.target.closest("[data-composer-toggle]");
  if (composerToggle) {
    const id = composerToggle.dataset.composerToggle;
    const set = new Set(state.composerSelectedIds);
    if (set.has(id)) set.delete(id);
    else set.add(id);
    state.composerSelectedIds = Array.from(set);
    render();
    return;
  }

  const filterBtn = ev.target.closest("[data-vocab-filter]");
  if (filterBtn) {
    state.vocabFilter = filterBtn.dataset.vocabFilter;
    render();
    return;
  }

  const vsToggle = ev.target.closest("[data-vs-toggle]");
  if (vsToggle) {
    const parts = String(vsToggle.dataset.vsToggle || "").split(":");
    if (parts.length >= 3) {
      const [specKey, prop, val] = parts;
      if (!state.visualSpecState[specKey]) state.visualSpecState[specKey] = {};
      state.visualSpecState[specKey][prop] = val;
      render();
    }
    return;
  }

  const demoSet = ev.target.closest("[data-demo-set]");
  if (demoSet) {
    const [k, rawV] = demoSet.dataset.demoSet.split(":");
    const numV = Number(rawV);
    state.demoState[k] = rawV === "true" ? true : rawV === "false" ? false : (!Number.isNaN(numV) && rawV.trim() !== "" ? numV : rawV);
    render();
    return;
  }

  const demoAct = ev.target.closest("[data-demo-action]");
  if (demoAct) {
    const da = demoAct.dataset.demoAction;
    if (da === "burst") {
      state.demoState.rawCalls += 8;
      state.demoState.debouncedCalls += 1;
    } else if (da === "toast") {
      state.demoState.toastCount += 1;
      showToast(t("visToastSaved"));
    } else if (da === "like") {
      state.demoState.optLikes += 1;
    } else if (da === "micro") {
      state.demoState.microSaved = !state.demoState.microSaved;
    }
    render();
    return;
  }

  const actBtn = ev.target.closest("[data-action]");
  if (!actBtn) return;
  const action = actBtn.dataset.action;

  if (action === "toggle-cover") {
    state.coverOpen = !state.coverOpen;
    render();
  } else if (action === "toggle-motion") {
    state.motionPaused = !state.motionPaused;
    document.body.classList.toggle("motion-paused", state.motionPaused);
    render();
  } else if (action === "toggle-show-orig") {
    const id = actBtn.dataset.id || "";
    if (id) {
      if (state.showOriginalIds.has(id)) state.showOriginalIds.delete(id);
      else state.showOriginalIds.add(id);
      render();
    }
  } else if (action === "toggle-recipe-preview") {
    const id = actBtn.dataset.id || "";
    if (id) {
      if (state.openRecipePreviews.has(id)) state.openRecipePreviews.delete(id);
      else state.openRecipePreviews.add(id);
      render();
    }
  } else if (action === "album-prev" || action === "album-next") {
    const allItems = getAlbumItems();
    const pos = allItems.findIndex((i) => i.key === state.selectedAlbumKey);
    const nextPos = action === "album-prev" ? Math.max(0, pos - 1) : Math.min(allItems.length - 1, pos + 1);
    if (allItems[nextPos]) state.selectedAlbumKey = allItems[nextPos].key;
    render();
  } else if (action === "collect-mission") {
    const rawMission = MYSTERY_MISSIONS.find((m) => m.id === actBtn.dataset.mission);
    if (rawMission) {
      const mv = resolveMission(rawMission, state.lang);
      await collectAtlasTerm({
        term: mv.term,
        local: mv.local,
        category: mv.rawCategory || mv.category,
        cue: mv.spoken,
        prompt: mv.prompt,
        why: mv.why,
      });
    }
  } else if (action === "collect-atlas") {
    try {
      const item = JSON.parse(decodeURIComponent(actBtn.dataset.payload || "%7B%7D"));
      await collectAtlasTerm(item);
    } catch {
      // Ignore malformed payload
    }
  } else if (action === "speak-tts") {
    speakTerm(actBtn.dataset.text || "");
  } else if (action === "copy-text") {
    await copyText(actBtn.dataset.text || "");
  } else if (action === "load-combo") {
    state.composerSelectedIds = (actBtn.dataset.ids || "").split(",").map((s) => s.trim()).filter(Boolean);
    state.composerLoadedComboId = actBtn.dataset.comboId || "";
    state.composerGoal = actBtn.dataset.goal || state.composerGoal;
    render();
    try {
      const res = await callServer("app_compose_spell", {
        term_ids: state.composerSelectedIds,
        goal: state.composerGoal,
        lang: state.lang,
      });
      state.composerCompiled = String(res.prompt || "");
      if (state.composerCompiled) showToast(t("statusComposed"));
      render();
    } catch (err) {
      showToast(String(err?.message || "Compose failed"));
    }
  } else if (action === "compile-spell") {
    try {
      const res = await callServer("app_compose_spell", {
        term_ids: state.composerSelectedIds,
        goal: state.composerGoal,
        lang: state.lang,
      });
      state.composerCompiled = String(res.prompt || "");
      if (state.composerCompiled) showToast(t("statusComposed"));
      render();
    } catch (err) {
      showToast(String(err?.message || "Compose failed"));
    }
  } else if (action === "save-combo") {
    const name = (document.getElementById("combo-save-name")?.value || state.composerSaveName || "").trim();
    if (!name || !state.composerSelectedIds.length) return;
    try {
      const sc = await callServer("app_save_combo", {
        name,
        term_ids: state.composerSelectedIds,
        goal_template: state.composerGoal,
        lang: state.lang,
      });
      mergePayload(sc);
      state.composerSaveName = "";
      showToast(t("statusComboSaved"));
      render();
    } catch (err) {
      showToast(String(err?.message || "Save combo failed"));
    }
  } else if (action === "delete-combo") {
    try {
      const sc = await callServer("app_delete_combo", { id: actBtn.dataset.id, lang: state.lang });
      mergePayload(sc);
      showToast(t("statusComboDeleted"));
      render();
    } catch (err) {
      showToast(String(err?.message || "Delete combo failed"));
    }
  } else if (action === "practice-blind-spot") {
    const deck = getQuizDeck();
    const pos = deck.findIndex((e) => e.id === actBtn.dataset.id);
    if (pos >= 0) state.quizIndex = pos;
    state.quizRevealed = false;
    state.activeTab = "quiz";
    render();
  } else if (action === "srs-review") {
    const quality = actBtn.dataset.quality || "good";
    try {
      const sc = await callServer("app_review_srs", {
        id: actBtn.dataset.id,
        quality,
        lang: state.lang,
      });
      const prevGold = Boolean(state.data.entries.find((e) => e.id === actBtn.dataset.id)?.srs?.gold_foil);
      mergePayload(sc);
      const nextGold = Boolean(state.data.entries.find((e) => e.id === actBtn.dataset.id)?.srs?.gold_foil);
      if (quality === "again") state.quizStreak = 0;
      else state.quizStreak += 1;
      state.quizRevealed = false;
      state.quizIndex += 1;
      showToast(!prevGold && nextGold ? t("statusSrsGold") : t("statusSrsSaved"));
      render();
    } catch (err) {
      showToast(String(err?.message || "Review failed"));
    }
  } else if (action === "send-chat") {
    await sendPromptToChat(actBtn.dataset.text || "");
  } else if (action === "attach-ctx") {
    await attachPromptContext(actBtn.dataset.label || "", actBtn.dataset.text || "");
  } else if (action === "toggle-pinned") {
    try {
      const sc = await callServer("app_toggle_pinned", { id: actBtn.dataset.id, lang: state.lang });
      mergePayload(sc);
      render();
      showToast(t("statusPinned"));
    } catch (err) {
      showToast(String(err?.message || "Pin failed"));
    }
  } else if (action === "toggle-mastered") {
    const sc = await callServer("app_toggle_mastered", { id: actBtn.dataset.id, lang: state.lang });
    mergePayload(sc);
    render();
    showToast(t("statusSaved"));
  } else if (action === "delete-entry") {
    const sc = await callServer("app_delete_entry", { id: actBtn.dataset.id, lang: state.lang });
    mergePayload(sc, { silentArrival: true });
    render();
  } else if (action === "focus-entry") {
    state.selectedAlbumKey = `e:${actBtn.dataset.id}`;
    state.activeTab = "coach";
    render();
  } else if (action === "quiz-reveal") {
    state.quizRevealed = true;
    render();
  } else if (action === "quiz-pass") {
    const sc = await callServer("app_toggle_mastered", { id: actBtn.dataset.id, mastered: true, lang: state.lang });
    mergePayload(sc);
    state.quizStreak += 1;
    state.quizRevealed = false;
    state.quizIndex += 1;
    render();
    showToast(t("markMastered"));
  } else if (action === "quiz-again") {
    state.quizStreak = 0;
    state.quizRevealed = false;
    state.quizIndex += 1;
    render();
  } else if (action === "toggle-recipe-form") {
    state.recipeFormOpen = !state.recipeFormOpen;
    render();
  } else if (action === "submit-recipe") {
    const term = document.getElementById("rf-term")?.value?.trim() || "";
    const spoken = document.getElementById("rf-spoken")?.value?.trim() || "";
    const prompt = document.getElementById("rf-prompt")?.value?.trim() || "";
    if (!term || !spoken || !prompt) return;
    const sc = await callServer("app_save_recipe", { term, spoken, prompt, lang: state.lang });
    mergePayload(sc);
    state.recipeFormOpen = false;
    render();
    showToast(t("statusSaved"));
  } else if (action === "delete-recipe") {
    const sc = await callServer("app_delete_recipe", { id: actBtn.dataset.id, lang: state.lang });
    mergePayload(sc);
    render();
  } else if (action === "export-one") {
    const res = await callServer("app_export_obsidian", { id: actBtn.dataset.id, lang: state.lang });
    showToast(res.ok ? t("statusExported") : res.error || "Obsidian vault not set");
  } else if (action === "export-all-obsidian") {
    const vaultPath = document.getElementById("obs-vault-input")?.value?.trim() || "";
    const folder = document.getElementById("obs-folder-input")?.value?.trim() || "Speak-to-Learn";
    const includeStarter = Boolean(document.getElementById("obs-starter-chk")?.checked);
    const res = await callServer("app_export_obsidian", {
      vault_path: vaultPath,
      folder,
      include_starter_pack: includeStarter,
      lang: state.lang,
    });
    showToast(res.ok ? `${t("statusExported")} (${res.export?.exported_notes || 0})` : res.error || "Export failed");
  } else if (action === "launch-sprite") {
    const spriteTheme = resolveTheme(state.themePref, state.hostTheme);
    await callServer("app_launch_desktop_sprite", {
      lang: state.lang,
      theme: spriteTheme === "spatial" || spriteTheme === "swiss" ? spriteTheme : spriteTheme,
    });
    showToast(t("statusSprite"));
  }
});

document.addEventListener("input", (ev) => {
  const vsRng = ev.target.closest("[data-vs-range]");
  if (vsRng) {
    const specKey = vsRng.dataset.vsRange;
    const val = Number(vsRng.value);
    if (!state.visualSpecState[specKey]) state.visualSpecState[specKey] = {};
    state.visualSpecState[specKey].sliderVal = val;
    const cachedSpec = state.visualSpecCache[specKey];
    const studio = vsRng.closest(".vis-studio");
    if (studio && cachedSpec) {
      const stageWrap = studio.querySelector(`[data-vs-slider-stage]`);
      const readout = studio.querySelector(`[data-vs-readout]`);
      if (stageWrap) stageWrap.innerHTML = renderSliderLabStageHtml(cachedSpec, val);
      if (readout) readout.textContent = `${formatSliderVal(val, cachedSpec.step)}${cachedSpec.unit}`;
    } else {
      render();
    }
    return;
  }
  const rng = ev.target.closest("[data-demo-range]");
  if (rng) {
    state.demoState[rng.dataset.demoRange] = Number(rng.value);
    render();
    return;
  }
  if (ev.target.id === "vocab-search") {
    state.vocabSearch = ev.target.value;
    render();
  } else if (ev.target.id === "composer-goal") {
    state.composerGoal = ev.target.value;
    state.composerLoadedComboId = "";
  } else if (ev.target.id === "combo-save-name") {
    state.composerSaveName = ev.target.value;
  } else if (ev.target.id === "recipe-search") {
    state.recipeSearch = ev.target.value;
    render();
  } else if (ev.target.id === "atlas-search") {
    state.atlasQuery = ev.target.value;
    if (state.atlasSearchTimer) clearTimeout(state.atlasSearchTimer);
    state.atlasSearchTimer = setTimeout(() => {
      loadAtlas(state.atlasQuery, state.atlasGroup);
    }, 180);
  }
});

document.addEventListener("change", async (ev) => {
  if (ev.target.id === "lang-select") {
    state.lang = ev.target.value;
    state.langSource = "explicit";
    state.langInitialized = true;
    if (state.composerLoadedComboId) {
      const allCombos = [
        ...(Array.isArray(state.data.starter_combos) && state.data.starter_combos.length ? state.data.starter_combos : FALLBACK_STARTER_COMBOS),
        ...(Array.isArray(state.data.combos) ? state.data.combos : []),
      ];
      const hitCombo = allCombos.find((c) => c.id === state.composerLoadedComboId);
      if (hitCombo && hitCombo.goal_template && typeof hitCombo.goal_template === "object") {
        state.composerGoal = pickLocalized(hitCombo.goal_template, state.lang) || state.composerGoal;
      }
    }
    applyResolvedTheme();
    render();
    try {
      await callServer("app_save_ui_prefs", { lang: state.lang });
    } catch {
      // Ignore if offline preview
    }
    await refreshState({ includeRecipes: true });
    await loadAtlas(state.atlasQuery, state.atlasGroup);
    if (state.composerCompiled && state.composerSelectedIds.length) {
      try {
        const res = await callServer("app_compose_spell", {
          term_ids: state.composerSelectedIds,
          goal: state.composerGoal,
          lang: state.lang,
        });
        if (res?.prompt) {
          state.composerCompiled = String(res.prompt);
          render();
        }
      } catch {
        // Keep last compiled prompt quietly
      }
    }
  } else if (ev.target.id === "obs-vault-select") {
    const inp = document.getElementById("obs-vault-input");
    if (inp) inp.value = ev.target.value;
  } else if (ev.target.id === "obs-autosync-chk") {
    const vaultPath = document.getElementById("obs-vault-input")?.value?.trim() || "";
    const folder = document.getElementById("obs-folder-input")?.value?.trim() || "Speak-to-Learn";
    const includeStarter = Boolean(document.getElementById("obs-starter-chk")?.checked);
    const res = await callServer("app_save_obsidian_prefs", {
      auto_sync: Boolean(ev.target.checked),
      vault_path: vaultPath,
      folder,
      include_starter_pack: includeStarter,
      lang: state.lang,
    });
    if (res.obsidian_prefs) state.data.obsidian_prefs = res.obsidian_prefs;
    showToast(t("statusSaved"));
  }
});

document.addEventListener("keydown", async (ev) => {
  const active = document.activeElement;
  const tag = (active?.tagName || "").toLowerCase();

  // Roving arrow keyboard support for bookmark role="tablist"
  if (active?.getAttribute("role") === "tab" && active.dataset.tab) {
    const idx = VALID_TABS.indexOf(active.dataset.tab);
    let nextIdx = -1;
    if (ev.key === "ArrowRight" || ev.key === "ArrowDown") nextIdx = (idx + 1) % VALID_TABS.length;
    else if (ev.key === "ArrowLeft" || ev.key === "ArrowUp") nextIdx = (idx - 1 + VALID_TABS.length) % VALID_TABS.length;
    else if (ev.key === "Home") nextIdx = 0;
    else if (ev.key === "End") nextIdx = VALID_TABS.length - 1;
    if (nextIdx >= 0) {
      ev.preventDefault();
      state.activeTab = VALID_TABS[nextIdx];
      render();
      document.getElementById(`bm-${state.activeTab}`)?.focus();
      if (state.activeTab === "atlas" && !state.atlasLoadedOnce) await loadAtlas(state.atlasQuery, state.atlasGroup);
      else if (state.activeTab === "recipes" && !state.data.starter_recipes.length) await refreshState({ includeRecipes: true });
      return;
    }
  }

  if (tag === "input" || tag === "textarea" || tag === "select") return;

  if (!state.coverOpen && (ev.key === "Enter" || ev.key === " ")) {
    ev.preventDefault();
    state.coverOpen = true;
    render();
    return;
  }

  if (state.activeTab === "quiz") {
    const deck = getQuizDeck();
    if (!deck.length) return;
    if (ev.code === "Space") {
      ev.preventDefault();
      state.quizRevealed = !state.quizRevealed;
      render();
    } else if (["1", "2", "3"].includes(ev.key) && state.quizRevealed) {
      const qMap = { "1": "again", "2": "good", "3": "easy" };
      const quality = qMap[ev.key];
      const e = deck[state.quizIndex % deck.length];
      const sc = await callServer("app_review_srs", { id: e.id, quality, lang: state.lang });
      mergePayload(sc);
      state.quizStreak = quality === "again" ? 0 : state.quizStreak + 1;
      state.quizRevealed = false;
      state.quizIndex += 1;
      render();
    }
  } else if (state.activeTab === "coach") {
    const allItems = getAlbumItems();
    const pos = allItems.findIndex((i) => i.key === state.selectedAlbumKey);
    if (ev.key === "ArrowLeft" && pos > 0) {
      state.selectedAlbumKey = allItems[pos - 1].key;
      render();
    } else if (ev.key === "ArrowRight" && pos >= 0 && pos < allItems.length - 1) {
      state.selectedAlbumKey = allItems[pos + 1].key;
      render();
    }
  }
});

// Register ALL MCP App handlers BEFORE app.connect() so zero notifications are missed
app.ontoolinput = ({ arguments: args }) => {
  if (args?.view && VALID_TABS.includes(args.view)) {
    state.activeTab = args.view;
    state.coverOpen = true;
  }
  if (args?.lang && I18N[args.lang]) {
    state.lang = args.lang;
    state.langSource = "explicit";
    state.langInitialized = true;
    applyResolvedTheme();
  }
  render();
};

app.ontoolresult = async (result) => {
  if (result?.structuredContent) {
    mergePayload(result.structuredContent, { focusTerm: true, fromToolResult: true });
    render();
    if (result.structuredContent.lang && result.structuredContent.lang !== state.lang) {
      await refreshState({ includeRecipes: true });
    }
    if (state.activeTab === "atlas" && !state.atlasLoadedOnce) {
      loadAtlas(state.atlasQuery, state.atlasGroup);
    }
  }
};

app.onhostcontextchanged = (ctx) => {
  if (ctx?.theme) {
    state.hostTheme = ctx.theme;
    applyDocumentTheme(ctx.theme);
    applyResolvedTheme();
  }
  if (ctx?.styles?.variables) {
    applyHostStyleVariables(ctx.styles.variables);
  }
  if (ctx?.locale && (state.langSource === "browser" || state.langSource === "host")) {
    const detected = detectLocaleLang(ctx.locale);
    state.langSource = "host";
    if (detected !== state.lang) {
      state.lang = detected;
      applyResolvedTheme();
      refreshState({ includeRecipes: true });
      if (state.atlasLoadedOnce) loadAtlas(state.atlasQuery, state.atlasGroup);
    }
  }
  render();
};

async function boot() {
  applyResolvedTheme();
  render();
  try {
    await app.connect();
    state.connected = true;
    const ctx = app.getHostContext();
    const caps = app.getHostCapabilities() || {};
    state.caps = {
      message: Boolean(caps.message),
      updateModelContext: Boolean(caps.updateModelContext),
      serverTools: caps.serverTools !== false,
    };
    if (ctx?.theme) {
      state.hostTheme = ctx.theme;
      applyDocumentTheme(ctx.theme);
      applyResolvedTheme();
    }
    if (ctx?.styles?.variables) {
      applyHostStyleVariables(ctx.styles.variables);
    }
    if (ctx?.locale && state.langSource === "browser") {
      state.lang = detectLocaleLang(ctx.locale);
      state.langSource = "host";
      applyResolvedTheme();
    }
    await refreshState({ includeRecipes: true, probePrefs: true });
    if (state.activeTab === "atlas") {
      await loadAtlas(state.atlasQuery, state.atlasGroup);
    }
    document.addEventListener("visibilitychange", () => {
      if (document.visibilityState === "visible") {
        refreshState({ includeRecipes: false });
      }
    });
    setInterval(() => {
      if (document.visibilityState !== "hidden") {
        refreshState({ includeRecipes: false });
      }
    }, 2500);
  } catch (err) {
    showToast(`MCP connect: ${err?.message || err}`);
  }
}

boot();
