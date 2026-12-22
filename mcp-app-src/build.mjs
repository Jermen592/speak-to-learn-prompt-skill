import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import * as esbuild from "esbuild";

const buildDir = path.dirname(fileURLToPath(import.meta.url));
const entry = path.join(buildDir, "app.mjs");
const outHtml = path.resolve(buildDir, "..", "ui", "mcp_app.html");

const result = await esbuild.build({
  entryPoints: [entry],
  bundle: true,
  minify: true,
  format: "iife",
  target: ["es2022"],
  write: false,
  platform: "browser",
});

const jsBundle = result.outputFiles[0].text.replace(/<\/script/gi, "<\\/script");

const css = `:root{
  color-scheme:light dark;
  --spring-easing:linear(0,0.14 8%,0.48 18%,0.88 30%,1.12 42%,1.04 56%,0.98 70%,1.01 84%,1);
  --stamp-easing:linear(0,0.35 12%,1.18 28%,0.94 46%,1.04 66%,1);
  --font-sans:"Segoe UI Variable Text","Noto Sans TC","PingFang HK","Microsoft JhengHei UI",system-ui,-apple-system,sans-serif;
  --font-serif:"Noto Serif TC","Songti TC","PMingLiU",Georgia,Cambria,"Times New Roman",serif;
  --font-mono:"Cascadia Mono","JetBrains Mono","Cascadia Code",ui-monospace,Consolas,monospace;
}

/* Theme 1: Storybook Day (Warm Parchment Leather Grimoire) */
[data-theme="storybook-day"]{
  color-scheme:light;
  --desk-bg:#D5C2A5;
  --desk-grain:rgba(94,51,32,.075);
  --leather:#5B3120;
  --leather-dark:#3B1E12;
  --leather-hi:#7B452E;
  --gold:#DFB152;
  --gold-deep:#9A670E;
  --gold-soft:#FDF2CF;
  --paper:#FAF4E6;
  --paper-edge:#E5D9BF;
  --paper-alt:#F1E7D2;
  --gutter-shadow:rgba(74,44,24,.20);
  --ink:#221E1A;
  --ink-muted:#574D43;
  --border:#3B2D22;
  --border-soft:#D0C0A2;
  --accent:#0F766E;
  --accent-ink:#FFFFFF;
  --accent-soft:#DCF2EE;
  --warm:#B0431E;
  --warm-soft:#FCE8DE;
  --ok:#047857;
  --ok-soft:#D1FAE5;
  --warn:#B45309;
  --danger:#B91C1C;
  --code-bg:#1F2433;
  --code-fg:#F5F2EA;
  --focus:#0F766E;
  --cta-bg:#0F766E;
  --cta-ink:#FFFFFF;
  --shadow:4px 4px 0 #3B1E12;
  --book-shadow:0 16px 36px rgba(45,25,12,.32),0 6px 0 #3B1E12;
  --bm-grimoire:#B84A24;
  --bm-composer:#9A3412;
  --bm-dna:#1D4ED8;
  --bm-atlas:#0F766E;
  --bm-quiz:#B97A0C;
  --bm-vocab:#2B59A2;
  --bm-recipes:#6D3B8E;
  --bm-obsidian:#4B3F72;
  --pixel-border:2px;
  --radius:0px;
}

/* Theme 2: Storybook Night (Midnight Library Low-Glare Tome) */
[data-theme="storybook-night"]{
  color-scheme:dark;
  --desk-bg:#0D111C;
  --desk-grain:rgba(148,163,210,.045);
  --leather:#242B42;
  --leather-dark:#141928;
  --leather-hi:#353F60;
  --gold:#F2C96B;
  --gold-deep:#D4A138;
  --gold-soft:#312816;
  --paper:#1B2132;
  --paper-edge:#283047;
  --paper-alt:#232B40;
  --gutter-shadow:rgba(4,7,15,.58);
  --ink:#F3EDE0;
  --ink-muted:#B6BFD2;
  --border:#607094;
  --border-soft:#323C58;
  --accent:#5EEAD4;
  --accent-ink:#0B191B;
  --accent-soft:#123234;
  --warm:#F5A270;
  --warm-soft:#3A241C;
  --ok:#34D399;
  --ok-soft:#0F3328;
  --warn:#FBBF24;
  --danger:#FB7185;
  --code-bg:#0E121E;
  --code-fg:#EBF4F2;
  --focus:#5EEAD4;
  --cta-bg:#5EEAD4;
  --cta-ink:#091B1E;
  --shadow:4px 4px 0 #0B0F1A;
  --book-shadow:0 18px 44px rgba(0,0,0,.62),0 6px 0 #0E121F;
  --bm-grimoire:#C45834;
  --bm-composer:#C2410C;
  --bm-dna:#3B82F6;
  --bm-atlas:#0F766E;
  --bm-quiz:#C28212;
  --bm-vocab:#3267BA;
  --bm-recipes:#7E48A3;
  --bm-obsidian:#5F4F96;
  --pixel-border:2px;
  --radius:0px;
}

/* Theme 3: Storybook Minimal (Crisp Paper, Low Ornament) */
[data-theme="storybook-minimal"]{
  color-scheme:light;
  --desk-bg:#EDEBE6;
  --desk-grain:transparent;
  --leather:#3A3733;
  --leather-dark:#22201D;
  --leather-hi:#504B45;
  --gold:#C59B43;
  --gold-deep:#826119;
  --gold-soft:#F7F1E1;
  --paper:#FFFFFF;
  --paper-edge:#E7E3DC;
  --paper-alt:#F7F5F0;
  --gutter-shadow:rgba(34,32,29,.08);
  --ink:#1D1B18;
  --ink-muted:#57524B;
  --border:#CFC9BF;
  --border-soft:#E4DFD6;
  --accent:#0F766E;
  --accent-ink:#FFFFFF;
  --accent-soft:#E6F4F2;
  --warm:#B0431E;
  --warm-soft:#FDF0EB;
  --ok:#047857;
  --ok-soft:#E6F6F0;
  --warn:#B45309;
  --danger:#B91C1C;
  --code-bg:#1D1F24;
  --code-fg:#F3F4F6;
  --focus:#0F766E;
  --cta-bg:#1D1B18;
  --cta-ink:#FFFFFF;
  --shadow:0 2px 10px rgba(29,27,24,.07);
  --book-shadow:0 8px 24px rgba(29,27,24,.10);
  --bm-grimoire:#A94A2A;
  --bm-composer:#8A3418;
  --bm-dna:#2563EB;
  --bm-atlas:#0F766E;
  --bm-quiz:#A67418;
  --bm-vocab:#2C5599;
  --bm-recipes:#633B82;
  --bm-obsidian:#4B3F72;
  --pixel-border:1px;
  --radius:6px;
}

/* Theme 4: Spatial (Preserved V7.0 Dark Glass) */
[data-theme="spatial"]{
  color-scheme:dark;
  --desk-bg:#0A0F1C;
  --desk-grain:rgba(45,212,191,.03);
  --leather:#101829;
  --leather-dark:#070B14;
  --leather-hi:#1B263E;
  --gold:#5EEAD4;
  --gold-deep:#2DD4BF;
  --gold-soft:rgba(45,212,191,.12);
  --paper:rgba(16,24,40,.92);
  --paper-edge:rgba(20,30,50,.88);
  --paper-alt:rgba(11,17,30,.9);
  --gutter-shadow:rgba(2,6,23,.55);
  --ink:#F1F5F9;
  --ink-muted:#94A3B8;
  --border:rgba(148,163,184,.26);
  --border-soft:rgba(148,163,184,.16);
  --accent:#2DD4BF;
  --accent-ink:#042F2E;
  --accent-soft:rgba(45,212,191,.14);
  --warm:#FBBF24;
  --warm-soft:rgba(251,191,36,.12);
  --ok:#34D399;
  --ok-soft:rgba(52,211,153,.14);
  --warn:#FBBF24;
  --danger:#FB7185;
  --code-bg:#090E1A;
  --code-fg:#E2F8F5;
  --focus:#2DD4BF;
  --cta-bg:#F8FAFC;
  --cta-ink:#09090B;
  --shadow:0 12px 28px rgba(2,6,23,.45);
  --book-shadow:0 16px 40px rgba(2,6,23,.55);
  --bm-grimoire:#0F766E;
  --bm-composer:#EA580C;
  --bm-dna:#2563EB;
  --bm-atlas:#0284C7;
  --bm-quiz:#B45309;
  --bm-vocab:#4338CA;
  --bm-recipes:#7E22CE;
  --bm-obsidian:#475569;
  --pixel-border:1px;
  --radius:12px;
}

/* Theme 5: Swiss (Preserved V7.0 Minimal Light) */
[data-theme="swiss"]{
  color-scheme:light;
  --desk-bg:#F4F5F7;
  --desk-grain:transparent;
  --leather:#09090B;
  --leather-dark:#000000;
  --leather-hi:#27272A;
  --gold:#0052FF;
  --gold-deep:#0041CC;
  --gold-soft:#EEF4FF;
  --paper:#FFFFFF;
  --paper-edge:#F1F5F9;
  --paper-alt:#F8FAFC;
  --gutter-shadow:rgba(15,23,42,.08);
  --ink:#09090B;
  --ink-muted:#52525B;
  --border:#D4D4D8;
  --border-soft:#E4E4E7;
  --accent:#0052FF;
  --accent-ink:#FFFFFF;
  --accent-soft:#EFF6FF;
  --warm:#B45309;
  --warm-soft:#FEF3C7;
  --ok:#047857;
  --ok-soft:#ECFDF5;
  --warn:#B45309;
  --danger:#BE123C;
  --code-bg:#0F172A;
  --code-fg:#F8FAFC;
  --focus:#0052FF;
  --cta-bg:#09090B;
  --cta-ink:#FFFFFF;
  --shadow:0 4px 14px rgba(15,23,42,.08);
  --book-shadow:0 10px 28px rgba(15,23,42,.09);
  --bm-grimoire:#09090B;
  --bm-composer:#C2410C;
  --bm-dna:#1D4ED8;
  --bm-atlas:#0052FF;
  --bm-quiz:#B45309;
  --bm-vocab:#047857;
  --bm-recipes:#6D28D9;
  --bm-obsidian:#3F3F46;
  --pixel-border:1px;
  --radius:8px;
}

*{box-sizing:border-box}
html,body{margin:0;padding:0;min-height:100%;background-color:var(--desk-bg);color:var(--ink);font-family:var(--font-sans);font-size:15px;line-height:1.68;-webkit-font-smoothing:antialiased}
body{
  background-image:
    repeating-linear-gradient(90deg,transparent 0,transparent 48px,var(--desk-grain) 48px,var(--desk-grain) 50px);
}
button,input,select,textarea{font:inherit;color:inherit}
:where(a,button,input,select,textarea,summary,[tabindex]):focus-visible{
  outline:3px solid var(--focus);
  outline-offset:2px;
}

.pixel-font{font-family:var(--font-mono);letter-spacing:.04em;font-weight:700}
.story-serif{font-family:var(--font-serif);letter-spacing:.01em}
.pixel-art{image-rendering:pixelated;shape-rendering:crispEdges}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}

#app{display:flex;flex-direction:column;min-height:100vh}

/* Compact Single-Row Utility Header (< 12% viewport height) */
.utility-bar{
  position:sticky;
  top:0;
  z-index:40;
  background:var(--leather-dark);
  color:#FAF4E6;
  border-bottom:2px solid var(--gold-deep);
  padding:6px 10px;
}
.utility-inner{
  max-width:1120px;
  margin:0 auto;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:6px;
  min-height:34px;
}
.brand{display:flex;align-items:center;gap:7px;min-width:0}
.brand-title{font-weight:800;font-size:13.5px;letter-spacing:.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#FFF8E8}
.brand-badge{font-family:var(--font-mono);font-size:10px;font-weight:700;padding:1px 5px;background:var(--gold);color:#261607;margin-left:3px}
.live-dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:#64748B;flex:none}
.live-dot.live{background:#34D399}
.live-dot.idle{background:#FBBF24}
.util-actions{display:flex;align-items:center;gap:4px;flex:none}
.util-btn,.util-select{
  display:inline-flex;
  align-items:center;
  gap:4px;
  padding:4px 8px;
  border:2px solid rgba(223,177,82,.55);
  background:var(--leather);
  color:#FAF4E6;
  font-size:11.5px;
  font-weight:700;
  cursor:pointer;
  white-space:nowrap;
  border-radius:var(--radius);
  transition:background-color 140ms ease-out,border-color 140ms ease-out,transform 120ms ease-out;
}
.util-btn:hover,.util-select:hover{background:var(--leather-hi);border-color:var(--gold)}
.util-btn:active{transform:translateY(1px)}
.util-select option{background:var(--leather-dark);color:#FAF4E6}
.hide-xs{display:inline}
@media(max-width:460px){.hide-xs{display:none}}

/* Native Popover Settings (Modern Web Guidance) */
.settings-popover{
  margin:0;
  padding:14px;
  background:var(--paper);
  color:var(--ink);
  border:3px solid var(--border);
  box-shadow:5px 5px 0 var(--leather-dark);
  width:min(310px,92vw);
  border-radius:var(--radius);
}
.settings-popover:is(:popover-open,.\:popover-open){
  display:block;
  position:fixed;
  top:50px;
  right:12px;
  left:auto;
}
.pop-head{display:flex;align-items:center;justify-content:space-between;border-bottom:2px solid var(--border-soft);padding-bottom:6px;margin-bottom:10px;font-size:12px}
.pop-section{margin-bottom:10px;font-size:12.5px}
.pop-label{display:block;font-weight:700;font-size:11.5px;color:var(--ink-muted);margin-bottom:5px;text-transform:uppercase;letter-spacing:.04em}
.theme-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:5px}
.pop-privacy{background:var(--paper-alt);border:1px solid var(--border-soft);padding:8px;font-size:11.5px;color:var(--ink-muted);line-height:1.5}

/* Stage 1: Closed Leather Grimoire Cover (Optional Preview) */
.cover-stage{
  perspective:1400px;
  display:flex;
  justify-content:center;
  align-items:center;
  min-height:calc(100vh - 54px);
  padding:18px 12px 32px;
}
.closed-book{
  position:relative;
  width:min(440px,94vw);
  background:var(--leather);
  border:4px solid var(--leather-dark);
  border-left:18px solid var(--leather-dark);
  padding:22px 20px 20px 24px;
  color:#FAF3E3;
  box-shadow:8px 0 0 var(--paper-edge),12px 0 0 #BFA98A,16px 0 0 var(--paper-edge),20px 0 0 var(--leather-dark),0 20px 42px rgba(20,12,6,.48);
  cursor:pointer;
  transform-origin:left center;
  border-radius:var(--radius);
}
.cover-inner-frame{
  border:2px solid var(--gold);
  padding:20px 16px;
  background:radial-gradient(circle at 50% 35%,var(--leather-hi),var(--leather) 75%);
  position:relative;
  text-align:center;
}
.corner{position:absolute;width:12px;height:12px;border:3px solid var(--gold);pointer-events:none}
.corner-tl{top:6px;left:6px;border-right:0;border-bottom:0}
.corner-tr{top:6px;right:6px;border-left:0;border-bottom:0}
.corner-bl{bottom:6px;left:6px;border-right:0;border-top:0}
.corner-br{bottom:6px;right:6px;border-left:0;border-top:0}
.cover-kicker{font-family:var(--font-mono);font-size:10.5px;letter-spacing:.16em;color:var(--gold);margin-bottom:6px}
.cover-title{font-family:var(--font-serif);font-size:24px;font-weight:700;margin:8px 0 4px;color:#FFF6DE}
.cover-sub{font-family:var(--font-mono);font-size:11px;color:var(--gold);margin:0 0 14px}
.cover-stats{display:inline-flex;flex-wrap:wrap;justify-content:center;gap:6px 10px;padding:6px 12px;background:rgba(20,10,6,.52);border:1px solid var(--gold);font-size:12px;color:#FBF2DE;margin-bottom:16px}
.cover-note{font-size:12px;color:#E8D8BC;margin:12px 0 0;line-height:1.55}

/* Stage 2: Open Book Spread Frame */
.book-stage{padding:10px 8px 26px;flex:1}
.open-book-shell{
  max-width:1120px;
  margin:0 auto;
  display:flex;
  flex-direction:column;
  gap:0;
}

/* Physical Colored Bookmark Tabs (Single-Row Accessible Tablist) */
.bookmark-rail{
  display:flex;
  flex-direction:row;
  overflow-x:auto;
  scrollbar-width:none;
  gap:4px;
  padding:0 4px;
  z-index:10;
}
.bookmark-rail::-webkit-scrollbar{display:none}
.bookmark-tab{
  flex:none;
  display:inline-flex;
  align-items:center;
  gap:5px;
  padding:7px 11px;
  border:2px solid var(--leather-dark);
  border-bottom:0;
  color:#FFFFFF;
  font-size:12px;
  font-weight:800;
  cursor:pointer;
  white-space:nowrap;
  border-radius:var(--radius) var(--radius) 0 0;
  opacity:.86;
  transform:translateY(2px);
  transition:transform 140ms ease-out,opacity 140ms ease-out,filter 140ms ease-out;
}
.bookmark-tab:hover{opacity:1;filter:brightness(1.06)}
.bookmark-tab[aria-selected="true"]{
  opacity:1;
  transform:translateY(0);
  border-width:3px;
  border-bottom:4px solid var(--gold);
  box-shadow:0 -2px 0 var(--gold);
}
.bm-grimoire{background:var(--bm-grimoire)}
.bm-composer{background:var(--bm-composer)}
.bm-dna{background:var(--bm-dna)}
.bm-atlas{background:var(--bm-atlas)}
.bm-quiz{background:var(--bm-quiz);color:#FFFDF7}
.bm-vocab{background:var(--bm-vocab)}
.bm-recipes{background:var(--bm-recipes)}
.bm-obsidian{background:var(--bm-obsidian)}
.tab-shape{font-size:11px;opacity:.9}

/* Leather Hardcover Board */
.book-board{
  background:var(--leather);
  border:3px solid var(--leather-dark);
  padding:7px 7px 10px;
  box-shadow:var(--book-shadow);
  border-radius:var(--radius);
  min-width:0;
}

/* RPG Top Ribbon inside Leather Board */
.rpg-bar{
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  justify-content:space-between;
  gap:6px 12px;
  padding:2px 6px 7px;
  color:#FAF4E6;
  font-size:11.5px;
}
.rpg-left,.rpg-right{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px}
.xp-wrap{display:inline-flex;align-items:center;gap:6px}
.xp-track{width:88px;height:9px;background:#1A110C;border:1px solid var(--gold);padding:1px}
.xp-fill{height:100%;background:var(--gold);transition:width 280ms ease-out}
.rpg-level{color:var(--gold);font-family:var(--font-mono);font-weight:700;font-size:11.5px}
.rpg-stat{font-weight:700;font-size:11.5px;white-space:nowrap}

/* Stacked Paper Edges Frame */
.paper-pages-frame{
  background:var(--paper-edge);
  padding:0 5px 5px;
  border:var(--pixel-border) solid var(--border);
  background-image:repeating-linear-gradient(90deg,var(--paper-edge) 0,var(--paper-edge) 2px,rgba(55,36,18,.14) 2px,rgba(55,36,18,.14) 3px);
  border-radius:var(--radius);
  position:relative;
}

/* Two-Page Open Spread with Stitched Center Spine Gutter */
.book-spread{
  background:var(--paper);
  border:var(--pixel-border) solid var(--border);
  position:relative;
  display:grid;
  grid-template-columns:1fr;
  border-radius:var(--radius);
}
.book-spread.single-page{grid-template-columns:1fr}
.spine-stitches{display:none}
@media(min-width:780px){
  .book-spread.two-page{
    grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);
    min-height:500px;
  }
  .book-spread.two-page::after{
    content:"";
    position:absolute;
    top:0;bottom:0;
    left:46.51%;
    width:28px;
    transform:translateX(-50%);
    background:linear-gradient(90deg,transparent 0%,var(--gutter-shadow) 42%,rgba(28,18,10,.30) 50%,var(--gutter-shadow) 58%,transparent 100%);
    pointer-events:none;
    z-index:2;
  }
  .book-spread.two-page .spine-stitches{
    display:block;
    position:absolute;
    top:20px;bottom:20px;
    left:46.51%;
    width:4px;
    transform:translateX(-50%);
    background:repeating-linear-gradient(180deg,var(--gold-deep) 0,var(--gold-deep) 8px,transparent 8px,transparent 30px);
    opacity:.72;
    pointer-events:none;
    z-index:3;
  }
  .book-spread.two-page .page-left{padding-right:24px}
  .book-spread.two-page .page-right{padding-left:24px}
}
@media(max-width:779px){
  .book-spread.two-page .page-left{border-bottom:2px dashed var(--border-soft)}
}

.book-page{
  padding:14px 14px 16px;
  display:flex;
  flex-direction:column;
  gap:12px;
  min-width:0;
}
.page-header-row{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  border-bottom:2px solid var(--border-soft);
  padding-bottom:6px;
  font-size:11.5px;
  color:var(--ink-muted);
}
.page-num{font-family:var(--font-mono);font-weight:700;letter-spacing:.03em}
.page-tag{font-weight:800;color:var(--accent);font-size:11px;white-space:nowrap}

/* Crisp Pixel Buttons */
.px-btn{
  display:inline-flex;
  align-items:center;
  justify-content:center;
  gap:5px;
  padding:6px 11px;
  border:var(--pixel-border) solid var(--border);
  background:var(--paper);
  color:var(--ink);
  font-size:12.5px;
  font-weight:700;
  cursor:pointer;
  box-shadow:2px 2px 0 var(--border);
  border-radius:var(--radius);
  text-decoration:none;
  transition:transform 120ms ease-out,box-shadow 120ms ease-out,background-color 120ms ease-out;
}
.px-btn:hover:not(:disabled){background:var(--paper-alt);transform:translate(-1px,-1px);box-shadow:3px 3px 0 var(--border)}
.px-btn:active:not(:disabled){transform:translate(1px,1px);box-shadow:0 0 0 var(--border)}
.px-btn:disabled{opacity:.4;cursor:not-allowed}
.px-btn.sm{padding:4px 8px;font-size:11.5px}
.px-btn.xs{padding:3px 7px;font-size:11px;box-shadow:1px 1px 0 var(--border)}
.px-btn.lg{padding:10px 14px;font-size:14px}
.px-btn.full{width:100%}
.px-btn.primary{background:var(--cta-bg);color:var(--cta-ink)}
.px-btn.primary:hover:not(:disabled){filter:brightness(1.08);background:var(--cta-bg)}
.px-btn.accent{background:var(--accent);color:var(--accent-ink)}
.px-btn.accent:hover:not(:disabled){filter:brightness(1.08);background:var(--accent)}
.px-btn.gold{background:var(--gold);color:#261607;border-color:#3B240B;box-shadow:2px 2px 0 #3B240B}
.px-btn.gold:hover:not(:disabled){filter:brightness(1.06);background:var(--gold)}
.px-btn.ok-solid{background:var(--ok);color:#FFFFFF;border-color:var(--border)}
[data-theme="storybook-night"] .px-btn.ok-solid,[data-theme="spatial"] .px-btn.ok-solid{color:#05221B}
.px-btn.danger-ghost{color:var(--danger);background:transparent;border-color:var(--border-soft);box-shadow:none}
.px-btn.active{background:var(--accent);color:var(--accent-ink);border-color:var(--border)}
.flex1{flex:1}

/* Search & Filter Inputs */
.search-input,.field-input{
  width:100%;
  padding:8px 10px;
  border:var(--pixel-border) solid var(--border);
  background:var(--paper-alt);
  color:var(--ink);
  font-size:13.5px;
  border-radius:var(--radius);
}
.search-input:focus,.field-input:focus{border-color:var(--accent);background:var(--paper)}
.pill-row{display:flex;flex-wrap:wrap;gap:5px}

/* Collectible Album Grid */
.album-grid{
  display:grid;
  grid-template-columns:repeat(2,minmax(0,1fr));
  gap:8px;
  align-content:start;
}
@media(max-width:410px){.album-grid{grid-template-columns:1fr}}
.album-card{
  text-align:left;
  padding:9px;
  border:var(--pixel-border) solid var(--border);
  background:var(--paper-alt);
  color:var(--ink);
  cursor:pointer;
  display:flex;
  flex-direction:column;
  gap:5px;
  border-radius:var(--radius);
  min-width:0;
  transition:transform 130ms ease-out,box-shadow 130ms ease-out,border-color 130ms ease-out;
}
.album-card:hover{transform:translate(-1px,-1px);box-shadow:3px 3px 0 var(--border)}
.album-card.selected{background:var(--paper);border:3px solid var(--accent);box-shadow:3px 3px 0 var(--border)}
.album-card.locked{
  border-style:dashed;
  background:repeating-linear-gradient(-45deg,var(--paper-alt),var(--paper-alt) 8px,var(--paper-edge) 8px,var(--paper-edge) 10px);
}
.album-meta{display:flex;align-items:center;justify-content:space-between;gap:4px;font-family:var(--font-mono);font-size:10px;color:var(--gold-deep)}
.album-body{display:flex;align-items:center;gap:8px;min-width:0}
.album-title{font-weight:800;font-size:12.5px;line-height:1.3;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.album-sub{font-size:11px;color:var(--ink-muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.rarity-tag{font-family:var(--font-mono);font-size:10px;font-weight:700;padding:1px 6px;background:var(--gold-soft);border:1px solid var(--gold-deep);color:var(--gold-deep)}

/* Ink Stamp Seal */
.ink-stamp{
  display:inline-flex;
  align-items:center;
  gap:4px;
  padding:2px 8px;
  border:2px solid var(--accent);
  color:var(--accent);
  font-family:var(--font-mono);
  font-size:10.5px;
  font-weight:800;
  transform:rotate(-6deg);
}

/* Reading-First Spell Detail Page (Right Page) */
.spell-hero{display:flex;align-items:flex-start;gap:11px}
.relic-frame{padding:7px;background:var(--paper-alt);border:var(--pixel-border) solid var(--border);flex:none;display:grid;place-items:center}
.spell-kicker{display:flex;flex-wrap:wrap;align-items:center;gap:5px 7px;margin-bottom:4px;font-family:var(--font-mono);font-size:10.5px}
.spell-title{font-family:var(--font-serif);font-size:20px;font-weight:700;line-height:1.3;margin:0;color:var(--ink)}
.spell-sub{font-family:var(--font-mono);font-size:11.5px;color:var(--accent);margin-top:2px;font-weight:700}
.spoken-box{
  padding:10px 12px;
  background:var(--warm-soft);
  border:var(--pixel-border) solid var(--warm);
  border-radius:var(--radius);
}
.box-label{display:block;font-family:var(--font-mono);font-size:10.5px;font-weight:700;letter-spacing:.04em;color:var(--warm);margin-bottom:3px;text-transform:uppercase}
.box-label.accent{color:var(--accent)}
.spoken-box p{margin:0;font-family:var(--font-serif);font-size:15px;line-height:1.65;color:var(--ink)}
.prompt-box{
  padding:11px 12px;
  background:var(--code-bg);
  color:var(--code-fg);
  border:var(--pixel-border) solid var(--border);
  border-radius:var(--radius);
}
.prompt-box code,.mini-code{
  display:block;
  font-family:var(--font-mono);
  font-size:12.5px;
  line-height:1.6;
  white-space:pre-wrap;
  word-break:break-word;
}
.mini-code{background:var(--code-bg);color:var(--code-fg);padding:8px 10px;border:1px solid var(--border);margin:4px 0}
.reading-copy{margin:0;font-size:15px;line-height:1.72;color:var(--ink);max-width:65ch}
.reading-muted{margin:0;font-size:13.5px;line-height:1.65;color:var(--ink-muted)}
.action-row{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.page-footer{margin-top:auto;padding-top:10px;border-top:2px solid var(--border-soft);display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:12px}

/* Collapsible <details> notes (Modern Web Guidance) */
details.note-box{
  background:var(--paper-alt);
  border:1px solid var(--border-soft);
  padding:8px 10px;
  font-size:13px;
  border-radius:var(--radius);
}
details.note-box > summary{list-style:none;cursor:pointer;font-weight:700;display:flex;align-items:center;justify-content:space-between;gap:8px}
details.note-box > summary::-webkit-details-marker{display:none}
details.note-box .chev{display:inline-block;transition:transform 140ms ease-out}
details.note-box[open] .chev{transform:rotate(90deg)}
details.note-box .note-body{margin-top:6px;color:var(--ink-muted);line-height:1.6}

/* Interactive Micro-Labs (All V7.0 Labs Preserved) */
.lab-box{background:var(--paper-alt);border:var(--pixel-border) solid var(--border);padding:11px;border-radius:var(--radius)}
.lab-head{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px;font-size:11.5px;font-weight:800;color:var(--ink-muted)}
.chip{display:inline-flex;align-items:center;gap:4px;font-size:10.5px;font-weight:700;padding:2px 7px;background:var(--paper);border:1px solid var(--border-soft);color:var(--ink-muted);border-radius:var(--radius)}
.chip.ok{color:var(--ok);background:var(--ok-soft);border-color:var(--ok)}
.chip.accent{color:var(--accent);background:var(--accent-soft);border-color:var(--accent)}
.seg-row{display:flex;gap:4px;margin-bottom:8px}
.seg{flex:1;padding:5px 7px;border:1px solid var(--border);background:var(--paper);color:var(--ink-muted);font-size:11.5px;font-weight:700;cursor:pointer;border-radius:var(--radius)}
.seg.active{background:var(--accent);color:var(--accent-ink);border-color:var(--border)}
.ba-grid{display:grid;gap:8px;grid-template-columns:1fr}
.ba-grid.split{grid-template-columns:1fr 1fr}
@media(max-width:440px){.ba-grid.split{grid-template-columns:1fr}}
.ba-col{background:var(--paper);border:1px solid var(--border-soft);padding:8px;font-size:12.5px}
.ba-col.bad{border-left:4px solid var(--danger)}
.ba-col.good{border-left:4px solid var(--ok)}
.ba-col small{display:block;font-size:10px;font-weight:800;color:var(--ink-muted);margin-bottom:3px;text-transform:uppercase}
.ba-col p{margin:0}
.glass-stage{position:relative;height:90px;overflow:hidden;background:linear-gradient(135deg,#0EA5E9,#6366F1,#14B8A6);display:flex;align-items:center;justify-content:center;margin-bottom:8px;border:1px solid var(--border)}
.glass-orb{position:absolute;width:60px;height:60px;border-radius:50%;filter:blur(4px)}
.orb-a{background:#F472B6;top:-12px;left:18px}
.orb-b{background:#FACC15;bottom:-14px;right:24px}
.glass-card{position:relative;z-index:1;padding:8px 12px;border:1px solid rgba(255,255,255,.45);color:#FFFFFF;text-align:center;text-shadow:0 1px 2px rgba(0,0,0,.4)}
.glass-card strong{display:block;font-size:12px}
.glass-card span{font-size:10.5px}
.lab-sliders{display:flex;flex-direction:column;gap:6px}
.lab-sliders label{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:12px;color:var(--ink-muted)}
.lab-sliders input[type=range]{flex:1;accent-color:var(--accent)}
.bar-track{flex:1;height:8px;background:var(--paper);border:1px solid var(--border-soft);overflow:hidden}
.bar-track.tall{height:12px;margin:6px 0}
.bar-fill{height:100%;background:var(--accent);transition:width 200ms ease-out}
.bar-fill.alt{background:#3B82F6}
.bar-fill.warn{background:var(--warn)}
.bar-fill.danger{background:var(--danger)}
.prob-bars{display:flex;flex-direction:column;gap:5px;margin-top:6px}
.prob-row{display:grid;grid-template-columns:62px 1fr 38px;align-items:center;gap:6px;font-size:11.5px}
.ws-preview{border:2px dashed var(--accent);background:var(--paper);display:flex;flex-direction:column;margin-bottom:8px}
.debounce-row{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.metric-pill{background:var(--paper);border:1px solid var(--border-soft);padding:5px 9px;font-size:11.5px;display:flex;gap:6px;align-items:center}
.metric-pill.danger strong{color:var(--danger)}
.metric-pill.ok strong{color:var(--ok)}
.demo-quote,.demo-pre{margin:0;padding:9px 10px;background:var(--paper);border:1px solid var(--border-soft);font-size:12.5px;white-space:pre-wrap}

/* Atlas List & Detail Cards */
.atlas-list{display:flex;flex-direction:column;gap:6px;max-height:390px;overflow-y:auto;padding-right:2px}
.atlas-row{
  width:100%;
  text-align:left;
  padding:9px 10px;
  border:var(--pixel-border) solid var(--border-soft);
  background:var(--paper-alt);
  color:var(--ink);
  cursor:pointer;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  border-radius:var(--radius);
}
.atlas-row:hover{border-color:var(--border)}
.atlas-row.active{border-color:var(--accent);background:var(--accent-soft);border-width:2px}
.atlas-row-title{font-weight:800;font-size:13px;display:block}
.atlas-row-sub{font-size:11px;color:var(--ink-muted)}
.atlas-term-card{
  padding:10px 11px;
  background:var(--paper-alt);
  border:1px solid var(--border-soft);
  border-left:4px solid var(--accent);
  display:flex;
  flex-direction:column;
  gap:5px;
}
.source-box{
  padding:10px 12px;
  background:var(--accent-soft);
  border:var(--pixel-border) solid var(--accent);
  font-size:13px;
  line-height:1.6;
}
.discovery-pre{
  margin:0;
  padding:10px 11px;
  background:var(--code-bg);
  color:var(--code-fg);
  border:var(--pixel-border) solid var(--border);
  font-family:var(--font-mono);
  font-size:12px;
  line-height:1.55;
  white-space:pre-wrap;
  word-break:break-word;
}

/* List cards (Vocab & Recipes) */
.list-stack{display:flex;flex-direction:column;gap:8px}
.list-card{
  padding:11px 12px;
  background:var(--paper-alt);
  border:var(--pixel-border) solid var(--border-soft);
  border-radius:var(--radius);
  display:flex;
  flex-direction:column;
  gap:6px;
}
.list-head{display:flex;align-items:center;justify-content:space-between;gap:8px}
.link-title{background:none;border:0;padding:0;color:var(--ink);font-weight:800;font-size:14px;text-align:left;cursor:pointer}
.link-title:hover{color:var(--accent);text-decoration:underline}
.list-sub{font-size:13px;color:var(--ink-muted)}
.form-card{display:flex;flex-direction:column;gap:8px;padding:12px;background:var(--paper-alt);border:var(--pixel-border) solid var(--border)}
.field-group{display:flex;flex-direction:column;gap:5px}
.field-group label{font-size:12.5px;font-weight:700;color:var(--ink-muted)}
.check-row{display:flex;align-items:center;gap:8px;font-size:13.5px;cursor:pointer}
.empty-card{text-align:center;padding:24px 14px;border:2px dashed var(--border-soft);background:var(--paper-alt)}
.empty-card h3{margin:6px 0;font-family:var(--font-serif);font-size:18px}
.quiz-spoken-box{padding:16px;background:var(--gold-soft);border:2px solid var(--gold-deep);font-family:var(--font-serif);font-size:17px;font-weight:700;line-height:1.6}
.mystery-stage{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:12px;padding:16px 8px}

/* Mythic Gold Foil Card & Seal (V9.0 FSRS Mastery) */
.album-card.gold-foil{
  border:3px solid #D4A138;
  background:linear-gradient(135deg,var(--gold-soft) 0%,var(--paper) 48%,var(--gold-soft) 100%);
  box-shadow:0 0 0 1px #9A670E,3px 3px 0 #7C4D06;
  position:relative;
  overflow:hidden;
}
.album-card.gold-foil.selected{border-color:#B45309;box-shadow:0 0 0 2px var(--accent),3px 3px 0 #7C4D06}
.gold-foil-seal{
  display:inline-flex;
  align-items:center;
  gap:3px;
  padding:1px 6px;
  font-family:var(--font-mono);
  font-size:10px;
  font-weight:800;
  color:#2B1A06;
  background:linear-gradient(90deg,#F5D47A,#DFB152,#FFF0B8,#DFB152);
  border:1px solid #8A5B0B;
  letter-spacing:.03em;
}
.due-badge{
  display:inline-flex;
  align-items:center;
  justify-content:center;
  min-width:17px;
  height:17px;
  padding:0 4px;
  background:#B91C1C;
  color:#FFFFFF;
  font-family:var(--font-mono);
  font-size:10px;
  font-weight:800;
  border:1px solid #FFF5F5;
  margin-left:2px;
}

/* V9.0 Spell Composer & Combos */
.composer-pick-grid{display:flex;flex-wrap:wrap;gap:6px;max-height:190px;overflow-y:auto;padding:2px}
.term-pick-btn{
  display:inline-flex;
  align-items:center;
  gap:5px;
  padding:5px 9px;
  border:var(--pixel-border) solid var(--border-soft);
  background:var(--paper-alt);
  color:var(--ink);
  font-size:12px;
  font-weight:700;
  cursor:pointer;
  border-radius:var(--radius);
}
.term-pick-btn:hover{border-color:var(--border)}
.term-pick-btn.selected{background:var(--accent-soft);border-color:var(--accent);color:var(--ink);border-width:2px}
.combo-grid{display:grid;grid-template-columns:1fr;gap:7px}
.combo-card{
  padding:9px 10px;
  border:var(--pixel-border) solid var(--border-soft);
  background:var(--paper-alt);
  display:flex;
  flex-direction:column;
  gap:4px;
  border-radius:var(--radius);
}
.combo-card:hover{border-color:var(--border)}
.compiled-box{
  padding:11px 12px;
  background:var(--code-bg);
  color:var(--code-fg);
  border:2px solid var(--gold-deep);
  font-family:var(--font-mono);
  font-size:12.5px;
  line-height:1.6;
  white-space:pre-wrap;
  word-break:break-word;
  margin:0;
}

/* V9.0 Prompt DNA 7-Axis Radar & Blind Spots */
.dna-radar-wrap{display:flex;justify-content:center;align-items:center;padding:6px 0}
.dna-radar-svg{width:100%;max-width:340px;height:auto;display:block}
.dna-axis-label{font-family:var(--font-sans);font-size:12px;font-weight:700;fill:var(--ink)}
.dna-grid-ring{fill:none;stroke:var(--border-soft);stroke-width:1.2}
.dna-grid-spoke{stroke:var(--border-soft);stroke-width:1}
.dna-polygon{fill:var(--accent-soft);stroke:var(--accent);stroke-width:2.5;fill-opacity:.72}
.dna-dot{fill:var(--gold);stroke:var(--border);stroke-width:1.5}
.domain-meter-row{display:grid;grid-template-columns:minmax(108px,1.2fr) 1fr 44px;align-items:center;gap:8px;font-size:12.5px}
.blind-spot-card{
  text-align:left;
  width:100%;
  padding:9px 11px;
  background:var(--warm-soft);
  border:var(--pixel-border) solid var(--warm);
  color:var(--ink);
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  border-radius:var(--radius);
}
.blind-spot-card:hover{filter:brightness(1.03)}
.blind-spot-main{background:none;border:0;padding:0;color:inherit;text-align:left;cursor:pointer;flex:1;min-width:140px}
.blind-spot-actions{display:flex;align-items:center;gap:5px;flex-wrap:wrap}

/* V9.1 1-Click Show Original / Localized Toggle */
.orig-toggle-btn{
  display:inline-flex;
  align-items:center;
  gap:3px;
  padding:2px 7px;
  border:1px dashed var(--accent);
  background:var(--accent-soft);
  color:var(--ink);
  font-family:var(--font-mono);
  font-size:10.5px;
  font-weight:700;
  cursor:pointer;
  border-radius:var(--radius);
  white-space:nowrap;
}
.orig-toggle-btn:hover{border-style:solid;filter:brightness(1.04)}
.orig-toggle-btn.is-orig{background:var(--warm-soft);border-color:var(--warm);border-style:solid}

/* V9.1 Rich Visual Reference & Interactive UI Design Studio */
.vis-studio{
  background:var(--paper-alt);
  border:var(--pixel-border) solid var(--border);
  padding:10px 11px;
  border-radius:var(--radius);
  display:flex;
  flex-direction:column;
  gap:8px;
  min-width:0;
  overflow:hidden;
}
.vis-studio-head{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:6px;
  flex-wrap:wrap;
  font-size:11.5px;
  font-weight:800;
  color:var(--ink-muted);
}
.vis-canvas{
  background:var(--paper);
  border:1px solid var(--border-soft);
  padding:9px;
  border-radius:var(--radius);
  min-width:0;
  overflow:hidden;
  position:relative;
}
.vis-canvas.dark-stage,.vis-thumb.dark-stage{
  background:#121726;
  color:#F8FAFC;
  border-color:#2E3A59;
}
.vis-svg{width:100%;height:auto;display:block;max-height:132px}
.vis-thumb{
  background:var(--paper);
  border:1px solid var(--border-soft);
  border-radius:var(--radius);
  padding:6px 8px;
  min-width:0;
  overflow:hidden;
  display:flex;
  flex-direction:column;
  gap:4px;
}
.vis-thumb .vis-svg{max-height:76px}
.vis-thumb-head{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:4px;
  font-family:var(--font-mono);
  font-size:9.5px;
  font-weight:700;
  color:var(--ink-muted);
}
.vis-thumb.dark-stage .vis-thumb-head{color:#94A3B8}
.vis-head-badges{display:inline-flex;align-items:center;gap:5px;flex-wrap:wrap}
.vis-source-pill{
  display:inline-flex;
  align-items:center;
  gap:3px;
  padding:2px 7px;
  font-family:var(--font-mono);
  font-size:10px;
  font-weight:800;
  border-radius:var(--radius);
  border:1px solid var(--border-soft);
  background:var(--paper);
  color:var(--ink-muted);
  white-space:nowrap;
}
.vis-source-pill.xs{font-size:9px;padding:1px 5px}
.vis-source-pill.is-ai{background:var(--gold-soft);color:var(--gold-deep);border-color:var(--gold-deep)}
[data-theme="storybook-night"] .vis-source-pill.is-ai,[data-theme="spatial"] .vis-source-pill.is-ai{color:var(--gold);border-color:var(--gold)}
.vis-source-pill.is-ui{background:var(--accent-soft);color:var(--accent);border-color:var(--accent)}
.vis-source-pill.is-bp{background:var(--paper);color:var(--ink-muted);border-color:var(--border-soft)}

/* V9.2 Dynamic Declarative visual_spec Interactive UI Engine */
.vs-uicard-stage{position:relative;padding:9px;border-radius:var(--radius);overflow:hidden}
.vs-uicard-stage.stage-plain{background:#E5E7EB;color:#1F2937;border:1px dashed #9CA3AF}
.vs-uicard-plain{
  background:#F9FAFB;
  color:#374151;
  border:1px solid #D1D5DB;
  padding:8px 10px;
  font-family:system-ui,sans-serif;
  font-size:11.5px;
  display:flex;
  flex-direction:column;
  gap:4px;
}
.vs-plain-tag{font-family:var(--font-mono);font-size:9.5px;color:#6B7280}
.vs-plain-title{font-size:12.5px;font-weight:600;color:#111827}
.vs-plain-sub{font-size:11px;color:#4B5563}
.vs-plain-metrics{font-size:10.5px;color:#4B5563}
.vs-plain-btn{display:inline-block;padding:2px 8px;background:#E5E7EB;border:1px solid #9CA3AF;color:#111827;font-size:11px}

.vs-uicard{padding:10px 12px;display:flex;flex-direction:column;gap:6px;min-width:0}
.vs-uicard-top{display:flex;align-items:center;justify-content:space-between;gap:6px;flex-wrap:wrap}
.vs-uicard-badge{font-family:var(--font-mono);font-size:9.5px;font-weight:800;padding:1px 7px;letter-spacing:.03em}
.vs-uicard-preset{font-family:var(--font-mono);font-size:9.5px;opacity:.75;text-transform:uppercase}
.vs-uicard-title{font-size:13.5px;font-weight:800;line-height:1.25;word-break:break-word}
.vs-uicard-sub{font-size:11px;line-height:1.4;word-break:break-word}
.vs-uicard-metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(74px,1fr));gap:5px}
.vs-uicard-metric{padding:4px 6px;font-size:10px;display:flex;flex-direction:column;gap:1px;min-width:0}
.vs-uicard-metric span{opacity:.78;font-size:9.5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.vs-uicard-metric strong{font-family:var(--font-mono);font-size:11px;font-weight:800}
.vs-uicard-foot{display:flex;align-items:center;padding-top:2px}
.vs-uicard-cta{display:inline-flex;align-items:center;padding:4px 10px;font-size:10.5px;font-weight:800}

/* Style 1: Neubrutalism (thick dark ink border + crisp offset hard shadow) */
.vs-uicard-stage.stage-neubrutalism{
  --vs-accent:#FF6B35;
  background-color:#EFE9DC;
  background-image:radial-gradient(#111111 .85px,transparent .85px);
  background-size:10px 10px;
  padding:10px 14px 14px 10px;
}
.vs-uicard.vs-style-neubrutalism{
  background:#FFFDF7;
  color:#111111;
  border:3px solid #111111;
  box-shadow:5px 5px 0 #111111;
  border-radius:0;
}
.vs-style-neubrutalism .vs-uicard-badge{background:var(--vs-accent);color:#111111;border:2px solid #111111;box-shadow:2px 2px 0 #111111;font-weight:900;text-transform:uppercase}
.vs-style-neubrutalism .vs-uicard-preset{color:#111111;font-weight:800}
.vs-style-neubrutalism .vs-uicard-title{color:#111111;font-weight:900;font-size:14px}
.vs-style-neubrutalism .vs-uicard-sub{color:#27272A;font-weight:600}
.vs-style-neubrutalism .vs-uicard-metric{background:#F4F0E4;border:2px solid #111111;color:#111111}
.vs-style-neubrutalism .vs-uicard-cta{background:var(--vs-accent);color:#111111;border:2px solid #111111;box-shadow:3px 3px 0 #111111;border-radius:0;font-weight:900}

/* Style 2: Glassmorphism */
.vs-uicard-stage.stage-glass{--vs-accent:#38BDF8;background:linear-gradient(135deg,#0F172A 0%,#1E1B4B 52%,#0F766E 100%);padding:11px}
.vs-orb{position:absolute;border-radius:50%;filter:blur(8px);pointer-events:none}
.vs-orb-1{width:68px;height:68px;background:var(--vs-accent);top:-14px;left:12px;opacity:.74}
.vs-orb-2{width:64px;height:64px;background:#F472B6;bottom:-16px;right:14px;opacity:.66}
.vs-uicard.vs-style-glass{
  position:relative;
  z-index:1;
  background:rgba(255,255,255,.17);
  backdrop-filter:blur(12px);
  -webkit-backdrop-filter:blur(12px);
  border:1px solid rgba(255,255,255,.44);
  box-shadow:0 8px 24px rgba(0,0,0,.28);
  border-radius:12px;
  color:#FFFFFF;
}
.vs-style-glass .vs-uicard-badge{background:rgba(255,255,255,.22);color:#FFFFFF;border:1px solid rgba(255,255,255,.45);border-radius:999px}
.vs-style-glass .vs-uicard-sub,.vs-style-glass .vs-uicard-preset{color:rgba(248,250,252,.88)}
.vs-style-glass .vs-uicard-metric{background:rgba(15,23,42,.36);border:1px solid rgba(255,255,255,.26);color:#FFFFFF;border-radius:8px}
.vs-style-glass .vs-uicard-cta{background:rgba(255,255,255,.94);color:#0F172A;border-radius:999px;font-weight:800}

/* Style 3: Editorial */
.vs-uicard-stage.stage-editorial{--vs-accent:#B0431E;background:var(--paper-alt);padding:8px}
.vs-uicard.vs-style-editorial{
  background:var(--paper);
  color:var(--ink);
  border-top:3px solid var(--ink);
  border-bottom:1px solid var(--border);
  border-left:1px solid var(--border-soft);
  border-right:1px solid var(--border-soft);
  border-radius:0;
}
.vs-style-editorial .vs-uicard-title{font-family:var(--font-serif);font-size:15px;font-weight:700}
.vs-style-editorial .vs-uicard-sub{color:var(--ink-muted)}
.vs-style-editorial .vs-uicard-badge{color:var(--vs-accent);background:transparent;border-bottom:1.5px solid var(--vs-accent);padding:0 2px;letter-spacing:.08em}
.vs-style-editorial .vs-uicard-metric{border-top:1px solid var(--border-soft);background:transparent}
.vs-style-editorial .vs-uicard-cta{background:var(--ink);color:var(--paper);border-radius:0}

/* Style 4: Minimal */
.vs-uicard-stage.stage-minimal{--vs-accent:var(--accent);background:var(--paper-alt);padding:8px}
.vs-uicard.vs-style-minimal{
  background:var(--paper);
  color:var(--ink);
  border:1px solid var(--border);
  border-radius:10px;
  box-shadow:0 2px 8px rgba(0,0,0,.06);
}
.vs-style-minimal .vs-uicard-sub{color:var(--ink-muted)}
.vs-style-minimal .vs-uicard-badge{background:var(--paper-alt);color:var(--vs-accent);border:1px solid var(--border-soft);border-radius:6px}
.vs-style-minimal .vs-uicard-metric{background:var(--paper-alt);border:1px solid var(--border-soft);border-radius:6px}
.vs-style-minimal .vs-uicard-cta{background:var(--vs-accent);color:#FFFFFF;border-radius:6px}

/* Style 5: Cyber */
.vs-uicard-stage.stage-cyber{
  --vs-accent:#2DD4BF;
  background-color:#070B14;
  background-image:linear-gradient(rgba(45,212,191,.09) 1px,transparent 1px),linear-gradient(90deg,rgba(45,212,191,.09) 1px,transparent 1px);
  background-size:14px 14px;
  padding:10px;
}
.vs-uicard.vs-style-cyber{
  background:rgba(12,19,34,.94);
  color:#F1F5F9;
  border:1.5px solid var(--vs-accent);
  box-shadow:0 0 14px rgba(45,212,191,.22),inset 0 0 0 1px rgba(45,212,191,.14);
  border-radius:4px;
}
.vs-style-cyber .vs-uicard-title{font-family:var(--font-mono);color:#FFFFFF;font-size:13px}
.vs-style-cyber .vs-uicard-sub,.vs-style-cyber .vs-uicard-preset{color:#94A3B8}
.vs-style-cyber .vs-uicard-badge{background:rgba(45,212,191,.15);color:var(--vs-accent);border:1px solid var(--vs-accent);border-radius:3px}
.vs-style-cyber .vs-uicard-metric{background:#0B1324;border:1px solid #1E293B;color:#E2E8F0;border-radius:3px}
.vs-style-cyber .vs-uicard-cta{background:var(--vs-accent);color:#041316;font-family:var(--font-mono);font-weight:900;border-radius:3px}

/* Style 6: Storybook */
.vs-uicard-stage.stage-storybook{--vs-accent:#DFB152;background:#5B3120;padding:9px}
.vs-uicard.vs-style-storybook{
  background:#FAF3E3;
  color:#221E1A;
  border:2px solid var(--vs-accent);
  box-shadow:inset 0 0 0 2px #8A5B0B,3px 3px 0 #2A150C;
  border-radius:2px;
}
.vs-style-storybook .vs-uicard-title{font-family:var(--font-serif);color:#221E1A;font-size:14.5px}
.vs-style-storybook .vs-uicard-sub,.vs-style-storybook .vs-uicard-preset{color:#574D43}
.vs-style-storybook .vs-uicard-badge{background:#FDF2CF;color:#7C4D06;border:1px solid #9A670E}
.vs-style-storybook .vs-uicard-metric{background:#F1E7D2;border:1px solid #D0C0A2;color:#221E1A}
.vs-style-storybook .vs-uicard-cta{background:var(--vs-accent);color:#261607;border:1.5px solid #3B240B;font-weight:800}

/* layout-grid, flow-diagram, slider-lab, metric-compare */
.vs-lgrid-frame.is-mobile{max-width:210px;margin:0 auto;padding:6px;border:2px solid var(--border);border-radius:12px;background:var(--paper-alt)}
.vs-mobile-notch{display:flex;justify-content:center;margin-bottom:5px}
.vs-mobile-notch span{width:36px;height:4px;border-radius:999px;background:var(--border)}
.vs-lgrid{display:grid;gap:6px}
.vs-lgrid.vs-cols-2{grid-template-columns:repeat(2,minmax(0,1fr))}
.vs-lgrid.vs-cols-3{grid-template-columns:repeat(3,minmax(0,1fr))}
.vs-lgrid.vs-cols-4{grid-template-columns:repeat(4,minmax(0,1fr))}
.vs-lgrid.is-mobile{grid-template-columns:1fr}
.vs-lblock{
  padding:6px 8px;
  border:1.5px solid var(--border-soft);
  background:var(--paper-alt);
  border-radius:var(--radius);
  font-size:10.5px;
  display:flex;
  flex-direction:column;
  gap:2px;
  min-width:0;
}
.vs-lblock strong{font-size:11px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.vs-lblock span{font-family:var(--font-mono);font-size:9.5px;color:var(--ink-muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.vs-span-1{grid-column:span 1}
.vs-span-2{grid-column:span 2}
.vs-span-3{grid-column:span 3}
.vs-span-4{grid-column:span 4}
.vs-lgrid.is-mobile .vs-lblock{grid-column:span 1}

.vs-flow{display:flex;flex-wrap:wrap;align-items:stretch;gap:5px}
.vs-flow-node{
  flex:1 1 78px;
  padding:6px 8px;
  border:1.5px solid var(--border-soft);
  background:var(--paper-alt);
  border-radius:var(--radius);
  display:flex;
  flex-direction:column;
  justify-content:center;
  gap:2px;
  min-width:0;
}
.vs-flow-node strong{font-size:10.5px;line-height:1.3;word-break:break-word}
.vs-flow-node span{font-family:var(--font-mono);font-size:9px;color:var(--ink-muted)}
.vs-flow-arrow{display:inline-flex;align-items:center;justify-content:center;font-family:var(--font-mono);font-weight:900;font-size:12.5px;color:var(--accent);padding:0 1px;flex:none}

.vs-tone-accent{background:var(--accent-soft);border-color:var(--accent)}
.vs-tone-ok{background:var(--ok-soft);border-color:var(--ok)}
.vs-tone-warn{background:var(--warm-soft);border-color:var(--warn)}
.vs-tone-danger{background:var(--warm-soft);border-color:var(--danger)}

.vs-slider-stage{
  position:relative;
  min-height:76px;
  padding:10px;
  border-radius:var(--radius);
  background:var(--paper-alt);
  border:1px dashed var(--border-soft);
  display:flex;
  align-items:center;
  justify-content:center;
  overflow:hidden;
}
.vs-slider-stage.is-blur-stage{background:linear-gradient(135deg,#0EA5E9,#6366F1,#0F766E);border-style:solid}
.vs-slider-stage.is-opacity-stage{
  background-color:var(--paper-alt);
  background-image:repeating-conic-gradient(var(--border-soft) 0% 25%,transparent 0% 50%);
  background-size:14px 14px;
}
.vs-slider-card{
  position:relative;
  z-index:1;
  width:100%;
  max-width:256px;
  padding:9px 11px;
  background:var(--paper);
  color:var(--ink);
  border:2px solid var(--vs-accent,var(--accent));
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
}
.vs-slider-token{font-family:var(--font-mono);font-size:10px;font-weight:800;padding:2px 6px;background:var(--accent-soft);color:var(--ink);border:1px solid var(--accent);white-space:nowrap}
.vs-slider-tiles{
  position:relative;
  z-index:1;
  width:100%;
  display:grid;
  grid-template-columns:repeat(3,minmax(0,1fr));
  background:var(--paper);
  border:1.5px solid var(--vs-accent,var(--accent));
  border-radius:var(--radius);
}
.vs-slider-tile{padding:6px 5px;background:var(--accent-soft);border:1px solid var(--accent);font-family:var(--font-mono);font-size:10px;font-weight:700;text-align:center}

.vs-mcomp{display:flex;flex-direction:column;gap:7px}
.vs-mcomp-row{display:flex;flex-direction:column;gap:3px}
.vs-mcomp-head{display:flex;align-items:center;justify-content:space-between;gap:6px;flex-wrap:wrap;font-size:10.5px}
.vs-mcomp-nums{font-family:var(--font-mono);font-size:10px;font-weight:700}
.vs-mcomp-nums .is-before{color:var(--ink-muted)}
.vs-mcomp-nums .is-after{color:var(--ok)}
.vs-mcomp-bars{display:flex;flex-direction:column;gap:3px}
.vs-mcomp-track{height:7px;background:var(--paper-alt);border:1px solid var(--border-soft);border-radius:999px;overflow:hidden}
.vs-mcomp-fill{height:100%;border-radius:999px;transition:width 200ms ease-out}
.vs-mcomp-fill.is-before{background:var(--warm);opacity:.72}
.vs-mcomp-fill.is-after{background:var(--ok)}
.vs-mcomp-fill.is-after.tone-accent{background:var(--accent)}
.vs-mcomp-fill.is-after.tone-warn{background:var(--warn)}
.vs-mcomp-fill.is-after.tone-danger{background:var(--danger)}
.vs-caption{font-size:10.5px;color:var(--ink-muted);line-height:1.4;margin-top:5px}

/* Interactive UI Design Mockups */
.mock-bento{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
.mock-bento.stack{grid-template-columns:1fr}
.mock-bento-tile{
  padding:7px 8px;
  background:var(--paper-alt);
  border:1px solid var(--border-soft);
  border-radius:var(--radius);
  font-size:10.5px;
  line-height:1.35;
  min-width:0;
}
.mock-bento-tile strong{display:block;font-size:11.5px;color:var(--ink)}
.mock-bento-tile.hero{grid-column:span 2;background:var(--accent-soft);border-color:var(--accent)}
.mock-bento.stack .mock-bento-tile.hero{grid-column:span 1}

.mock-skel-row{display:flex;align-items:center;gap:8px}
.mock-skel-avatar{width:30px;height:30px;border-radius:50%;background:var(--border-soft);flex:none}
.mock-skel-lines{flex:1;display:flex;flex-direction:column;gap:5px;min-width:0}
.mock-skel-bar{
  height:8px;
  border-radius:3px;
  background:linear-gradient(90deg,var(--border-soft) 25%,var(--paper-edge) 50%,var(--border-soft) 75%);
  background-size:200% 100%;
}

.mock-hier-box{display:flex;flex-direction:column;gap:5px;padding:4px 2px}
.mock-hier-flat div{font-size:11.5px;color:var(--ink-muted);font-weight:400}
.mock-hier-pro h4{margin:0;font-size:15px;font-weight:800;line-height:1.25;color:var(--ink)}
.mock-hier-pro p{margin:0;font-size:11px;color:var(--ink-muted)}
.mock-cta-pill{
  display:inline-flex;
  align-self:flex-start;
  padding:3px 9px;
  background:var(--accent);
  color:var(--accent-ink);
  font-size:10.5px;
  font-weight:800;
  border-radius:var(--radius);
}

.mock-empty-box{
  text-align:center;
  padding:9px;
  border:1px dashed var(--border);
  background:var(--paper-alt);
  display:flex;
  flex-direction:column;
  align-items:center;
  gap:4px;
  font-size:11px;
}

.mock-slop-box{
  padding:9px;
  background:linear-gradient(135deg,#6D28D9,#DB2777,#2563EB);
  color:#FFFFFF;
  text-align:center;
  border-radius:10px;
  position:relative;
  overflow:hidden;
  font-size:10.5px;
}
.mock-ed-box{
  padding:8px 10px;
  background:var(--paper);
  border:1px solid var(--border);
  display:grid;
  grid-template-columns:1fr auto;
  align-items:center;
  gap:8px;
  font-size:11px;
}
.mock-ed-kpi{font-family:var(--font-mono);font-size:14px;font-weight:800;color:var(--accent)}

.mock-cards-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px}
.mock-cards-masonry{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px;align-items:start}
.mock-mini-card{background:var(--paper-alt);border:1px solid var(--border-soft);padding:6px;font-size:10px;border-radius:var(--radius)}

.mock-viewport{border:1px solid var(--border);background:var(--paper-alt);overflow:hidden;border-radius:var(--radius)}
.mock-sticky-bar{
  display:flex;
  align-items:center;
  justify-content:space-between;
  padding:4px 8px;
  background:var(--accent-soft);
  border-bottom:2px solid var(--accent);
  font-size:10px;
  font-weight:800;
}
.mock-scroll-body{padding:6px 8px;font-size:10px;color:var(--ink-muted);display:flex;flex-direction:column;gap:4px}

.mock-resp-grid{display:grid;gap:5px}
.mock-resp-grid.cols-3{grid-template-columns:repeat(3,minmax(0,1fr))}
.mock-resp-grid.cols-2{grid-template-columns:repeat(2,minmax(0,1fr))}
.mock-resp-grid.cols-1{grid-template-columns:1fr}
.mock-resp-cell{background:var(--accent-soft);border:1px solid var(--accent);padding:5px 6px;font-family:var(--font-mono);font-size:10px;font-weight:700;text-align:center}

.mock-split-stage{display:grid;grid-template-columns:1.25fr 1fr;gap:6px;min-height:58px;position:relative}
.mock-pane{background:var(--paper-alt);border:1px solid var(--border-soft);padding:6px;font-size:10px}
.mock-pane.drawer{border-color:var(--accent);background:var(--accent-soft)}
.mock-scrim{
  position:absolute;
  inset:0;
  background:rgba(12,16,26,.68);
  display:grid;
  place-items:center;
  padding:6px;
}
.mock-modal-box{background:var(--paper);color:var(--ink);border:2px solid var(--border);padding:6px 10px;font-size:10.5px;font-weight:700}

.mock-fold-line{
  margin:5px 0;
  border-top:2px dashed var(--warm);
  font-family:var(--font-mono);
  font-size:9px;
  font-weight:800;
  color:var(--warm);
  padding-top:2px;
}

.mock-toast-stage{
  min-height:54px;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:6px;
  flex-wrap:wrap;
}
.mock-toast-pill{
  display:inline-flex;
  align-items:center;
  gap:6px;
  padding:4px 9px;
  background:var(--code-bg);
  color:var(--code-fg);
  border-left:3px solid var(--ok);
  font-size:10.5px;
  font-weight:700;
  border-radius:var(--radius);
}

.mock-cmdk{
  background:#121726;
  color:#F1F5F9;
  border:1px solid #334155;
  border-radius:6px;
  overflow:hidden;
  font-size:10.5px;
}
.mock-cmdk-input{
  padding:5px 8px;
  border-bottom:1px solid #293548;
  font-family:var(--font-mono);
  color:#5EEAD4;
  display:flex;
  justify-content:space-between;
}
.mock-cmdk-item{
  width:100%;
  text-align:left;
  background:transparent;
  border:0;
  color:#CBD5E1;
  padding:4px 8px;
  font-size:10.5px;
  cursor:pointer;
  display:flex;
  justify-content:space-between;
}
.mock-cmdk-item.active,.mock-cmdk-item:hover{background:#1E293B;color:#FFFFFF}

.mock-filetree{
  font-family:var(--font-mono);
  font-size:10.5px;
  line-height:1.5;
  background:var(--code-bg);
  color:var(--code-fg);
  padding:7px 9px;
  border-radius:var(--radius);
}
.mock-ft-ok{color:#34D399;font-weight:700}
.mock-ft-lock{color:#94A3B8}

/* Composer Visual Preview Strip & Recipe Preview */
.composer-visual-strip{
  display:grid;
  grid-template-columns:repeat(auto-fit,minmax(136px,1fr));
  gap:7px;
}
.composer-vis-card{
  background:var(--paper-alt);
  border:1px solid var(--border-soft);
  padding:6px;
  border-radius:var(--radius);
  display:flex;
  flex-direction:column;
  gap:4px;
  min-width:0;
}
.composer-vis-title{
  font-size:10.5px;
  font-weight:800;
  white-space:nowrap;
  overflow:hidden;
  text-overflow:ellipsis;
  color:var(--ink);
}
.recipe-vis-wrap{margin-top:2px}

/* V9.0 FSRS 3-Grade Buttons & Offline TTS Button */
.fsrs-row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
.px-btn.fsrs-again{background:#991B1B;color:#FFFFFF;border-color:#450A0A}
.px-btn.fsrs-good{background:var(--accent);color:var(--accent-ink)}
.px-btn.fsrs-easy{background:var(--gold);color:#261607;border-color:#3B240B}
.tts-btn{
  display:inline-flex;
  align-items:center;
  gap:4px;
  padding:3px 7px;
  border:1px solid var(--border);
  background:var(--paper);
  color:var(--ink);
  font-family:var(--font-mono);
  font-size:11px;
  font-weight:700;
  cursor:pointer;
  border-radius:var(--radius);
}
.tts-btn:hover{border-color:var(--accent);background:var(--accent-soft)}

/* Toast */
.toast{
  position:fixed;
  left:50%;
  bottom:16px;
  transform:translate(-50%,16px);
  opacity:0;
  pointer-events:none;
  background:var(--gold);
  color:#261607;
  border:3px solid #3B240B;
  box-shadow:4px 4px 0 #261607;
  padding:7px 15px;
  font-size:12.5px;
  font-weight:800;
  z-index:99;
  transition:opacity 180ms ease-out,transform 180ms ease-out;
}
.toast.show{opacity:1;transform:translate(-50%,0)}

/* GPU-compositor animations ONLY when motion is preferred & not paused */
@keyframes book-swing-open{
  0%{transform:rotateY(0deg) scale(1);opacity:1}
  60%{transform:rotateY(-85deg) scale(1.02);opacity:.9}
  100%{transform:rotateY(-135deg) scale(.96);opacity:0}
}
@keyframes spread-arrive{
  0%{opacity:0;transform:scale(.97) translateY(8px)}
  100%{opacity:1;transform:scale(1) translateY(0)}
}
@keyframes page-flip-in{
  0%{opacity:.3;transform:translateX(8px)}
  100%{opacity:1;transform:translateX(0)}
}
@keyframes stamp-slam{
  0%{opacity:0;transform:scale(1.9) rotate(-14deg)}
  65%{opacity:1;transform:scale(.94) rotate(-6deg)}
  100%{opacity:1;transform:scale(1) rotate(-6deg)}
}
@keyframes pet-idle{
  0%,100%{transform:translateY(0)}
  50%{transform:translateY(-4px)}
}
@keyframes foil-pulse{
  0%,100%{filter:brightness(1)}
  50%{filter:brightness(1.06)}
}
@keyframes skel-shimmer{
  0%{background-position:200% 0}
  100%{background-position:-200% 0}
}
@media(prefers-reduced-motion:no-preference){
  body:not(.motion-paused) .album-card.gold-foil{animation:foil-pulse 3.2s ease-in-out infinite}
  body:not(.motion-paused) .mock-shimmer{animation:skel-shimmer 1.6s linear infinite}
  body:not(.motion-paused) .closed-book.opening{animation:book-swing-open 460ms ease-in forwards}
  body:not(.motion-paused) .open-book-shell.arriving{animation:spread-arrive 360ms ease-out both;animation-timing-function:var(--spring-easing)}
  body:not(.motion-paused) .page-flip{animation:page-flip-in 220ms ease-out both}
  body:not(.motion-paused) .stamp-new{animation:stamp-slam 380ms ease-out both;animation-timing-function:var(--stamp-easing)}
  body:not(.motion-paused) .anim-idle{animation:pet-idle 2.4s ease-in-out infinite}
}

/* Forced-Colors (Windows High Contrast) fallback */
@media(forced-colors:active){
  .book-board,.book-spread,.album-card,.px-btn,.bookmark-tab,.settings-popover,.prompt-box,.spoken-box,.source-box{
    border:2px solid CanvasText!important;
    box-shadow:none!important;
  }
  .bookmark-tab[aria-selected="true"]{
    border-color:Highlight!important;
    outline:2px solid Highlight!important;
  }
  .xp-fill,.bar-fill,.vs-mcomp-fill.is-after{background:Highlight!important}
  .vs-uicard,.vs-lblock,.vs-flow-node,.vis-source-pill{border:2px solid CanvasText!important}
}`;

const html = `<!doctype html>
<html lang="en" data-theme="storybook-day">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>Speak to Learn — V9.2 Open-Book Prompt Grimoire</title>
<style>${css}</style>
</head>
<body>
<div id="app"></div>
<script>${jsBundle}</script>
</body>
</html>
`;

fs.writeFileSync(outHtml, html, { encoding: "utf8" });
const extUrls = html.match(/https?:\/\/[^\s"'<>)]+/gi) || [];
const hasScriptSrc = /<script\s+[^>]*src=/i.test(html);
const hasLinkHref = /<link\s+[^>]*rel=["']stylesheet["'][^>]*href=/i.test(html);
console.log(
  JSON.stringify({
    ok: !hasScriptSrc && !hasLinkHref,
    outHtml,
    bytes: Buffer.byteLength(html, "utf8"),
    jsBytes: Buffer.byteLength(jsBundle, "utf8"),
    hasScriptSrc,
    hasLinkHref,
    externalUrlCount: extUrls.length,
  }),
);
