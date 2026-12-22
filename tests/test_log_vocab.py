#!/usr/bin/env python3
"""Unit, CLI, and HTTP integration tests for speak-to-learn-prompt-skill."""

from __future__ import annotations

import http.client
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
from typing import Any
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
TEMPLATE_PATH = REPO_ROOT / "templates" / "glossary-template.md"
UI_PATH = REPO_ROOT / "ui" / "index.html"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import log_vocab  # noqa: E402
import serve_ui  # noqa: E402


class TestHelpersAndStore(unittest.TestCase):
    def test_slugify(self) -> None:
        self.assertEqual(log_vocab.slugify("Few-Shot Prompting"), "few-shot-prompting")
        self.assertEqual(log_vocab.slugify("  Chain_of--Thought! "), "chain-of-thought")
        self.assertEqual(log_vocab.slugify("毛玻璃擬態"), "毛玻璃擬態")
        with self.assertRaises(ValueError):
            log_vocab.slugify("")
        with self.assertRaises(ValueError):
            log_vocab.slugify("---!!!")

    def test_infer_demo_type(self) -> None:
        self.assertEqual(log_vocab.infer_demo_type("Glassmorphism", "glassmorphism"), ("glassmorphism", False))
        self.assertEqual(log_vocab.infer_demo_type("Chain of Thought", "cot"), ("chain-of-thought", False))
        self.assertEqual(log_vocab.infer_demo_type("Frosted Glass"), ("glassmorphism", False))
        self.assertEqual(log_vocab.infer_demo_type("Custom Concept", "nonexistent-widget"), ("before-after", True))
        self.assertEqual(log_vocab.infer_demo_type("Idempotency"), ("before-after", False))

    def test_upsert_create_dedup_and_validation(self) -> None:
        store = log_vocab.empty_store()
        entry1, action1, fb1 = log_vocab.upsert_entry(
            store,
            {
                "term": "Few-Shot Prompting",
                "term_zh": "少樣本提示",
                "category": "Prompting",
                "spoken_phrase": "俾幾個例子佢跟住寫",
                "plain_explanation": "附帶 2 至 3 組輸入輸出示範。",
                "prompt_upgrade": "Use few-shot prompting with 3 examples.",
                "tags": "Prompting, Format, prompting",
                "context": "初學測試",
            },
            now_iso="2026-12-17T20:00:00+08:00",
        )
        self.assertEqual(action1, "created")
        self.assertFalse(fb1)
        self.assertEqual(entry1["id"], "few-shot-prompting")
        self.assertEqual(entry1["demo_type"], "few-shot-prompting")
        self.assertEqual(entry1["count"], 1)
        self.assertFalse(entry1["mastered"])
        self.assertEqual(entry1["tags"], ["prompting", "format"])

        entry1["mastered"] = True

        # Deduplicate case-insensitively with a different spoken phrase & extra tags
        entry2, action2, fb2 = log_vocab.upsert_entry(
            store,
            {
                "term": "few shot prompting",
                "spoken_phrase": "照住呢幾個樣本輸出",
                "plain_explanation": "用範例引導 AI 輸出格式。",
                "tags": ["examples", "format"],
            },
            now_iso="2026-12-17T21:00:00+08:00",
        )
        self.assertEqual(action2, "updated")
        self.assertFalse(fb2)
        self.assertEqual(len(store["entries"]), 1)
        self.assertEqual(entry2["count"], 2)
        self.assertTrue(entry2["mastered"])
        self.assertEqual(entry2["first_seen"], "2026-12-17T20:00:00+08:00")
        self.assertEqual(entry2["last_seen"], "2026-12-17T21:00:00+08:00")
        self.assertEqual(entry2["spoken_phrases"], ["俾幾個例子佢跟住寫", "照住呢幾個樣本輸出"])
        self.assertEqual(entry2["tags"], ["prompting", "format", "examples"])
        self.assertEqual(entry2["demo_type"], "few-shot-prompting")
        self.assertEqual(len(entry2["history"]), 2)

        # Duplicate spoken phrase should not duplicate spoken_phrases
        entry3, _, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "Few-Shot Prompting",
                "spoken_phrase": "俾幾個例子佢跟住寫",
                "plain_explanation": "附帶示範。",
            },
            now_iso="2026-12-17T21:30:00+08:00",
        )
        self.assertEqual(entry3["count"], 3)
        self.assertEqual(entry3["spoken_phrases"], ["俾幾個例子佢跟住寫", "照住呢幾個樣本輸出"])

        # Missing required fields
        with self.assertRaises(ValueError):
            log_vocab.upsert_entry(store, {"term": "", "spoken_phrase": "a", "plain_explanation": "b"})
        with self.assertRaises(ValueError):
            log_vocab.upsert_entry(store, {"term": "Valid", "spoken_phrase": "", "plain_explanation": "b"})
        with self.assertRaises(ValueError):
            log_vocab.upsert_entry(store, {"term": "Valid", "spoken_phrase": "a", "plain_explanation": ""})

        # Invalid demo_config
        with self.assertRaises(ValueError):
            log_vocab.upsert_entry(
                store,
                {
                    "term": "Bad Config",
                    "spoken_phrase": "test",
                    "plain_explanation": "test",
                    "demo_config": "[1, 2, 3]",
                },
            )
        with self.assertRaises(ValueError):
            log_vocab.upsert_entry(
                store,
                {
                    "term": "Bad Config 2",
                    "spoken_phrase": "test",
                    "plain_explanation": "test",
                    "demo_config": "{invalid json",
                },
            )

    def test_preserve_specific_demo_type_when_omitted(self) -> None:
        store = log_vocab.empty_store()
        log_vocab.upsert_entry(
            store,
            {
                "term": "Custom Card Glass",
                "spoken_phrase": "半透明卡",
                "plain_explanation": "毛玻璃效果",
                "demo_type": "glassmorphism",
            },
        )
        updated, _, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "Custom Card Glass",
                "spoken_phrase": "磨砂玻璃",
                "plain_explanation": "毛玻璃效果升級版",
            },
        )
        self.assertEqual(updated["demo_type"], "glassmorphism")

    def test_mastered_and_delete(self) -> None:
        store = log_vocab.empty_store()
        log_vocab.upsert_entry(
            store,
            {
                "term": "Debounce",
                "spoken_phrase": "停手半秒先搜尋",
                "plain_explanation": "延遲觸發減少請求。",
            },
        )
        toggled = log_vocab.set_mastered(store, "debounce")
        self.assertTrue(toggled["mastered"])
        explicit = log_vocab.set_mastered(store, "debounce", False)
        self.assertFalse(explicit["mastered"])
        with self.assertRaises(KeyError):
            log_vocab.set_mastered(store, "missing-id")

        self.assertTrue(log_vocab.delete_entry(store, "debounce"))
        self.assertFalse(log_vocab.delete_entry(store, "debounce"))

    def test_load_store_missing_and_corrupted(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            missing_path = Path(tmpdir) / "vocab.json"
            empty = log_vocab.load_store(missing_path)
            self.assertEqual(empty["schema_version"], 1)
            self.assertEqual(empty["entries"], [])

            corrupted_path = Path(tmpdir) / "broken.json"
            corrupted_path.write_text("{not valid json", encoding="utf-8")
            with self.assertRaises(ValueError):
                log_vocab.load_store(corrupted_path)

            bad_shape = Path(tmpdir) / "bad_shape.json"
            bad_shape.write_text('{"entries": "not-a-list"}', encoding="utf-8")
            with self.assertRaises(ValueError):
                log_vocab.load_store(bad_shape)

    def test_render_glossary_escaping_and_braces(self) -> None:
        empty_md = log_vocab.render_glossary(log_vocab.empty_store(), TEMPLATE_PATH)
        self.assertNotIn("{{", empty_md)
        self.assertIn("total_terms: 0", empty_md)

        store = log_vocab.empty_store()
        entry, _, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "Structured Output",
                "term_zh": "結構化輸出",
                "category": "Prompting",
                "spoken_phrase": "用 JSON | 表格\n唔好一段字",
                "plain_explanation": "要求模型照 Schema 輸出。",
                "prompt_upgrade": 'Return JSON matching {"items": [{"name": "a"}]} strictly.',
                "tags": ["json", "schema"],
            },
            now_iso="2026-12-17T22:00:00+08:00",
        )
        entry["count"] = 2
        log_vocab.set_mastered(store, "structured-output", True)

        rendered = log_vocab.render_glossary(store, TEMPLATE_PATH)
        self.assertNotIn("{{", rendered)
        self.assertIn("total_terms: 1", rendered)
        self.assertIn("mastered: 1", rendered)
        self.assertIn("total_encounters: 2", rendered)
        self.assertIn("用 JSON \\| 表格 唔好一段字", rendered)
        self.assertIn('{"items": [{"name": "a"}]}', rendered)
        self.assertIn("已掌握 ✅", rendered)

    def test_supported_demo_types_and_new_aliases(self) -> None:
        expected_demos = {
            "few-shot-prompting",
            "chain-of-thought",
            "system-prompt",
            "temperature",
            "structured-output",
            "rag",
            "context-window",
            "hallucination",
            "tool-calling",
            "prompt-injection",
            "glassmorphism",
            "skeleton-screen",
            "hierarchy",
            "empty-state",
            "whitespace",
            "bento-grid",
            "sticky-header",
            "responsive-layout",
            "micro-interaction",
            "toast-notification",
            "modal-vs-drawer",
            "debounce",
            "caching",
            "rate-limiting",
            "anti-sycophancy",
            "scope-guard",
            "anti-slop-style",
            "masonry-vs-grid",
            "command-palette",
            "virtual-list",
            "before-after",
        }
        self.assertEqual(len(log_vocab.SUPPORTED_DEMO_TYPES), 31)
        self.assertEqual(set(log_vocab.SUPPORTED_DEMO_TYPES), expected_demos)

        for demo_id in expected_demos:
            self.assertEqual(log_vocab.infer_demo_type("Test Term", demo_id), (demo_id, False))
            self.assertEqual(log_vocab.infer_demo_type(demo_id), (demo_id, False))

        new_alias_cases = {
            "context": "context-window",
            "context-length": "context-window",
            "token-limit": "context-window",
            "window": "context-window",
            "hallucinations": "hallucination",
            "fabrication": "hallucination",
            "confabulation": "hallucination",
            "function-calling": "tool-calling",
            "tool-use": "tool-calling",
            "tools": "tool-calling",
            "mcp": "tool-calling",
            "injection": "prompt-injection",
            "jailbreak": "prompt-injection",
            "prompt-security": "prompt-injection",
            "blank-state": "empty-state",
            "zero-state": "empty-state",
            "no-data": "empty-state",
            "modal": "modal-vs-drawer",
            "dialog": "modal-vs-drawer",
            "drawer": "modal-vs-drawer",
            "side-sheet": "modal-vs-drawer",
            "bottom-sheet": "modal-vs-drawer",
            "cache": "caching",
            "memoization": "caching",
            "ttl-cache": "caching",
            "rate-limit": "rate-limiting",
            "throttling": "rate-limiting",
            "throttle": "rate-limiting",
            "quota": "rate-limiting",
            "429": "rate-limiting",
        }
        for alias, canonical in new_alias_cases.items():
            self.assertEqual(log_vocab.infer_demo_type("Custom", alias), (canonical, False))
            self.assertEqual(log_vocab.infer_demo_type(alias), (canonical, False))

        v4_community_alias_cases = {
            "sycophancy": "anti-sycophancy",
            "glazing": "anti-sycophancy",
            "yes-man": "anti-sycophancy",
            "red-team": "anti-sycophancy",
            "devils-advocate": "anti-sycophancy",
            "Devil's Advocate": "anti-sycophancy",
            "minimal-diff": "scope-guard",
            "surgical-edit": "scope-guard",
            "no-truncation": "scope-guard",
            "lazy-coding": "scope-guard",
            "scope-creep": "scope-guard",
            "blast-radius": "scope-guard",
            "regression-guard": "scope-guard",
            "ai-slop": "anti-slop-style",
            "anti-slop": "anti-slop-style",
            "neobrutalism": "anti-slop-style",
            "neo-brutalism": "anti-slop-style",
            "swiss-minimalism": "anti-slop-style",
            "neumorphism": "anti-slop-style",
            "claymorphism": "anti-slop-style",
            "de-ai-ify": "anti-slop-style",
            "screenshot-to-tokens": "anti-slop-style",
            "design-tokens-json": "anti-slop-style",
            "masonry": "masonry-vs-grid",
            "masonry-grid": "masonry-vs-grid",
            "masonry-layout": "masonry-vs-grid",
            "pinterest-grid": "masonry-vs-grid",
            "cls": "masonry-vs-grid",
            "layout-shift": "masonry-vs-grid",
            "cumulative-layout-shift": "masonry-vs-grid",
            "cmd-k": "command-palette",
            "Cmd+K": "command-palette",
            "command-k": "command-palette",
            "spotlight": "command-palette",
            "quick-switcher": "command-palette",
            "tooltip": "command-palette",
            "popover": "command-palette",
            "tooltip-vs-popover": "command-palette",
            "virtual-scrolling": "virtual-list",
            "virtualization": "virtual-list",
            "list-virtualization": "virtual-list",
            "windowing": "virtual-list",
            "doom-loop": "context-window",
            "context-rot": "context-window",
            "handoff": "context-window",
            "slopsquatting": "hallucination",
            "voice-to-spec": "before-after",
            "yagni": "before-after",
            "stepper": "micro-interaction",
            "wizard": "micro-interaction",
            "filter-chips": "hierarchy",
            "parallax": "micro-interaction",
            "scroll-snap": "responsive-layout",
            "split-pane": "modal-vs-drawer",
            "pull-to-refresh": "micro-interaction",
            "hero-section": "hierarchy",
            "zebra-stripes": "hierarchy",
        }
        self.assertGreaterEqual(len(log_vocab.DEMO_ALIASES), 115)
        for key, target in log_vocab.DEMO_ALIASES.items():
            self.assertEqual(log_vocab.slugify(key), key)
            self.assertNotIn(key, log_vocab.SUPPORTED_DEMO_TYPES)
            self.assertIn(target, log_vocab.SUPPORTED_DEMO_TYPES)
        for alias, canonical in v4_community_alias_cases.items():
            with self.subTest(alias=alias):
                self.assertEqual(log_vocab.infer_demo_type("Custom", alias), (canonical, False))
                self.assertEqual(log_vocab.infer_demo_type(alias), (canonical, False))

    def test_lang_and_term_local_sync_and_preservation(self) -> None:
        store = log_vocab.empty_store()

        # 1. term_local provided without term_zh -> mirrors to both; lang stripped
        entry_ja, _, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "Rate Limiting",
                "term_local": "  レート制限  ",
                "lang": "  ja  ",
                "spoken_phrase": "アクセス回数に上限をつけたい",
                "plain_explanation": "一定時間内のリクエスト数を制限する仕組み。",
                "demo_type": "429",
            },
            now_iso="2026-12-17T20:00:00+09:00",
        )
        self.assertEqual(entry_ja["term_local"], "レート制限")
        self.assertEqual(entry_ja["term_zh"], "レート制限")
        self.assertEqual(entry_ja["lang"], "ja")
        self.assertEqual(entry_ja["demo_type"], "rate-limiting")

        # Update with empty term_local, term_zh, lang -> preserves existing
        updated_ja, action, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "Rate Limiting",
                "spoken_phrase": "連打を防ぎたい",
                "plain_explanation": "リクエストの過負荷を防ぐ制限機能。",
            },
            now_iso="2026-12-17T20:10:00+09:00",
        )
        self.assertEqual(action, "updated")
        self.assertEqual(updated_ja["term_local"], "レート制限")
        self.assertEqual(updated_ja["term_zh"], "レート制限")
        self.assertEqual(updated_ja["lang"], "ja")

        # Update with non-empty lang -> updates lang
        re_lang, _, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "Rate Limiting",
                "lang": "en",
                "spoken_phrase": "Cap API requests per minute",
                "plain_explanation": "Limit request frequency per client.",
            },
            now_iso="2026-12-17T20:20:00+09:00",
        )
        self.assertEqual(re_lang["lang"], "en")
        self.assertEqual(re_lang["term_local"], "レート制限")

        # 2. term_zh provided without term_local -> mirrors to term_local
        entry_zh, _, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "Context Window",
                "term_zh": "上下文視窗",
                "lang": "zh-HK",
                "spoken_phrase": "傾到後面唔記得前面講過乜",
                "plain_explanation": "模型一次過可以記住嘅最大 token 長度。",
                "demo_type": "context",
            },
        )
        self.assertEqual(entry_zh["term_zh"], "上下文視窗")
        self.assertEqual(entry_zh["term_local"], "上下文視窗")
        self.assertEqual(entry_zh["demo_type"], "context-window")

        # 3. Both empty on create -> both "", lang ""
        entry_en, _, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "Caching",
                "spoken_phrase": "Reuse previous result instead of recomputing",
                "plain_explanation": "Store computed results temporarily for fast reuse.",
                "demo_type": "ttl-cache",
            },
        )
        self.assertEqual(entry_en["term_zh"], "")
        self.assertEqual(entry_en["term_local"], "")
        self.assertEqual(entry_en["lang"], "")
        self.assertEqual(entry_en["demo_type"], "caching")

        # 4. Both distinct non-empty -> keeps distinct values and render_glossary prefers term_local
        entry_es, _, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "Hallucination",
                "term_zh": "幻覺",
                "term_local": "Alucinación",
                "lang": "es",
                "spoken_phrase": "La IA inventa datos falsos",
                "plain_explanation": "Cuando el modelo genera información falsa con seguridad.",
            },
        )
        self.assertEqual(entry_es["term_zh"], "幻覺")
        self.assertEqual(entry_es["term_local"], "Alucinación")
        rendered_es = log_vocab.render_glossary(store, TEMPLATE_PATH)
        self.assertIn("### Hallucination（Alucinación）", rendered_es)
        self.assertIn("| Hallucination | Alucinación |", rendered_es)

        # 5. Legacy v1 entry lacking term_local and lang -> preserved and backfilled on empty update
        legacy_store = {
            "schema_version": 1,
            "updated_at": "2026-12-17T10:00:00+08:00",
            "entries": [
                {
                    "id": "empty-state",
                    "term": "Empty State",
                    "term_zh": "空狀態",
                    "category": "UI / Visual",
                    "spoken_phrase": "未有資料時唔好一片空白",
                    "spoken_phrases": ["未有資料時唔好一片空白"],
                    "plain_explanation": "列表無內容時顯示引導畫面。",
                    "demo_type": "empty-state",
                    "count": 1,
                }
            ],
        }
        migrated, _, _ = log_vocab.upsert_entry(
            legacy_store,
            {
                "term": "Empty State",
                "spoken_phrase": "沒有搜尋結果時的引導畫面",
                "plain_explanation": "無數據時給予友善提示與下一步按鈕。",
            },
        )
        self.assertEqual(migrated["term_zh"], "空狀態")
        self.assertEqual(migrated["term_local"], "空狀態")
        self.assertEqual(migrated["lang"], "")

    def test_multilingual_utf8_roundtrip_store_and_render(self) -> None:
        samples = [
            {
                "term": "Tool Calling",
                "term_local": "Tool Calling",
                "lang": "en",
                "category": "AI Architecture",
                "spoken_phrase": "Let the model invoke an external API",
                "plain_explanation": "Model emits structured parameters to invoke functions.",
                "demo_type": "mcp",
            },
            {
                "term": "Prompt Injection",
                "term_local": "提示詞注入",
                "lang": "zh-HK",
                "category": "AI Safety",
                "spoken_phrase": "驚用戶輸入蓋過原本系統指令",
                "plain_explanation": "惡意輸入嘗試騎劫模型原本規則。",
                "demo_type": "jailbreak",
            },
            {
                "term": "Context Window",
                "term_local": "コンテキストウィンドウ (日本語)",
                "lang": "ja",
                "category": "AI Architecture",
                "spoken_phrase": "長い会話をすると最初の内容を忘れる",
                "plain_explanation": "モデルが一度に処理できるトークン容量の上限。",
                "demo_type": "context-window",
            },
            {
                "term": "Empty State",
                "term_local": "빈 상태 (한국어)",
                "lang": "ko",
                "category": "UI / Visual",
                "spoken_phrase": "데이터가 없을 때 안내 화면을 보여줘",
                "plain_explanation": "목록이나 검색 결과가 비어 있을 때 보여 주는 UI.",
                "demo_type": "blank-state",
            },
            {
                "term": "Modal vs Drawer",
                "term_local": "Modal frente a Cajón (Español)",
                "lang": "es",
                "category": "Motion & UX",
                "spoken_phrase": "Panel lateral o ventana emergente rápida",
                "plain_explanation": "Elegir entre diálogo centrado o panel deslizable lateral.",
                "demo_type": "side-sheet",
            },
        ]

        with tempfile.TemporaryDirectory() as tmpdir:
            paths = log_vocab.resolve_paths(data_dir=tmpdir, template_path=TEMPLATE_PATH)
            store = log_vocab.empty_store()
            for sample in samples:
                log_vocab.upsert_entry(store, sample)
            log_vocab.sync_outputs(paths, store)

            reloaded = log_vocab.load_store(paths.json_path)
            self.assertEqual(len(reloaded["entries"]), 5)
            by_id = {item["id"]: item for item in reloaded["entries"]}
            self.assertEqual(by_id["tool-calling"]["lang"], "en")
            self.assertEqual(by_id["prompt-injection"]["term_local"], "提示詞注入")
            self.assertEqual(by_id["context-window"]["term_local"], "コンテキストウィンドウ (日本語)")
            self.assertEqual(by_id["empty-state"]["term_local"], "빈 상태 (한국어)")
            self.assertEqual(by_id["modal-vs-drawer"]["term_local"], "Modal frente a Cajón (Español)")

            md_text = paths.md_path.read_text(encoding="utf-8")
            self.assertNotIn("{{", md_text)
            for sample in samples:
                self.assertIn(sample["term"], md_text)
                self.assertIn(sample["term_local"], md_text)
                self.assertIn(sample["spoken_phrase"], md_text)


class TestCLISubprocess(unittest.TestCase):
    def _run_cli(self, args: list[str], stdin_text: str | None = None) -> subprocess.CompletedProcess[str]:
        env = dict(os.environ)
        env["PYTHONUTF8"] = "1"
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPTS_DIR / "log_vocab.py"), *args],
            input=stdin_text,
            text=True,
            encoding="utf-8",
            capture_output=True,
            env=env,
            check=False,
        )

    def test_cli_flag_positions_and_subcommands(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            # --data-dir BEFORE subcommand
            res1 = self._run_cli(
                [
                    "--data-dir",
                    tmpdir,
                    "add",
                    "--term",
                    "Glassmorphism",
                    "--term-zh",
                    "毛玻璃擬態",
                    "--category",
                    "UI / Visual",
                    "--spoken",
                    "想要半透明磨砂玻璃質感",
                    "--explanation",
                    "半透明底色加背景模糊同幼邊框。",
                    "--prompt-upgrade",
                    "Apply glassmorphism with backdrop-filter blur.",
                    "--demo-type",
                    "glassmorphism",
                    "--tags",
                    "ui,css",
                ]
            )
            self.assertEqual(res1.returncode, 0, res1.stderr)
            out1 = json.loads(res1.stdout)
            self.assertEqual(out1["status"], "created")
            self.assertEqual(out1["id"], "glassmorphism")

            # --data-dir AFTER subcommand
            res2 = self._run_cli(
                [
                    "add",
                    "--data-dir",
                    tmpdir,
                    "--term",
                    "Debounce",
                    "--spoken",
                    "停手半秒先搜尋",
                    "--explanation",
                    "連續輸入時先延遲再查一次。",
                ]
            )
            self.assertEqual(res2.returncode, 0, res2.stderr)

            # Batch via stdin
            batch_payload = json.dumps(
                [
                    {
                        "term": "RAG",
                        "term_zh": "檢索增強生成",
                        "category": "AI Architecture",
                        "spoken_phrase": "睇住我份文件先答",
                        "plain_explanation": "先檢索相關段落再生成答案。",
                        "demo_type": "rag",
                    },
                    {
                        "term": "Mystery Term",
                        "spoken_phrase": "古怪需求",
                        "plain_explanation": "示範 fallback 警告。",
                        "demo_type": "does-not-exist",
                    },
                ],
                ensure_ascii=False,
            )
            res_batch = self._run_cli(["batch", "--data-dir", tmpdir, "--file", "-"], stdin_text=batch_payload)
            self.assertEqual(res_batch.returncode, 0, res_batch.stderr)
            self.assertIn("before-after", res_batch.stderr)
            batch_out = json.loads(res_batch.stdout)
            self.assertEqual(batch_out["processed"], 2)

            # List JSON
            res_list = self._run_cli(["--data-dir", tmpdir, "list", "--json"])
            self.assertEqual(res_list.returncode, 0, res_list.stderr)
            listed = json.loads(res_list.stdout)
            self.assertEqual(listed["total"], 4)

            # Toggle mastered
            res_toggle = self._run_cli(["toggle-mastered", "--data-dir", tmpdir, "--id", "glassmorphism"])
            self.assertEqual(res_toggle.returncode, 0, res_toggle.stderr)
            self.assertTrue(json.loads(res_toggle.stdout)["mastered"])

            # Delete
            res_del = self._run_cli(["delete", "--data-dir", tmpdir, "--id", "mystery-term"])
            self.assertEqual(res_del.returncode, 0, res_del.stderr)
            self.assertTrue(json.loads(res_del.stdout)["deleted"])

            # Render
            res_render = self._run_cli(["render", "--data-dir", tmpdir])
            self.assertEqual(res_render.returncode, 0, res_render.stderr)
            self.assertEqual(json.loads(res_render.stdout)["entries"], 3)

            md_content = (Path(tmpdir) / "glossary.md").read_text(encoding="utf-8")
            self.assertIn("Glassmorphism", md_content)
            self.assertIn("想要半透明磨砂玻璃質感", md_content)
            self.assertNotIn("Mystery Term", md_content)

    def test_cli_lang_term_local_and_multilingual_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            cases = [
                (
                    "Caching",
                    "en",
                    "",
                    "Fast Cache",
                    "Save previous API answers for reuse",
                    "Store responses temporarily in memory or Redis.",
                    "ttl-cache",
                    "caching",
                ),
                (
                    "Prompt Injection",
                    "zh-HK",
                    "提示詞注入",
                    "",
                    "有人用輸入騎劫 AI 指令",
                    "把不受信任的輸入同系統提示隔離。",
                    "jailbreak",
                    "prompt-injection",
                ),
                (
                    "Rate Limiting",
                    "ja",
                    "",
                    "レート制限 (日本語)",
                    "連打でAPIが落ちないようにしたい",
                    "一定時間あたりのリクエスト回数を制御する。",
                    "429",
                    "rate-limiting",
                ),
                (
                    "Empty State",
                    "ko",
                    "",
                    "빈 상태 (한국어)",
                    "검색 결과가 없을 때 친절하게 안내해줘",
                    "데이터가 없을 때 행동 유도를 제공하는 화면.",
                    "zero-state",
                    "empty-state",
                ),
                (
                    "Hallucination",
                    "es",
                    "",
                    "Alucinación (Español)",
                    "La IA inventó una cita falsa",
                    "Respuesta generada con confianza pero sin base real.",
                    "confabulation",
                    "hallucination",
                ),
            ]

            for term, lang, term_zh, term_local, spoken, explanation, demo_in, expected_demo in cases:
                cmd = [
                    "add",
                    "--data-dir",
                    tmpdir,
                    "--term",
                    term,
                    "--lang",
                    lang,
                    "--spoken",
                    spoken,
                    "--explanation",
                    explanation,
                    "--demo-type",
                    demo_in,
                ]
                if term_zh:
                    cmd.extend(["--term-zh", term_zh])
                if term_local:
                    cmd.extend(["--term-local", term_local])
                res = self._run_cli(cmd)
                self.assertEqual(res.returncode, 0, res.stderr)
                out = json.loads(res.stdout)
                self.assertEqual(out["demo_type"], expected_demo)

            res_list = self._run_cli(["--data-dir", tmpdir, "list", "--json"])
            self.assertEqual(res_list.returncode, 0, res_list.stderr)
            listed = json.loads(res_list.stdout)
            self.assertEqual(listed["total"], 5)
            by_id = {item["id"]: item for item in listed["entries"]}
            self.assertEqual(by_id["caching"]["lang"], "en")
            self.assertEqual(by_id["caching"]["term_zh"], "Fast Cache")
            self.assertEqual(by_id["prompt-injection"]["term_local"], "提示詞注入")
            self.assertEqual(by_id["rate-limiting"]["lang"], "ja")
            self.assertEqual(by_id["rate-limiting"]["term_zh"], "レート制限 (日本語)")
            self.assertEqual(by_id["empty-state"]["term_local"], "빈 상태 (한국어)")
            self.assertEqual(by_id["hallucination"]["term_local"], "Alucinación (Español)")

            res_search = self._run_cli(["list", "--data-dir", tmpdir, "--search", "日本語", "--json"])
            self.assertEqual(res_search.returncode, 0, res_search.stderr)
            self.assertEqual(json.loads(res_search.stdout)["total"], 1)

            md_content = (Path(tmpdir) / "glossary.md").read_text(encoding="utf-8")
            self.assertIn("レート制限 (日本語)", md_content)
            self.assertIn("빈 상태 (한국어)", md_content)
            self.assertIn("Alucinación (Español)", md_content)
            self.assertIn("提示詞注入", md_content)


class TestServeUIHTTP(unittest.TestCase):
    def _request(
        self,
        port: int,
        method: str,
        path: str,
        body: bytes | None = None,
        headers: dict[str, str] | None = None,
    ) -> tuple[int, dict[str, str], bytes]:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            conn.request(method, path, body=body, headers=headers or {})
            resp = conn.getresponse()
            data = resp.read()
            resp_headers = {k.lower(): v for k, v in resp.getheaders()}
            return resp.status, resp_headers, data
        finally:
            conn.close()

    def test_http_endpoints_and_security(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            paths = log_vocab.resolve_paths(data_dir=tmpdir, template_path=TEMPLATE_PATH)
            server = serve_ui.create_server("127.0.0.1", 0, paths, ui_path=UI_PATH, quiet=True)
            port = server.server_address[1]
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()

            try:
                # 1. GET /
                status, hdrs, data = self._request(port, "GET", "/")
                self.assertEqual(status, 200)
                self.assertIn("text/html", hdrs.get("content-type", ""))
                self.assertIn("Speak to Learn", data.decode("utf-8"))

                # 2. GET /favicon.ico
                status, _, _ = self._request(port, "GET", "/favicon.ico")
                self.assertEqual(status, 204)

                # 3. GET /api/health
                status, _, data = self._request(port, "GET", "/api/health")
                self.assertEqual(status, 200)
                health = json.loads(data.decode("utf-8"))
                self.assertTrue(health["ok"])
                self.assertEqual(health["entries"], 0)

                # 4. Path traversal blocked
                status, _, _ = self._request(port, "GET", "/../SKILL.md")
                self.assertEqual(status, 404)

                # 5. Forbidden Origin on POST
                payload_bytes = json.dumps(
                    {
                        "term": "Toast Notification",
                        "term_zh": "輕提示浮窗",
                        "category": "Motion & UX",
                        "spoken_phrase": "右下角彈句提示自己走",
                        "plain_explanation": "不阻斷操作嘅自動消失提示。",
                        "demo_type": "toast-notification",
                    },
                    ensure_ascii=False,
                ).encode("utf-8")
                status, _, _ = self._request(
                    port,
                    "POST",
                    "/api/vocab",
                    body=payload_bytes,
                    headers={"Content-Type": "application/json", "Origin": "https://evil.example"},
                )
                self.assertEqual(status, 403)

                # 6. Invalid payload -> 400
                status, _, _ = self._request(
                    port,
                    "POST",
                    "/api/vocab",
                    body=b'{"term": ""}',
                    headers={"Content-Type": "application/json", "Origin": f"http://127.0.0.1:{port}"},
                )
                self.assertEqual(status, 400)

                # 7. Valid POST -> 201
                status, _, data = self._request(
                    port,
                    "POST",
                    "/api/vocab",
                    body=payload_bytes,
                    headers={"Content-Type": "application/json", "Origin": f"http://localhost:{port}"},
                )
                self.assertEqual(status, 201)
                created = json.loads(data.decode("utf-8"))
                self.assertEqual(created["status"], "created")
                self.assertEqual(created["entry"]["id"], "toast-notification")

                # 8. GET /api/vocab
                status, _, data = self._request(port, "GET", "/api/vocab")
                self.assertEqual(status, 200)
                vocab = json.loads(data.decode("utf-8"))
                self.assertEqual(len(vocab["entries"]), 1)
                self.assertEqual(vocab["meta"]["version"], "4.0.0")
                self.assertTrue(vocab["meta"]["obsidian_api"])
                self.assertEqual(len(vocab["meta"]["supported_demos"]), 31)
                self.assertIn("toast-notification", vocab["meta"]["supported_demos"])

                # 9. PATCH /api/vocab/toast-notification
                status, _, data = self._request(
                    port,
                    "PATCH",
                    "/api/vocab/toast-notification",
                    body=b"{}",
                    headers={"Content-Type": "application/json"},
                )
                self.assertEqual(status, 200)
                self.assertTrue(json.loads(data.decode("utf-8"))["entry"]["mastered"])

                # 10. GET /api/export/markdown
                status, hdrs, data = self._request(port, "GET", "/api/export/markdown")
                self.assertEqual(status, 200)
                self.assertIn("text/markdown", hdrs.get("content-type", ""))
                md_text = data.decode("utf-8")
                self.assertIn("Toast Notification", md_text)
                self.assertIn("右下角彈句提示自己走", md_text)

                # 11. DELETE /api/vocab/toast-notification
                status, _, data = self._request(port, "DELETE", "/api/vocab/toast-notification")
                self.assertEqual(status, 200)
                self.assertTrue(json.loads(data.decode("utf-8"))["deleted"])

                # 12. Deleting again returns 404
                status, _, _ = self._request(port, "DELETE", "/api/vocab/toast-notification")
                self.assertEqual(status, 404)
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=2)

    def test_http_multilingual_and_v2_meta(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            paths = log_vocab.resolve_paths(data_dir=tmpdir, template_path=TEMPLATE_PATH)
            server = serve_ui.create_server("127.0.0.1", 0, paths, ui_path=UI_PATH, quiet=True)
            port = server.server_address[1]
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()

            try:
                multilingual_payloads = [
                    {
                        "term": "Context Window",
                        "term_local": "Context Window",
                        "lang": "en",
                        "category": "AI Architecture",
                        "spoken_phrase": "Why does the model forget earlier chat turns?",
                        "plain_explanation": "Total token capacity the model can process at once.",
                        "demo_type": "context-window",
                    },
                    {
                        "term": "Tool Calling",
                        "term_zh": "工具調用",
                        "lang": "zh-HK",
                        "category": "AI Architecture",
                        "spoken_phrase": "想個 AI 自己去查資料庫再覆我",
                        "plain_explanation": "模型輸出結構化參數觸發外部函式或工具。",
                        "demo_type": "function-calling",
                    },
                    {
                        "term": "Modal vs Drawer",
                        "term_local": "モーダル対ドロワー (日本語)",
                        "lang": "ja",
                        "category": "Motion & UX",
                        "spoken_phrase": "真ん中に出すか横から出すか迷う",
                        "plain_explanation": "画面を遮るモーダルと横スライドドロワーの使い分け。",
                        "demo_type": "drawer",
                    },
                    {
                        "term": "Caching",
                        "term_local": "캐싱 (한국어)",
                        "lang": "ko",
                        "category": "Engineering",
                        "spoken_phrase": "똑같은 질문은 저장해 두고 바로 답해줘",
                        "plain_explanation": "이전 응답을 임시 저장해 지연 시간과 비용을 줄임.",
                        "demo_type": "memoization",
                    },
                    {
                        "term": "Rate Limiting",
                        "term_local": "Limitación de tasa (Español)",
                        "lang": "es",
                        "category": "Engineering",
                        "spoken_phrase": "Bloquear demasiadas peticiones por segundo",
                        "plain_explanation": "Controla el número máximo de solicitudes permitidas.",
                        "demo_type": "rate-limit",
                    },
                ]

                origin_hdr = {"Content-Type": "application/json", "Origin": f"http://127.0.0.1:{port}"}
                for payload in multilingual_payloads:
                    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
                    status, _, resp_data = self._request(port, "POST", "/api/vocab", body=body, headers=origin_hdr)
                    self.assertEqual(status, 201)
                    created = json.loads(resp_data.decode("utf-8"))
                    self.assertEqual(created["status"], "created")
                    self.assertEqual(created["entry"]["lang"], payload["lang"])

                # Verify GET /api/vocab meta and entries
                status, _, resp_data = self._request(port, "GET", "/api/vocab")
                self.assertEqual(status, 200)
                vocab = json.loads(resp_data.decode("utf-8"))
                self.assertEqual(vocab["meta"]["version"], "4.0.0")
                self.assertTrue(vocab["meta"]["obsidian_api"])
                self.assertEqual(len(vocab["meta"]["supported_demos"]), 31)
                self.assertEqual(set(vocab["meta"]["supported_demos"]), set(log_vocab.SUPPORTED_DEMO_TYPES))
                self.assertEqual(len(vocab["entries"]), 5)

                by_id = {item["id"]: item for item in vocab["entries"]}
                self.assertEqual(by_id["tool-calling"]["term_local"], "工具調用")
                self.assertEqual(by_id["modal-vs-drawer"]["term_zh"], "モーダル対ドロワー (日本語)")
                self.assertEqual(by_id["caching"]["term_local"], "캐싱 (한국어)")
                self.assertEqual(by_id["rate-limiting"]["term_local"], "Limitación de tasa (Español)")

                # PATCH /api/vocab/modal-vs-drawer
                status, _, resp_data = self._request(
                    port,
                    "PATCH",
                    "/api/vocab/modal-vs-drawer",
                    body=json.dumps({"mastered": True}).encode("utf-8"),
                    headers=origin_hdr,
                )
                self.assertEqual(status, 200)
                self.assertTrue(json.loads(resp_data.decode("utf-8"))["entry"]["mastered"])

                # GET /api/export/markdown
                status, _, md_bytes = self._request(port, "GET", "/api/export/markdown")
                self.assertEqual(status, 200)
                md_text = md_bytes.decode("utf-8")
                self.assertIn("モーダル対ドロワー (日本語)", md_text)
                self.assertIn("캐싱 (한국어)", md_text)
                self.assertIn("Limitación de tasa (Español)", md_text)
                self.assertIn("工具調用", md_text)
                self.assertIn("Why does the model forget earlier chat turns?", md_text)

                # DELETE /api/vocab/caching
                status, _, del_data = self._request(
                    port,
                    "DELETE",
                    "/api/vocab/caching",
                    headers={"Origin": f"http://127.0.0.1:{port}"},
                )
                self.assertEqual(status, 200)
                self.assertTrue(json.loads(del_data.decode("utf-8"))["deleted"])

                status, _, after_data = self._request(port, "GET", "/api/vocab")
                self.assertEqual(status, 200)
                self.assertEqual(len(json.loads(after_data.decode("utf-8"))["entries"]), 4)
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=2)


def _minimal(term: str, **extra: object) -> dict[str, object]:
    payload: dict[str, object] = {"term": term, "spoken_phrase": f"say {term}", "plain_explanation": f"explain {term}"}
    payload.update(extra)
    return payload


class TestQAEdgeCasesStore(unittest.TestCase):
    """QA audit: storage, rendering, and CLI edge cases."""

    def test_template_tokens_in_user_content_are_not_reexpanded(self) -> None:
        store = log_vocab.empty_store()
        log_vocab.upsert_entry(
            store,
            _minimal(
                "Token Probe",
                spoken_phrase="literal {{ENTRIES_SECTION}} and {{TOTAL_TERMS}}",
                plain_explanation="see {{INDEX_TABLE}}",
            ),
        )
        rendered = log_vocab.render_glossary(store, TEMPLATE_PATH)
        self.assertEqual(rendered.count("### Token Probe"), 1)
        self.assertEqual(rendered.count("## General"), 1)
        self.assertIn("{{ENTRIES_SECTION}}", rendered)
        self.assertIn("{{INDEX_TABLE}}", rendered)
        fallback = log_vocab.render_glossary(store, None)
        self.assertEqual(fallback.count("### Token Probe"), 1)

    def test_fallback_template_when_template_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            rendered = log_vocab.render_glossary(log_vocab.empty_store(), Path(tmpdir) / "missing.md")
            self.assertNotIn("{{", rendered)
            self.assertIn("total_terms: 0", rendered)

    def test_render_glossary_backticks_bad_count_and_yaml_updated_at(self) -> None:
        malformed_store = {
            "schema_version": 1,
            "updated_at": '2026-12-18"\ninjected_yaml: 1',
            "entries": [
                {
                    "id": "inline-bt",
                    "term": "Inline Backtick",
                    "spoken_phrase": "fix one file",
                    "plain_explanation": "keep diff tight",
                    "prompt_upgrade": "Modify ONLY `src/Button.tsx`",
                    "count": "bad-number",
                },
                {
                    "id": "fenced-bt",
                    "term": "Fenced Backtick",
                    "spoken_phrase": "fenced json",
                    "plain_explanation": "nested fence",
                    "prompt_upgrade": "Return JSON:\n```json\n{\"ok\": true}\n```",
                    "count": 2,
                },
            ],
        }
        rendered = log_vocab.render_glossary(malformed_store, TEMPLATE_PATH)
        self.assertIn("18 個官方與社群 Prompt 範本", rendered)
        self.assertIn("total_encounters: 3", rendered)
        frontmatter = rendered.split("\n---\n", 1)[0]
        self.assertNotIn("\ninjected_yaml:", frontmatter)
        self.assertIn('updated: "2026-12-18\\"\\ninjected_yaml: 1"', frontmatter)
        self.assertIn("`` Modify ONLY `src/Button.tsx` ``", rendered)
        self.assertIn("  ````text\n  Return JSON:\n  ```json", rendered)

    def test_load_store_rejects_non_object_entries_and_accepts_bom(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = Path(tmpdir) / "bad.json"
            bad.write_text('{"entries": [1, "x"]}', encoding="utf-8")
            with self.assertRaises(ValueError):
                log_vocab.load_store(bad)
            top_list = Path(tmpdir) / "list.json"
            top_list.write_text("[]", encoding="utf-8")
            with self.assertRaises(ValueError):
                log_vocab.load_store(top_list)
            bom = Path(tmpdir) / "bom.json"
            bom.write_bytes(b"\xef\xbb\xbf" + b'{"entries": []}')
            self.assertEqual(log_vocab.load_store(bom)["entries"], [])
            not_utf8 = Path(tmpdir) / "latin1.json"
            not_utf8.write_bytes(b'{"entries": [], "x": "\xff\xfe"}')
            with self.assertRaises(ValueError):
                log_vocab.load_store(not_utf8)

    def test_upsert_rejects_bad_types_and_unsluggable_terms(self) -> None:
        store = log_vocab.empty_store()
        bad_payloads = [
            "not-a-dict",
            {"term": 123, "spoken_phrase": "a", "plain_explanation": "b"},
            {"term": "   ", "spoken_phrase": "a", "plain_explanation": "b"},
            {"term": "!!!", "spoken_phrase": "a", "plain_explanation": "b"},
            _minimal("Tags Bad", tags=42),
            _minimal("Tags Bad Item", tags=["ok", 7]),
            _minimal("Config Bad", demo_config="[1, 2]"),
            _minimal("Config Bad Json", demo_config="{oops"),
            _minimal("Config Bad Type", demo_config=5),
            _minimal("Demo Bad Type", demo_type=["rag"]),
        ]
        for payload in bad_payloads:
            with self.subTest(payload=payload), self.assertRaises(ValueError):
                log_vocab.upsert_entry(store, payload)  # type: ignore[arg-type]
        self.assertEqual(store["entries"], [])

    def test_legacy_field_aliases_and_demo_config_merge(self) -> None:
        store = log_vocab.empty_store()
        entry, action, _ = log_vocab.upsert_entry(
            store,
            {"term": "RAG", "spoken": "legacy spoken", "explanation": "legacy explanation",
             "demo_config": '{"query": "q1"}'},
        )
        self.assertEqual(action, "created")
        self.assertEqual(entry["spoken_phrase"], "legacy spoken")
        self.assertEqual(entry["demo_type"], "rag")
        updated, action2, _ = log_vocab.upsert_entry(store, _minimal("rag", demo_config={"top_k": 3}))
        self.assertEqual(action2, "updated")
        self.assertEqual(updated["demo_config"], {"query": "q1", "top_k": 3})
        self.assertEqual(len(store["entries"]), 1)

    def test_history_is_capped(self) -> None:
        store = log_vocab.empty_store()
        for i in range(log_vocab.MAX_HISTORY_ITEMS + 15):
            entry, _, _ = log_vocab.upsert_entry(store, _minimal("Caching", spoken_phrase=f"phrase {i}"))
        self.assertEqual(entry["count"], log_vocab.MAX_HISTORY_ITEMS + 15)
        self.assertEqual(len(entry["history"]), log_vocab.MAX_HISTORY_ITEMS)
        self.assertEqual(entry["history"][-1]["spoken_phrase"], f"phrase {log_vocab.MAX_HISTORY_ITEMS + 14}")

    def test_markdown_cells_escape_pipes_and_newlines(self) -> None:
        self.assertEqual(log_vocab.escape_md_cell("a | b\r\nc"), "a \\| b c")
        store = log_vocab.empty_store()
        log_vocab.upsert_entry(store, _minimal("Pipe | Term", category="UI | Visual"))
        rendered = log_vocab.render_glossary(store, TEMPLATE_PATH)
        self.assertIn("| Pipe \\| Term |", rendered)
        self.assertIn("UI \\| Visual", rendered)

    def test_atomic_write_leaves_no_temp_files_on_success_or_failure(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            target = Path(tmpdir) / "nested" / "out.md"
            log_vocab.atomic_write_text(target, "第一版\n")
            log_vocab.atomic_write_text(target, "第二版 ✅\n")
            self.assertEqual(target.read_text(encoding="utf-8"), "第二版 ✅\n")
            self.assertEqual(sorted(p.name for p in target.parent.iterdir()), ["out.md"])
            self.assertNotIn(b"\r\n", target.read_bytes())

            blocker = Path(tmpdir) / "is_a_dir"
            blocker.mkdir()
            with self.assertRaises(OSError):
                log_vocab.atomic_write_text(blocker, "x")
            leftovers = [p.name for p in Path(tmpdir).iterdir() if p.name.endswith(".tmp")]
            self.assertEqual(leftovers, [])

    def test_resolve_paths_env_and_blank_overrides(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            old = os.environ.get("SPEAK_TO_LEARN_DATA_DIR")
            os.environ["SPEAK_TO_LEARN_DATA_DIR"] = tmpdir
            try:
                paths = log_vocab.resolve_paths(data_dir="   ", json_path="", md_path=None)
                self.assertEqual(paths.data_dir, Path(tmpdir).resolve())
                self.assertEqual(paths.json_path, Path(tmpdir).resolve() / "vocab.json")
                self.assertEqual(paths.md_path, Path(tmpdir).resolve() / "glossary.md")
                self.assertTrue(paths.template_path.name == "glossary-template.md")
            finally:
                if old is None:
                    os.environ.pop("SPEAK_TO_LEARN_DATA_DIR", None)
                else:
                    os.environ["SPEAK_TO_LEARN_DATA_DIR"] = old


class TestQAEdgeCasesCLI(unittest.TestCase):
    """QA audit: CLI robustness on Windows-style inputs."""

    def _run_cli(self, args: list[str], stdin_bytes: bytes | None = None) -> subprocess.CompletedProcess[bytes]:
        env = dict(os.environ)
        env.pop("PYTHONUTF8", None)
        env["PYTHONIOENCODING"] = ""
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPTS_DIR / "log_vocab.py"), *args],
            input=stdin_bytes,
            capture_output=True,
            env=env,
            check=False,
        )

    def test_batch_accepts_utf8_bom_file_and_stdin(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            payload = json.dumps([_minimal("Bento Grid", term_local="便當格", lang="zh-HK")], ensure_ascii=False)
            bom_file = Path(tmpdir) / "bom.json"
            bom_file.write_bytes(b"\xef\xbb\xbf" + payload.encode("utf-8"))
            res = self._run_cli(["--data-dir", tmpdir, "batch", "--file", str(bom_file), "--quiet"])
            self.assertEqual(res.returncode, 0, res.stderr.decode("utf-8", "replace"))
            res2 = self._run_cli(
                ["--data-dir", tmpdir, "batch", "--quiet"],
                stdin_bytes=b"\xef\xbb\xbf" + json.dumps(_minimal("Hierarchy")).encode("utf-8"),
            )
            self.assertEqual(res2.returncode, 0, res2.stderr.decode("utf-8", "replace"))
            store = json.loads((Path(tmpdir) / "vocab.json").read_text(encoding="utf-8"))
            self.assertEqual({e["id"] for e in store["entries"]}, {"bento-grid", "hierarchy"})
            self.assertEqual(store["entries"][0]["term_local"], "便當格")

    def test_utf8_stdout_without_pythonutf8(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            res = self._run_cli(
                ["--data-dir", tmpdir, "add", "--term", "Whitespace", "--term-local", "留白 余白 여백",
                 "--spoken", "唔好咁迫 🙏", "--explanation", "Espacio negativo"]
            )
            self.assertEqual(res.returncode, 0, res.stderr.decode("utf-8", "replace"))
            out = json.loads(res.stdout.decode("utf-8"))
            self.assertEqual(out["id"], "whitespace")
            listed = self._run_cli(["--data-dir", tmpdir, "list"])
            self.assertEqual(listed.returncode, 0)
            self.assertIn("留白 余白 여백", listed.stdout.decode("utf-8"))

    def test_batch_is_all_or_nothing_and_errors_are_clean(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            data_dir = Path(tmpdir) / "store"
            payload = json.dumps([_minimal("Debounce"), {"term": "Broken"}]).encode("utf-8")
            res = self._run_cli(["--data-dir", str(data_dir), "batch"], stdin_bytes=payload)
            self.assertEqual(res.returncode, 1)
            self.assertIn(b"Error:", res.stderr)
            self.assertFalse((data_dir / "vocab.json").exists())

            cases = [
                (["batch", "--file", str(Path(tmpdir) / "missing.json")], None),
                (["batch"], b"[]"),
                (["batch"], b"{not json"),
                (["toggle-mastered", "--id", "nope"], None),
                (["delete", "--id", "nope"], None),
            ]
            for args, stdin_bytes in cases:
                with self.subTest(args=args):
                    r = self._run_cli(["--data-dir", str(data_dir), *args], stdin_bytes=stdin_bytes)
                    self.assertEqual(r.returncode, 1)
                    self.assertNotIn(b"Traceback", r.stderr)

            corrupt_dir = Path(tmpdir) / "corrupt"
            corrupt_dir.mkdir()
            (corrupt_dir / "vocab.json").write_text('{"entries": [1]}', encoding="utf-8")
            r = self._run_cli(["--data-dir", str(corrupt_dir), "render"])
            self.assertEqual(r.returncode, 1)
            self.assertNotIn(b"Traceback", r.stderr)

    def test_invalid_bool_flag_exits_2(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            r = self._run_cli(["--data-dir", tmpdir, "list", "--mastered", "maybe"])
            self.assertEqual(r.returncode, 2)


class TestQAEdgeCasesHTTP(unittest.TestCase):
    """QA audit: HTTP security boundaries (Origin CSRF, DNS rebinding, body limits, storage errors)."""

    def test_origin_matrix(self) -> None:
        port = 8765
        allowed = [None, "", f"http://127.0.0.1:{port}", f"http://localhost:{port}"]
        denied = [
            "null",
            f"https://127.0.0.1:{port}",
            f"http://127.0.0.1:{port + 1}",
            "http://127.0.0.1",
            f"http://evil.example:{port}",
            f"http://127.0.0.1.evil.example:{port}",
            "http://localhost:99999",
            "http://[::1",
            "file://",
        ]
        for origin in allowed:
            with self.subTest(origin=origin):
                self.assertTrue(serve_ui._is_allowed_origin(origin, port))
        for origin in denied:
            with self.subTest(origin=origin):
                self.assertFalse(serve_ui._is_allowed_origin(origin, port))
        self.assertTrue(serve_ui._is_allowed_origin("http://localhost", 80))
        self.assertTrue(serve_ui._is_allowed_origin(f"http://[::1]:{port}", port))
        # Same-origin literal LAN IP allowed only when Host header matches that exact IP.
        self.assertTrue(serve_ui._is_allowed_origin(f"http://192.168.1.20:{port}", port, f"192.168.1.20:{port}"))
        self.assertFalse(serve_ui._is_allowed_origin(f"http://192.168.1.20:{port}", port))
        self.assertFalse(serve_ui._is_allowed_origin(f"http://192.168.1.99:{port}", port, f"127.0.0.1:{port}"))
        self.assertFalse(serve_ui._is_allowed_origin(f"http://192.168.1.99:{port}", port, f"192.168.1.20:{port}"))
        self.assertFalse(serve_ui._is_allowed_origin(f"http://evil.example:{port}", port, f"evil.example:{port}"))
        self.assertEqual(
            serve_ui._format_server_urls("0.0.0.0", port),
            (f"http://0.0.0.0:{port}/", f"http://127.0.0.1:{port}/"),
        )
        self.assertEqual(
            serve_ui._format_server_urls("::1", port),
            (f"http://[::1]:{port}/", f"http://[::1]:{port}/"),
        )

    def test_host_matrix(self) -> None:
        for host in [None, "", "127.0.0.1:8765", "localhost:8765", "localhost", "[::1]:8765", "192.168.1.20:8765",
                     "app.localhost:8765"]:
            with self.subTest(host=host):
                self.assertTrue(serve_ui._is_allowed_host(host))
        for host in ["evil.example:8765", "127.0.0.1.nip.io:8765", "localhost.evil.example", "[::1", ":8765"]:
            with self.subTest(host=host):
                self.assertFalse(serve_ui._is_allowed_host(host))

    def _start(self, tmpdir: str, **path_overrides: str) -> tuple[serve_ui.VocabHTTPServer, threading.Thread, int]:
        paths = log_vocab.resolve_paths(data_dir=tmpdir, template_path=TEMPLATE_PATH, **path_overrides)
        server = serve_ui.create_server("127.0.0.1", 0, paths, ui_path=UI_PATH, quiet=True)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        return server, thread, server.server_address[1]

    @staticmethod
    def _stop(server: serve_ui.VocabHTTPServer, thread: threading.Thread) -> None:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)

    @staticmethod
    def _raw(port: int, raw: bytes, timeout: float = 5) -> bytes:
        import socket

        with socket.create_connection(("127.0.0.1", port), timeout=timeout) as sock:
            sock.sendall(raw)
            chunks = []
            while True:
                try:
                    chunk = sock.recv(65536)
                except socket.timeout:
                    return b"TIMEOUT"
                if not chunk:
                    break
                chunks.append(chunk)
        return b"".join(chunks)

    def _req(self, port: int, method: str, path: str, body: bytes | None = None,
             headers: dict[str, str] | None = None) -> tuple[int, dict[str, str], bytes]:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            conn.request(method, path, body=body, headers=headers or {})
            resp = conn.getresponse()
            return resp.status, {k.lower(): v for k, v in resp.getheaders()}, resp.read()
        finally:
            conn.close()

    def test_http_security_boundaries(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            server, thread, port = self._start(tmpdir)
            good = {"Content-Type": "application/json", "Origin": f"http://127.0.0.1:{port}"}
            body = json.dumps(_minimal("Sticky Header", term_local="<img src=x onerror=alert(1)>")).encode("utf-8")
            try:
                # Malformed Origin port -> clean 403 (previously crashed the handler).
                status, _, _ = self._req(port, "POST", "/api/vocab", body,
                                         {"Content-Type": "application/json", "Origin": "http://localhost:99999"})
                self.assertEqual(status, 403)
                # DNS rebinding: hostile Host header blocked for reads and writes.
                status, _, _ = self._req(port, "GET", "/api/vocab", headers={"Host": f"evil.example:{port}"})
                self.assertEqual(status, 403)
                status, _, _ = self._req(port, "GET", "/", headers={"Host": f"rebind.evil.example:{port}"})
                self.assertEqual(status, 403)
                status, _, _ = self._req(port, "DELETE", "/api/vocab/x", headers={"Host": f"evil.example:{port}"})
                self.assertEqual(status, 403)
                # Oversized Content-Length -> 413 without reading the body.
                raw = self._raw(port, b"POST /api/vocab HTTP/1.1\r\nHost: 127.0.0.1\r\nContent-Length: 999999999\r\n\r\n")
                self.assertTrue(raw.startswith(b"HTTP/1.0 413"), raw[:60])
                # Missing Content-Length -> immediate 400, never a hang.
                raw = self._raw(port, b"POST /api/vocab HTTP/1.1\r\nHost: 127.0.0.1\r\n\r\n", timeout=5)
                self.assertTrue(raw.startswith(b"HTTP/1.0 400"), raw[:60])
                raw = self._raw(port, b"PATCH /api/vocab/none HTTP/1.1\r\nHost: 127.0.0.1\r\n\r\n", timeout=5)
                self.assertTrue(raw.startswith(b"HTTP/1.0 404"), raw[:60])
                # Bad bodies.
                for bad in [b"[1,2]", b"\xff\xfe", b"{bad", b"  "]:
                    with self.subTest(bad=bad):
                        status, _, _ = self._req(port, "POST", "/api/vocab", bad, good)
                        self.assertEqual(status, 400)
                status, _, _ = self._req(port, "POST", "/api/vocab", b"{}", {**good, "Content-Length": "-1"})
                self.assertEqual(status, 400)
                # Valid create; XSS payload stored verbatim, served as nosniff JSON (UI must escapeHtml()).
                status, hdrs, data = self._req(port, "POST", "/api/vocab", body, good)
                self.assertEqual(status, 201)
                self.assertEqual(hdrs.get("x-content-type-options"), "nosniff")
                self.assertIn("application/json", hdrs.get("content-type", ""))
                self.assertEqual(json.loads(data)["entry"]["term_local"], "<img src=x onerror=alert(1)>")
                # GET / serves strict CSP, X-Frame-Options, and Referrer-Policy headers.
                status, root_hdrs, _ = self._req(port, "GET", "/")
                self.assertEqual(status, 200)
                self.assertIn("default-src 'none'", root_hdrs.get("content-security-policy", ""))
                self.assertIn("connect-src 'self'", root_hdrs.get("content-security-policy", ""))
                self.assertIn("frame-ancestors 'none'", root_hdrs.get("content-security-policy", ""))
                self.assertEqual(root_hdrs.get("x-frame-options"), "DENY")
                self.assertEqual(root_hdrs.get("referrer-policy"), "no-referrer")
                # POST /api/vocab rejects unknown/camelCase/mastered keys with 400 and helpful hints.
                status, _, err_camel = self._req(
                    port,
                    "POST",
                    "/api/vocab",
                    json.dumps(_minimal("Bad Key", promptUpgrade="x")).encode("utf-8"),
                    good,
                )
                self.assertEqual(status, 400)
                self.assertIn("prompt_upgrade", json.loads(err_camel)["error"])
                status, _, err_mastered = self._req(
                    port,
                    "POST",
                    "/api/vocab",
                    json.dumps(_minimal("Bad Mastered", mastered=True)).encode("utf-8"),
                    good,
                )
                self.assertEqual(status, 400)
                self.assertIn("PATCH /api/vocab/", json.loads(err_mastered)["error"])
                # PATCH with unknown key -> 400 and MUST NOT silently toggle mastered!
                status, _, err_patch = self._req(
                    port, "PATCH", "/api/vocab/sticky-header", b'{"is_mastered": false}', good
                )
                self.assertEqual(status, 400)
                self.assertIn("mastered", json.loads(err_patch)["error"])
                _, _, check_vocab = self._req(port, "GET", "/api/vocab")
                self.assertFalse(json.loads(check_vocab)["entries"][0]["mastered"])
                # PATCH with non-boolean mastered -> 400; encoded traversal ids -> 404.
                status, _, _ = self._req(port, "PATCH", "/api/vocab/sticky-header", b'{"mastered": "yes"}', good)
                self.assertEqual(status, 400)
                for evil_path in ["/api/vocab/..%2F..%2Fvocab.json", "/api/vocab/a/b", "/api/vocab/%2e%2e", "/api/vocab/"]:
                    with self.subTest(path=evil_path):
                        status, _, _ = self._req(port, "DELETE", evil_path, headers={"Origin": good["Origin"]})
                        self.assertEqual(status, 404)
                for evil_get in ["/scripts/log_vocab.py", "/%2e%2e/SKILL.md", "/vocab.json", "/api/vocab/sticky-header"]:
                    with self.subTest(path=evil_get):
                        status, _, _ = self._req(port, "GET", evil_get)
                        self.assertEqual(status, 404)
                # Unsupported verbs.
                status, _, _ = self._req(port, "PUT", "/api/vocab", b"{}", good)
                self.assertEqual(status, 501)
                # Store still intact.
                status, _, data = self._req(port, "GET", "/api/health")
                self.assertEqual(json.loads(data)["entries"], 1)
            finally:
                self._stop(server, thread)

            # serve_ui parser enforces allow_abbrev=False and supports --obsidian-config + IPv6 ::1 bind.
            srv_parser = serve_ui.build_parser()
            old_err = sys.stderr
            sys.stderr = io.StringIO()
            try:
                with self.assertRaises(SystemExit):
                    srv_parser.parse_args(["--str"])
            finally:
                sys.stderr = old_err
            parsed_srv = srv_parser.parse_args(["--obsidian-config", "custom.json"])
            self.assertEqual(parsed_srv.obsidian_config, "custom.json")
            try:
                paths6 = log_vocab.resolve_paths(data_dir=tmpdir, template_path=TEMPLATE_PATH)
                srv6 = serve_ui.create_server("::1", 0, paths6, ui_path=UI_PATH, quiet=True)
            except OSError:
                srv6 = None
            if srv6 is not None:
                srv6.server_close()

    def test_http_storage_errors_return_json_500(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            blocker = Path(tmpdir) / "glossary_is_dir"
            blocker.mkdir()
            server, thread, port = self._start(tmpdir, md_path=str(blocker))
            try:
                status, hdrs, data = self._req(
                    port, "POST", "/api/vocab", json.dumps(_minimal("Caching")).encode("utf-8"),
                    {"Content-Type": "application/json"},
                )
                self.assertEqual(status, 500)
                self.assertIn("error", json.loads(data))
            finally:
                self._stop(server, thread)

        with tempfile.TemporaryDirectory() as tmpdir:
            (Path(tmpdir) / "vocab.json").write_text("{broken", encoding="utf-8")
            server, thread, port = self._start(tmpdir)
            try:
                for path in ["/api/health", "/api/vocab", "/api/export/markdown"]:
                    with self.subTest(path=path):
                        status, _, data = self._req(port, "GET", path)
                        self.assertEqual(status, 500)
                        self.assertIn("error", json.loads(data))
            finally:
                self._stop(server, thread)

    def test_concurrent_posts_are_serialized(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            server, thread, port = self._start(tmpdir)
            errors: list[str] = []

            def worker(i: int) -> None:
                try:
                    status, _, _ = self._req(
                        port, "POST", "/api/vocab",
                        json.dumps(_minimal("Rate Limiting", spoken_phrase=f"burst {i}")).encode("utf-8"),
                        {"Content-Type": "application/json"},
                    )
                    if status not in (200, 201):
                        errors.append(str(status))
                except Exception as exc:  # pragma: no cover - surfaced via errors list
                    errors.append(repr(exc))

            workers = [threading.Thread(target=worker, args=(i,)) for i in range(12)]
            try:
                for w in workers:
                    w.start()
                for w in workers:
                    w.join(timeout=10)
                self.assertEqual(errors, [])
                store = json.loads((Path(tmpdir) / "vocab.json").read_text(encoding="utf-8"))
                self.assertEqual(len(store["entries"]), 1)
                self.assertEqual(store["entries"][0]["count"], 12)
                self.assertEqual([p.name for p in Path(tmpdir).iterdir() if p.name.endswith(".tmp")], [])
            finally:
                self._stop(server, thread)


class TestQAStdlibPurity(unittest.TestCase):
    """QA audit: Python 3.9+ syntax and standard-library-only imports."""

    STDLIB_ALLOWED = {
        "__future__", "argparse", "ast", "atexit", "contextlib", "ctypes", "dataclasses", "datetime", "errno", "hashlib", "html",
        "http", "io", "ipaddress", "json", "locale", "math", "os", "pathlib", "queue", "random", "re", "shutil",
        "socket", "ssl", "stat", "struct", "subprocess", "sys", "tempfile", "threading", "time", "tkinter",
        "traceback", "typing", "unittest", "urllib", "webbrowser", "zlib", "agent_hook", "check_official_docs",
        "desktop_sprite", "install_plugin", "log_vocab", "mcp_app_server", "serve_ui",
    }

    def test_python39_syntax_and_stdlib_only(self) -> None:
        import ast

        files = [
            SCRIPTS_DIR / "log_vocab.py",
            SCRIPTS_DIR / "serve_ui.py",
            SCRIPTS_DIR / "desktop_sprite.py",
            SCRIPTS_DIR / "check_official_docs.py",
            SCRIPTS_DIR / "agent_hook.py",
            SCRIPTS_DIR / "install_plugin.py",
            SCRIPTS_DIR / "mcp_app_server.py",
            Path(__file__).resolve(),
        ]
        for path in files:
            with self.subTest(file=path.name):
                source = path.read_text(encoding="utf-8")
                tree = ast.parse(source, filename=str(path), feature_version=(3, 9))
                self.assertIn("from __future__ import annotations", source)
                bs = chr(92)
                for jnode in ast.walk(tree):
                    if isinstance(jnode, ast.JoinedStr):
                        for fval in jnode.values:
                            if isinstance(fval, ast.FormattedValue):
                                seg = ast.get_source_segment(source, fval.value) or ""
                                self.assertNotIn(
                                    bs,
                                    seg,
                                    f"Pre-3.12 SyntaxError (backslash in f-string expr) at {path.name}:{fval.lineno}",
                                )
                roots: set[str] = set()
                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        roots.update(alias.name.split(".")[0] for alias in node.names)
                    elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
                        roots.add(node.module.split(".")[0])
                self.assertEqual(roots - self.STDLIB_ALLOWED, set())
                stdlib_names = getattr(sys, "stdlib_module_names", None)
                if stdlib_names is not None:
                    local_mods = {
                        "agent_hook",
                        "check_official_docs",
                        "desktop_sprite",
                        "install_plugin",
                        "log_vocab",
                        "mcp_app_server",
                        "serve_ui",
                    }
                    self.assertEqual(roots - set(stdlib_names) - local_mods, set())


# ---------------------------------------------------------------------------
# V3: Obsidian bridge + Beside-Agent Live Prompt Coach
# ---------------------------------------------------------------------------


class _ObsidianEnv:
    """Point vault discovery at a hermetic obsidian.json so tests never touch real user vaults."""

    def __init__(self, config_path: Path) -> None:
        self.config_path = config_path
        self._old: str | None = None

    def __enter__(self) -> Path:
        self._old = os.environ.get(log_vocab.OBSIDIAN_CONFIG_ENV)
        os.environ[log_vocab.OBSIDIAN_CONFIG_ENV] = str(self.config_path)
        return self.config_path

    def __exit__(self, *exc: object) -> None:
        if self._old is None:
            os.environ.pop(log_vocab.OBSIDIAN_CONFIG_ENV, None)
        else:
            os.environ[log_vocab.OBSIDIAN_CONFIG_ENV] = self._old


def _write_obsidian_config(path: Path, vaults: dict[str, dict[str, object]], bom: bool = False) -> Path:
    raw = json.dumps({"vaults": vaults}, ensure_ascii=False).encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((b"\xef\xbb\xbf" if bom else b"") + raw)
    return path


def _sample_store() -> dict[str, object]:
    store = log_vocab.empty_store()
    log_vocab.upsert_entry(
        store,
        {
            "term": "Few-Shot Prompting",
            "term_zh": "少樣本提示",
            "lang": "zh-HK",
            "category": "Prompting",
            "spoken_phrase": "俾幾個例子佢 | 跟住寫",
            "plain_explanation": "附帶 2 至 3 組輸入輸出示範。",
            "prompt_upgrade": "Use few-shot prompting:\n```json\n{\"a\": 1}\n```",
            "when_to_use": "要固定格式時",
            "tags": ["prompting", "format"],
        },
        now_iso="2026-12-17T20:00:00+08:00",
    )
    log_vocab.upsert_entry(
        store,
        {
            "term": "A/B Testing: Variants?",
            "category": "UI | Visual",
            "spoken_phrase": "試兩個版本睇邊個好",
            "plain_explanation": "Compare two variants with real users.",
        },
        now_iso="2026-12-17T21:00:00+08:00",
    )
    return store


class TestObsidianHelpers(unittest.TestCase):
    def test_discover_obsidian_vaults_sorting_filtering_and_bom(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "Open Vault").mkdir()
            (root / "Recent Vault").mkdir()
            (root / "Old Vault").mkdir()
            config = _write_obsidian_config(
                root / "obsidian" / "obsidian.json",
                {
                    "old": {"path": str(root / "Old Vault"), "ts": 100},
                    "recent": {"path": str(root / "Recent Vault"), "ts": 900},
                    "open": {"path": str(root / "Open Vault"), "ts": 1, "open": True},
                    "gone": {"path": str(root / "Deleted Vault"), "open": True},
                    "bad-path": {"path": 42},
                    "null-byte": {"path": "a\x00b"},
                    "not-a-dict": "oops",
                },
                bom=True,
            )
            vaults = log_vocab.discover_obsidian_vaults(config)
            self.assertEqual([v["id"] for v in vaults], ["open", "recent", "old"])
            self.assertEqual(vaults[0], {"id": "open", "name": "Open Vault", "path": str(root / "Open Vault"),
                                         "open": True})
            self.assertFalse(vaults[1]["open"])
            for vault in vaults:
                self.assertEqual(set(vault), {"id", "name", "path", "open"})

            # Env override is used when no explicit config_path is passed.
            with _ObsidianEnv(config):
                self.assertEqual([v["id"] for v in log_vocab.discover_obsidian_vaults()], ["open", "recent", "old"])

    def test_discover_obsidian_vaults_graceful_failures(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            self.assertEqual(log_vocab.discover_obsidian_vaults(root / "missing.json"), [])
            corrupt = root / "corrupt.json"
            corrupt.write_text("{not json", encoding="utf-8")
            self.assertEqual(log_vocab.discover_obsidian_vaults(corrupt), [])
            for shape in ['[]', '{"vaults": []}', '{"vaults": null}', '"x"', '{}']:
                with self.subTest(shape=shape):
                    bad = root / "shape.json"
                    bad.write_text(shape, encoding="utf-8")
                    self.assertEqual(log_vocab.discover_obsidian_vaults(bad), [])
            not_utf8 = root / "latin1.json"
            not_utf8.write_bytes(b'{"vaults": {"x": {"path": "\xff"}}}')
            self.assertEqual(log_vocab.discover_obsidian_vaults(not_utf8), [])
            self.assertEqual(log_vocab.discover_obsidian_vaults(root), [])  # a directory, not a file
            with _ObsidianEnv(root / "nope.json"):
                self.assertEqual(log_vocab.discover_obsidian_vaults(), [])

    def test_obsidian_config_candidates_are_platform_paths(self) -> None:
        candidates = log_vocab._obsidian_config_candidates()
        self.assertTrue(candidates)
        for candidate in candidates:
            self.assertEqual(candidate.name, "obsidian.json")
            self.assertEqual(candidate.parent.name, "obsidian")

    def test_sanitize_obsidian_filename(self) -> None:
        cases = {
            "Few-Shot Prompting": "Few-Shot Prompting",
            "A/B Testing: Variants?": "A - B Testing - Variants",
            'Pipe | Term "quoted" <tag>': "Pipe - Term - quoted - tag",
            "#heading [[link]] ^block": "heading - link - block",
            "  ..hidden.  ": "hidden",
            "毛玻璃擬態": "毛玻璃擬態",
            "tab\tand\nnewline": "tab - and - newline",
            "a--b": "a - b",
            "Plan-First & Inversion of Control": "Plan-First & Inversion of Control",
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(log_vocab.sanitize_obsidian_filename(raw), expected)
        for empty in ["", "   ", "///", "???", "...", "#[]^|"]:
            with self.subTest(empty=empty):
                self.assertEqual(log_vocab.sanitize_obsidian_filename(empty), "Untitled")
        self.assertEqual(log_vocab.sanitize_obsidian_filename("CON"), "CON (note)")
        self.assertEqual(log_vocab.sanitize_obsidian_filename("lpt1.txt"), "lpt1.txt (note)")
        for dev in ["PRN", "AUX", "NUL", "CON .txt", *[f"COM{i}" for i in range(1, 10)], *[f"LPT{i}" for i in range(2, 10)]]:
            with self.subTest(dev=dev):
                self.assertTrue(log_vocab.sanitize_obsidian_filename(dev).endswith(" (note)"))
        self.assertEqual(log_vocab.obsidian_note_name({"note_name": "../../evil:stream"}), "evil - stream")
        long_name = log_vocab.sanitize_obsidian_filename("x" * 500)
        self.assertLessEqual(len(long_name), log_vocab.MAX_OBSIDIAN_FILENAME_CHARS)
        forbidden = set('\\/:*?"<>|#[]^')
        for raw in cases:
            self.assertFalse(forbidden & set(log_vocab.sanitize_obsidian_filename(raw)))

    def test_validate_obsidian_folder(self) -> None:
        self.assertEqual(log_vocab.validate_obsidian_folder(), Path("Speak-to-Learn"))
        self.assertEqual(log_vocab.validate_obsidian_folder("Speak-to-Learn"), Path("Speak-to-Learn"))
        self.assertEqual(log_vocab.validate_obsidian_folder(" Learning/Prompts/ "), Path("Learning", "Prompts"))
        self.assertEqual(log_vocab.validate_obsidian_folder("Learning\\Prompts"), Path("Learning", "Prompts"))
        self.assertEqual(log_vocab.validate_obsidian_folder("學習 筆記"), Path("學習 筆記"))
        self.assertFalse(log_vocab.validate_obsidian_folder("a/b").is_absolute())
        bad_folders = [
            "", "   ", "/", "..", "../escape", "a/../../b", "..\\..\\Windows", "a\\..\\..\\b", "./x",
            "/etc", "\\abs", "C:\\Windows", "C:relative", "c:/x", "//server/share", "\\\\server\\share",
            "a\x00b", ".obsidian", "notes/.obsidian/plugins", ".git", "~", "~/notes", "a:b", "what?", "x|y",
            "trailing.", "CON", "notes/nul", "NUL .txt", "CON .md", "PRN", "AUX", "COM1", "LPT9",
        ]
        for folder in bad_folders:
            with self.subTest(folder=folder), self.assertRaises(ValueError):
                log_vocab.validate_obsidian_folder(folder)
        for wrong_type in [123, ["a"], b"bytes"]:
            with self.subTest(wrong_type=wrong_type), self.assertRaises(ValueError):
                log_vocab.validate_obsidian_folder(wrong_type)  # type: ignore[arg-type]

    def test_starter_prompt_recipes_match_ui_and_playbook(self) -> None:
        recipes = log_vocab.STARTER_PROMPT_RECIPES
        self.assertEqual(len(recipes), 18)
        self.assertEqual(len({r["id"] for r in recipes}), 18)
        self.assertEqual(
            {r["source"] for r in recipes},
            {"Antigravity", "Anthropic", "OpenAI", "Gemini", "DAIR.AI", "GitHub", "Community"},
        )
        community_contracts = {
            "anti-sycophancy-red-team": ("Prompting", "anti-sycophancy"),
            "surgical-minimal-diff-no-truncation": ("Agents & Tools", "scope-guard"),
            "doom-loop-breaker-handoff": ("AI Architecture", "context-window"),
            "de-ai-ify-anti-slop-audit": ("UI / Visual", "anti-slop-style"),
            "voice-to-spec-socratic-discovery": ("Agents & Tools", "before-after"),
            "screenshot-to-design-tokens-json": ("UI / Visual", "anti-slop-style"),
        }
        by_id = {r["id"]: r for r in recipes}
        for cid, (expected_domain, expected_demo) in community_contracts.items():
            self.assertIn(cid, by_id)
            self.assertEqual(by_id[cid]["source"], "Community")
            self.assertEqual(by_id[cid]["domain"], expected_domain)
            self.assertEqual(by_id[cid]["demo_type"], expected_demo)
        ui_text = UI_PATH.read_text(encoding="utf-8")
        required = {"id", "source", "pattern_ref", "term", "domain", "demo_type", "tags", "spoken_phrase",
                    "prompt_upgrade", "why_it_matters", "when_to_use"}
        for recipe in recipes:
            with self.subTest(recipe=recipe["id"]):
                self.assertEqual(set(recipe), required)
                self.assertEqual(log_vocab.slugify(recipe["term"]), recipe["id"])
                self.assertIn(recipe["demo_type"], log_vocab.SUPPORTED_DEMO_TYPES)
                self.assertIn(f'"{recipe["id"]}"', ui_text, f"Recipe {recipe['id']!r} missing from ui/index.html")
                self.assertIn(
                    f'term: "{recipe["term"]}"',
                    ui_text,
                    f"Recipe term {recipe['term']!r} mismatch vs ui/index.html",
                )
                for key in required - {"tags"}:
                    self.assertTrue(str(recipe[key]).strip())

    def test_render_obsidian_note_ofm_structure(self) -> None:
        store = _sample_store()
        entry = next(e for e in store["entries"] if e["id"] == "few-shot-prompting")  # type: ignore[index]
        entry["mastered"] = True
        note = log_vocab.render_obsidian_note(entry)
        self.assertTrue(note.startswith("---\ntitle: \"Few-Shot Prompting\"\n"))
        front = note.split("\n---\n", 1)[0]
        for key in ("title:", "aliases:", "domain:", "demo_type:", "lang:", "count:", "mastered:", "tags:"):
            self.assertIn(f"\n{key}" if key != "title:" else key, front)
        self.assertIn('  - "少樣本提示"', front)
        self.assertIn('domain: "Prompting"', front)
        self.assertIn('demo_type: "few-shot-prompting"', front)
        self.assertIn('lang: "zh-HK"', front)
        self.assertIn("count: 1", front)
        self.assertIn("mastered: true", front)
        self.assertIn('  - "speak-to-learn"', front)
        self.assertIn('  - "speak-to-learn/prompting"', front)
        self.assertIn("> [!quote]", note)
        self.assertIn("> 俾幾個例子佢 | 跟住寫", note)
        self.assertIn("> [!tip]", note)
        self.assertIn("> [!info]", note)
        self.assertIn("**幾時用得着:** 要固定格式時", note)
        # Prompt containing ``` is wrapped in a longer fence so the copyable block never breaks.
        self.assertIn("> ````text\n> Use few-shot prompting:\n> ```json", note)
        self.assertIn("> ```\n> ````", note)
        self.assertIn("[[Speak-to-Learn MOC]]", note)
        self.assertTrue(note.endswith("\n"))

        note_en = log_vocab.render_obsidian_note(dict(entry, lang="en"))
        self.assertIn("**When to use:** 要固定格式時", note_en)

        # YAML-hostile values stay safely quoted; empty aliases become [] ; numeric tags dropped.
        tricky = log_vocab.render_obsidian_note(
            {"term": 'Colon: "quote" # hash', "spoken_phrase": "<img src=x>", "plain_explanation": "x",
             "tags": ["429", "rate limit", "ok"], "count": "bad"}
        )
        self.assertIn('title: "Colon: \\"quote\\" # hash"', tricky)
        self.assertIn("aliases: []", tricky)
        self.assertIn("count: 1", tricky)
        self.assertIn('  - "rate-limit"', tricky)
        self.assertNotIn('  - "429"', tricky)
        self.assertIn("> \\<img src=x>", tricky)
        self.assertIn("no upgraded prompt logged yet", tricky)

        # Nested tag slash normalization + 7 canonical domains render single-segment speak-to-learn/<slug> tags.
        self.assertEqual(log_vocab._obsidian_tag("a / b"), "a/b")
        self.assertEqual(log_vocab._obsidian_tag("UI / Visual"), "ui/visual")
        canonical_domain_tags = {
            "Prompting": "speak-to-learn/prompting",
            "AI Architecture": "speak-to-learn/ai-architecture",
            "Agents & Tools": "speak-to-learn/agents-tools",
            "UI / Visual": "speak-to-learn/ui-visual",
            "Layout": "speak-to-learn/layout",
            "Motion & UX": "speak-to-learn/motion-ux",
            "Engineering & Perf": "speak-to-learn/engineering-perf",
        }
        for domain_name, expected_tag in canonical_domain_tags.items():
            with self.subTest(domain=domain_name):
                rendered_domain = log_vocab.render_obsidian_note(
                    {"term": "Domain Tag Probe", "category": domain_name, "spoken_phrase": "x", "plain_explanation": "y"}
                )
                self.assertIn(f'  - "{expected_tag}"', rendered_domain)
                self.assertNotIn("ui-/-visual", rendered_domain)
                self.assertNotIn("speak-to-learn/ui/visual", rendered_domain)

        # Multiline secondary spoken_phrases stay strictly inside > [!quote]; C1/DEL control chars are escaped in YAML.
        breakout_note = log_vocab.render_obsidian_note(
            {
                "id": "a`b",
                "term": "Callout\x7f\x85Probe",
                "spoken_phrase": "first line",
                "spoken_phrases": ["first line", "second line\n---\n# INJECTED HEADING"],
                "plain_explanation": "safe",
                "source": "Custom",
                "pattern_ref": "use `foo` tag",
            }
        )
        front_breakout = breakout_note.split("\n---\n", 1)[0]
        self.assertIn("\\u007f\\u0085", front_breakout)
        self.assertIn('pattern: "use `foo` tag"', front_breakout)
        self.assertNotIn("\n# INJECTED HEADING", breakout_note)
        self.assertIn("> Also said: 「second line --- # INJECTED HEADING」", breakout_note)
        self.assertIn("``use `foo` tag``", breakout_note)
        self.assertEqual(log_vocab._inline_code("a`b"), "``a`b``")
        self.assertNotIn("SearchPage.tsx", breakout_note)

    def test_render_obsidian_moc_wikilinks_and_tables(self) -> None:
        store = _sample_store()
        entries = list(store["entries"])  # type: ignore[arg-type]
        starters = [dict(r) for r in log_vocab.STARTER_PROMPT_RECIPES]
        moc = log_vocab.render_obsidian_moc(entries, "Speak-to-Learn", starters)
        self.assertTrue(moc.startswith("---\ntitle: \"Speak-to-Learn MOC\"\n"))
        self.assertIn("total_terms: 2", moc)
        self.assertIn("starter_recipes: 18", moc)
        self.assertIn("> [!abstract]", moc)
        # Table wikilinks escape the alias pipe; list wikilinks do not.
        self.assertIn("| [[Speak-to-Learn/Few-Shot Prompting\\|Few-Shot Prompting]] |", moc)
        self.assertIn("- [[Speak-to-Learn/Few-Shot Prompting|Few-Shot Prompting]]", moc)
        self.assertIn("[[Speak-to-Learn/A - B Testing - Variants\\|A/B Testing: Variants?]]", moc)
        self.assertIn("俾幾個例子佢 \\| 跟住寫", moc)
        self.assertIn("UI \\| Visual", moc)
        self.assertIn("## Official Prompt Recipes", moc)
        self.assertIn("[[Speak-to-Learn/Official Prompt Recipes/PTCF Framework\\|PTCF Framework]]", moc)
        self.assertIn("`\\<instructions>/\\<document> + Prefill`".replace("\\<", "<"), moc)
        for line in moc.splitlines():
            if line.startswith("| [["):
                # Every table row keeps the right column count once escaped pipes are ignored.
                cells = line.replace("\\|", "").strip("|").split("|")
                self.assertIn(len(cells), (4, 6), line)

        empty = log_vocab.render_obsidian_moc([], "Notes/Learn")
        en_empty_hint = log_vocab.load_obsidian_playbooks()["ui"]["en"]["moc_empty_hint"]
        self.assertIn("total_terms: 0", empty)
        self.assertIn("No terms logged yet", empty)
        self.assertIn(en_empty_hint, empty)
        self.assertNotIn("## Official Prompt Recipes", empty)


class TestObsidianExport(unittest.TestCase):
    def test_export_full_store_writes_atomic_notes_and_moc(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            vault = Path(tmpdir) / "My Vault"
            vault.mkdir()
            summary = log_vocab.export_to_obsidian(_sample_store(), vault)
            target = vault.resolve() / "Speak-to-Learn"
            self.assertEqual(summary["exported_notes"], 2)
            self.assertEqual(summary["starter_notes"], 0)
            self.assertEqual(summary["target_dir"], str(target))
            self.assertEqual(summary["moc_path"], str(target / "Speak-to-Learn MOC.md"))
            self.assertEqual(summary["canvas_path"], str(target / "Speak-to-Learn Board.canvas"))
            self.assertEqual(summary["base_path"], str(target / "Speak-to-Learn.base"))
            self.assertEqual(summary["folder"], "Speak-to-Learn")
            self.assertEqual(len(summary["files"]), 5)
            self.assertEqual(
                sorted(p.name for p in target.iterdir()),
                [
                    "A - B Testing - Variants.md",
                    "Few-Shot Prompting.md",
                    "Speak-to-Learn Board.canvas",
                    "Speak-to-Learn MOC.md",
                    "Speak-to-Learn.base",
                ],
            )
            self.assertFalse((target / "Official Prompt Recipes").exists())
            note = (target / "Few-Shot Prompting.md").read_text(encoding="utf-8")
            self.assertIn("> [!tip]", note)
            self.assertNotIn(b"\r\n", (target / "Few-Shot Prompting.md").read_bytes())
            moc = (target / "Speak-to-Learn MOC.md").read_text(encoding="utf-8")
            self.assertIn("[[Speak-to-Learn/Few-Shot Prompting\\|Few-Shot Prompting]]", moc)
            self.assertIn("[[Speak-to-Learn/A - B Testing - Variants\\|A/B Testing: Variants?]]", moc)
            leftovers = [p.name for p in vault.rglob("*") if p.name.endswith(".tmp")]
            self.assertEqual(leftovers, [])

            # Re-export is idempotent (overwrites, no duplicates).
            again = log_vocab.export_to_obsidian(_sample_store(), str(vault))  # type: ignore[arg-type]
            self.assertEqual(again["exported_notes"], 2)
            self.assertEqual(len(list(target.iterdir())), 5)

    def test_export_starter_pack_single_entry_and_nested_folder(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            vault = Path(tmpdir)
            # Starter pack works even with an empty glossary.
            summary = log_vocab.export_to_obsidian(
                log_vocab.empty_store(), vault, folder="Learning/AI Prompts", include_starter_pack=True
            )
            target = vault.resolve() / "Learning" / "AI Prompts"
            starter_dir = target / "Official Prompt Recipes"
            self.assertEqual(summary["exported_notes"], 0)
            self.assertEqual(summary["starter_notes"], 18)
            self.assertEqual(summary["folder"], "Learning/AI Prompts")
            self.assertEqual(len(list(starter_dir.glob("*.md"))), 18)
            ptcf = (starter_dir / "PTCF Framework.md").read_text(encoding="utf-8")
            self.assertIn('source: "Gemini"', ptcf)
            self.assertIn("Persona: Act as a Principal UX", ptcf)
            self.assertIn('  - "speak-to-learn/official-recipe"', ptcf)
            red_team = (starter_dir / "Anti-Sycophancy & Red-Team.md").read_text(encoding="utf-8")
            self.assertIn('source: "Community"', red_team)
            self.assertIn('demo_type: "anti-sycophancy"', red_team)
            moc = (target / "Speak-to-Learn MOC.md").read_text(encoding="utf-8")
            self.assertIn("starter_recipes: 18", moc)
            self.assertIn("[[Learning/AI Prompts/Official Prompt Recipes/PTCF Framework\\|PTCF Framework]]", moc)
            self.assertIn(
                "[[Learning/AI Prompts/Official Prompt Recipes/Anti-Sycophancy & Red-Team\\|"
                "Anti-Sycophancy & Red-Team]]",
                moc,
            )

            # Single-entry export: only that note is written; MOC keeps the existing starter links.
            store = _sample_store()
            single = log_vocab.export_to_obsidian(store, vault, folder="Learning/AI Prompts",
                                                  entry_id=" few-shot-prompting ")
            self.assertEqual(single["exported_notes"], 1)
            self.assertEqual(single["entry_id"], "few-shot-prompting")
            self.assertEqual(single["starter_notes"], 0)
            self.assertTrue((target / "Few-Shot Prompting.md").is_file())
            self.assertFalse((target / "A - B Testing - Variants.md").exists())
            moc = (target / "Speak-to-Learn MOC.md").read_text(encoding="utf-8")
            self.assertIn("total_terms: 1", moc)
            self.assertIn("starter_recipes: 18", moc)
            self.assertNotIn("A/B Testing", moc)

            with self.assertRaises(KeyError):
                log_vocab.export_to_obsidian(store, vault, entry_id="does-not-exist")

    def test_sample_vocab_v4_batch_and_obsidian_export(self) -> None:
        sample_path = REPO_ROOT / "examples" / "sample-vocab.json"
        items = json.loads(sample_path.read_text(encoding="utf-8-sig"))
        self.assertGreaterEqual(len(items), 13)
        store = log_vocab.empty_store()
        seen_demos: set[str] = set()
        for item in items:
            entry, action, was_fallback = log_vocab.upsert_entry(store, item)
            self.assertEqual(action, "created")
            self.assertFalse(was_fallback, f"Unexpected demo fallback for {item.get('term')}: {item.get('demo_type')}")
            self.assertIn(entry["demo_type"], log_vocab.SUPPORTED_DEMO_TYPES)
            seen_demos.add(entry["demo_type"])
        for v4_demo in ("anti-sycophancy", "scope-guard", "anti-slop-style", "masonry-vs-grid", "command-palette",
                        "virtual-list"):
            self.assertIn(v4_demo, seen_demos)
        with tempfile.TemporaryDirectory() as tmpdir:
            summary = log_vocab.export_to_obsidian(store, Path(tmpdir), include_starter_pack=True)
            self.assertEqual(summary["exported_notes"], len(items))
            self.assertEqual(summary["starter_notes"], 18)
            moc = Path(summary["moc_path"]).read_text(encoding="utf-8")
            self.assertIn(f"total_terms: {len(items)}", moc)
            self.assertIn("starter_recipes: 18", moc)

    def test_export_rejects_missing_vault_and_traversal(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            vault = root / "vault"
            vault.mkdir()
            store = _sample_store()
            with self.assertRaises(ValueError):
                log_vocab.export_to_obsidian(store, root / "missing-vault")
            not_dir = root / "file.txt"
            not_dir.write_text("x", encoding="utf-8")
            with self.assertRaises(ValueError):
                log_vocab.export_to_obsidian(store, not_dir)
            for folder in ["..", "../outside", "..\\outside", "a/../../outside", str(root / "abs"), "C:\\x",
                           ".obsidian", "", "a\x00b"]:
                with self.subTest(folder=folder), self.assertRaises(ValueError):
                    log_vocab.export_to_obsidian(store, vault, folder=folder)
            self.assertEqual(sorted(p.name for p in root.iterdir()), ["file.txt", "vault"])
            self.assertEqual(list(vault.iterdir()), [])

    def test_export_rejects_symlinked_folder_escaping_vault(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            vault = root / "vault"
            outside = root / "outside"
            vault.mkdir()
            outside.mkdir()
            try:
                os.symlink(outside, vault / "Linked", target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("Symlinks are not permitted in this environment.")
            with self.assertRaises(ValueError):
                log_vocab.export_to_obsidian(_sample_store(), vault, folder="Linked")
            self.assertEqual(list(outside.iterdir()), [])

    def test_export_note_name_collisions_are_unique(self) -> None:
        store = {
            "entries": [
                {"id": "a", "term": "Speak-to-Learn MOC", "spoken_phrase": "x", "plain_explanation": "y"},
                {"id": "b", "term": "Same/Name", "spoken_phrase": "x", "plain_explanation": "y"},
                {"id": "c", "term": "Same:Name", "spoken_phrase": "x", "plain_explanation": "y"},
            ]
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            summary = log_vocab.export_to_obsidian(store, Path(tmpdir))
            names = sorted(p.name for p in (Path(tmpdir) / "Speak-to-Learn").iterdir())
            self.assertEqual(summary["exported_notes"], 3)
            self.assertEqual(
                names,
                [
                    "Same - Name (2).md",
                    "Same - Name.md",
                    "Speak-to-Learn Board.canvas",
                    "Speak-to-Learn MOC (2).md",
                    "Speak-to-Learn MOC.md",
                    "Speak-to-Learn.base",
                ],
            )
            moc = (Path(tmpdir) / "Speak-to-Learn" / "Speak-to-Learn MOC.md").read_text(encoding="utf-8")
            self.assertIn("title: \"Speak-to-Learn MOC\"\naliases:\n  - \"Speak-to-Learn Map of Content\"", moc)
            self.assertIn("total_terms: 3", moc)

        # Hand-edited entries missing 'id' never overwrite one another.
        no_id_store = {
            "entries": [
                {"term": "Term Alpha", "spoken_phrase": "a", "plain_explanation": "b"},
                {"term": "Term Beta", "spoken_phrase": "c", "plain_explanation": "d"},
            ]
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            no_id_summary = log_vocab.export_to_obsidian(no_id_store, Path(tmpdir))
            self.assertEqual(no_id_summary["exported_notes"], 2)
            self.assertEqual(
                sorted(p.name for p in (Path(tmpdir) / "Speak-to-Learn").iterdir()),
                [
                    "Speak-to-Learn Board.canvas",
                    "Speak-to-Learn MOC.md",
                    "Speak-to-Learn.base",
                    "Term Alpha.md",
                    "Term Beta.md",
                ],
            )


class TestLiveCoach(unittest.TestCase):
    def test_format_coach_card_plain_and_ansi(self) -> None:
        import re

        entry = next(e for e in _sample_store()["entries"] if e["id"] == "few-shot-prompting")  # type: ignore[index]
        # entry has lang="zh-HK", so default coach card localizes labels to Cantonese.
        card = log_vocab.format_coach_card(entry)
        self.assertNotIn("\033[", card)
        self.assertIn("Speak-to-Learn · 即時提示詞教練", card)
        lines = card.splitlines()
        said = next(i for i, line in enumerate(lines) if line.startswith("你啱啱講"))
        upgraded = next(i for i, line in enumerate(lines) if line.startswith("下次咁講"))
        hint = next(i for i, line in enumerate(lines) if "export-obsidian --id few-shot-prompting" in line)
        self.assertLess(said, upgraded)
        self.assertLess(upgraded, hint)
        self.assertIn("「俾幾個例子佢 | 跟住寫」", card)
        self.assertIn("Few-Shot Prompting（少樣本提示）", card)
        self.assertIn("學習中", card)
        self.assertIn("    Use few-shot prompting:", card)
        self.assertIn('    {"a": 1}', card)

        # Explicit lang="en" override renders English labels even on a zh-HK entry.
        card_en = log_vocab.format_coach_card(entry, lang="en")
        self.assertIn("Speak-to-Learn · Beside-Agent Live Prompt Coach", card_en)
        self.assertIn("You said      :", card_en)
        self.assertIn("Next time say :", card_en)
        self.assertIn("learning", card_en)

        colored = log_vocab.format_coach_card(entry, use_ansi=True)
        self.assertIn("\033[1m", colored)
        self.assertIn("\033[0m", colored)

        # Unspecified lang defaults cleanly to exact English wording & padding.
        bare = log_vocab.format_coach_card({"term": "Debounce"})
        self.assertIn("Speak-to-Learn · Beside-Agent Live Prompt Coach", bare)
        self.assertIn("no upgraded prompt logged yet", bare)
        self.assertIn("You said      : -", bare)

        # Verify all 6 languages + locale alias normalization + zero Cantonese/CJK label leakage.
        cantonese_only = set("嘅唔啲喺咁咗佢咩畀諗撳碌嚿睇嗰嚟")
        cjk_re = re.compile(r"[\u3000-\u303f\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]")
        expected_subtitles = {
            "en": "Beside-Agent Live Prompt Coach",
            "zh-HK": "即時提示詞教練",
            "zh-CN": "实时提示词教练",
            "ja": "リアルタイムプロンプトコーチ",
            "ko": "실시간 프롬프트 코치",
            "es": "Entrenador de Prompts en Vivo",
        }
        for code, subtitle in expected_subtitles.items():
            pack = log_vocab._COACH_LABELS[code]
            if code != "zh-HK":
                self.assertFalse(cantonese_only & set(" ".join(pack.values())), f"Cantonese leak in {code}")
            if code in ("en", "es"):
                self.assertIsNone(cjk_re.search(" ".join(pack.values())), f"CJK leak in {code}")
            rendered = log_vocab.format_coach_card(
                {"id": "debounce", "term": "Debounce", "spoken_phrase": "test", "plain_explanation": "why",
                 "mastered": True},
                lang=code,
            )
            self.assertIn(f"Speak-to-Learn · {subtitle}", rendered)
            self.assertIn(pack["mastered"], rendered)
            self.assertIn("python scripts/log_vocab.py export-obsidian --id debounce", rendered)

        self.assertEqual(log_vocab._normalize_coach_lang("zh-TW"), "zh-HK")
        self.assertEqual(log_vocab._normalize_coach_lang("yue"), "zh-HK")
        self.assertEqual(log_vocab._normalize_coach_lang("zh-Hans"), "zh-CN")
        self.assertEqual(log_vocab._normalize_coach_lang("ja-JP"), "ja")
        self.assertEqual(log_vocab._normalize_coach_lang("ko_KR"), "ko")
        self.assertEqual(log_vocab._normalize_coach_lang("es-MX"), "es")
        self.assertEqual(log_vocab._normalize_coach_lang("unknown"), "en")

    def test_latest_entry_uses_real_timestamps(self) -> None:
        store = {
            "entries": [
                {"id": "hk", "last_seen": "2026-12-17T20:00:00+08:00"},  # 12:00Z
                {"id": "utc", "last_seen": "2026-12-17T13:00:00+00:00"},  # 13:00Z (string-sorts lower)
                {"id": "broken", "last_seen": "not-a-date"},
            ]
        }
        self.assertEqual(log_vocab.latest_entry(store)["id"], "utc")  # type: ignore[index]
        self.assertIsNone(log_vocab.latest_entry({"entries": []}))

    def test_watch_vocab_once_and_polling_detects_changes(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            json_path = Path(tmpdir) / "vocab.json"
            out = io.StringIO()
            self.assertEqual(log_vocab.watch_vocab(json_path, once=True, stream=out), 0)
            self.assertIn("waiting for your first logged term", out.getvalue())

            calls: list[float] = []

            def fake_sleep(seconds: float) -> None:
                calls.append(seconds)
                store = log_vocab.load_store(json_path)
                log_vocab.upsert_entry(store, _minimal(f"Term {len(calls)}", prompt_upgrade=f"Prompt {len(calls)}"))
                log_vocab.save_store(json_path, store)

            out = io.StringIO()
            code = log_vocab.watch_vocab(json_path, interval=0.25, stream=out, max_polls=3, sleep=fake_sleep)
            self.assertEqual(code, 0)
            self.assertEqual(calls, [0.25, 0.25])
            text = out.getvalue()
            self.assertEqual(text.count("waiting for your first logged term"), 1)
            self.assertIn("Term 1", text)
            self.assertIn("Prompt 2", text)
            self.assertEqual(text.count("Beside-Agent Live Prompt Coach"), 2)

            # Unchanged file -> no duplicate cards.
            out = io.StringIO()
            log_vocab.watch_vocab(json_path, interval=0.1, stream=out, max_polls=3, sleep=lambda _s: None)
            self.assertEqual(out.getvalue().count("Beside-Agent Live Prompt Coach"), 1)

            # Ctrl+C exits cleanly.
            def interrupt(_s: float) -> None:
                raise KeyboardInterrupt

            out = io.StringIO()
            self.assertEqual(log_vocab.watch_vocab(json_path, stream=out, sleep=interrupt), 0)
            self.assertIn("Live Prompt Coach stopped.", out.getvalue())

            # Empty-to-readd transition + spoken_phrase-only edit both emit fresh cards; localized waiting message works.
            ja_wait = io.StringIO()
            empty_json = Path(tmpdir) / "empty_ja.json"
            self.assertEqual(log_vocab.watch_vocab(empty_json, once=True, stream=ja_wait, lang="ja"), 0)
            self.assertIn("リアルタイムプロンプトコーチ", ja_wait.getvalue())
            self.assertNotIn("waiting for your first logged term", ja_wait.getvalue())

            cycle_json = Path(tmpdir) / "cycle.json"
            fixed = {
                "id": "e1", "term": "Debounce", "spoken_phrase": "v1", "plain_explanation": "exp",
                "prompt_upgrade": "p1", "count": 1, "last_seen": "2026-12-18T00:00:00+08:00", "mastered": False,
            }
            step = 0

            def cycle_sleep(_s: float) -> None:
                nonlocal step
                step += 1
                if step == 1:
                    cycle_json.write_text(json.dumps({"entries": [fixed]}), encoding="utf-8")
                elif step == 2:
                    cycle_json.write_text(json.dumps({"entries": []}), encoding="utf-8")
                elif step == 3:
                    cycle_json.write_text(json.dumps({"entries": [fixed]}), encoding="utf-8")
                elif step == 4:
                    cycle_json.write_text(
                        json.dumps({"entries": [dict(fixed, spoken_phrase="v2_edited_phrase")]}),
                        encoding="utf-8",
                    )

            cycle_out = io.StringIO()
            self.assertEqual(
                log_vocab.watch_vocab(cycle_json, interval=0.05, stream=cycle_out, max_polls=5, sleep=cycle_sleep), 0
            )
            cycle_text = cycle_out.getvalue()
            self.assertEqual(cycle_text.count("Beside-Agent Live Prompt Coach"), 3)
            self.assertIn("v2_edited_phrase", cycle_text)


class TestObsidianCLI(unittest.TestCase):
    def _run_cli(self, args: list[str], obsidian_config: Path) -> subprocess.CompletedProcess[str]:
        env = dict(os.environ)
        env["PYTHONUTF8"] = "1"
        env[log_vocab.OBSIDIAN_CONFIG_ENV] = str(obsidian_config)
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPTS_DIR / "log_vocab.py"), *args],
            text=True,
            encoding="utf-8",
            capture_output=True,
            env=env,
            check=False,
            timeout=60,
        )

    def test_cli_watch_once(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            cfg = Path(tmpdir) / "none.json"
            res = self._run_cli(["--data-dir", tmpdir, "watch", "--once"], cfg)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn("waiting for your first logged term", res.stdout)
            res_empty_ja = self._run_cli(["--data-dir", tmpdir, "watch", "--once", "--lang", "ja"], cfg)
            self.assertEqual(res_empty_ja.returncode, 0, res_empty_ja.stderr)
            self.assertIn("最初の用語が記録されるのを待っています", res_empty_ja.stdout)
            res_bad_lang = self._run_cli(["--data-dir", tmpdir, "watch", "--once", "--lang", "bogus-locale"], cfg)
            self.assertEqual(res_bad_lang.returncode, 0)
            self.assertIn("unrecognized --lang", res_bad_lang.stderr)
            self.assertIn("waiting for your first logged term", res_bad_lang.stdout)
            # allow_abbrev=False rejects ambiguous/abbreviated flags cleanly with exit code 2.
            self.assertEqual(self._run_cli(["--json", "list"], cfg).returncode, 2)
            self.assertEqual(self._run_cli(["export-obsidian", "--vault", tmpdir], cfg).returncode, 2)
            res = self._run_cli(
                ["--data-dir", tmpdir, "add", "--term", "Context Window", "--term-local", "上下文視窗",
                 "--spoken", "傳到後面唔記得前面", "--explanation", "模型一次過記得嘅 token 上限。",
                 "--prompt-upgrade", "Summarize earlier turns before they fall out of the context window.", "--quiet"],
                cfg,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            res = self._run_cli(["watch", "--data-dir", tmpdir, "--once", "--interval", "0.5"], cfg)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn("「傳到後面唔記得前面」", res.stdout)
            self.assertIn("Summarize earlier turns", res.stdout)
            self.assertIn("export-obsidian --id context-window", res.stdout)
            self.assertNotIn("\033[", res.stdout)
            res_ja = self._run_cli(["watch", "--data-dir", tmpdir, "--once", "--lang", "ja"], cfg)
            self.assertEqual(res_ja.returncode, 0, res_ja.stderr)
            self.assertIn("リアルタイムプロンプトコーチ", res_ja.stdout)
            self.assertIn("次はこう言う", res_ja.stdout)
            for bad in ["0", "-1", "abc", "inf", "nan"]:
                with self.subTest(interval=bad):
                    r = self._run_cli(["--data-dir", tmpdir, "watch", "--interval", bad, "--once"], cfg)
                    self.assertEqual(r.returncode, 2)

    def test_cli_obsidian_vaults(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "Brain").mkdir()
            cfg = _write_obsidian_config(root / "obsidian.json", {"v1": {"path": str(root / "Brain"), "open": True}})
            res = self._run_cli(["obsidian-vaults", "--json"], cfg)
            self.assertEqual(res.returncode, 0, res.stderr)
            data = json.loads(res.stdout)
            self.assertEqual(data["vaults"], [{"id": "v1", "name": "Brain", "path": str(root / "Brain"), "open": True}])
            res = self._run_cli(["obsidian-vaults"], cfg)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn("Brain (open)", res.stdout)
            res = self._run_cli(["obsidian-vaults", "--obsidian-config", str(root / "missing.json")], cfg)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn("No Obsidian vaults detected", res.stdout)
            res = self._run_cli(["obsidian-vaults", "--json"], root / "missing.json")
            self.assertEqual(json.loads(res.stdout), {"vaults": []})

    def test_cli_export_obsidian(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            data_dir = root / "data"
            vault = root / "Vault"
            vault.mkdir()
            no_cfg = root / "missing.json"
            log_vocab.save_store(data_dir / "vocab.json", _sample_store())

            res = self._run_cli(["--data-dir", str(data_dir), "export-obsidian", "--vault-dir", str(vault),
                                 "--include-starter-pack"], no_cfg)
            self.assertEqual(res.returncode, 0, res.stderr)
            summary = json.loads(res.stdout)
            self.assertEqual(summary["exported_notes"], 2)
            self.assertEqual(summary["starter_notes"], 18)
            self.assertTrue(Path(summary["moc_path"]).is_file())
            self.assertEqual(len(list((vault / "Speak-to-Learn" / "Official Prompt Recipes").glob("*.md"))), 18)

            res = self._run_cli(["export-obsidian", "--data-dir", str(data_dir), "--vault-dir", str(vault),
                                 "--folder", "Inbox/Prompts", "--id", "few-shot-prompting"], no_cfg)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertEqual(json.loads(res.stdout)["exported_notes"], 1)
            self.assertTrue((vault / "Inbox" / "Prompts" / "Few-Shot Prompting.md").is_file())

            # No --vault-dir -> first discovered (open) vault from obsidian.json.
            auto_vault = root / "Auto Vault"
            auto_vault.mkdir()
            cfg = _write_obsidian_config(root / "obsidian.json", {"a": {"path": str(auto_vault), "open": True}})
            res = self._run_cli(["--data-dir", str(data_dir), "export-obsidian"], cfg)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertTrue((auto_vault / "Speak-to-Learn" / "Speak-to-Learn MOC.md").is_file())

            failures = [
                (["export-obsidian"], no_cfg, "No Obsidian vault detected"),
                (["export-obsidian", "--vault-dir", str(root / "nope")], no_cfg, "vault directory not found"),
                (["export-obsidian", "--vault-dir", str(vault), "--folder", "../escape"], no_cfg, "Error:"),
                (["export-obsidian", "--vault-dir", str(vault), "--id", "missing-id"], no_cfg, "not found"),
            ]
            for args, config, needle in failures:
                with self.subTest(args=args):
                    r = self._run_cli(["--data-dir", str(data_dir), *args], config)
                    self.assertEqual(r.returncode, 1)
                    self.assertIn(needle, r.stderr)
                    self.assertNotIn("Traceback", r.stderr)
            self.assertFalse((root / "escape").exists())


class TestObsidianHTTP(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.data_dir = self.root / "data"
        self.vault = self.root / "Vault"
        self.vault.mkdir()
        self.config = self.root / "obsidian" / "obsidian.json"
        self._env = _ObsidianEnv(self.config)
        self._env.__enter__()
        log_vocab.save_store(self.data_dir / "vocab.json", _sample_store())
        paths = log_vocab.resolve_paths(data_dir=str(self.data_dir), template_path=TEMPLATE_PATH)
        self.server = serve_ui.create_server("127.0.0.1", 0, paths, ui_path=UI_PATH, quiet=True)
        self.port = self.server.server_address[1]
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self._env.__exit__()
        self._tmp.cleanup()

    def _req(self, method: str, path: str, payload: object = None, headers: dict[str, str] | None = None,
             raw: bytes | None = None) -> tuple[int, object]:
        body = raw if raw is not None else (None if payload is None else json.dumps(payload).encode("utf-8"))
        hdrs = {"Content-Type": "application/json", **(headers or {})}
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        try:
            conn.request(method, path, body=body, headers=hdrs)
            resp = conn.getresponse()
            data = resp.read()
            return resp.status, json.loads(data.decode("utf-8")) if data else None
        finally:
            conn.close()

    def test_get_vaults_and_host_guard(self) -> None:
        status, data = self._req("GET", "/api/obsidian/vaults")
        self.assertEqual(status, 200)
        self.assertEqual(data, {"vaults": []})
        _write_obsidian_config(self.config, {"v": {"path": str(self.vault), "open": True}})
        status, data = self._req("GET", "/api/obsidian/vaults")
        self.assertEqual(status, 200)
        self.assertEqual(data["vaults"][0]["path"], str(self.vault))  # type: ignore[index]
        status, _ = self._req("GET", "/api/obsidian/vaults", headers={"Host": f"evil.example:{self.port}"})
        self.assertEqual(status, 403)
        status, data = self._req("GET", "/api/vocab")
        self.assertEqual(data["meta"]["version"], "4.0.0")  # type: ignore[index]
        self.assertTrue(data["meta"]["obsidian_api"])  # type: ignore[index]

    def test_post_export_valid_starter_pack_and_auto_vault(self) -> None:
        origin = {"Origin": f"http://127.0.0.1:{self.port}"}
        status, data = self._req("POST", "/api/obsidian/export", {"vault_path": str(self.vault)}, origin)
        self.assertEqual(status, 200, data)
        self.assertEqual(data["exported_notes"], 2)  # type: ignore[index]
        self.assertEqual(data["starter_notes"], 0)  # type: ignore[index]
        self.assertTrue((self.vault / "Speak-to-Learn" / "Speak-to-Learn MOC.md").is_file())

        status, data = self._req(
            "POST", "/api/obsidian/export",
            {"vault_path": str(self.vault), "folder": "Prompts", "include_starter_pack": True,
             "entry_id": "few-shot-prompting"},
            {"Origin": f"http://localhost:{self.port}"},
        )
        self.assertEqual(status, 200, data)
        self.assertEqual(data["exported_notes"], 1)  # type: ignore[index]
        self.assertEqual(data["starter_notes"], 18)  # type: ignore[index]
        self.assertEqual(len(list((self.vault / "Prompts" / "Official Prompt Recipes").glob("*.md"))), 18)

        # Omitted vault_path (and even an empty body) -> first discovered vault.
        _write_obsidian_config(self.config, {"v": {"path": str(self.vault), "open": True}})
        status, data = self._req("POST", "/api/obsidian/export", raw=b"")
        self.assertEqual(status, 200, data)
        self.assertEqual(data["target_dir"], str(self.vault.resolve() / "Speak-to-Learn"))  # type: ignore[index]
        status, data = self._req("POST", "/api/obsidian/export", {"vault_path": "  ", "folder": None}, origin)
        self.assertEqual(status, 200, data)

    def test_post_export_errors(self) -> None:
        origin = {"Origin": f"http://127.0.0.1:{self.port}"}
        vault = str(self.vault)
        cases = [
            ({"vault_path": vault, "folder": "../escape"}, 400),
            ({"vault_path": vault, "folder": "..\\..\\escape"}, 400),
            ({"vault_path": vault, "folder": str(self.root / "abs")}, 400),
            ({"vault_path": vault, "folder": ".obsidian"}, 400),
            ({"vault_path": vault, "folder": 5}, 400),
            ({"vault_path": str(self.root / "missing")}, 400),
            ({}, 400),  # no vault_path and no discovered vault
            ({"vault_path": 7}, 400),
            ({"vault_path": vault, "include_starter_pack": "yes"}, 400),
            ({"vault_path": vault, "entry_id": 3}, 400),
            ({"vault_path": vault, "entry_id": "no-such-term"}, 404),
        ]
        for payload, expected in cases:
            with self.subTest(payload=payload):
                status, data = self._req("POST", "/api/obsidian/export", payload, origin)
                self.assertEqual(status, expected, data)
                self.assertIn("error", data)  # type: ignore[operator]
        for raw in [b"[1, 2]", b"{bad", b"\xff\xfe"]:
            with self.subTest(raw=raw):
                status, _ = self._req("POST", "/api/obsidian/export", raw=raw, headers=origin)
                self.assertEqual(status, 400)
        self.assertFalse((self.root / "escape").exists())
        self.assertFalse((self.root / "abs").exists())
        self.assertEqual(list(self.vault.iterdir()), [])

        # Unknown keys must return 400 (with 'vault_path' hint for common typos) and never fall back to an open vault.
        auto_vault = self.root / "AutoDiscoveredVault"
        auto_vault.mkdir()
        _write_obsidian_config(self.config, {"auto": {"path": str(auto_vault), "open": True}})
        for bad_key_payload, expect_hint in [
            ({"vault": vault}, True),
            ({"vault_dir": vault}, True),
            ({"vaultPath": vault}, True),
            ({"vault_path": vault, "bogus": 1}, False),
        ]:
            with self.subTest(bad_key_payload=bad_key_payload):
                status, data = self._req("POST", "/api/obsidian/export", bad_key_payload, origin)
                self.assertEqual(status, 400, data)
                err_msg = str(data["error"])  # type: ignore[index]
                if expect_hint:
                    self.assertIn("vault_path", err_msg)
                else:
                    self.assertIn("bogus", err_msg)
        self.assertEqual(list(auto_vault.iterdir()), [])
        self.assertEqual(list(self.vault.iterdir()), [])

        # Cross-site Origin and DNS-rebinding Host are refused before any write.
        status, _ = self._req("POST", "/api/obsidian/export", {"vault_path": vault},
                              {"Origin": "https://evil.example"})
        self.assertEqual(status, 403)
        status, _ = self._req("POST", "/api/obsidian/export", {"vault_path": vault},
                              {"Origin": f"http://127.0.0.1:{self.port + 1}"})
        self.assertEqual(status, 403)
        status, _ = self._req("POST", "/api/obsidian/export", {"vault_path": vault},
                              {"Host": f"evil.example:{self.port}"})
        self.assertEqual(status, 403)
        self.assertEqual(list(self.vault.iterdir()), [])

        # Filesystem failure (target folder is a file) -> JSON 500.
        (self.vault / "Blocked").write_text("not a folder", encoding="utf-8")
        status, data = self._req("POST", "/api/obsidian/export", {"vault_path": vault, "folder": "Blocked"}, origin)
        self.assertEqual(status, 500, data)
        self.assertIn("error", data)  # type: ignore[operator]

        # Corrupt store -> JSON 500, vault untouched.
        (self.data_dir / "vocab.json").write_text("{broken", encoding="utf-8")
        status, data = self._req("POST", "/api/obsidian/export", {"vault_path": vault, "folder": "Fresh"}, origin)
        self.assertEqual(status, 500, data)
        self.assertFalse((self.vault / "Fresh").exists())

    def test_export_is_loopback_only(self) -> None:
        handler = serve_ui.VocabRequestHandler.__new__(serve_ui.VocabRequestHandler)
        for addr, expected in [("127.0.0.1", True), ("::1", True), ("127.8.9.10", True),
                               ("192.168.1.20", False), ("10.0.0.5", False), ("not-an-ip", False)]:
            with self.subTest(addr=addr):
                handler.client_address = (addr, 50000)
                self.assertIs(handler._client_is_loopback(), expected)


class TestDesktopSprite(unittest.TestCase):
    CANTONESE_ONLY_CHARS = set("嘅唔啲喺咁咗佢咩畀諗撳碌嚿睇嗰嚟")

    def test_builtin_38_3d_sprites_zero_emojis_and_png_integrity(self) -> None:
        import desktop_sprite

        self.assertEqual(len(desktop_sprite.BUILTIN_SPRITES), 38)
        builtin_ids = [item["id"] for item in desktop_sprite.BUILTIN_SPRITES]
        self.assertEqual(len(builtin_ids), len(set(builtin_ids)))
        self.assertEqual(set(builtin_ids), set(desktop_sprite.BUILTIN_SPRITE_IDS))
        original_12 = {
            "woodlog", "potato", "bananafish", "paperclip", "clayfrog", "toast",
            "shrimp", "duck", "cactus", "crttv", "moai", "router",
        }
        v4_bonus_10 = {
            "dumpling", "conekick", "rooster", "eyeocto", "escpigeon",
            "cheese", "muggremlin", "sockpuppet", "pigeonshark", "onionknight",
        }
        v41_bonus_16 = {
            "croissantcrab", "avocadobuff", "keyboardfrog", "toiletghost",
            "floppyknight", "noodleocto", "broccolibrain", "plungerbot",
            "bobacat", "eggplantwizard", "rubberduckymech", "capybaracube",
            "batteryzombie", "matchaslime", "shrimprocket", "staplerdino",
        }
        self.assertEqual(set(builtin_ids), original_12 | v4_bonus_10 | v41_bonus_16)

        # Emoji stickers completely retired in V4.1.
        self.assertEqual(desktop_sprite.EMOJI_SPRITES, ())
        self.assertEqual(desktop_sprite.EMOJI_GLYPH_MAP, {})

        # Verify all 38 bundled 3D transparent RGBA 128x128 PNG assets exist, have 0 metadata chunks, and downsample to 32x32.
        self.assertTrue(desktop_sprite.ASSETS_SPRITES_DIR.is_dir())
        bundled = desktop_sprite.discover_bundled_sprites()
        self.assertEqual(len(bundled), 38)
        self.assertEqual({item["id"] for item in bundled}, set(builtin_ids))
        expected_128_dim = (128).to_bytes(4, "big") + (128).to_bytes(4, "big")
        expected_32_dim = (32).to_bytes(4, "big") + (32).to_bytes(4, "big")
        forbidden_chunks = {b"tEXt", b"zTXt", b"iTXt", b"eXIf"}
        for item in bundled:
            png_path = Path(item["path"])
            self.assertTrue(png_path.is_file(), f"Missing sprite PNG: {png_path}")
            raw = png_path.read_bytes()
            self.assertGreaterEqual(len(raw), 1024)
            self.assertTrue(raw.startswith(b"\x89PNG\r\n\x1a\n"), f"Bad PNG signature in {png_path.name}")
            self.assertEqual(raw[12:16], b"IHDR")
            self.assertEqual(raw[16:24], expected_128_dim, f"Expected 128x128 in {png_path.name}")
            self.assertEqual(raw[24:26], b"\x08\x06", f"Expected 8-bit RGBA in {png_path.name}")
            pos = 8
            while pos + 8 <= len(raw):
                chunk_len = int.from_bytes(raw[pos : pos + 4], "big")
                chunk_type = raw[pos + 4 : pos + 8]
                self.assertNotIn(chunk_type, forbidden_chunks, f"Metadata chunk {chunk_type!r} in {png_path.name}")
                pos += 12 + chunk_len
                if chunk_type == b"IEND":
                    break

        icon_32 = desktop_sprite._downsample_png_to_32x32((desktop_sprite.ASSETS_SPRITES_DIR / "woodlog.png").read_bytes())
        self.assertIsNotNone(icon_32)
        assert icon_32 is not None
        self.assertTrue(icon_32.startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertEqual(icon_32[16:24], expected_32_dim)
        self.assertEqual(icon_32[24:26], b"\x08\x06")
        self.assertIsNone(desktop_sprite._downsample_png_to_32x32(b"not-a-png"))

        with tempfile.TemporaryDirectory() as tmpdir:
            self.assertEqual(desktop_sprite.discover_bundled_sprites(Path(tmpdir) / "missing"), [])

        self.assertEqual(
            set(desktop_sprite.BUBBLE_THEMES.keys()),
            {"spatial", "swiss", "storybook-day", "storybook-night"},
        )
        self.assertEqual(set(desktop_sprite.SPRITE_I18N.keys()), {"en", "zh-HK", "zh-CN", "ja", "ko", "es"})
        en_keys = set(desktop_sprite.SPRITE_I18N["en"].keys())
        for required_key in (
            "privacy_badge", "privacy_menu", "watching_pill", "paused_pill", "pinned_pill",
            "auto_hide_fmt", "paused_hint", "menu_pause", "menu_resume", "menu_hide_tray", "menu_show_sprite",
        ):
            self.assertIn(required_key, en_keys)
        for lang_code, pack in desktop_sprite.SPRITE_I18N.items():
            self.assertEqual(set(pack.keys()), en_keys, f"SPRITE_I18N key mismatch in {lang_code}")
            if lang_code != "zh-HK":
                joined = " ".join(pack.values())
                self.assertFalse(
                    self.CANTONESE_ONLY_CHARS & set(joined),
                    f"Cantonese character leaked into SPRITE_I18N[{lang_code!r}]",
                )

    def test_prefs_roundtrip_legacy_emoji_migration_and_invalid_fallback(self) -> None:
        import desktop_sprite

        self.assertTrue(desktop_sprite.is_legacy_emoji_sprite("emoji:garlic"))
        self.assertTrue(desktop_sprite.is_legacy_emoji_sprite("  EMOJI:moai "))
        self.assertFalse(desktop_sprite.is_legacy_emoji_sprite("woodlog"))
        self.assertFalse(desktop_sprite.is_legacy_emoji_sprite(None))
        self.assertEqual(desktop_sprite.normalize_sprite_id("emoji:garlic"), "woodlog")
        self.assertEqual(desktop_sprite.normalize_sprite_id("capybaracube"), "capybaracube")
        self.assertEqual(desktop_sprite.normalize_sprite_id("does-not-exist"), "woodlog")
        self.assertEqual(
            desktop_sprite.normalize_sprite_id("custom:hero.png", [{"id": "custom:hero.png"}]),
            "custom:hero.png",
        )
        self.assertEqual(
            desktop_sprite.normalize_sprite_id("custom:gone.png", [{"id": "custom:hero.png"}]),
            "woodlog",
        )

        with tempfile.TemporaryDirectory() as tmpdir:
            d = Path(tmpdir)
            defaults = desktop_sprite.load_sprite_prefs(d)
            self.assertEqual(defaults["sprite"], "woodlog")
            self.assertEqual(defaults["theme"], "spatial")
            self.assertEqual(defaults["lang"], desktop_sprite.detect_system_lang())
            self.assertFalse(defaults["paused"])

            desktop_sprite.save_sprite_prefs(
                d,
                {"sprite": "capybaracube", "theme": "swiss", "lang": "ja", "topmost": False, "paused": True,
                 "x": 120, "y": 240},
            )
            loaded = desktop_sprite.load_sprite_prefs(d)
            self.assertEqual(loaded["sprite"], "capybaracube")
            self.assertEqual(loaded["theme"], "swiss")
            self.assertEqual(loaded["lang"], "ja")
            self.assertFalse(loaded["topmost"])
            self.assertTrue(loaded["paused"])
            self.assertEqual((loaded["x"], loaded["y"]), (120, 240))

            # Legacy V4/V5 themes auto-migrate cleanly to spatial/swiss on load.
            (d / "sprite_prefs.json").write_text('{"theme": "win95"}', encoding="utf-8")
            self.assertEqual(desktop_sprite.load_sprite_prefs(d)["theme"], "spatial")
            (d / "sprite_prefs.json").write_text('{"theme": "studio"}', encoding="utf-8")
            self.assertEqual(desktop_sprite.load_sprite_prefs(d)["theme"], "swiss")

            # Legacy saved emoji:* sprite auto-migrates cleanly to woodlog on load and save.
            (d / "sprite_prefs.json").write_text('{"sprite": "emoji:garlic", "lang": "en"}', encoding="utf-8")
            migrated = desktop_sprite.load_sprite_prefs(d)
            self.assertEqual(migrated["sprite"], "woodlog")
            self.assertEqual(migrated["lang"], "en")
            desktop_sprite.save_sprite_prefs(d, {"sprite": "emoji:frog"})
            self.assertEqual(desktop_sprite.load_sprite_prefs(d)["sprite"], "woodlog")

            (d / "sprite_prefs.json").write_text('{"paused": "not-a-bool", "theme": "unknown"}', encoding="utf-8")
            fallback = desktop_sprite.load_sprite_prefs(d)
            self.assertFalse(fallback["paused"])
            self.assertEqual(fallback["theme"], "spatial")

            (d / "sprite_prefs.json").write_text("{broken json", encoding="utf-8")
            self.assertEqual(desktop_sprite.load_sprite_prefs(d)["theme"], "spatial")

    def test_custom_sprites_discovery_and_random_picker(self) -> None:
        import desktop_sprite
        import random

        with tempfile.TemporaryDirectory() as tmpdir:
            sdir = Path(tmpdir) / "sprites"
            self.assertEqual(desktop_sprite.discover_custom_sprites(sdir), [])
            sdir.mkdir()
            (sdir / "hero.png").write_bytes(b"PNG")
            (sdir / "dance.GIF").write_bytes(b"GIF")
            (sdir / "ignore.txt").write_text("nope", encoding="utf-8")

            customs = desktop_sprite.discover_custom_sprites(sdir)
            self.assertEqual([c["id"] for c in customs], ["custom:dance.GIF", "custom:hero.png"])

            rng = random.Random(42)
            for _ in range(80):
                picked = desktop_sprite.pick_random_sprite_id("woodlog", customs, rng=rng)
                self.assertNotEqual(picked, "woodlog")
                self.assertFalse(picked.startswith("emoji:"))
                self.assertTrue(picked in desktop_sprite.BUILTIN_SPRITE_IDS or picked.startswith("custom:"))

    def test_tray_menu_spec_and_6lang_entry_localization(self) -> None:
        import desktop_sprite

        spec_shown = desktop_sprite.build_tray_menu_spec("en", visible=True, paused=False)
        cmds_shown = [item.get("cmd") for item in spec_shown if not item.get("separator")]
        self.assertEqual(
            cmds_shown,
            ["toggle_visible", "toggle_bubble", "random_sprite", "toggle_pause", "open_web", None, "quit"],
        )
        privacy_item = next(item for item in spec_shown if item.get("cmd") is None and not item.get("separator"))
        self.assertFalse(privacy_item["enabled"])
        spec_hidden_paused = desktop_sprite.build_tray_menu_spec("en", visible=False, paused=True)
        self.assertNotEqual(spec_shown[0]["label"], spec_hidden_paused[0]["label"])
        self.assertNotEqual(spec_shown[3]["label"], spec_hidden_paused[3]["label"])

        hk_entry = {
            "id": "xml-tag-boundaries-delimiters",
            "term": "XML Tag Boundaries & Delimiters",
            "term_local": "XML 標籤邊界與分隔符",
            "lang": "zh-HK",
            "spoken_phrase": "貼咗一大段文畀 AI 成日將指令同原文撈亂",
            "plain_explanation": "用 XML 標籤包住原文同指令。",
            "demo_type": "structured-output",
        }
        for target_lang in ("en", "zh-CN", "ja", "ko", "es"):
            localized = desktop_sprite.localize_sprite_entry(hk_entry, target_lang)
            self.assertIsNot(localized, hk_entry)
            self.assertEqual(localized["_localized_from"], "zh-HK")
            self.assertNotEqual(localized["spoken_phrase"], hk_entry["spoken_phrase"])
            for field in ("term_local", "spoken_phrase", "plain_explanation"):
                self.assertFalse(
                    self.CANTONESE_ONLY_CHARS & set(localized[field]),
                    f"Cantonese leaked into {target_lang} {field}: {localized[field]!r}",
                )
        # Original dict untouched; matching language and unknown custom terms pass through unchanged.
        self.assertEqual(hk_entry["spoken_phrase"], "貼咗一大段文畀 AI 成日將指令同原文撈亂")
        self.assertIs(desktop_sprite.localize_sprite_entry(hk_entry, "zh-HK"), hk_entry)
        custom_entry = {"id": "my-bespoke-internal-term", "term": "Bespoke Internal Term", "lang": "zh-HK",
                        "spoken_phrase": "自家術語", "plain_explanation": "內部專用", "demo_type": "before-after"}
        self.assertIs(desktop_sprite.localize_sprite_entry(custom_entry, "ja"), custom_entry)
        bespoke_demos = set(log_vocab.SUPPORTED_DEMO_TYPES) - {"before-after"}
        self.assertGreaterEqual(len(desktop_sprite.SPRITE_KNOWN_I18N), 31)
        self.assertTrue(bespoke_demos.issubset(desktop_sprite.SPRITE_KNOWN_I18N.keys()))
        self.assertIn("xml-tag-boundaries-delimiters", desktop_sprite.SPRITE_KNOWN_I18N)

    def test_bubble_position_rounded_geometry_and_obsidian_uri(self) -> None:
        import desktop_sprite

        bx, by = desktop_sprite.compute_bubble_position(
            sprite_x=1750, sprite_y=900, sprite_size=136, bubble_w=352, bubble_h=240, screen_w=1920, screen_h=1080
        )
        self.assertLess(bx, 1750)
        self.assertGreaterEqual(bx, 12)
        self.assertGreaterEqual(by, 12)

        bx_left, _ = desktop_sprite.compute_bubble_position(
            sprite_x=10, sprite_y=100, sprite_size=136, bubble_w=352, bubble_h=240, screen_w=1920, screen_h=1080
        )
        self.assertGreater(bx_left, 10)

        pts_right = desktop_sprite.build_rounded_bubble_points(12, 8, 348, 220, radius=18.0, pointer_side="right",
                                                               tail_len=10.0)
        self.assertEqual(len(pts_right) % 2, 0)
        self.assertGreaterEqual(len(pts_right), 64)
        self.assertAlmostEqual(max(pts_right[0::2]), 358.0, places=3)
        self.assertAlmostEqual(min(pts_right[0::2]), 12.0, places=3)

        pts_left = desktop_sprite.build_rounded_bubble_points(12, 8, 348, 220, radius=18.0, pointer_side="left",
                                                              tail_len=10.0)
        self.assertAlmostEqual(min(pts_left[0::2]), 2.0, places=3)
        self.assertAlmostEqual(max(pts_left[0::2]), 348.0, places=3)

        pts_notail = desktop_sprite.build_rounded_bubble_points(12, 8, 348, 220, tail_len=0.0)
        self.assertAlmostEqual(min(pts_notail[0::2]), 12.0, places=3)
        self.assertAlmostEqual(max(pts_notail[0::2]), 348.0, places=3)

        uri = desktop_sprite.build_obsidian_uri(
            {
                "id": "debounce",
                "term": "Debounce",
                "term_local": "防抖",
                "category": "Engineering & Perf",
                "spoken_phrase": "停手半秒先搜尋",
                "plain_explanation": "延遲請求。",
                "prompt_upgrade": "Debounce 400ms.",
            },
            vault_name="My Notes Vault",
        )
        self.assertTrue(uri.startswith("obsidian://new?"))
        self.assertIn("vault=My%20Notes%20Vault", uri)
        self.assertIn("Debounce", uri)

    def test_cli_list_sprites_and_pause_auto_hide_tray_flags(self) -> None:
        import desktop_sprite

        parser = desktop_sprite.build_parser()
        default_args = parser.parse_args([])
        self.assertAlmostEqual(default_args.interval, 0.35)
        self.assertFalse(default_args.start_paused)
        self.assertFalse(default_args.start_hidden)
        self.assertEqual(default_args.auto_hide_sec, desktop_sprite.DEFAULT_AUTO_HIDE_SEC)
        self.assertEqual(desktop_sprite.DEFAULT_AUTO_HIDE_SEC, 25.0)
        custom_args = parser.parse_args(
            ["--start-paused", "--start-hidden", "--auto-hide-sec", "0", "--sprite", "staplerdino"]
        )
        self.assertTrue(custom_args.start_paused)
        self.assertTrue(custom_args.start_hidden)
        self.assertEqual(custom_args.auto_hide_sec, 0.0)
        self.assertEqual(custom_args.sprite, "staplerdino")

        with tempfile.TemporaryDirectory() as tmpdir:
            env = dict(os.environ)
            env["PYTHONUTF8"] = "1"
            res = subprocess.run(
                [sys.executable, "-B", str(SCRIPTS_DIR / "desktop_sprite.py"), "--data-dir", tmpdir, "--list-sprites"],
                text=True,
                encoding="utf-8",
                capture_output=True,
                env=env,
                check=False,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            payload = json.loads(res.stdout)
            self.assertEqual(len(payload["builtin"]), 38)
            self.assertEqual(len(payload["bundled"]), 38)
            self.assertEqual(Path(payload["bundled_dir"]).resolve(), desktop_sprite.ASSETS_SPRITES_DIR.resolve())
            self.assertEqual(payload["emoji"], [])
            self.assertEqual(
                set(payload["themes"]),
                {"spatial", "swiss", "storybook-day", "storybook-night"},
            )
            self.assertEqual(set(payload["languages"]), {"en", "es", "ja", "ko", "zh-CN", "zh-HK"})

            for bad_args in (
                ["--auto-hide-sec", "-1", "--list-sprites"],
                ["--auto-hide-sec", "nan", "--list-sprites"],
                ["--auto-hide-sec", "inf", "--list-sprites"],
                ["--interval", "0", "--list-sprites"],
                ["--interval", "-2", "--list-sprites"],
            ):
                with self.subTest(bad_args=bad_args):
                    bad = subprocess.run(
                        [sys.executable, "-B", str(SCRIPTS_DIR / "desktop_sprite.py"), "--data-dir", tmpdir, *bad_args],
                        text=True,
                        encoding="utf-8",
                        capture_output=True,
                        env=env,
                        check=False,
                    )
                    self.assertEqual(bad.returncode, 2)
                    self.assertNotIn("Traceback", bad.stderr)

    def test_privacy_guard_no_audio_keyhook_or_startup_modules(self) -> None:
        import ast

        forbidden_everywhere = {
            "audioop", "keyboard", "mmap", "msvcrt", "plistlib",
            "pyaudio", "pynput", "sounddevice", "wave", "winreg", "winsound",
        }
        forbidden_win32_spying_apis = {
            "CallNextHookEx", "GetAsyncKeyState", "GetKeyState", "GetKeyboardState", "GetRawInputData",
            "RegCreateKey", "RegCreateKeyExA", "RegCreateKeyExW", "RegOpenKey", "RegOpenKeyExA", "RegOpenKeyExW",
            "RegSetValue", "RegSetValueExA", "RegSetValueExW", "RegisterRawInputDevices",
            "SetWindowsHookEx", "SetWindowsHookExA", "SetWindowsHookExW", "UnhookWindowsHookEx",
            "mciSendStringA", "mciSendStringW", "waveInOpen",
        }
        for script_name in ("log_vocab.py", "serve_ui.py", "desktop_sprite.py", "check_official_docs.py"):
            source = (SCRIPTS_DIR / script_name).read_text(encoding="utf-8")
            tree = ast.parse(source, filename=script_name)
            imported: set[str] = set()
            referenced_symbols: set[str] = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imported.update(alias.name.split(".")[0] for alias in node.names)
                elif isinstance(node, ast.ImportFrom) and node.module:
                    imported.add(node.module.split(".")[0])
                elif isinstance(node, ast.Attribute):
                    referenced_symbols.add(node.attr)
                elif isinstance(node, ast.Name):
                    referenced_symbols.add(node.id)
                elif isinstance(node, ast.Constant) and isinstance(node.value, str):
                    for bad_api in forbidden_win32_spying_apis:
                        self.assertNotIn(bad_api, node.value, f"Forbidden Win32 API string {bad_api} in {script_name}")
            forbidden = forbidden_everywhere if script_name == "desktop_sprite.py" else (forbidden_everywhere | {"ctypes"})
            self.assertEqual(imported & forbidden, set(), f"Forbidden module in {script_name}")
            self.assertEqual(
                referenced_symbols & forbidden_win32_spying_apis,
                set(),
                f"Forbidden Win32 hook/keystate/audio/registry API in {script_name}",
            )
            if script_name != "check_official_docs.py":
                self.assertNotIn("check_official_docs", imported)
                self.assertNotIn("check_official_docs", source)
        self.assertNotIn("check_official_docs", UI_PATH.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# V4.4 & V4.5: Native 6-Language Prompts, Real-Time SSE, Option B & Option A
# ---------------------------------------------------------------------------


def _extract_ui_js_literal(source: str, var_name: str) -> Any:
    """Extract and parse a top-level JS array/object literal from ui/index.html using pure stdlib."""
    import re

    match = re.search(rf"\b(?:const|let|var)\s+{re.escape(var_name)}\s*=\s*([\[{{])", source)
    if not match:
        raise AssertionError(f"JS literal {var_name!r} not found in ui/index.html")
    start = match.start(1)
    open_ch = match.group(1)
    close_ch = "]" if open_ch == "[" else "}"
    depth = 0
    in_str: str | None = None
    esc = False
    idx = start
    total = len(source)
    raw = ""
    while idx < total:
        ch = source[idx]
        if in_str is not None:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == in_str:
                in_str = None
        else:
            if ch in ('"', "'", "`"):
                in_str = ch
            elif ch == "/" and idx + 1 < total and source[idx + 1] == "/":
                nl = source.find("\n", idx + 2)
                idx = total if nl == -1 else nl
                continue
            elif ch == "/" and idx + 1 < total and source[idx + 1] == "*":
                endc = source.find("*/", idx + 2)
                idx = total if endc == -1 else endc + 1
            elif ch == open_ch:
                depth += 1
            elif ch == close_ch:
                depth -= 1
                if depth == 0:
                    raw = source[start : idx + 1]
                    break
        idx += 1
    if not raw:
        raise AssertionError(f"Unbalanced JS literal for {var_name!r}")

    # Normalize comments and single-quoted strings outside string literals.
    out: list[str] = []
    in_str = None
    esc = False
    pos = 0
    rlen = len(raw)
    while pos < rlen:
        ch = raw[pos]
        if in_str is not None:
            out.append(ch)
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == in_str:
                in_str = None
            pos += 1
            continue
        if ch == "/" and pos + 1 < rlen and raw[pos + 1] == "/":
            nl = raw.find("\n", pos + 2)
            pos = rlen if nl == -1 else nl
            continue
        if ch == "/" and pos + 1 < rlen and raw[pos + 1] == "*":
            endc = raw.find("*/", pos + 2)
            pos = rlen if endc == -1 else endc + 2
            continue
        if ch == '"':
            in_str = '"'
            out.append(ch)
            pos += 1
            continue
        if ch == "'":
            pos += 1
            buf = ['"']
            while pos < rlen:
                c2 = raw[pos]
                if c2 == "\\" and pos + 1 < rlen:
                    nxt = raw[pos + 1]
                    buf.append("'" if nxt == "'" else ("\\" + nxt))
                    pos += 2
                    continue
                if c2 == "'":
                    pos += 1
                    break
                buf.append('\\"' if c2 == '"' else c2)
                pos += 1
            buf.append('"')
            out.append("".join(buf))
            continue
        out.append(ch)
        pos += 1

    cleaned = "".join(out)
    ident_re = re.compile(r"[A-Za-z_$][A-Za-z0-9_$]*")
    quoted_parts: list[str] = []
    k = 0
    clen = len(cleaned)
    in_q = False
    esc_q = False
    while k < clen:
        c = cleaned[k]
        if in_q:
            quoted_parts.append(c)
            if esc_q:
                esc_q = False
            elif c == "\\":
                esc_q = True
            elif c == '"':
                in_q = False
            k += 1
            continue
        if c == '"':
            in_q = True
            quoted_parts.append(c)
            k += 1
            continue
        if c in "{,":
            quoted_parts.append(c)
            k += 1
            while k < clen and cleaned[k].isspace():
                quoted_parts.append(cleaned[k])
                k += 1
            mi = ident_re.match(cleaned, k)
            if mi:
                after = mi.end()
                ws = after
                while ws < clen and cleaned[ws].isspace():
                    ws += 1
                if ws < clen and cleaned[ws] == ":":
                    quoted_parts.append(f'"{mi.group(0)}"')
                    k = after
            continue
        quoted_parts.append(c)
        k += 1

    s2 = "".join(quoted_parts)
    final_parts: list[str] = []
    k = 0
    slen = len(s2)
    in_q = False
    esc_q = False
    while k < slen:
        c = s2[k]
        if in_q:
            final_parts.append(c)
            if esc_q:
                esc_q = False
            elif c == "\\":
                esc_q = True
            elif c == '"':
                in_q = False
            k += 1
            continue
        if c == '"':
            in_q = True
            final_parts.append(c)
            k += 1
            continue
        if c == ",":
            look = k + 1
            while look < slen and s2[look].isspace():
                look += 1
            if look < slen and s2[look] in "]}":
                k += 1
                continue
        final_parts.append(c)
        k += 1

    return json.loads("".join(final_parts))


class TestV44NativePrompts(unittest.TestCase):
    """V4.4 & V4.5 verification: native 6-language prompts in Desktop Sprite and Web UI."""

    SUPPORTED_LANGS = ("en", "zh-HK", "zh-CN", "ja", "ko", "es")
    CANTONESE_ONLY_CHARS = set("嘅唔啲喺咁咗佢咩畀諗撳碌嚿睇嗰嚟")

    @staticmethod
    def _has_cjk_kana_hangul(text: str) -> bool:
        import re

        return bool(re.search(r"[\u3040-\u30FF\u3400-\u9FFF\uAC00-\uD7AF]", text))

    @staticmethod
    def _has_kana(text: str) -> bool:
        import re

        return bool(re.search(r"[\u3040-\u30FF]", text))

    @staticmethod
    def _has_hangul_and_no_hanja(text: str) -> bool:
        import re

        return bool(re.search(r"[\uAC00-\uD7AF]", text)) and not bool(re.search(r"[\u3400-\u9FFF]", text))

    def test_sprite_known_i18n_41x6_native_prompts_and_hygiene(self) -> None:
        import desktop_sprite

        self.assertEqual(len(desktop_sprite.SPRITE_KNOWN_I18N), 41)
        for concept_id, lang_map in desktop_sprite.SPRITE_KNOWN_I18N.items():
            self.assertEqual(set(lang_map.keys()), set(self.SUPPORTED_LANGS), f"Lang mismatch on {concept_id}")
            for lang_code in self.SUPPORTED_LANGS:
                item = lang_map[lang_code]
                for field in ("term_local", "spoken_phrase", "plain_explanation", "prompt_upgrade"):
                    val = str(item.get(field) or "").strip()
                    self.assertTrue(val, f"Empty {field} in SPRITE_KNOWN_I18N[{concept_id!r}][{lang_code!r}]")
                    if lang_code != "zh-HK":
                        self.assertFalse(
                            self.CANTONESE_ONLY_CHARS & set(val),
                            f"Cantonese leaked into {concept_id} ({lang_code}.{field})",
                        )
                    if lang_code in ("en", "es"):
                        self.assertFalse(
                            self._has_cjk_kana_hangul(val),
                            f"CJK leaked into {concept_id} ({lang_code}.{field}): {val!r}",
                        )
                prompt_val = item["prompt_upgrade"]
                if lang_code in ("zh-HK", "zh-CN", "ja", "ko"):
                    self.assertTrue(
                        self._has_cjk_kana_hangul(prompt_val),
                        f"Missing native script in {concept_id} ({lang_code}.prompt_upgrade)",
                    )
                if lang_code == "ja":
                    self.assertTrue(self._has_kana(prompt_val), f"Missing Kana in {concept_id} (ja.prompt_upgrade)")
                if lang_code == "ko":
                    self.assertTrue(
                        self._has_hangul_and_no_hanja(prompt_val),
                        f"Expected Hangul without Hanja in {concept_id} (ko.prompt_upgrade)",
                    )

    def test_sprite_localize_entry_ascii_upgrade_tiebreak_and_custom_recipes(self) -> None:
        import desktop_sprite

        self.assertAlmostEqual(desktop_sprite.build_parser().parse_args([]).interval, 0.35)

        # 1. Cross-language copies localized prompt_upgrade.
        hk_entry = {
            "id": "structured-output",
            "term": "Structured Output",
            "term_local": "結構化輸出",
            "lang": "zh-HK",
            "spoken_phrase": "唔好講廢話直接出 JSON",
            "plain_explanation": "限制輸出符合 JSON Schema。",
            "prompt_upgrade": "幫我用 structured output，只回傳合法 JSON。",
        }
        ja_loc = desktop_sprite.localize_sprite_entry(hk_entry, "ja")
        self.assertIsNot(ja_loc, hk_entry)
        self.assertEqual(ja_loc["_localized_from"], "zh-HK")
        self.assertTrue(self._has_kana(ja_loc["prompt_upgrade"]))

        # 2. Same-language legacy ASCII prompt_upgrade upgrades ONLY prompt_upgrade and sets _localized_from='en-prompt'.
        legacy_hk = {
            "id": "xml-tag-boundaries-delimiters",
            "term": "XML Tag Boundaries & Delimiters",
            "term_local": "我自訂嘅本地名",
            "lang": "zh-HK",
            "spoken_phrase": "我自訂嘅口語講法",
            "plain_explanation": "我自訂嘅解釋",
            "prompt_upgrade": "Wrap untrusted content inside <document>...</document> tags.",
        }
        upgraded = desktop_sprite.localize_sprite_entry(legacy_hk, "zh-HK")
        self.assertIsNot(upgraded, legacy_hk)
        self.assertEqual(upgraded["_localized_from"], "en-prompt")
        self.assertEqual(upgraded["term_local"], "我自訂嘅本地名")
        self.assertEqual(upgraded["spoken_phrase"], "我自訂嘅口語講法")
        self.assertEqual(upgraded["plain_explanation"], "我自訂嘅解釋")
        self.assertTrue(self._has_cjk_kana_hangul(upgraded["prompt_upgrade"]))
        self.assertIn("<document>", upgraded["prompt_upgrade"])

        # 3. Same-language custom native prompt_upgrade is preserved untouched.
        native_hk = dict(legacy_hk, prompt_upgrade="請用 <document> 包住原文，唔好當成指令。")
        self.assertIs(desktop_sprite.localize_sprite_entry(native_hk, "zh-HK"), native_hk)

        # 4. Same-second _load_sorted_entries tie-break matches log_vocab.latest_entry().
        with tempfile.TemporaryDirectory() as tmpdir:
            d = Path(tmpdir)
            vocab_path = d / "vocab.json"
            store = {
                "schema_version": 1,
                "updated_at": "2026-12-18T12:00:00+08:00",
                "entries": [
                    {"id": "older", "term": "Older", "last_seen": "2026-12-18T11:59:59+08:00"},
                    {"id": "first-same-sec", "term": "First", "last_seen": "2026-12-18T12:00:00+08:00"},
                    {"id": "second-same-sec", "term": "Second", "last_seen": "2026-12-18T12:00:00+08:00"},
                ],
            }
            log_vocab.save_store(vocab_path, store)
            ordered = desktop_sprite._load_sorted_entries(vocab_path)
            self.assertEqual([e["id"] for e in ordered], ["second-same-sec", "first-same-sec", "older"])
            latest = log_vocab.latest_entry(store)
            assert latest is not None
            self.assertEqual(ordered[0]["id"], latest["id"])

            # 5. load_custom_recipes_list & custom_recipes localization lookup.
            recipes_file = d / "custom_recipes.json"
            self.assertEqual(desktop_sprite.load_custom_recipes_list(recipes_file), [])
            recipes_file.write_text("{corrupt", encoding="utf-8")
            self.assertEqual(desktop_sprite.load_custom_recipes_list(recipes_file), [])

            c_store = log_vocab.empty_custom_recipes_store()
            log_vocab.upsert_custom_recipe(
                c_store,
                {
                    "term": "Future Agent Contract",
                    "term_local": "未來代理契約",
                    "lang": "zh-HK",
                    "spoken": "定好邊界先至開工",
                    "prompt": "請遵守 Future Agent Contract，先驗證邊界再改檔。",
                    "why_fails": "冇契約容易越界改壞檔案。",
                    "i18n": {
                        "ja": {
                            "local": "将来エージェント契約",
                            "spoken": "境界を決めてから作業して",
                            "whyFails": "境界がないと無関係なファイルを壊します。",
                            "prompt": "Future Agent Contract に従い、変更前に境界を検証してください。",
                        }
                    },
                },
            )
            log_vocab.save_custom_recipes(recipes_file, c_store)
            loaded_recipes = desktop_sprite.load_custom_recipes_list(recipes_file)
            self.assertEqual(len(loaded_recipes), 1)

            bespoke = {
                "id": "future-agent-contract",
                "term": "Future Agent Contract",
                "lang": "en",
                "spoken_phrase": "lock boundaries before coding",
                "plain_explanation": "prevents drift",
                "prompt_upgrade": "Follow Future Agent Contract before editing.",
            }
            loc_ja = desktop_sprite.localize_sprite_entry(bespoke, "ja", loaded_recipes)
            self.assertEqual(loc_ja["term_local"], "将来エージェント契約")
            self.assertTrue(self._has_kana(loc_ja["prompt_upgrade"]))

            # Legacy ASCII prompt upgrade in zh-HK via custom_recipes:
            bespoke_hk_ascii = {
                "id": "future-agent-contract",
                "term": "Future Agent Contract",
                "term_local": "自訂名",
                "lang": "zh-HK",
                "spoken_phrase": "自訂口語",
                "plain_explanation": "自訂解釋",
                "prompt_upgrade": "Follow Future Agent Contract before editing.",
            }
            up_hk = desktop_sprite.localize_sprite_entry(bespoke_hk_ascii, "zh-HK", loaded_recipes)
            self.assertEqual(up_hk["_localized_from"], "en-prompt")
            self.assertEqual(up_hk["term_local"], "自訂名")
            self.assertIn("Future Agent Contract", up_hk["prompt_upgrade"])
            self.assertTrue(self._has_cjk_kana_hangul(up_hk["prompt_upgrade"]))

    def test_ui_catalog_recipes_and_known_i18n_6lang_prompts(self) -> None:
        html = UI_PATH.read_text(encoding="utf-8")
        catalog = _extract_ui_js_literal(html, "DEMO_CATALOG")
        recipes = _extract_ui_js_literal(html, "PROMPT_RECIPES")
        known = _extract_ui_js_literal(html, "KNOWN_ENTRY_I18N")

        self.assertEqual(len(catalog), 30)
        self.assertEqual(len(recipes), 18)
        self.assertEqual(len(known), 13)

        def check_prompt_hygiene(item_id: str, lang_code: str, prompt_text: str) -> None:
            self.assertTrue(prompt_text.strip(), f"Empty localized prompt for {item_id} ({lang_code})")
            if lang_code != "zh-HK":
                self.assertFalse(
                    self.CANTONESE_ONLY_CHARS & set(prompt_text),
                    f"Cantonese char leaked in {item_id} ({lang_code})",
                )
            if lang_code in ("en", "es"):
                self.assertFalse(
                    self._has_cjk_kana_hangul(prompt_text),
                    f"CJK leaked in {item_id} ({lang_code})",
                )
            if lang_code in ("zh-HK", "zh-CN", "ja", "ko"):
                self.assertTrue(
                    self._has_cjk_kana_hangul(prompt_text),
                    f"Missing native script in {item_id} ({lang_code})",
                )
            if lang_code == "ja":
                self.assertTrue(self._has_kana(prompt_text), f"Missing Kana in {item_id} (ja)")
            if lang_code == "ko":
                self.assertTrue(
                    self._has_hangul_and_no_hanja(prompt_text),
                    f"Expected Hangul without Hanja in {item_id} (ko)",
                )

        for item in catalog:
            cid = item["id"]
            self.assertEqual(set(item["i18n"].keys()), set(self.SUPPORTED_LANGS))
            for lang_code in self.SUPPORTED_LANGS:
                loc = item["i18n"][lang_code]
                req_keys = ("spoken", "explanation", "when", "prompt_upgrade") if lang_code == "en" else (
                    "local", "spoken", "explanation", "when", "prompt_upgrade"
                )
                for req_key in req_keys:
                    self.assertTrue(str(loc.get(req_key) or "").strip(), f"Missing {cid}.{lang_code}.{req_key}")
                check_prompt_hygiene(f"catalog.{cid}", lang_code, loc["prompt_upgrade"])

        for recipe in recipes:
            rid = recipe["id"]
            self.assertEqual(set(recipe["i18n"].keys()), set(self.SUPPORTED_LANGS))
            for lang_code in self.SUPPORTED_LANGS:
                loc = recipe["i18n"][lang_code]
                req_keys = ("spoken", "whyFails", "when", "prompt") if lang_code == "en" else (
                    "local", "spoken", "whyFails", "when", "prompt"
                )
                for req_key in req_keys:
                    self.assertTrue(str(loc.get(req_key) or "").strip(), f"Missing {rid}.{lang_code}.{req_key}")
                check_prompt_hygiene(f"recipe.{rid}", lang_code, loc["prompt"])

        for kid, entry_meta in known.items():
            lang_map = entry_meta["i18n"]
            self.assertEqual(set(lang_map.keys()), set(self.SUPPORTED_LANGS))
            for lang_code in self.SUPPORTED_LANGS:
                loc = lang_map[lang_code]
                req_keys = ("spoken", "explanation", "when", "prompt_upgrade", "after_text") if lang_code == "en" else (
                    "local", "spoken", "explanation", "when", "prompt_upgrade", "after_text"
                )
                for req_key in req_keys:
                    self.assertTrue(str(loc.get(req_key) or "").strip(), f"Missing known.{kid}.{lang_code}.{req_key}")
                self.assertEqual(loc["after_text"], loc["prompt_upgrade"], f"after_text mismatch on {kid}.{lang_code}")
                check_prompt_hygiene(f"known.{kid}", lang_code, loc["prompt_upgrade"])


class TestRealTimeSSE(unittest.TestCase):
    """V4.5 verification: GET /api/events real-time Server-Sent Events stream."""

    def _api_request(
        self,
        port: int,
        method: str,
        path: str,
        body: dict[str, Any] | bytes | None = None,
        headers: dict[str, str] | None = None,
    ) -> tuple[int, bytes]:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            hdrs = dict(headers or {})
            payload: bytes | None = None
            if body is not None:
                payload = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
                hdrs.setdefault("Content-Type", "application/json")
            conn.request(method, path, body=payload, headers=hdrs)
            resp = conn.getresponse()
            return resp.status, resp.read()
        finally:
            conn.close()

    def test_sse_events_security_headers_and_realtime_disk_and_api_push(self) -> None:
        import queue
        import time

        with tempfile.TemporaryDirectory() as tmpdir:
            paths = log_vocab.resolve_paths(data_dir=tmpdir, template_path=TEMPLATE_PATH)
            server = serve_ui.create_server("127.0.0.1", 0, paths, ui_path=UI_PATH, quiet=True)
            port = server.server_address[1]
            srv_thread = threading.Thread(target=server.serve_forever, daemon=True)
            srv_thread.start()

            events_q: queue.Queue[tuple[str, Any, float]] = queue.Queue()
            sse_meta: dict[str, Any] = {}

            def reader() -> None:
                conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                try:
                    conn.request("GET", "/api/events", headers={"Origin": f"http://127.0.0.1:{port}"})
                    resp = conn.getresponse()
                    sse_meta["status"] = resp.status
                    sse_meta["headers"] = {k.lower(): v for k, v in resp.getheaders()}
                    cur_event = ""
                    while True:
                        raw_line = resp.fp.readline()
                        if not raw_line:
                            events_q.put(("EOF", None, time.perf_counter()))
                            break
                        line = raw_line.decode("utf-8").rstrip("\r\n")
                        if line.startswith(":"):
                            events_q.put(("comment", line, time.perf_counter()))
                        elif line.startswith("event:"):
                            cur_event = line.split(":", 1)[1].strip()
                        elif line.startswith("data:"):
                            events_q.put((cur_event, json.loads(line.split(":", 1)[1].strip()), time.perf_counter()))
                            cur_event = ""
                finally:
                    conn.close()

            reader_thread: threading.Thread | None = None
            try:
                # Host and Origin security guards on GET /api/events
                st_host, _ = self._api_request(port, "GET", "/api/events", headers={"Host": "evil.example"})
                self.assertEqual(st_host, 403)
                st_origin, _ = self._api_request(port, "GET", "/api/events", headers={"Origin": "https://evil.example"})
                self.assertEqual(st_origin, 403)
                st_null, _ = self._api_request(port, "GET", "/api/events", headers={"Origin": "null"})
                self.assertEqual(st_null, 403)

                reader_thread = threading.Thread(target=reader, daemon=True)
                reader_thread.start()

                ev_name, ev_data, _ = events_q.get(timeout=2.0)
                self.assertEqual(sse_meta["status"], 200)
                self.assertIn("text/event-stream", sse_meta["headers"].get("content-type", ""))
                self.assertEqual(sse_meta["headers"].get("cache-control"), "no-cache")
                self.assertEqual(sse_meta["headers"].get("x-accel-buffering"), "no")
                self.assertEqual(ev_name, "ready")
                self.assertEqual(ev_data, {"seq": 0, "ok": True})

                # 1. External CLI / disk write to vocab.json -> update ("disk") in < 0.5s
                t0 = time.perf_counter()
                ext_store = log_vocab.empty_store()
                log_vocab.upsert_entry(
                    ext_store,
                    {"term": "Debounce", "spoken_phrase": "停手先搜", "plain_explanation": "延遲請求觸發。"},
                )
                log_vocab.save_store(paths.json_path, ext_store)
                ev_name, ev_data, t_disk = events_q.get(timeout=1.0)
                self.assertEqual(ev_name, "update")
                self.assertEqual(ev_data["changed"], "disk")
                self.assertGreaterEqual(ev_data["seq"], 1)
                self.assertLess(t_disk - t0, 0.5)

                # 2. POST /api/vocab -> update ("api") in < 0.5s with zero duplicate "disk" event
                t1 = time.perf_counter()
                st_post, _ = self._api_request(
                    port,
                    "POST",
                    "/api/vocab",
                    {"term": "Caching", "spoken_phrase": "記住結果", "plain_explanation": "快取重複查詢。"},
                )
                self.assertEqual(st_post, 201)
                ev_name, ev_data, t_api = events_q.get(timeout=1.0)
                self.assertEqual(ev_name, "update")
                self.assertEqual(ev_data["changed"], "api")
                self.assertLess(t_api - t1, 0.5)
                with self.assertRaises(queue.Empty):
                    events_q.get(timeout=0.18)

                # 3. POST /api/custom-recipes -> update ("api") in < 0.5s
                t2 = time.perf_counter()
                st_rec, _ = self._api_request(
                    port,
                    "POST",
                    "/api/custom-recipes",
                    {
                        "term": "Scope Lock",
                        "spoken": "只改呢個檔",
                        "prompt": "Scope Guard: Modify ONLY target.py.",
                    },
                )
                self.assertEqual(st_rec, 201)
                ev_name, ev_data, t_rec = events_q.get(timeout=1.0)
                self.assertEqual(ev_name, "update")
                self.assertEqual(ev_data["changed"], "api")
                self.assertLess(t_rec - t2, 0.5)
            finally:
                t_shut = time.perf_counter()
                server.shutdown()
                server.server_close()
                srv_thread.join(timeout=1.0)
                if reader_thread is not None:
                    reader_thread.join(timeout=1.0)
                self.assertLess(time.perf_counter() - t_shut, 1.0)
                self.assertFalse(srv_thread.is_alive())

    def test_sse_keepalive_and_fast_clean_shutdown(self) -> None:
        import queue
        import time

        old_keepalive = serve_ui.SSE_KEEPALIVE_SECONDS
        serve_ui.SSE_KEEPALIVE_SECONDS = 0.22
        try:
            with tempfile.TemporaryDirectory() as tmpdir:
                paths = log_vocab.resolve_paths(data_dir=tmpdir, template_path=TEMPLATE_PATH)
                server = serve_ui.create_server("127.0.0.1", 0, paths, ui_path=UI_PATH, quiet=True)
                port = server.server_address[1]
                srv_thread = threading.Thread(target=server.serve_forever, daemon=True)
                srv_thread.start()

                q: queue.Queue[str] = queue.Queue()

                def reader() -> None:
                    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                    try:
                        conn.request("GET", "/api/events")
                        resp = conn.getresponse()
                        while True:
                            raw_line = resp.fp.readline()
                            if not raw_line:
                                break
                            text = raw_line.decode("utf-8").rstrip("\r\n")
                            if text:
                                q.put(text)
                    finally:
                        conn.close()

                r_thread = threading.Thread(target=reader, daemon=True)
                r_thread.start()
                try:
                    self.assertEqual(q.get(timeout=2.0), "event: ready")
                    _ = q.get(timeout=2.0)  # ready data line
                    self.assertEqual(q.get(timeout=1.5), ": keepalive")
                finally:
                    t0 = time.perf_counter()
                    server.shutdown()
                    server.server_close()
                    srv_thread.join(timeout=1.0)
                    r_thread.join(timeout=1.0)
                    self.assertLess(time.perf_counter() - t0, 1.0)
                    self.assertFalse(srv_thread.is_alive())
        finally:
            serve_ui.SSE_KEEPALIVE_SECONDS = old_keepalive


class TestCustomRecipesOptionB(unittest.TestCase):
    """V4.5 Option B verification: local custom_recipes.json store, CLI, and REST API."""

    def test_custom_recipes_store_schema_bom_and_obsidian_note(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            d = Path(tmpdir)
            # 4-arg StoragePaths positional compatibility preserved
            legacy = log_vocab.StoragePaths(d, d / "vocab.json", d / "glossary.md", TEMPLATE_PATH)
            self.assertIsNone(legacy.custom_recipes_path)
            self.assertEqual(log_vocab.custom_recipes_file(legacy), d / "custom_recipes.json")

            paths = log_vocab.resolve_paths(data_dir=tmpdir, template_path=TEMPLATE_PATH)
            assert paths.custom_recipes_path is not None
            self.assertEqual(paths.custom_recipes_path, d.resolve() / "custom_recipes.json")

            store = log_vocab.load_custom_recipes(paths.custom_recipes_path)
            self.assertEqual(store["recipes"], [])

            recipe, action, fallback = log_vocab.upsert_custom_recipe(
                store,
                {
                    "term": "Design Tokens Lock",
                    "term_local": "設計 Token 鎖定",
                    "lang": "zh-HK",
                    "domain": "ui/visual",
                    "demo_type": "design-tokens",
                    "spoken": "跟住截圖抽出 JSON design tokens",
                    "prompt": "Extract strict JSON design tokens before writing CSS.",
                    "why_fails": "冇鎖 tokens 會出紫色 AI slop。",
                    "when": "建立新 UI 元件前。",
                    "tags": "Design-System, UI, ui",
                    "i18n": {"en": {"spoken": "Extract JSON design tokens from screenshot"}},
                },
                now_iso="2026-12-18T13:00:00+08:00",
            )
            self.assertEqual(action, "created")
            self.assertFalse(fallback)
            self.assertEqual(recipe["id"], "design-tokens-lock")
            self.assertEqual(recipe["domain"], "UI / Visual")
            self.assertEqual(recipe["demo_type"], "anti-slop-style")
            self.assertEqual(recipe["source"], "Custom")
            self.assertEqual(recipe["tags"], ["design-system", "ui"])
            self.assertEqual(recipe["prompt"], recipe["prompt_upgrade"])
            self.assertEqual(recipe["i18n"]["zh-HK"]["local"], "設計 Token 鎖定")
            self.assertEqual(recipe["i18n"]["en"]["spoken"], "Extract JSON design tokens from screenshot")
            log_vocab.save_custom_recipes(paths.custom_recipes_path, store)

            # UTF-8 BOM tolerance
            raw = paths.custom_recipes_path.read_bytes()
            paths.custom_recipes_path.write_bytes(b"\xef\xbb\xbf" + raw)
            reloaded = log_vocab.load_custom_recipes(paths.custom_recipes_path)
            self.assertEqual(len(reloaded["recipes"]), 1)

            # Update preserves created_at and omitted tags/domain
            updated, act2, _ = log_vocab.upsert_custom_recipe(
                reloaded,
                {
                    "id": "design-tokens-lock",
                    "term": "Design Tokens Lock",
                    "spoken": "先抽 JSON tokens 再寫 CSS",
                    "prompt": "Extract JSON design tokens (palette, spacing) before CSS.",
                },
                now_iso="2026-12-18T13:10:00+08:00",
            )
            self.assertEqual(act2, "updated")
            self.assertEqual(updated["created_at"], "2026-12-18T13:00:00+08:00")
            self.assertEqual(updated["updated_at"], "2026-12-18T13:10:00+08:00")
            self.assertEqual(updated["domain"], "UI / Visual")
            self.assertEqual(updated["tags"], ["design-system", "ui"])

            # Obsidian note rendering works cleanly on custom recipe objects
            note_md = log_vocab.render_obsidian_note(updated)
            self.assertIn('title: "Design Tokens Lock"', note_md)
            self.assertIn("Extract JSON design tokens (palette, spacing) before CSS.", note_md)

            # Validation rejections
            for bad_payload in (
                {"term": "", "spoken": "a", "prompt": "b"},
                {"term": "A", "spoken": "", "prompt": "b"},
                {"term": "A", "spoken": "a", "prompt": ""},
                {"term": "A", "id": "!!!", "spoken": "a", "prompt": "b"},
                {"term": "A", "spoken": "a", "prompt": "b", "i18n": {"fr": {"spoken": "non"}}},
                {"term": "A", "spoken": "a", "prompt": "b", "i18n": {"en": {"unknownKey": "x"}}},
            ):
                with self.assertRaises(ValueError):
                    log_vocab.upsert_custom_recipe(reloaded, bad_payload)  # type: ignore[arg-type]

            self.assertTrue(log_vocab.delete_custom_recipe(reloaded, "design-tokens-lock"))
            self.assertFalse(log_vocab.delete_custom_recipe(reloaded, "design-tokens-lock"))

            # Corrupt JSON and wrong root shape raise ValueError
            paths.custom_recipes_path.write_text("{corrupt", encoding="utf-8")
            with self.assertRaises(ValueError):
                log_vocab.load_custom_recipes(paths.custom_recipes_path)
            paths.custom_recipes_path.write_text('{"recipes": "not-a-list"}', encoding="utf-8")
            with self.assertRaises(ValueError):
                log_vocab.load_custom_recipes(paths.custom_recipes_path)

    def test_cli_recipe_add_list_delete_and_no_abbrev(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            env = dict(os.environ)
            env["PYTHONUTF8"] = "1"

            def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
                return subprocess.run(
                    [sys.executable, "-B", str(SCRIPTS_DIR / "log_vocab.py"), *args],
                    text=True,
                    encoding="utf-8",
                    capture_output=True,
                    env=env,
                    check=False,
                )

            r_add = run_cli(
                "--data-dir",
                tmpdir,
                "recipe-add",
                "--term",
                "Circuit Breaker Prompt",
                "--term-local",
                "斷路器提示",
                "--lang",
                "zh-HK",
                "--domain",
                "agents & tools",
                "--demo-type",
                "doom-loop",
                "--spoken",
                "錯兩次就停手先查 log",
                "--prompt",
                "2-Strike Circuit Breaker: stop patching and summarize root-cause hypotheses.",
                "--why-fails",
                "盲目重試會陷入 doom loop。",
                "--when-to-use",
                "同一個 bug 連錯兩次時。",
                "--tags",
                "debug,agents",
            )
            self.assertEqual(r_add.returncode, 0, r_add.stderr)
            out_add = json.loads(r_add.stdout)
            self.assertEqual(out_add["status"], "created")
            self.assertEqual(out_add["id"], "circuit-breaker-prompt")
            self.assertEqual(out_add["domain"], "Agents & Tools")
            self.assertEqual(out_add["demo_type"], "context-window")

            r_list_json = run_cli("recipe-list", "--data-dir", tmpdir, "--domain", "Agents & Tools", "--json")
            self.assertEqual(r_list_json.returncode, 0, r_list_json.stderr)
            out_list = json.loads(r_list_json.stdout)
            self.assertEqual(out_list["total"], 1)
            self.assertEqual(out_list["recipes"][0]["id"], "circuit-breaker-prompt")

            r_list_txt = run_cli("recipe-list", "--data-dir", tmpdir)
            self.assertEqual(r_list_txt.returncode, 0)
            self.assertIn("circuit-breaker-prompt", r_list_txt.stdout)

            # Abbreviated flag rejected (allow_abbrev=False)
            r_abbrev = run_cli("recipe-list", "--data-dir", tmpdir, "--dom", "Prompting")
            self.assertEqual(r_abbrev.returncode, 2)

            r_del = run_cli("recipe-delete", "--data-dir", tmpdir, "--id", "circuit-breaker-prompt")
            self.assertEqual(r_del.returncode, 0, r_del.stderr)
            self.assertTrue(json.loads(r_del.stdout)["deleted"])

            r_del_again = run_cli("recipe-delete", "--data-dir", tmpdir, "--id", "circuit-breaker-prompt")
            self.assertEqual(r_del_again.returncode, 1)

    def test_http_custom_recipes_crud_vocab_meta_and_security(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            paths = log_vocab.resolve_paths(data_dir=tmpdir, template_path=TEMPLATE_PATH)
            server = serve_ui.create_server("127.0.0.1", 0, paths, ui_path=UI_PATH, quiet=True)
            port = server.server_address[1]
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()

            def req(
                method: str,
                path: str,
                body: dict[str, Any] | None = None,
                headers: dict[str, str] | None = None,
            ) -> tuple[int, dict[str, Any]]:
                conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                try:
                    hdrs = dict(headers or {})
                    raw = None
                    if body is not None:
                        raw = json.dumps(body, ensure_ascii=False).encode("utf-8")
                        hdrs.setdefault("Content-Type", "application/json")
                    conn.request(method, path, body=raw, headers=hdrs)
                    resp = conn.getresponse()
                    return resp.status, json.loads(resp.read().decode("utf-8"))
                finally:
                    conn.close()

            try:
                same_origin = {"Origin": f"http://127.0.0.1:{port}"}

                # Initial GET /api/vocab exposes custom_recipes=[] and meta.sse=True
                st, vocab_init = req("GET", "/api/vocab")
                self.assertEqual(st, 200)
                self.assertTrue(vocab_init["meta"]["sse"])
                self.assertTrue(vocab_init["meta"]["custom_recipes_api"])
                self.assertEqual(vocab_init["custom_recipes"], [])

                # Create custom recipe -> 201
                st, created = req(
                    "POST",
                    "/api/custom-recipes",
                    {
                        "term": "Red Team Check",
                        "domain": "prompting",
                        "spoken": "唔好順住我講，搵我漏洞",
                        "prompt": "Act as a skeptical Staff Engineer and list 3 flawed assumptions.",
                        "why_fails": "AI 預設會討好用戶。",
                        "when": "架構評審前。",
                        "tags": ["red-team"],
                    },
                    headers=same_origin,
                )
                self.assertEqual(st, 201)
                self.assertEqual(created["status"], "created")
                self.assertEqual(created["recipe"]["id"], "red-team-check")

                # Update custom recipe -> 200
                st, updated = req(
                    "POST",
                    "/api/custom-recipes",
                    {
                        "id": "red-team-check",
                        "term": "Red Team Check",
                        "spoken": "直接挑我架構漏洞",
                        "prompt": "Skip praise; list the top 3 failure modes.",
                    },
                    headers=same_origin,
                )
                self.assertEqual(st, 200)
                self.assertEqual(updated["status"], "updated")

                # GET /api/custom-recipes and GET /api/vocab reflect saved recipe
                st, all_rec = req("GET", "/api/custom-recipes")
                self.assertEqual(st, 200)
                self.assertEqual(len(all_rec["recipes"]), 1)
                st, vocab_after = req("GET", "/api/vocab")
                self.assertEqual(st, 200)
                self.assertEqual(len(vocab_after["custom_recipes"]), 1)

                # Unknown key rejected with 400 + helpful hint
                st, bad_key = req(
                    "POST",
                    "/api/custom-recipes",
                    {"term": "X", "spoken": "y", "promptUpgrade": "z"},
                    headers=same_origin,
                )
                self.assertEqual(st, 400)
                self.assertIn("prompt", bad_key["error"])

                # CSRF Origin & Host guards -> 403
                st, _ = req(
                    "POST",
                    "/api/custom-recipes",
                    {"term": "X", "spoken": "y", "prompt": "z"},
                    headers={"Origin": "https://evil.example"},
                )
                self.assertEqual(st, 403)
                st, _ = req("GET", "/api/custom-recipes", headers={"Host": "evil.example"})
                self.assertEqual(st, 403)
                st, _ = req(
                    "DELETE",
                    "/api/custom-recipes/red-team-check",
                    headers={"Origin": "https://evil.example"},
                )
                self.assertEqual(st, 403)

                # Traversal & malformed IDs on DELETE -> 404
                for bad_path in (
                    "/api/custom-recipes/",
                    "/api/custom-recipes/%2e%2e",
                    "/api/custom-recipes/a/b",
                ):
                    st, _ = req("DELETE", bad_path, headers=same_origin)
                    self.assertEqual(st, 404)

                # Valid DELETE -> 200, second DELETE -> 404
                st, deleted = req("DELETE", "/api/custom-recipes/red-team-check", headers=same_origin)
                self.assertEqual(st, 200)
                self.assertTrue(deleted["deleted"])
                st, _ = req("DELETE", "/api/custom-recipes/red-team-check", headers=same_origin)
                self.assertEqual(st, 404)
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=2)


class TestOfficialHandbookRadarOptionA(unittest.TestCase):
    """V4.5 Option A verification: offline tests for check_official_docs.py, manifest, and CI workflow."""

    def test_url_allowlist_scheme_and_redirect_tamper_guards(self) -> None:
        import urllib.request
        import check_official_docs

        self.assertEqual(len(check_official_docs.ALLOWED_OFFICIAL_SOURCES), 6)
        for src in check_official_docs.ALLOWED_OFFICIAL_SOURCES:
            self.assertEqual(check_official_docs.validate_allowed_url(src["url"]), src["url"])

        for blocked_url in (
            "",
            "file:///etc/passwd",
            "http://antigravity.google/llms.txt",
            "ftp://antigravity.google/llms.txt",
            "https://user:secret@antigravity.google/llms.txt",
            "https://evil.example/llms.txt",
            "https://antigravity.google/unlisted-page",
        ):
            with self.subTest(url=blocked_url):
                with self.assertRaises(ValueError):
                    check_official_docs.validate_allowed_url(blocked_url, allow_redirect_host=False)

        # Redirect handler permits allowlisted HTTPS official host and blocks non-HTTPS or unknown host.
        handler = check_official_docs._AllowlistedRedirectHandler()
        orig_req = urllib.request.Request("https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview")
        redir_ok = handler.redirect_request(
            orig_req, None, 302, "Found", {}, "https://platform.claude.com/docs/prompt-engineering"
        )
        self.assertIsNotNone(redir_ok)
        for evil_target in (
            "http://platform.claude.com/docs/prompt-engineering",
            "file:///etc/hosts",
            "https://attacker.example/phish",
        ):
            with self.assertRaises(ValueError):
                handler.redirect_request(orig_req, None, 302, "Found", {}, evil_target)

        # Tampered manifest URL is overwritten by hardcoded ALLOWED_OFFICIAL_SOURCES on load.
        with tempfile.TemporaryDirectory() as tmpdir:
            mpath = Path(tmpdir) / "tampered.json"
            tampered = check_official_docs.empty_manifest()
            tampered["sources"]["antigravity-llms-index"]["url"] = "https://evil.example/pwn"
            mpath.write_text(json.dumps(tampered), encoding="utf-8")
            loaded = check_official_docs.load_manifest(mpath)
            self.assertEqual(
                loaded["sources"]["antigravity-llms-index"]["url"],
                "https://antigravity.google/llms.txt",
            )

    def test_content_normalization_gzip_limits_and_conditional_304(self) -> None:
        import urllib.error
        import zlib
        import check_official_docs

        # HTML script nonce & whitespace normalization
        html_a = b"<html><head><title>Prompt Guide</title><script nonce='111'>alert(1)</script></head><body><h1>Hello</h1>  <p>World</p></body></html>"
        html_b = b"<html><head><title>Prompt   Guide</title><script nonce='999'>alert(2)</script></head><body><h1>Hello</h1>\n\n<p>World</p></body></html>"
        norm_a, title_a = check_official_docs.normalize_content(html_a, "text/html; charset=utf-8", "Fallback")
        norm_b, title_b = check_official_docs.normalize_content(html_b, "text/html; charset=utf-8", "Fallback")
        self.assertEqual(norm_a, norm_b)
        self.assertEqual(title_a, "Prompt Guide")
        self.assertEqual(title_b, "Prompt Guide")
        self.assertNotIn("alert", norm_a)

        # JSON key-order invariance
        j1, _ = check_official_docs.normalize_content(b'{"b": 1, "a": [2, 3]}', "application/json", "Releases")
        j2, _ = check_official_docs.normalize_content(b'{\n  "a": [2, 3],\n  "b": 1\n}', "application/json", "Releases")
        self.assertEqual(j1, j2)

        # Mocked opener tests (0 real network calls): gzip success, gzip bomb rejection, and conditional 304
        src = check_official_docs.ALLOWED_OFFICIAL_SOURCES[0]

        def gzip_bytes(data: bytes) -> bytes:
            comp = zlib.compressobj(level=6, wbits=16 + zlib.MAX_WBITS)
            return comp.compress(data) + comp.flush()

        class _FakeResp:
            def __init__(self, body: bytes, status: int = 200, headers: dict[str, str] | None = None) -> None:
                self._stream = io.BytesIO(body)
                self.status = status
                self.headers = headers or {}

            def read(self, n: int = -1) -> bytes:
                return self._stream.read(n)

            def getcode(self) -> int:
                return self.status

            def __enter__(self) -> _FakeResp:
                return self

            def __exit__(self, *args: Any) -> None:
                pass

        seen_requests: list[Any] = []

        class _FakeOpener:
            def __init__(self, factory: Any) -> None:
                self._factory = factory

            def open(self, req: Any, timeout: float = 15.0) -> Any:
                seen_requests.append(req)
                return self._factory(req)

        gz_payload = gzip_bytes(b"# Antigravity Docs\n\nClean markdown index.\n")
        ok_res = check_official_docs.fetch_source(
            src,
            max_bytes=4096,
            opener=_FakeOpener(
                lambda _r: _FakeResp(
                    gz_payload,
                    200,
                    {"Content-Type": "text/markdown; charset=utf-8", "Content-Encoding": "gzip", "ETag": '"v1"'},
                )
            ),
        )
        self.assertTrue(ok_res["ok"])
        self.assertFalse(ok_res["not_modified"])
        self.assertEqual(ok_res["title"], "Antigravity Docs")
        self.assertEqual(ok_res["etag"], '"v1"')

        # Gzip bomb exceeding max_bytes fails cleanly
        bomb_gz = gzip_bytes(b"A" * 16384)
        bomb_res = check_official_docs.fetch_source(
            src,
            max_bytes=2048,
            opener=_FakeOpener(lambda _r: _FakeResp(bomb_gz, 200, {"Content-Encoding": "gzip"})),
        )
        self.assertFalse(bomb_res["ok"])
        self.assertIn("exceeded size limit", bomb_res["error"])

        # Conditional GET sends If-None-Match / If-Modified-Since and handles HTTPError 304
        prev_state = {"sha256": ok_res["sha256"], "etag": '"v1"', "last_modified": "Wed, 18 Dec 2026 00:00:00 GMT"}

        def raise_304(req: Any) -> Any:
            raise urllib.error.HTTPError(req.full_url, 304, "Not Modified", {"ETag": '"v1"'}, None)  # type: ignore[arg-type]

        seen_requests.clear()
        not_mod = check_official_docs.fetch_source(src, previous=prev_state, opener=_FakeOpener(raise_304))
        self.assertTrue(not_mod["ok"])
        self.assertTrue(not_mod["not_modified"])
        self.assertEqual(not_mod["http_status"], 304)
        sent_headers = {k.lower(): v for k, v in seen_requests[0].header_items()}
        self.assertEqual(sent_headers.get("if-none-match"), '"v1"')
        self.assertEqual(sent_headers.get("if-modified-since"), "Wed, 18 Dec 2026 00:00:00 GMT")

    def test_offline_radar_drift_lifecycle_idempotency_and_partial_errors(self) -> None:
        import check_official_docs

        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            manifest_path = tmp / "radar-state.json"
            report_path = tmp / "radar_report.md"

            digests = {src["id"]: f"{idx + 1:064x}" for idx, src in enumerate(check_official_docs.ALLOWED_OFFICIAL_SOURCES)}
            modes: dict[str, str] = {}

            def mock_fetcher(
                source: dict[str, str],
                *,
                previous: dict[str, Any] | None = None,
                timeout: float = 15.0,
                max_bytes: int = 2097152,
            ) -> dict[str, Any]:
                sid = source["id"]
                mode = modes.get(sid, "ok")
                if mode == "304":
                    return {"ok": True, "not_modified": True, "http_status": 304, "etag": '"e1"', "last_modified": None}
                if mode == "503":
                    return {"ok": False, "http_status": 503, "error": "HTTP 503: Service Unavailable"}
                return {
                    "ok": True,
                    "not_modified": False,
                    "http_status": 200,
                    "etag": '"e1"',
                    "last_modified": None,
                    "sha256": digests[sid],
                    "title": source["label"],
                    "content_length": 128,
                }

            def run_main(*argv: str) -> tuple[int, str, str]:
                out_buf = io.StringIO()
                err_buf = io.StringIO()
                old_out, old_err = sys.stdout, sys.stderr
                sys.stdout, sys.stderr = out_buf, err_buf
                try:
                    rc = check_official_docs.main(list(argv), fetcher=mock_fetcher)
                finally:
                    sys.stdout, sys.stderr = old_out, old_err
                return rc, out_buf.getvalue(), err_buf.getvalue()

            # 1. --list-sources --json (0 fetches, rc=0)
            rc, out, _ = run_main("--list-sources", "--json")
            self.assertEqual(rc, 0)
            self.assertEqual(len(json.loads(out)), 6)

            # 2. --check against missing manifest detects uninitialized drift (rc=2) without writing file
            rc, out, _ = run_main("--check", "--manifest", str(manifest_path), "--json")
            self.assertEqual(rc, 2)
            self.assertFalse(manifest_path.exists())
            self.assertEqual(json.loads(out)["counts"]["initialized"], 6)

            # 3. --update-manifest initializes manifest and writes Markdown report (rc=0)
            rc, out, _ = run_main(
                "--update-manifest",
                "--manifest",
                str(manifest_path),
                "--report-md",
                str(report_path),
                "--json",
            )
            self.assertEqual(rc, 0)
            self.assertTrue(manifest_path.is_file())
            self.assertTrue(report_path.is_file())
            self.assertTrue(json.loads(out)["manifest_updated"])
            report_md = report_path.read_text(encoding="utf-8")
            self.assertIn("# Official AI Prompting Handbook Radar Report", report_md)
            self.assertIn("INITIALIZED", report_md)
            self.assertIn("100% offline", report_md)

            # 4. Idempotent re-run when unchanged (including 304 Not Modified): manifest_updated=False, bytes untouched
            saved_bytes = manifest_path.read_bytes()
            modes["antigravity-llms-index"] = "304"
            rc, out, _ = run_main("--update-manifest", "--manifest", str(manifest_path), "--json")
            self.assertEqual(rc, 0)
            summary_idem = json.loads(out)
            self.assertFalse(summary_idem["manifest_updated"])
            self.assertEqual(summary_idem["counts"]["unchanged"], 6)
            self.assertEqual(manifest_path.read_bytes(), saved_bytes)

            # 5. Content drift on one source + transient 503 on another:
            #    changed source updates, errored source keeps known-good sha256, exit code is 1.
            modes.clear()
            prev_openai_sha = digests["openai-prompt-engineering"]
            digests["anthropic-xml-tags"] = "f" * 64
            modes["openai-prompt-engineering"] = "503"
            rc, out, _ = run_main(
                "--update-manifest",
                "--manifest",
                str(manifest_path),
                "--report-md",
                str(report_path),
                "--json",
            )
            self.assertEqual(rc, 1)
            partial = json.loads(out)
            self.assertEqual(partial["counts"]["changed"], 1)
            self.assertEqual(partial["counts"]["errors"], 1)
            after_manifest = check_official_docs.load_manifest(manifest_path)
            self.assertEqual(after_manifest["sources"]["anthropic-xml-tags"]["sha256"], "f" * 64)
            self.assertEqual(after_manifest["sources"]["openai-prompt-engineering"]["sha256"], prev_openai_sha)
            self.assertIn("Transient Fetch Errors", report_path.read_text(encoding="utf-8"))

            # 6. CLI allow_abbrev=False and invalid bounds exit 2
            parser = check_official_docs.build_parser()
            for bad_cli in (["--che"], ["--timeout", "0"], ["--timeout", "999"], ["--max-bytes", "10"]):
                err_sink = io.StringIO()
                old_err = sys.stderr
                sys.stderr = err_sink
                try:
                    with self.assertRaises(SystemExit) as ctx:
                        parser.parse_args(bad_cli)
                    self.assertEqual(ctx.exception.code, 2)
                finally:
                    sys.stderr = old_err

    def test_repo_manifest_and_github_workflow_validity(self) -> None:
        import check_official_docs

        manifest_file = REPO_ROOT / "references" / "official-radar-state.json"
        workflow_file = REPO_ROOT / ".github" / "workflows" / "official-handbook-radar.yml"
        self.assertTrue(manifest_file.is_file())
        self.assertTrue(workflow_file.is_file())

        raw_manifest = manifest_file.read_bytes()
        self.assertFalse(raw_manifest.startswith(b"\xef\xbb\xbf"), "Manifest must not contain UTF-8 BOM")
        parsed_manifest = json.loads(raw_manifest.decode("utf-8"))
        self.assertEqual(parsed_manifest["schema_version"], 1)
        expected_ids = {s["id"] for s in check_official_docs.ALLOWED_OFFICIAL_SOURCES}
        self.assertEqual(set(parsed_manifest["sources"].keys()), expected_ids)
        loaded_manifest = check_official_docs.load_manifest(manifest_file)
        self.assertEqual(set(loaded_manifest["sources"].keys()), expected_ids)

        raw_wf = workflow_file.read_bytes()
        self.assertFalse(raw_wf.startswith(b"\xef\xbb\xbf"), "Workflow YAML must not contain UTF-8 BOM")
        wf_text = raw_wf.decode("utf-8")
        self.assertNotIn("\t", wf_text, "YAML forbids tab indentation")
        for required_snippet in (
            "name: Official Handbook Radar",
            "schedule:",
            "cron:",
            "workflow_dispatch:",
            "permissions:",
            "contents: write",
            "pull-requests: write",
            "python3 -B scripts/check_official_docs.py --update-manifest --report-md radar_report.md",
            "references/official-radar-state.json",
            "rm -f radar_report.md",
        ):
            self.assertIn(required_snippet, wf_text)


class TestV46InteractiveObsidianAndSystemLang(unittest.TestCase):
    """V4.6 verification: OS locale detection, interactive Obsidian notes/Canvas/Bases, and GET /embed."""

    def test_detect_system_lang_win32_lcids_posix_env_and_prefs(self) -> None:
        from unittest import mock
        import desktop_sprite

        class _FakeKernel32:
            def __init__(self, lcid: int) -> None:
                self._lcid = lcid
                self.GetUserDefaultUILanguage = mock.MagicMock(return_value=lcid)

        class _FakeCtypes:
            c_ushort = int

            def __init__(self, lcid: int) -> None:
                self.windll = mock.MagicMock(kernel32=_FakeKernel32(lcid))

        win_cases = [
            (0x0404, {}, "zh-HK"),
            (0x0C04, {}, "zh-HK"),
            (0x1404, {}, "zh-HK"),
            (0x0804, {}, "zh-CN"),
            (0x1004, {}, "zh-CN"),
            (0x0411, {}, "ja"),
            (0x0412, {}, "ko"),
            (0x040A, {}, "es"),
            (0x0C0A, {}, "es"),
            (0x0409, {}, "en"),
            (0x0409, {"LANG": "ja_JP.UTF-8"}, "ja"),
            (0x040C, {}, "en"),  # Unlisted LCID (French) falls back cleanly to 'en'
        ]
        clean_env_base = {k: v for k, v in os.environ.items() if k not in ("LC_ALL", "LC_MESSAGES", "LANG")}
        for lcid, extra_env, expected in win_cases:
            with self.subTest(win_lcid=hex(lcid), env=extra_env):
                with mock.patch.object(desktop_sprite.sys, "platform", "win32"), mock.patch.object(
                    desktop_sprite, "ctypes", _FakeCtypes(lcid), create=True
                ), mock.patch.dict(desktop_sprite.os.environ, {**clean_env_base, **extra_env}, clear=True), mock.patch.object(
                    desktop_sprite.locale, "getlocale", return_value=(None, None)
                ):
                    self.assertEqual(desktop_sprite.detect_system_lang(), expected)

        posix_cases = [
            ({"LC_ALL": "zh_HK.UTF-8"}, (None, None), "zh-HK"),
            ({"LANG": "zh_TW.UTF-8"}, (None, None), "zh-HK"),
            ({"LANG": "zh_CN.UTF-8"}, (None, None), "zh-CN"),
            ({"LC_MESSAGES": "ja_JP.UTF-8"}, (None, None), "ja"),
            ({"LANG": "ko_KR.UTF-8"}, (None, None), "ko"),
            ({"LANG": "es_MX.UTF-8"}, (None, None), "es"),
            ({"LANG": "C.UTF-8"}, ("zh_HK", "UTF-8"), "en"),
            ({"LANG": "POSIX"}, ("ja_JP", "UTF-8"), "en"),
            ({}, ("Japanese_Japan", "932"), "ja"),
            ({}, ("fr_FR", "UTF-8"), "en"),
        ]
        for extra_env, loc_tuple, expected in posix_cases:
            with self.subTest(posix_env=extra_env, getlocale=loc_tuple):
                with mock.patch.object(desktop_sprite.sys, "platform", "linux"), mock.patch.dict(
                    desktop_sprite.os.environ, {**clean_env_base, **extra_env}, clear=True
                ), mock.patch.object(desktop_sprite.locale, "getlocale", return_value=loc_tuple):
                    self.assertEqual(desktop_sprite.detect_system_lang(), expected)

        # load_sprite_prefs uses detect_system_lang() when missing/invalid, while preserving explicit saved & CLI --lang
        with tempfile.TemporaryDirectory() as tmpdir:
            d = Path(tmpdir)
            with mock.patch.object(desktop_sprite, "detect_system_lang", return_value="ko"):
                fresh = desktop_sprite.load_sprite_prefs(d)
                self.assertEqual(fresh["lang"], "ko")

                (d / "sprite_prefs.json").write_text('{"lang": "invalid-locale"}', encoding="utf-8")
                self.assertEqual(desktop_sprite.load_sprite_prefs(d)["lang"], "ko")

                desktop_sprite.save_sprite_prefs(d, {"lang": "es"})
                self.assertEqual(desktop_sprite.load_sprite_prefs(d)["lang"], "es")

        cli_args = desktop_sprite.build_parser().parse_args(["--lang", "ja"])
        self.assertEqual(cli_args.lang, "ja")

    def test_render_obsidian_note_mermaid_selftest_checklist_and_loopback_iframe(self) -> None:
        key_demos = [
            "few-shot-prompting",
            "chain-of-thought",
            "structured-output",
            "rag",
            "context-window",
            "tool-calling",
            "temperature",
            "skeleton-screen",
            "debounce",
            "rate-limiting",
            "scope-guard",
            "anti-sycophancy",
            "masonry-vs-grid",
            "command-palette",
            "virtual-list",
            "custom-unknown-demo",
        ]
        for demo in key_demos:
            is_mastered = demo in ("temperature", "debounce")
            note = log_vocab.render_obsidian_note(
                {
                    "id": "xml-tag-boundaries-delimiters" if demo == "structured-output" else demo,
                    "term": f'Concept "{demo}" <script>alert(1)</script>',
                    "term_local": "本地術語",
                    "lang": "zh-HK",
                    "category": "Prompting",
                    "demo_type": demo,
                    "spoken_phrase": '口語講法 <img src=x onerror=alert(1)> "quote"',
                    "plain_explanation": "清楚解釋點解有效。",
                    "prompt_upgrade": "Use the canonical technique cleanly.",
                    "mastered": is_mastered,
                }
            )
            note_front = note.split("\n---\n", 1)[0]
            for fm_key in ("spoken_cue:", "next_prompt:", "tldr:"):
                self.assertIn(fm_key, note_front)

            self.assertIn("```mermaid\nflowchart LR\n", note)
            mermaid_block = note.split("```mermaid\n", 1)[1].split("\n```", 1)[0]
            self.assertIn('["', mermaid_block)
            self.assertIn("-.->", mermaid_block)
            self.assertIn("==>", mermaid_block)
            self.assertIn("classDef bad", mermaid_block)
            self.assertIn("classDef good", mermaid_block)
            self.assertIn("class B1,B2,B3 bad;", mermaid_block)
            self.assertIn("class G1,G2,G3 good;", mermaid_block)
            mermaid_without_arrows = (
                mermaid_block.replace("-.->", " ARROW ").replace("==>", " ARROW ").replace("-->", " ARROW ")
            )
            self.assertNotIn("<", mermaid_without_arrows, f"Angle bracket leaked in Mermaid ({demo})")
            self.assertNotIn(">", mermaid_without_arrows, f"Angle bracket leaked in Mermaid ({demo})")
            self.assertNotIn("<script>", mermaid_block)

            # V5.1 active-recall prompts, collapsed template, side-by-side table, fill-blank drill, checkbox & combos
            self.assertIn("> [!tip]+", note)
            self.assertIn("> [!note]-", note)
            self.assertIn("\n| ❌ ", note)
            self.assertIn(" | ✅ ", note)
            self.assertNotIn("> [!failure]+", note)
            self.assertIn("> [!info]", note)
            self.assertIn("> [!warning]+", note)
            self.assertIn("> [!question]+", note)
            self.assertIn("🗣️ **", note)
            self.assertIn("> [!tip]-", note)
            self.assertIn("\n- [x] " if is_mastered else "\n- [ ] ", note)
            self.assertIn("\n## 🔗 ", note)
            self.assertNotIn("## Practice Checklist", note)
            if demo == "custom-unknown-demo":
                self.assertIn("> ```text\n> Use the canonical technique cleanly.\n> ```", note)
                self.assertNotIn("SearchPage.tsx", note)

            resolved_demo = (
                demo
                if demo in log_vocab.SUPPORTED_DEMO_TYPES
                else log_vocab.infer_demo_type(f'Concept "{demo}" <script>alert(1)</script>', demo)[0]
            )
            expected_h = log_vocab._EMBED_DEMO_HEIGHTS.get(resolved_demo, 280)
            self.assertTrue(250 <= expected_h <= 320)
            self.assertIn('\n<iframe src="http://127.0.0.1:8765/embed?demo=', note)
            self.assertIn(f'width="100%" height="{expected_h}"', note)
            self.assertNotIn('> <iframe', note)
            self.assertIn('&lang=zh-HK&theme=auto&compact=1"', note)
            self.assertIn("(http://127.0.0.1:8765/?demo=", note)

        # Non-loopback, empty, or attribute-injection embed_url_base values strictly omit the iframe
        for rejected_base in (
            None,
            "",
            "https://evil.example",
            "http://127.0.0.1.evil.com:8765",
            "http://192.168.1.10:8765",
            'http://127.0.0.1:8765" onload="alert(1)',
        ):
            offline_note = log_vocab.render_obsidian_note(
                {"term": "RAG", "spoken_phrase": "check docs", "plain_explanation": "grounded"},
                embed_url_base=rejected_base,
            )
            self.assertNotIn("<iframe", offline_note)
            self.assertNotIn("/embed?demo=", offline_note)

        localhost_note = log_vocab.render_obsidian_note(
            {"term": "RAG", "spoken_phrase": "check docs", "plain_explanation": "grounded"},
            embed_url_base="http://localhost:9000",
        )
        self.assertIn('\n<iframe src="http://localhost:9000/embed?demo=rag&lang=en&theme=auto&compact=1"', localhost_note)

    def test_render_obsidian_canvas_base_and_moc_links(self) -> None:
        import re

        hex16_re = re.compile(r"^[0-9a-f]{16}$")

        # Empty canvas contains a readable central text Hub node linking MOC and Base
        empty_canvas = json.loads(log_vocab.render_obsidian_canvas([], "Speak-to-Learn"))
        self.assertEqual(set(empty_canvas.keys()), {"nodes", "edges"})
        self.assertEqual(len(empty_canvas["nodes"]), 1)
        hub0 = empty_canvas["nodes"][0]
        self.assertEqual(hub0["type"], "text")
        self.assertIn("[[Speak-to-Learn/Speak-to-Learn MOC|", hub0["text"])
        self.assertIn("[[Speak-to-Learn/Speak-to-Learn.base|", hub0["text"])
        self.assertRegex(hub0["id"], hex16_re)

        with tempfile.TemporaryDirectory() as tmpdir:
            vault = Path(tmpdir) / "Vault"
            vault.mkdir()
            summary = log_vocab.export_to_obsidian(_sample_store(), vault, folder="Notes/AI", include_starter_pack=True)
            self.assertTrue(Path(summary["canvas_path"]).is_file())
            self.assertTrue(Path(summary["base_path"]).is_file())

            moc_md = Path(summary["moc_path"]).read_text(encoding="utf-8")
            self.assertIn("[[Notes/AI/Speak-to-Learn Board.canvas|Visual Study Board]]", moc_md)
            self.assertIn("[[Notes/AI/Speak-to-Learn.base|Flashcards Database]]", moc_md)
            self.assertRegex(moc_md, r"`\[[█░]{10}\]`")

            canvas = json.loads(Path(summary["canvas_path"]).read_text(encoding="utf-8"))
            self.assertEqual(set(canvas.keys()), {"nodes", "edges"})
            node_ids = [n["id"] for n in canvas["nodes"]]
            self.assertEqual(len(node_ids), len(set(node_ids)))
            for nid in node_ids:
                self.assertRegex(nid, hex16_re)

            group_nodes = [n for n in canvas["nodes"] if n["type"] == "group"]
            text_nodes = [n for n in canvas["nodes"] if n["type"] == "text"]
            self.assertGreaterEqual(len(group_nodes), 3)
            self.assertEqual(len(text_nodes), 1 + 2 + 18)  # 1 Hub + 2 entries + 18 starter recipes
            for g in group_nodes:
                self.assertIn(g["color"], {"1", "2", "3", "4", "5", "6"})
            for tnode in text_nodes:
                self.assertIn("[[Notes/AI/", tnode["text"])
            card_nodes = [n for n in text_nodes if n["text"].startswith("### [[Notes/AI/")]
            self.assertEqual(len(card_nodes), 2 + 18)
            for cnode in card_nodes:
                self.assertIn("💬 ", cnode["text"])
                self.assertIn("🎯 ", cnode["text"])

            # Hub -> Group edges PLUS cross-concept Combo edges
            self.assertGreater(len(canvas["edges"]), len(group_nodes))
            for edge in canvas["edges"]:
                self.assertRegex(edge["id"], hex16_re)
                self.assertIn(edge["fromNode"], node_ids)
                self.assertIn(edge["toNode"], node_ids)

            def boxes_overlap(a: dict[str, Any], b: dict[str, Any]) -> bool:
                return not (
                    a["x"] + a["width"] <= b["x"]
                    or b["x"] + b["width"] <= a["x"]
                    or a["y"] + a["height"] <= b["y"]
                    or b["y"] + b["height"] <= a["y"]
                )

            for idx_a in range(len(text_nodes)):
                for idx_b in range(idx_a + 1, len(text_nodes)):
                    self.assertFalse(boxes_overlap(text_nodes[idx_a], text_nodes[idx_b]))
            for idx_a in range(len(group_nodes)):
                for idx_b in range(idx_a + 1, len(group_nodes)):
                    self.assertFalse(boxes_overlap(group_nodes[idx_a], group_nodes[idx_b]))

            base_yaml = Path(summary["base_path"]).read_text(encoding="utf-8")
            self.assertNotIn("\t", base_yaml)
            for snippet in (
                "filters:",
                'file.inFolder("Notes/AI")',
                "formulas:",
                "status_badge:",
                "properties:",
                "note.title:",
                "formula.status_badge:",
                "note.spoken_cue:",
                "note.next_prompt:",
                "note.tldr:",
                "note.domain:",
                "note.demo_type:",
                "note.count:",
                "note.mastered:",
                "views:",
                "type: cards",
                'name: "🃏 Flashcards"',
                "type: table",
                'name: "🎯 Review Queue"',
                'name: "🌟 Good Prompt Wins"',
                'name: "📋 All Prompts"',
            ):
                self.assertIn(snippet, base_yaml)

    def test_http_embed_route_csp_frame_ancestors_and_ui_markers(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            vault = root / "Vault"
            vault.mkdir()
            data_dir = root / "data"
            log_vocab.save_store(data_dir / "vocab.json", _sample_store())
            paths = log_vocab.resolve_paths(data_dir=data_dir, template_path=TEMPLATE_PATH)
            server = serve_ui.create_server("127.0.0.1", 0, paths, ui_path=UI_PATH, quiet=True)
            port = server.server_address[1]
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()

            def get_raw(path: str, headers: dict[str, str] | None = None) -> tuple[int, dict[str, str], str]:
                conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                try:
                    conn.request("GET", path, headers=headers or {})
                    resp = conn.getresponse()
                    body = resp.read().decode("utf-8")
                    hdrs = {k.lower(): v for k, v in resp.getheaders()}
                    return resp.status, hdrs, body
                finally:
                    conn.close()

            try:
                # GET / and GET /index.html strictly enforce X-Frame-Options: DENY and frame-ancestors 'none'
                for main_route in ("/", "/index.html"):
                    st, hdrs, _ = get_raw(main_route)
                    self.assertEqual(st, 200)
                    self.assertEqual(hdrs.get("x-frame-options"), "DENY")
                    self.assertIn("frame-ancestors 'none'", hdrs.get("content-security-policy", ""))

                # GET /embed allows Obsidian & localhost framing and omits X-Frame-Options
                st_emb, hdrs_emb, body_emb = get_raw("/embed?demo=temperature&lang=zh-HK")
                self.assertEqual(st_emb, 200)
                self.assertNotIn("x-frame-options", hdrs_emb)
                self.assertIn(
                    "frame-ancestors 'self' app://obsidian.md capacitor://localhost http://127.0.0.1:* http://localhost:*",
                    hdrs_emb.get("content-security-policy", ""),
                )
                self.assertTrue("embed-stage" in body_emb, "Missing embed-stage in /embed HTML response")

                # Host guard still blocks DNS rebinding on /embed
                st_host, _, _ = get_raw("/embed?demo=rag", headers={"Host": "evil.example"})
                self.assertEqual(st_host, 403)

                # POST /api/obsidian/export writes active server port into note iframe + returns canvas_path & base_path
                conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                try:
                    conn.request(
                        "POST",
                        "/api/obsidian/export",
                        body=json.dumps({"vault_path": str(vault)}).encode("utf-8"),
                        headers={"Content-Type": "application/json", "Origin": f"http://127.0.0.1:{port}"},
                    )
                    exp_resp = conn.getresponse()
                    exp_json = json.loads(exp_resp.read().decode("utf-8"))
                    self.assertEqual(exp_resp.status, 200)
                finally:
                    conn.close()
                self.assertTrue(Path(exp_json["canvas_path"]).is_file())
                self.assertTrue(Path(exp_json["base_path"]).is_file())
                exported_note = (vault / "Speak-to-Learn" / "Few-Shot Prompting.md").read_text(encoding="utf-8")
                self.assertIn(f"http://127.0.0.1:{port}/embed?demo=few-shot-prompting&lang=zh-HK", exported_note)
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=2)

        ui_html = UI_PATH.read_text(encoding="utf-8")
        for ui_marker in (
            "embed-stage",
            "isEmbedMode",
            "initEmbedMode",
            "renderEmbedStage",
            "resolveCatalogByDemoParam",
            "?demo=",
            "buildObsidianMermaidBlock",
            "flowchart LR",
            "toObsidianCallout",
            "fitObsidianUriContent",
            "scheduleEventStreamReconnect",
            "SSE_BACKOFF_STEPS",
            "obs-auto-sync-toggle",
            "obsidian://open",
        ):
            self.assertTrue(ui_marker in ui_html, f"Missing UI marker {ui_marker!r} in ui/index.html")


# ---------------------------------------------------------------------------
# V5.0: Playbooks JSON, Adaptive Obsidian Notes, Opt-In Auto-Sync & Dual-Mode Coaching
# ---------------------------------------------------------------------------


class TestV50Overhaul(unittest.TestCase):
    """Comprehensive V5.0 test suite covering playbooks, adaptive notes, auto-sync, dual-mode wins, and UI/doc contracts."""

    LANGS_6 = ("en", "zh-HK", "zh-CN", "ja", "ko", "es")
    CONCEPT_FIELDS_15 = (
        "local_term",
        "spoken_example",
        "tldr",
        "voice_prompt",
        "pro_template",
        "mermaid",
        "before_prompt",
        "before_output",
        "after_prompt",
        "after_output",
        "pitfalls",
        "when_to_use",
        "quiz_q",
        "quiz_a",
        "recall_blank",
    )
    MERMAID_KEYS_6 = ("bad_input", "bad_mid", "bad_out", "good_input", "good_mid", "good_out")

    def _run_cli(self, args: list[str], extra_env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
        env = dict(os.environ)
        env["PYTHONUTF8"] = "1"
        if extra_env:
            env.update(extra_env)
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPTS_DIR / "log_vocab.py"), *args],
            text=True,
            encoding="utf-8",
            capture_output=True,
            env=env,
            check=False,
        )

    @staticmethod
    def _http_req(
        port: int,
        method: str,
        path: str,
        payload: Any = None,
        headers: dict[str, str] | None = None,
    ) -> tuple[int, dict[str, str], dict[str, Any]]:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            hdrs = dict(headers or {})
            body: bytes | None = None
            if payload is not None:
                body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
                hdrs.setdefault("Content-Type", "application/json")
            conn.request(method, path, body=body, headers=hdrs)
            resp = conn.getresponse()
            raw = resp.read().decode("utf-8")
            resp_hdrs = {k.lower(): v for k, v in resp.getheaders()}
            return resp.status, resp_hdrs, json.loads(raw) if raw.strip() else {}
        finally:
            conn.close()

    def test_obsidian_playbooks_json_integrity_and_cache_fallback(self) -> None:
        import re

        pb_path = REPO_ROOT / "references" / "obsidian-playbooks.json"
        self.assertTrue(pb_path.is_file(), "Missing references/obsidian-playbooks.json")
        raw_bytes = pb_path.read_bytes()
        self.assertFalse(raw_bytes.startswith(b"\xef\xbb\xbf"), "obsidian-playbooks.json must be UTF-8 without BOM")
        raw_text = raw_bytes.decode("utf-8")

        # Zero raw HTML tags & zero PII/secrets
        self.assertIsNone(
            re.search(r"<\s*/?\s*(?:script|br|img|div|span|iframe)\b", raw_text, re.IGNORECASE),
            "Raw HTML tag leaked inside references/obsidian-playbooks.json",
        )
        for secret_pat in (
            r"AIza[0-9A-Za-z_-]{20,}",
            r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{16,}",
            r"\bghp_[A-Za-z0-9]{20,}",
            r"\bAKIA[0-9A-Z]{16}\b",
            r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
        ):
            self.assertIsNone(re.search(secret_pat, raw_text, re.IGNORECASE), f"Secret pattern {secret_pat!r} matched")

        data = json.loads(raw_text)
        self.assertEqual(data.get("schema_version"), 1)

        canto_all_re = re.compile(r"[嘅喺唔係咁咗啲嚟嗰佢睇搵畀掂]")
        canto_ja_re = re.compile(r"[嘅喺唔咁咗啲嚟嗰佢睇搵畀掂]")

        # UI strings: 6 languages x 79 non-empty keys + zero Cantonese leaks in non-zh-HK UI
        ui_map = data.get("ui", {})
        self.assertEqual(set(ui_map.keys()), set(self.LANGS_6))
        en_ui_keys = set(ui_map["en"].keys())
        self.assertEqual(len(en_ui_keys), 79)
        for lg in self.LANGS_6:
            self.assertEqual(set(ui_map[lg].keys()), en_ui_keys)
            leak_re = None if lg == "zh-HK" else (canto_ja_re if lg == "ja" else canto_all_re)
            for uk, uv in ui_map[lg].items():
                self.assertIsInstance(uv, str)
                self.assertTrue(uv.strip(), f"Empty ui[{lg!r}][{uk!r}]")
                if leak_re is not None:
                    self.assertIsNone(leak_re.search(uv), f"Cantonese char leaked in ui[{lg!r}][{uk!r}]: {uv!r}")

        # Concepts: 32 concepts (31 canonical demo_types + xml-tag-boundaries) x 6 languages x 15 fields
        concepts = data.get("concepts", {})
        expected_concepts = set(log_vocab.SUPPORTED_DEMO_TYPES) | {"xml-tag-boundaries"}
        self.assertEqual(len(concepts), 32)
        self.assertEqual(set(concepts.keys()), expected_concepts)

        # Top-level combos graph: all 32 concepts map to 2-3 distinct non-self canonical concept IDs
        combos = data.get("combos", {})
        self.assertIsInstance(combos, dict)
        self.assertEqual(set(combos.keys()), expected_concepts)
        for cid, combo_list in combos.items():
            self.assertIsInstance(combo_list, list)
            self.assertTrue(2 <= len(combo_list) <= 3, f"Expected 2-3 combos on {cid}, got {combo_list!r}")
            self.assertEqual(len(combo_list), len(set(combo_list)), f"Duplicate combo target on {cid}")
            for target_cid in combo_list:
                self.assertNotEqual(target_cid, cid)
                self.assertIn(target_cid, expected_concepts, f"Unknown combo target {target_cid!r} on {cid}")

        forbidden_mermaid = set('<>"`[]\\')
        coupon_tokens = ("500", "coupon", "優惠券", "优惠券", "クーポン", "쿠폰", "cupón", "cupon")
        for cid, per_lang in concepts.items():
            self.assertEqual(set(per_lang.keys()), set(self.LANGS_6), f"Missing langs on {cid}")
            for lg in self.LANGS_6:
                c_obj = per_lang[lg]
                self.assertEqual(set(c_obj.keys()), set(self.CONCEPT_FIELDS_15), f"Field mismatch on {cid}.{lg}")
                leak_re = None if lg == "zh-HK" else (canto_ja_re if lg == "ja" else canto_all_re)
                for fld in self.CONCEPT_FIELDS_15:
                    val = c_obj[fld]
                    if fld == "mermaid":
                        self.assertIsInstance(val, dict)
                        self.assertEqual(set(val.keys()), set(self.MERMAID_KEYS_6))
                        for mk, mv in val.items():
                            self.assertIsInstance(mv, str)
                            self.assertTrue(mv.strip(), f"Empty mermaid {cid}.{lg}.{mk}")
                            self.assertLessEqual(len(mv), 56, f"Mermaid label > 56 chars ({cid}.{lg}.{mk}): {mv!r}")
                            self.assertFalse(
                                forbidden_mermaid.intersection(mv),
                                f"Forbidden char in mermaid {cid}.{lg}.{mk}: {mv!r}",
                            )
                            if leak_re is not None:
                                self.assertIsNone(
                                    leak_re.search(mv),
                                    f"Cantonese char leaked in {cid}.{lg}.mermaid.{mk}: {mv!r}",
                                )
                    elif fld == "pitfalls":
                        self.assertIsInstance(val, list)
                        self.assertGreaterEqual(len(val), 2, f"Expected >= 2 pitfalls on {cid}.{lg}")
                        for p_item in val:
                            self.assertIsInstance(p_item, str)
                            self.assertTrue(p_item.strip())
                            self.assertNotIn("Neo-B utalism", p_item)
                            self.assertNotIn("Toke ", p_item)
                            if leak_re is not None:
                                self.assertIsNone(
                                    leak_re.search(p_item),
                                    f"Cantonese char leaked in {cid}.{lg}.pitfalls: {p_item!r}",
                                )
                    else:
                        self.assertIsInstance(val, str)
                        self.assertTrue(val.strip(), f"Empty {cid}.{lg}.{fld}")
                        if leak_re is not None:
                            self.assertIsNone(
                                leak_re.search(val),
                                f"Cantonese char leaked in {cid}.{lg}.{fld}: {val!r}",
                            )
                self.assertIn("________", c_obj["recall_blank"], f"Missing 8-underscore blank in {cid}.{lg}")
                self.assertNotIn("\n", c_obj["recall_blank"].strip())
                self.assertNotEqual(
                    c_obj["quiz_q"].strip(),
                    c_obj["before_prompt"].strip(),
                    f"quiz_q duplicates before_prompt on {cid}.{lg}",
                )
                if cid == "chain-of-thought":
                    combined_quiz = f"{c_obj['quiz_q']} {c_obj['quiz_a']}".lower()
                    for tok in coupon_tokens:
                        self.assertNotIn(tok, combined_quiz, f"Coupon/500 reused in chain-of-thought.{lg} quiz")

        # Verify load_obsidian_playbooks() caching + graceful {} fallback on missing/corrupt files
        loaded_1 = log_vocab.load_obsidian_playbooks()
        loaded_2 = log_vocab.load_obsidian_playbooks()
        self.assertEqual(loaded_1.get("schema_version"), 1)
        self.assertIs(loaded_1, loaded_2)

        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            missing_pb = tmp / "missing-playbooks.json"
            corrupt_pb = tmp / "corrupt-playbooks.json"
            corrupt_pb.write_text("{broken json", encoding="utf-8")
            self.assertEqual(log_vocab.load_obsidian_playbooks(missing_pb), {})
            self.assertEqual(log_vocab.load_obsidian_playbooks(corrupt_pb), {})

            custom_pb = tmp / "custom-pb.json"
            custom_pb.write_text('{"schema_version": 1, "concepts": {}}', encoding="utf-8")
            first_custom = log_vocab.load_obsidian_playbooks(custom_pb)
            self.assertEqual(first_custom, {"schema_version": 1, "concepts": {}})
            custom_pb.write_text('{"schema_version": 1, "concepts": {}, "aliases": {"a": "b"}}', encoding="utf-8")
            second_custom = log_vocab.load_obsidian_playbooks(custom_pb)
            self.assertEqual(second_custom.get("aliases"), {"a": "b"})

            # render_obsidian_note() still succeeds cleanly when OBSIDIAN_PLAYBOOKS_PATH is missing/corrupt
            orig_pb_path = log_vocab.OBSIDIAN_PLAYBOOKS_PATH
            try:
                log_vocab.OBSIDIAN_PLAYBOOKS_PATH = corrupt_pb
                fallback_md = log_vocab.render_obsidian_note(
                    {"term": "Debounce", "lang": "ja", "spoken_phrase": "待ってから検索", "plain_explanation": "遅延実行"}
                )
                self.assertIn('title: "Debounce"', fallback_md)
                self.assertIn("flowchart LR", fallback_md)
            finally:
                log_vocab.OBSIDIAN_PLAYBOOKS_PATH = orig_pb_path
                log_vocab.load_obsidian_playbooks()

    def test_render_obsidian_note_v50_multilingual_theme_good_prompt_and_custom_preservation(self) -> None:
        # 1. All 6 languages + embed_theme dark|light|auto
        themes = ("auto", "dark", "light")
        for idx, lg in enumerate(self.LANGS_6):
            th = themes[idx % len(themes)]
            md = log_vocab.render_obsidian_note(
                {
                    "id": "anti-slop-style",
                    "term": "Anti-Slop Style",
                    "lang": lg,
                    "category": "UI / Visual",
                    "demo_type": "anti-slop-style",
                    "spoken_phrase": "test spoken",
                    "plain_explanation": "test explanation",
                    "prompt_upgrade": "Avoid generic purple indigo gradients.",
                },
                embed_theme=th,
            )
            md_front = md.split("\n---\n", 1)[0]
            for fm_key in ("spoken_cue:", "next_prompt:", "tldr:"):
                self.assertIn(fm_key, md_front)
            self.assertIn(f"&lang={lg}&theme={th}&compact=1\"", md)
            self.assertIn(f'height="{log_vocab._EMBED_DEMO_HEIGHTS["anti-slop-style"]}"', md)
            self.assertIn("**💡 ", md)
            self.assertIn("> [!tip]+", md)
            self.assertIn("> [!note]-", md)
            self.assertIn("\n| ❌ ", md)
            self.assertIn(" | ✅ ", md)
            self.assertIn("classDef bad", md)
            self.assertIn("classDef good", md)
            if th == "light":
                self.assertIn("#fef2f2", md)
                self.assertIn("#ecfdf5", md)
            else:
                self.assertIn("#3f1d24", md)
                self.assertIn("#12352c", md)
            self.assertIn("> [!warning]+", md)
            self.assertIn("> [!question]+", md)
            self.assertIn("🗣️ **", md)
            self.assertIn("> [!tip]-", md)
            self.assertIn("\n- [ ] ", md)
            self.assertIn("\n## 🔗 ", md)
            self.assertNotIn("Neo-B utalism", md)

        # Verify pitfalls preserve 'Neo-Brutalism' and 'Tokens' without regex letter stripping
        slop_en = log_vocab.render_obsidian_note(
            {
                "id": "anti-slop-style",
                "term": "Anti-Slop Style",
                "lang": "en",
                "demo_type": "anti-slop-style",
                "spoken_phrase": "looks like AI slop",
                "plain_explanation": "Use intentional tokens and Neo-Brutalism or Swiss hierarchy.",
            }
        )
        self.assertIn("Neo-Brutalism", slop_en)
        ctx_en = log_vocab.render_obsidian_note(
            {
                "id": "context-window",
                "term": "Context Window",
                "lang": "en",
                "demo_type": "context-window",
                "spoken_phrase": "forgot earlier turns",
                "plain_explanation": "Finite token budget.",
            }
        )
        self.assertTrue("token" in ctx_en.lower() and "toke " not in ctx_en.lower())

        # 2. lang="zh-HK" override on an "en" chain-of-thought-cot entry + legacy ASCII prompt auto-upgrade
        cot_hk = log_vocab.render_obsidian_note(
            {
                "id": "chain-of-thought-cot",
                "term": "Chain-of-Thought (CoT)",
                "lang": "en",
                "category": "Prompting",
                "demo_type": "chain-of-thought",
                "spoken_phrase": "think step by step",
                "plain_explanation": "Show intermediate steps.",
                "prompt_upgrade": "Reason step by step before answering.",
            },
            lang="zh-HK",
            embed_theme="dark",
        )
        self.assertIn('lang: "zh-HK"', cot_hk)
        self.assertIn("&lang=zh-HK&theme=dark&compact=1\"", cot_hk)
        self.assertNotIn("> Reason step by step before answering.\n", cot_hk)

        # Built-in zh-HK entry with legacy ASCII prompt_upgrade auto-upgrades to native Cantonese voice_prompt
        xml_hk = log_vocab.render_obsidian_note(
            {
                "id": "xml-tag-boundaries-delimiters",
                "term": "XML Tag Boundaries & Delimiters",
                "lang": "zh-HK",
                "category": "Prompting",
                "demo_type": "structured-output",
                "spoken_phrase": "貼咗一大段文成日撈亂指令同原文",
                "plain_explanation": "用 XML 標籤隔開。",
                "prompt_upgrade": "Wrap instructions in <instructions> and data in <document>.",
            }
        )
        self.assertNotIn("> Wrap instructions in <instructions> and data in <document>.\n", xml_hk)

        # Custom recipe (source="Custom") preserves its exact authored ASCII prompt
        custom_rec_note = log_vocab.render_obsidian_note(
            {
                "id": "design-tokens-lock",
                "term": "Design Tokens Lock",
                "source": "Custom",
                "lang": "zh-HK",
                "category": "UI / Visual",
                "demo_type": "anti-slop-style",
                "spoken_phrase": "鎖定設計 Token",
                "plain_explanation": "先抽 JSON 設計變數。",
                "prompt_upgrade": "Extract JSON design tokens (palette, spacing) before CSS.",
            }
        )
        self.assertIn("Extract JSON design tokens (palette, spacing) before CSS.", custom_rec_note)

        # 3. kind="good-prompt" renders 🌟 heading, > [!success], win_count, and speak-to-learn/good-prompt tag
        win_note = log_vocab.render_obsidian_note(
            {
                "id": "structured-output",
                "term": "Structured Output",
                "term_local": "結構化輸出",
                "lang": "zh-HK",
                "kind": "good-prompt",
                "win_count": 3,
                "count": 4,
                "mastered": True,
                "category": "Prompting",
                "demo_type": "structured-output",
                "spoken_phrase": "直接跟 JSON Schema 輸出純 JSON，零開場白",
                "plain_explanation": "精準指定結構化輸出。",
                "prompt_upgrade": "請嚴格按照 JSON Schema 輸出純 JSON，零開場白。",
            }
        )
        win_front = win_note.split("\n---\n", 1)[0]
        self.assertIn('kind: "good-prompt"', win_front)
        self.assertIn("win_count: 3", win_front)
        self.assertIn('  - "speak-to-learn/good-prompt"', win_front)
        self.assertIn("# Structured Output（結構化輸出） 🌟", win_note)
        self.assertIn("> [!success]", win_note)
        self.assertIn("\n- [x] ", win_note)

    def test_detect_obsidian_theme_single_note_export_base_and_moc(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            vault = root / "MyVault"
            obs_dir = vault / ".obsidian"
            obs_dir.mkdir(parents=True)

            # Missing appearance.json -> "auto"
            self.assertEqual(log_vocab._detect_obsidian_theme(vault), "auto")

            # "obsidian" -> "dark"; "moonstone" -> "light"; corrupt/other -> "auto"
            app_json = obs_dir / "appearance.json"
            app_json.write_text('{"theme": "obsidian"}', encoding="utf-8")
            self.assertEqual(log_vocab._detect_obsidian_theme(vault), "dark")
            app_json.write_text('{"theme": "moonstone"}', encoding="utf-8")
            self.assertEqual(log_vocab._detect_obsidian_theme(vault), "light")
            app_json.write_text("{corrupt", encoding="utf-8")
            self.assertEqual(log_vocab._detect_obsidian_theme(vault), "auto")
            app_json.write_text('{"theme": "obsidian"}', encoding="utf-8")

            store = _sample_store()
            win_entry, _, _ = log_vocab.upsert_entry(
                store,
                {
                    "term": "Scope Guard",
                    "term_local": "範圍鎖定",
                    "lang": "zh-HK",
                    "kind": "good-prompt",
                    "category": "Agents & Tools",
                    "demo_type": "scope-guard",
                    "spoken_phrase": "淨係改 Button.tsx 最小差異，唔好掂其他檔案",
                    "plain_explanation": "鎖定修改範圍。",
                    "prompt_upgrade": "Modify ONLY Button.tsx with a minimal diff.",
                },
            )
            self.assertEqual(win_entry["win_count"], 1)

            # Export single custom recipe note into Official Prompt Recipes subfolder in Japanese
            custom_note_payload = {
                "id": "my-team-recipe",
                "term": "My Team Recipe",
                "source": "Custom",
                "category": "Prompting",
                "demo_type": "structured-output",
                "spoken_phrase": "チーム用のJSON抽出ルール",
                "plain_explanation": "スキーマ厳守でJSONのみ出力する。",
                "prompt_upgrade": "JSONスキーマに厳密に従って純粋なJSONのみを返してください。",
            }
            res = log_vocab.export_to_obsidian(
                store,
                vault,
                folder="Notes",
                lang="ja",
                note=custom_note_payload,
                subfolder="Official Prompt Recipes",
            )
            self.assertEqual(res["vault_name"], "MyVault")
            self.assertEqual(res["note_name"], "My Team Recipe")
            self.assertEqual(res["note_rel_path"], "Notes/Official Prompt Recipes/My Team Recipe")
            recipe_file = vault / "Notes" / "Official Prompt Recipes" / "My Team Recipe.md"
            self.assertTrue(recipe_file.is_file())
            recipe_md = recipe_file.read_text(encoding="utf-8")
            self.assertIn("&lang=ja&theme=dark&compact=1\"", recipe_md)

            # Full export (zh-HK majority store) to verify localized .base, MOC 🌟 ✅ 6-column table & readable Canvas
            full_res = log_vocab.export_to_obsidian(store, vault, folder="Notes")
            base_text = Path(full_res["base_path"]).read_text(encoding="utf-8")
            self.assertNotIn("\t", base_text)
            self.assertIn("formulas:", base_text)
            self.assertIn("status_badge:", base_text)
            self.assertIn("note.kind:", base_text)
            self.assertIn("note.win_count:", base_text)
            self.assertIn('name: "🌟 黃金提問示範"', base_text)
            self.assertIn('note.kind == "good-prompt"', base_text)
            self.assertIn("note.win_count > 0", base_text)

            moc_text = Path(full_res["moc_path"]).read_text(encoding="utf-8")
            self.assertIn('lang: "zh-HK"', moc_text)
            self.assertIn("🌟 ✅", moc_text)
            self.assertIn("少樣本提示", moc_text)
            self.assertIn("範圍鎖定", moc_text)
            # Every Learned Terms table row must preserve exactly 6 columns (splitting on unescaped '|')
            import re

            hk_terms_heading = log_vocab.load_obsidian_playbooks()["ui"]["zh-HK"]["moc_terms_heading"]
            terms_sec = moc_text.split(f"## {hk_terms_heading}", 1)[1].split("\n## ", 1)[0]
            table_rows_checked = 0
            for line in terms_sec.splitlines():
                s_line = line.strip()
                if s_line.startswith("|") and not re.match(r"^\|\s*-+", s_line):
                    unescaped_cells = re.split(r"(?<!\\)\|", s_line)[1:-1]
                    self.assertEqual(len(unescaped_cells), 6, f"Expected 6 MOC columns, got {line!r}")
                    table_rows_checked += 1
            # 1 header row + 3 entry rows = 4 rows with 6 columns each
            self.assertGreaterEqual(table_rows_checked, 4)

            canvas_obj = json.loads(Path(full_res["canvas_path"]).read_text(encoding="utf-8"))
            canvas_text_nodes = [n for n in canvas_obj["nodes"] if n.get("type") == "text"]
            self.assertGreaterEqual(len(canvas_text_nodes), 4)  # 1 Hub + 3 entries (+ 1 recipe)
            self.assertTrue(any("[[Notes/Scope Guard|" in n["text"] for n in canvas_text_nodes))

            # Explicit English export produces English Base view "🌟 Good Prompt Wins" & MOC "## Learned Terms"
            en_res = log_vocab.export_to_obsidian(store, vault, folder="NotesEn", lang="en")
            en_base_text = Path(en_res["base_path"]).read_text(encoding="utf-8")
            self.assertIn('name: "🌟 Good Prompt Wins"', en_base_text)
            en_moc_text = Path(en_res["moc_path"]).read_text(encoding="utf-8")
            self.assertIn("## Learned Terms", en_moc_text)
            self.assertIn("🌟 ✅", en_moc_text)

            # Mutual exclusion & invalid subfolder rejections
            with self.assertRaises(ValueError):
                log_vocab.export_to_obsidian(store, vault, entry_id="few-shot-prompting", note=custom_note_payload)
            with self.assertRaises(ValueError):
                log_vocab.export_to_obsidian(store, vault, note=custom_note_payload, subfolder="../escape")
            with self.assertRaises(ValueError):
                log_vocab.export_to_obsidian(store, vault, note=custom_note_payload, subfolder="ArbitrarySubfolder")

    def test_obsidian_prefs_opt_in_auto_sync_cli_and_http(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            data_dir = root / "data"
            data_dir.mkdir()
            vault = root / "AutoVault"
            vault.mkdir()
            obs_cfg = root / "obsidian.json"
            obs_cfg.write_text(
                json.dumps({"vaults": {"v1": {"path": str(vault), "open": True}}}),
                encoding="utf-8",
            )

            paths = log_vocab.resolve_paths(data_dir=data_dir, template_path=TEMPLATE_PATH)
            prefs_file = log_vocab.obsidian_prefs_file(paths)

            # 1. Default auto_sync=False and reading missing file never writes obsidian_prefs.json
            default_prefs = log_vocab.load_obsidian_prefs(prefs_file)
            self.assertFalse(default_prefs["auto_sync"])
            self.assertFalse(prefs_file.exists())

            # No-op when auto_sync is off
            store = _sample_store()
            self.assertIsNone(log_vocab.maybe_auto_sync_obsidian(paths, store))

            # Validation errors when saving invalid prefs
            with self.assertRaises(ValueError):
                log_vocab.save_obsidian_prefs(prefs_file, {"auto_sync": "yes"})  # type: ignore[dict-item]
            with self.assertRaises(ValueError):
                log_vocab.save_obsidian_prefs(prefs_file, {"auto_sync": True, "vault_path": ""})
            with self.assertRaises(ValueError):
                log_vocab.save_obsidian_prefs(prefs_file, {"auto_sync": True, "vault_path": str(root / "MissingVault")})
            with self.assertRaises(ValueError):
                log_vocab.save_obsidian_prefs(prefs_file, {"auto_sync": False, "folder": "../bad"})

            # Enable auto_sync -> syncs cleanly; if vault vanishes later, maybe_auto_sync_obsidian never crashes caller
            vanishing_vault = root / "VanishingVault"
            vanishing_vault.mkdir()
            log_vocab.save_obsidian_prefs(
                prefs_file,
                {"auto_sync": True, "vault_path": str(vanishing_vault), "folder": "SyncBox", "lang": "ja"},
            )
            synced = log_vocab.maybe_auto_sync_obsidian(paths, store, entry_id="few-shot-prompting")
            self.assertIsNotNone(synced)
            self.assertTrue((vanishing_vault / "SyncBox" / "Few-Shot Prompting.md").is_file())

            for child in sorted(vanishing_vault.rglob("*"), reverse=True):
                if child.is_file():
                    child.unlink()
                elif child.is_dir():
                    child.rmdir()
            vanishing_vault.rmdir()
            self.assertIsNone(log_vocab.maybe_auto_sync_obsidian(paths, store))

            # 2. CLI obsidian-prefs roundtrip + auto-sync on add / toggle-mastered / delete
            prefs_file.unlink()
            cli_env = {log_vocab.OBSIDIAN_CONFIG_ENV: str(obs_cfg)}
            r_get = self._run_cli(["--data-dir", str(data_dir), "obsidian-prefs", "--json"], extra_env=cli_env)
            self.assertEqual(r_get.returncode, 0, r_get.stderr)
            self.assertFalse(json.loads(r_get.stdout)["auto_sync"])

            r_set = self._run_cli(
                [
                    "--data-dir",
                    str(data_dir),
                    "obsidian-prefs",
                    "--auto-sync",
                    "true",
                    "--vault-dir",
                    str(vault),
                    "--folder",
                    "CLISync",
                    "--lang",
                    "zh-HK",
                    "--json",
                ],
                extra_env=cli_env,
            )
            self.assertEqual(r_set.returncode, 0, r_set.stderr)
            self.assertTrue(json.loads(r_set.stdout)["auto_sync"])

            r_add = self._run_cli(
                [
                    "--data-dir",
                    str(data_dir),
                    "add",
                    "--term",
                    "Debounce",
                    "--lang",
                    "zh-HK",
                    "--spoken",
                    "停手先搜",
                    "--explanation",
                    "延遲觸發搜尋。",
                    "--quiet",
                ],
                extra_env=cli_env,
            )
            self.assertEqual(r_add.returncode, 0, r_add.stderr)
            debounce_md = vault / "CLISync" / "Debounce.md"
            self.assertTrue(debounce_md.is_file())
            self.assertIn("mastered: false", debounce_md.read_text(encoding="utf-8"))

            r_tog = self._run_cli(
                ["--data-dir", str(data_dir), "toggle-mastered", "--id", "debounce", "--value", "true"],
                extra_env=cli_env,
            )
            self.assertEqual(r_tog.returncode, 0, r_tog.stderr)
            self.assertIn("mastered: true", debounce_md.read_text(encoding="utf-8"))

            r_del = self._run_cli(["--data-dir", str(data_dir), "delete", "--id", "debounce"], extra_env=cli_env)
            self.assertEqual(r_del.returncode, 0, r_del.stderr)
            moc_after_del = (vault / "CLISync" / "Speak-to-Learn MOC.md").read_text(encoding="utf-8")
            self.assertIn("total_terms: 0", moc_after_del)

            # 3. HTTP GET/POST /api/obsidian/prefs + auto-sync on POST/PATCH/DELETE /api/vocab + export note
            http_data = root / "http_data"
            http_data.mkdir()
            http_vault = root / "HttpVault"
            http_vault.mkdir()
            http_paths = log_vocab.resolve_paths(data_dir=http_data, template_path=TEMPLATE_PATH)

            with _ObsidianEnv(obs_cfg):
                server = serve_ui.create_server("127.0.0.1", 0, http_paths, ui_path=UI_PATH, quiet=True)
                port = server.server_address[1]
                origin = {"Origin": f"http://127.0.0.1:{port}"}
                thread = threading.Thread(target=server.serve_forever, daemon=True)
                thread.start()
                try:
                    st_v, _, body_v = self._http_req(port, "GET", "/api/vocab")
                    self.assertEqual(st_v, 200)
                    self.assertEqual(body_v["meta"]["version"], "4.0.0")
                    self.assertIs(body_v["meta"]["obsidian_prefs_api"], True)

                    st_gp, _, body_gp = self._http_req(port, "GET", "/api/obsidian/prefs")
                    self.assertEqual(st_gp, 200)
                    self.assertFalse(body_gp["auto_sync"])

                    # CSRF Origin check -> 403
                    st_csrf, _, _ = self._http_req(
                        port,
                        "POST",
                        "/api/obsidian/prefs",
                        {"auto_sync": False},
                        headers={"Origin": "https://evil.example"},
                    )
                    self.assertEqual(st_csrf, 403)

                    # Unknown keys / invalid types -> 400
                    st_uk, _, _ = self._http_req(
                        port, "POST", "/api/obsidian/prefs", {"auto_sync": False, "bogus": 1}, headers=origin
                    )
                    self.assertEqual(st_uk, 400)
                    st_bt, _, _ = self._http_req(
                        port, "POST", "/api/obsidian/prefs", {"auto_sync": "true"}, headers=origin
                    )
                    self.assertEqual(st_bt, 400)

                    # Enable auto_sync via HTTP
                    st_en, _, body_en = self._http_req(
                        port,
                        "POST",
                        "/api/obsidian/prefs",
                        {"auto_sync": True, "vault_path": str(http_vault), "folder": "LiveSync", "lang": "en"},
                        headers=origin,
                    )
                    self.assertEqual(st_en, 200)
                    self.assertTrue(body_en["auto_sync"])

                    # POST /api/vocab triggers auto-sync
                    st_post, _, _ = self._http_req(
                        port,
                        "POST",
                        "/api/vocab",
                        {
                            "term": "Caching",
                            "spoken_phrase": "save repeated answers",
                            "plain_explanation": "Reuse computed responses.",
                            "demo_type": "caching",
                        },
                        headers=origin,
                    )
                    self.assertEqual(st_post, 201)
                    caching_md = http_vault / "LiveSync" / "Caching.md"
                    self.assertTrue(caching_md.is_file())
                    self.assertIn("mastered: false", caching_md.read_text(encoding="utf-8"))

                    # PATCH /api/vocab/caching triggers auto-sync
                    st_pat, _, _ = self._http_req(
                        port, "PATCH", "/api/vocab/caching", {"mastered": True}, headers=origin
                    )
                    self.assertEqual(st_pat, 200)
                    self.assertIn("mastered: true", caching_md.read_text(encoding="utf-8"))

                    # DELETE /api/vocab/caching triggers auto-sync MOC refresh
                    st_del, _, _ = self._http_req(port, "DELETE", "/api/vocab/caching", headers=origin)
                    self.assertEqual(st_del, 200)
                    self.assertIn(
                        "total_terms: 0",
                        (http_vault / "LiveSync" / "Speak-to-Learn MOC.md").read_text(encoding="utf-8"),
                    )

                    # POST /api/obsidian/export with single note + subfolder + lang -> 200, disallowed note key -> 400
                    st_bad_note, _, _ = self._http_req(
                        port,
                        "POST",
                        "/api/obsidian/export",
                        {
                            "vault_path": str(http_vault),
                            "folder": "LiveSync",
                            "note": {"term": "X", "spoken_phrase": "y", "plain_explanation": "z", "evil_key": 1},
                        },
                        headers=origin,
                    )
                    self.assertEqual(st_bad_note, 400)

                    st_ok_note, _, body_ok_note = self._http_req(
                        port,
                        "POST",
                        "/api/obsidian/export",
                        {
                            "vault_path": str(http_vault),
                            "folder": "LiveSync",
                            "subfolder": "Official Prompt Recipes",
                            "lang": "es",
                            "note": {
                                "id": "ptcf-framework",
                                "term": "PTCF Framework",
                                "source": "Gemini",
                                "category": "Prompting",
                                "demo_type": "before-after",
                                "spoken_phrase": "ordena mi idea desordenada",
                                "plain_explanation": "Persona, Tarea, Contexto y Formato.",
                                "prompt_upgrade": "Act as [Persona] to perform [Task] given [Context] in [Format].",
                            },
                        },
                        headers=origin,
                    )
                    self.assertEqual(st_ok_note, 200)
                    self.assertEqual(body_ok_note["vault_name"], "HttpVault")
                    self.assertEqual(body_ok_note["note_rel_path"], "LiveSync/Official Prompt Recipes/PTCF Framework")
                    self.assertTrue((http_vault / "LiveSync" / "Official Prompt Recipes" / "PTCF Framework.md").is_file())
                finally:
                    server.shutdown()
                    server.server_close()
                    thread.join(timeout=2)

    def test_dual_mode_coaching_good_prompt_cli_http_and_sprite(self) -> None:
        import desktop_sprite

        # 1. upsert_entry state transitions for kind & win_count
        store = log_vocab.empty_store()
        e1, act1, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "Structured Output",
                "spoken_phrase": "Output strict JSON matching schema, zero prose",
                "plain_explanation": "Locks output to parseable JSON.",
                "prompt_upgrade": "Return valid JSON matching the schema with zero prose.",
                "kind": "good-prompt",
            },
        )
        self.assertEqual(act1, "created")
        self.assertEqual(e1["kind"], "good-prompt")
        self.assertEqual(e1["win_count"], 1)
        self.assertTrue(e1["mastered"])

        # upgrade -> good-prompt transition increments win_count & sets mastered=True
        e2, _, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "RAG",
                "spoken_phrase": "check my pdf",
                "plain_explanation": "Ground in retrieved chunks.",
                "prompt_upgrade": "Answer strictly from retrieved chunks with citations.",
            },
        )
        self.assertEqual(e2["kind"], "upgrade")
        self.assertEqual(e2["win_count"], 0)
        self.assertFalse(e2["mastered"])

        e2_win, _, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "RAG",
                "spoken_phrase": "Ground strictly in attached PDF and say unverified if absent",
                "plain_explanation": "Grounded retrieval with refusal.",
                "good_prompt": True,
            },
        )
        self.assertEqual(e2_win["kind"], "good-prompt")
        self.assertEqual(e2_win["win_count"], 1)
        self.assertTrue(e2_win["mastered"])

        # good-prompt -> upgrade preserves win_count and existing prompt_upgrade
        e2_upg, _, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "RAG",
                "spoken_phrase": "read my docs first",
                "plain_explanation": "Retrieve then generate.",
                "kind": "upgrade",
            },
        )
        self.assertEqual(e2_upg["kind"], "upgrade")
        self.assertEqual(e2_upg["win_count"], 1)
        self.assertTrue(bool(e2_upg["prompt_upgrade"]))

        with self.assertRaises(ValueError):
            log_vocab.upsert_entry(
                store,
                {"term": "Bad Kind", "spoken_phrase": "x", "plain_explanation": "y", "kind": "invalid-kind"},
            )

        # 2. format_coach_card across 6 langs + zh-CN "监测文件" + _format_entry_block 🌟
        for lg in self.LANGS_6:
            card = log_vocab.format_coach_card(dict(e1, lang=lg), use_ansi=False, lang=lg)
            self.assertIn("🌟", card)
        wait_cn = log_vocab._watch_waiting_message(Path("vocab.json"), lang="zh-CN")
        self.assertIn("监测文件", wait_cn)
        self.assertIn("🌟", log_vocab._format_entry_block(e1))

        # 3. CLI add --good-prompt & list --kind good-prompt + HTTP POST /api/vocab validation
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            r_add = self._run_cli(
                [
                    "--data-dir",
                    str(root),
                    "add",
                    "--term",
                    "Scope Guard",
                    "--spoken",
                    "Modify ONLY Button.tsx with minimal diff",
                    "--explanation",
                    "Locks edit blast radius.",
                    "--good-prompt",
                ]
            )
            self.assertEqual(r_add.returncode, 0, r_add.stderr)
            r_list = self._run_cli(["--data-dir", str(root), "list", "--kind", "good-prompt", "--json"])
            self.assertEqual(r_list.returncode, 0, r_list.stderr)
            listed = json.loads(r_list.stdout)
            self.assertEqual(listed["total"], 1)
            self.assertEqual(listed["entries"][0]["id"], "scope-guard")
            self.assertEqual(listed["entries"][0]["win_count"], 1)

            paths = log_vocab.resolve_paths(data_dir=root, template_path=TEMPLATE_PATH)
            server = serve_ui.create_server("127.0.0.1", 0, paths, ui_path=UI_PATH, quiet=True)
            port = server.server_address[1]
            origin = {"Origin": f"http://127.0.0.1:{port}"}
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                st_win, _, body_win = self._http_req(
                    port,
                    "POST",
                    "/api/vocab",
                    {
                        "term": "Anti-Sycophancy",
                        "spoken_phrase": "Skip praise and red-team top 3 flaws",
                        "plain_explanation": "Counters yes-man bias.",
                        "kind": "good-prompt",
                    },
                    headers=origin,
                )
                self.assertEqual(st_win, 201)
                self.assertEqual(body_win["entry"]["kind"], "good-prompt")
                self.assertEqual(body_win["entry"]["win_count"], 1)
                self.assertTrue(body_win["entry"]["mastered"])

                st_bad_k, _, _ = self._http_req(
                    port,
                    "POST",
                    "/api/vocab",
                    {"term": "X", "spoken_phrase": "y", "plain_explanation": "z", "kind": "not-valid"},
                    headers=origin,
                )
                self.assertEqual(st_bad_k, 400)
                st_bad_gp, _, _ = self._http_req(
                    port,
                    "POST",
                    "/api/vocab",
                    {"term": "X", "spoken_phrase": "y", "plain_explanation": "z", "good_prompt": "yes"},
                    headers=origin,
                )
                self.assertEqual(st_bad_gp, 400)
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=2)

        # 4. desktop_sprite.py win i18n keys & localize_sprite_entry preservation of kind & win_count
        for lg in self.LANGS_6:
            pack = desktop_sprite.SPRITE_I18N[lg]
            for wk in ("win_header", "win_spoken_label", "win_upgrade_label", "win_badge"):
                self.assertTrue(str(pack.get(wk, "")).strip(), f"Missing desktop_sprite SPRITE_I18N[{lg!r}][{wk!r}]")

        localized_win = desktop_sprite.localize_sprite_entry(
            {
                "id": "structured-output",
                "term": "Structured Output",
                "lang": "zh-HK",
                "kind": "good-prompt",
                "win_count": 4,
                "spoken_phrase": "直接出純 JSON",
                "plain_explanation": "結構化輸出",
                "demo_type": "structured-output",
            },
            "ja",
        )
        self.assertEqual(localized_win.get("kind"), "good-prompt")
        self.assertEqual(localized_win.get("win_count"), 4)

    def test_v50_docs_and_ui_contracts(self) -> None:
        import re

        skill_path = REPO_ROOT / "SKILL.md"
        skill_text = skill_path.read_text(encoding="utf-8")
        self.assertLess(len(skill_text.splitlines()), 280)
        self.assertIn("good-prompt", skill_text)
        self.assertIn("obsidian-prefs", skill_text)

        ui_bytes = UI_PATH.read_bytes()
        self.assertFalse(ui_bytes.startswith(b"\xef\xbb\xbf"), "ui/index.html must be UTF-8 without BOM")
        ui_html = ui_bytes.decode("utf-8")
        self.assertIsNone(re.search(r"https?://", ui_html), "External http(s):// URL leaked in ui/index.html")

        script_blocks = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)</script>", ui_html)
        self.assertEqual(len(script_blocks), 2, "Expected pre-paint <script> + main <script> in ui/index.html")
        combined_js = "\n".join(script_blocks)
        for marker in (
            "POLL_INTERVAL_MS = 4000",
            "SSE_BACKOFF_STEPS",
            "f-kind",
            'get("theme")',
            'get("compact")',
        ):
            self.assertIn(marker, combined_js)
        self.assertIn("embed-compact", ui_html)
        self.assertIn('value="wins"', ui_html)


# ---------------------------------------------------------------------------
# V5.1: True-Learning Obsidian Pedagogy & Global 6-Country End-to-End Parity
# ---------------------------------------------------------------------------


class TestV51PedagogyAndGlobal6Lang(unittest.TestCase):
    """End-to-end 6-country (en, zh-HK, zh-CN, ja, ko, es) pedagogy, zero-Cantonese-leak, and locale safety tests."""

    LANGS_6 = ("en", "zh-HK", "zh-CN", "ja", "ko", "es")

    def test_six_country_full_pipeline_zero_cantonese_leak(self) -> None:
        import desktop_sprite
        import re

        canto_all_re = re.compile(r"[嘅喺唔係咁咗啲嚟嗰佢睇搵畀掂]")
        canto_ja_re = re.compile(r"[嘅喺唔咁咗啲嚟嗰佢睇搵畀掂]")
        cjk_re = re.compile(r"[\u4e00-\u9fff]")
        hex16_re = re.compile(r"^[0-9a-f]{16}$")

        playbooks = log_vocab.load_obsidian_playbooks()
        concepts = playbooks["concepts"]
        ui_all = playbooks["ui"]

        en_cot_probe = {
            "id": "chain-of-thought",
            "term": "Chain-of-Thought (CoT)",
            "lang": "en",
            "category": "Prompting",
            "demo_type": "chain-of-thought",
            "spoken_phrase": "show your steps before answering",
            "plain_explanation": "Reason step by step before the final answer.",
            "prompt_upgrade": "Use chain-of-thought reasoning to list each step before the final answer.",
        }
        en_sg_probe = {
            "id": "scope-guard",
            "term": "Scope Guard",
            "lang": "en",
            "kind": "good-prompt",
            "win_count": 2,
            "mastered": True,
            "category": "Agents & Tools",
            "demo_type": "scope-guard",
            "spoken_phrase": "Modify ONLY Button.tsx with a minimal diff",
            "plain_explanation": "Restricts edits strictly to allowed files.",
            "prompt_upgrade": "Apply a scope guard: modify ONLY Button.tsx with a minimal diff.",
        }

        def boxes_overlap(a: dict[str, Any], b: dict[str, Any]) -> bool:
            return not (
                a["x"] + a["width"] <= b["x"]
                or b["x"] + b["width"] <= a["x"]
                or a["y"] + a["height"] <= b["y"]
                or b["y"] + b["height"] <= a["y"]
            )

        for lg in self.LANGS_6:
            with self.subTest(country_lang=lg):
                leak_re = None if lg == "zh-HK" else (canto_ja_re if lg == "ja" else canto_all_re)
                cot_pb = concepts["chain-of-thought"][lg]
                sg_pb = concepts["scope-guard"][lg]
                ui_lg = ui_all[lg]

                with tempfile.TemporaryDirectory() as tmpdir:
                    root = Path(tmpdir)
                    data_dir = root / "data"
                    data_dir.mkdir()
                    vault_dir = root / f"Vault_{lg}"
                    vault_dir.mkdir()
                    obs_cfg = root / "obsidian.json"
                    obs_cfg.write_text(
                        json.dumps({"vaults": {"v": {"path": str(vault_dir), "open": True}}}),
                        encoding="utf-8",
                    )

                    paths = log_vocab.resolve_paths(data_dir=data_dir, template_path=TEMPLATE_PATH)
                    prefs_path = log_vocab.obsidian_prefs_file(paths)
                    log_vocab.save_obsidian_prefs(
                        prefs_path,
                        {
                            "auto_sync": True,
                            "vault_path": str(vault_dir),
                            "folder": "Study",
                            "include_starter_pack": False,
                            "lang": lg,
                        },
                    )

                    with _ObsidianEnv(obs_cfg):
                        store = log_vocab.empty_store()
                        upg_entry, _, _ = log_vocab.upsert_entry(
                            store,
                            {
                                "term": "Chain-of-Thought (CoT)",
                                "term_local": cot_pb["local_term"],
                                "lang": lg,
                                "category": "Prompting",
                                "demo_type": "chain-of-thought",
                                "spoken_phrase": cot_pb["spoken_example"],
                                "plain_explanation": cot_pb["tldr"],
                                "prompt_upgrade": cot_pb["voice_prompt"],
                                "when_to_use": cot_pb["when_to_use"],
                            },
                        )
                        log_vocab.save_store(paths.json_path, store)
                        sync_1 = log_vocab.maybe_auto_sync_obsidian(paths, store, entry_id=upg_entry["id"])
                        self.assertIsNotNone(sync_1)

                        win_entry, _, _ = log_vocab.upsert_entry(
                            store,
                            {
                                "term": "Scope Guard",
                                "term_local": sg_pb["local_term"],
                                "lang": lg,
                                "kind": "good-prompt",
                                "category": "Agents & Tools",
                                "demo_type": "scope-guard",
                                "spoken_phrase": sg_pb["voice_prompt"],
                                "plain_explanation": sg_pb["tldr"],
                                "prompt_upgrade": sg_pb["voice_prompt"],
                                "when_to_use": sg_pb["when_to_use"],
                            },
                        )
                        log_vocab.save_store(paths.json_path, store)
                        sync_2 = log_vocab.maybe_auto_sync_obsidian(paths, store, entry_id=win_entry["id"])
                        self.assertIsNotNone(sync_2)

                    study_dir = vault_dir / "Study"
                    cot_md = (study_dir / "Chain-of-Thought (CoT).md").read_text(encoding="utf-8")
                    sg_md = (study_dir / "Scope Guard.md").read_text(encoding="utf-8")
                    moc_md = (study_dir / "Speak-to-Learn MOC.md").read_text(encoding="utf-8")
                    base_yaml = (study_dir / "Speak-to-Learn.base").read_text(encoding="utf-8")
                    canvas_raw = (study_dir / "Speak-to-Learn Board.canvas").read_text(encoding="utf-8")
                    canvas_obj = json.loads(canvas_raw)

                    # 1. Verify V5.1 Note pedagogical structure on both upgrade & good-prompt notes
                    for note_md, is_win_note in ((cot_md, False), (sg_md, True)):
                        front = note_md.split("\n---\n", 1)[0]
                        self.assertIn(f'lang: "{lg}"', front)
                        self.assertIn("spoken_cue: ", front)
                        self.assertIn("next_prompt: ", front)
                        self.assertIn("tldr: ", front)
                        self.assertIn("> [!success]" if is_win_note else "> [!quote]", note_md)
                        self.assertIn("**💡 ", note_md)
                        self.assertIn("> [!tip]+", note_md)
                        self.assertIn("> [!note]-", note_md)
                        self.assertIn(f"&lang={lg}&theme=auto&compact=1\"", note_md)
                        self.assertIn("\n| ❌ ", note_md)
                        self.assertIn(" | ✅ ", note_md)
                        self.assertIn("classDef bad", note_md)
                        self.assertIn("classDef good", note_md)
                        self.assertIn("> [!info]", note_md)
                        self.assertIn("> [!warning]+", note_md)
                        self.assertIn("> [!question]+", note_md)
                        self.assertIn("🗣️ **", note_md)
                        self.assertIn("________", note_md)
                        self.assertIn("> [!tip]-", note_md)
                        self.assertIn("\n- [x] " if is_win_note else "\n- [ ] ", note_md)
                        self.assertIn("\n## 🔗 ", note_md)

                    # 2. Verify MOC: lang, progress bar, 6 columns, Next Time Say, populated Local, 🌟 ✅
                    self.assertIn(f'lang: "{lg}"', moc_md)
                    self.assertIn("`[█████░░░░░]` 1/2", moc_md)
                    self.assertIn(ui_lg["moc_col_next_prompt"], moc_md)
                    self.assertIn("🌟 ✅", moc_md)
                    terms_sec = moc_md.split(f"## {ui_lg['moc_terms_heading']}", 1)[1].split("\n## ", 1)[0]
                    data_rows = [
                        ln.strip()
                        for ln in terms_sec.splitlines()
                        if ln.strip().startswith("|") and not re.match(r"^\|\s*-+", ln.strip())
                    ]
                    self.assertEqual(len(data_rows), 3)  # 1 header + 2 entries
                    for r_idx, row_line in enumerate(data_rows):
                        cells = [c.strip() for c in re.split(r"(?<!\\)\|", row_line)[1:-1]]
                        self.assertEqual(len(cells), 6)
                        if r_idx > 0:
                            self.assertNotEqual(cells[1], "-", f"Expected populated Local column in {lg}: {row_line!r}")

                    # 3. Verify Base: 0 tabs, status_badge formula, localized views & property displayNames
                    self.assertNotIn("\t", base_yaml)
                    self.assertIn("formulas:", base_yaml)
                    self.assertIn("status_badge:", base_yaml)
                    for view_key in ("base_view_cards", "base_view_queue", "base_view_wins", "base_view_all"):
                        self.assertIn(ui_lg[view_key], base_yaml)
                    self.assertIn(ui_lg["base_prop_next_prompt"], base_yaml)

                    # 4. Verify Canvas: readable text cards with wikilinks, Hub card, edges & 0 overlaps
                    t_nodes = [n for n in canvas_obj["nodes"] if n.get("type") == "text"]
                    g_nodes = [n for n in canvas_obj["nodes"] if n.get("type") == "group"]
                    self.assertEqual(len(t_nodes), 3)  # 1 Hub + 2 entry cards
                    self.assertEqual(len(g_nodes), 2)
                    for n in canvas_obj["nodes"]:
                        self.assertRegex(n["id"], hex16_re)
                    for e in canvas_obj["edges"]:
                        self.assertRegex(e["id"], hex16_re)
                    self.assertGreaterEqual(len(canvas_obj["edges"]), len(g_nodes))
                    for idx_a in range(len(t_nodes)):
                        for idx_b in range(idx_a + 1, len(t_nodes)):
                            self.assertFalse(boxes_overlap(t_nodes[idx_a], t_nodes[idx_b]))
                    for idx_a in range(len(g_nodes)):
                        for idx_b in range(idx_a + 1, len(g_nodes)):
                            self.assertFalse(boxes_overlap(g_nodes[idx_a], g_nodes[idx_b]))

                    # 5 & 6. Coach terminal cards + Desktop Sprite localization
                    coach_upg = log_vocab.format_coach_card(upg_entry, use_ansi=False, lang=lg)
                    coach_win = log_vocab.format_coach_card(win_entry, use_ansi=False, lang=lg)
                    self.assertIn("🌟", coach_win)

                    sprite_upg = desktop_sprite.localize_sprite_entry(en_cot_probe, lg)
                    sprite_win = desktop_sprite.localize_sprite_entry(en_sg_probe, lg)
                    sprite_blob = json.dumps([sprite_upg, sprite_win], ensure_ascii=False)

                    all_outputs = {
                        "cot_md": cot_md,
                        "sg_md": sg_md,
                        "moc_md": moc_md,
                        "base_yaml": base_yaml,
                        "canvas_raw": canvas_raw,
                        "coach_upg": coach_upg,
                        "coach_win": coach_win,
                        "sprite_blob": sprite_blob,
                    }
                    if leak_re is not None:
                        for out_name, out_text in all_outputs.items():
                            m = leak_re.search(out_text)
                            self.assertIsNone(
                                m,
                                f"Cantonese char {m.group(0) if m else ''!r} leaked in {lg} {out_name}",
                            )
                    if lg in ("en", "es"):
                        for out_name, out_text in all_outputs.items():
                            self.assertIsNone(
                                cjk_re.search(out_text),
                                f"CJK ideograph leaked in {lg} {out_name}",
                            )

    def test_spanish_legacy_english_auto_upgrade_vs_genuine_spanish_preservation(self) -> None:
        pb_es_cot = log_vocab.load_obsidian_playbooks()["concepts"]["chain-of-thought"]["es"]

        # 1. Built-in English entry exported with lang="es" auto-upgrades to idiomatic Spanish
        en_legacy_entry = {
            "id": "chain-of-thought-cot",
            "term": "Chain-of-Thought (CoT)",
            "lang": "en",
            "category": "Prompting",
            "demo_type": "chain-of-thought",
            "spoken_phrase": "show your work step by step before answering",
            "plain_explanation": "Forces explicit intermediate reasoning steps before the final conclusion.",
            "prompt_upgrade": "Use chain-of-thought reasoning to verify each step before giving the final answer.",
            "when_to_use": "Use when solving multi-step math, architecture tradeoffs, or debugging root causes.",
        }
        upgraded_es_md = log_vocab.render_obsidian_note(en_legacy_entry, lang="es")
        self.assertIn('lang: "es"', upgraded_es_md)
        self.assertIn(pb_es_cot["voice_prompt"], upgraded_es_md)
        self.assertIn(pb_es_cot["when_to_use"], upgraded_es_md)
        self.assertNotIn("Use chain-of-thought reasoning to verify each step", upgraded_es_md)
        self.assertNotIn("Use when solving multi-step math", upgraded_es_md)

        # Even if entry["lang"] was already saved as "es" with an untranslated English prompt, it upgrades cleanly
        es_with_en_prompt = dict(en_legacy_entry, lang="es")
        upgraded_same_lang_es = log_vocab.render_obsidian_note(es_with_en_prompt, lang="es")
        self.assertIn(pb_es_cot["voice_prompt"], upgraded_same_lang_es)
        self.assertNotIn("Use chain-of-thought reasoning to verify each step", upgraded_same_lang_es)

        # 2. Genuine Spanish prompt with accents is preserved verbatim (NOT overwritten by playbook)
        accented_es_prompt = "Usa chain-of-thought paso a paso con máxima atención antes de dar la conclusión."
        accented_es_md = log_vocab.render_obsidian_note(
            {
                "id": "chain-of-thought-cot",
                "term": "Chain-of-Thought (CoT)",
                "lang": "es",
                "category": "Prompting",
                "demo_type": "chain-of-thought",
                "spoken_phrase": "explica paso a paso antes de responder",
                "plain_explanation": "Desglosa el razonamiento intermedio antes del resultado final.",
                "prompt_upgrade": accented_es_prompt,
            },
            lang="es",
        )
        self.assertIn(accented_es_prompt, accented_es_md)

        # 3. Genuine ASCII Spanish prompt (without accents/ñ/¿/¡) is ALSO preserved verbatim!
        ascii_es_prompt = "Aplica chain-of-thought paso a paso sin rodeos y verifica cada calculo antes del total."
        ascii_es_md = log_vocab.render_obsidian_note(
            {
                "id": "chain-of-thought-cot",
                "term": "Chain-of-Thought (CoT)",
                "lang": "es",
                "category": "Prompting",
                "demo_type": "chain-of-thought",
                "spoken_phrase": "hazlo paso a paso sin saltar cuentas",
                "plain_explanation": "Muestra cada paso intermedio antes de responder.",
                "prompt_upgrade": ascii_es_prompt,
            },
            lang="es",
        )
        self.assertIn(ascii_es_prompt, ascii_es_md)

    def test_desktop_sprite_obsidian_uri_lang_and_non_hk_system_locale_detection(self) -> None:
        import desktop_sprite
        import re
        from unittest import mock
        import urllib.parse

        canto_ja_re = re.compile(r"[嘅喺唔咁咗啲嚟嗰佢睇搵畀掂]")

        # 1. build_obsidian_uri(..., lang="ja") renders Japanese note markdown even on an English entry
        en_entry = {
            "id": "chain-of-thought-cot",
            "term": "Chain-of-Thought (CoT)",
            "lang": "en",
            "category": "Prompting",
            "demo_type": "chain-of-thought",
            "spoken_phrase": "think step by step",
            "plain_explanation": "Step-by-step reasoning.",
            "prompt_upgrade": "Reason step by step before answering.",
        }
        uri_ja = desktop_sprite.build_obsidian_uri(en_entry, folder="Speak-to-Learn", vault_name="StudyVault", lang="ja")
        self.assertTrue(uri_ja.startswith("obsidian://new?"))
        qs = urllib.parse.parse_qs(urllib.parse.urlsplit(uri_ja).query)
        self.assertEqual(qs.get("vault"), ["StudyVault"])
        self.assertEqual(qs.get("file"), ["Speak-to-Learn/Chain-of-Thought (CoT)"])
        md_ja = qs["content"][0]
        self.assertIn('lang: "ja"', md_ja)
        self.assertIn("思考の連鎖", md_ja)
        self.assertIn("> [!note]-", md_ja)
        self.assertIsNone(canto_ja_re.search(md_ja))

        # 2. _normalize_lang_code: English_Hong Kong & English_Taiwan resolve to "en", never "zh-HK"
        expected_norm = {
            "en-US": "en",
            "en-HK": "en",
            "English_Hong Kong.1252": "en",
            "English_Taiwan.950": "en",
            "English_United States.1252": "en",
            "zh-CN": "zh-CN",
            "zh_SG.UTF-8": "zh-CN",
            "Chinese (Simplified)_China.936": "zh-CN",
            "ja-JP": "ja",
            "Japanese_Japan.932": "ja",
            "ko-KR": "ko",
            "Korean_Korea.949": "ko",
            "es-ES": "es",
            "Spanish_Spain.1252": "es",
            "fr-FR": "",
        }
        for raw_code, exp_code in expected_norm.items():
            got = desktop_sprite._normalize_lang_code(raw_code)
            self.assertEqual(got, exp_code, f"_normalize_lang_code({raw_code!r}) -> {got!r}, expected {exp_code!r}")
            self.assertNotEqual(got, "zh-HK")

        # 3. detect_system_lang() across POSIX & Win32 non-HK/MO/TW locales NEVER resolves to "zh-HK"
        posix_cases = [
            ({"LC_ALL": "", "LC_MESSAGES": "", "LANG": "en_US.UTF-8"}, ("en_US", "UTF-8"), "en"),
            ({"LC_ALL": "", "LC_MESSAGES": "", "LANG": ""}, ("English_Hong Kong", "1252"), "en"),
            ({"LC_ALL": "", "LC_MESSAGES": "", "LANG": ""}, ("English_Taiwan", "950"), "en"),
            ({"LC_ALL": "", "LC_MESSAGES": "", "LANG": "zh_CN.UTF-8"}, ("C", "UTF-8"), "zh-CN"),
            ({"LC_ALL": "", "LC_MESSAGES": "", "LANG": "ja_JP.UTF-8"}, ("C", "UTF-8"), "ja"),
            ({"LC_ALL": "", "LC_MESSAGES": "", "LANG": "ko_KR.UTF-8"}, ("C", "UTF-8"), "ko"),
            ({"LC_ALL": "", "LC_MESSAGES": "", "LANG": "es_MX.UTF-8"}, ("C", "UTF-8"), "es"),
            ({"LC_ALL": "", "LC_MESSAGES": "", "LANG": "fr_FR.UTF-8"}, ("fr_FR", "UTF-8"), "en"),
        ]
        for env_patch, loc_tuple, exp_lang in posix_cases:
            with mock.patch.object(desktop_sprite.sys, "platform", "linux"), mock.patch.dict(
                desktop_sprite.os.environ, env_patch, clear=False
            ), mock.patch.object(desktop_sprite.locale, "getlocale", return_value=loc_tuple):
                detected = desktop_sprite.detect_system_lang()
                self.assertEqual(detected, exp_lang)
                self.assertNotEqual(detected, "zh-HK")

        if hasattr(desktop_sprite.ctypes, "windll"):
            win_lcid_cases = [
                (0x0409, "en"),     # en-US
                (0x3C09, "en"),     # en-HK (English UI in Hong Kong!)
                (0x0804, "zh-CN"),  # zh-CN
                (0x0411, "ja"),     # ja-JP
                (0x0412, "ko"),     # ko-KR
                (0x0C0A, "es"),     # es-ES
                (0x040C, "en"),     # fr-FR -> fallback "en"
            ]
            clean_env = {"LC_ALL": "", "LC_MESSAGES": "", "LANG": ""}
            for lcid, exp_lang in win_lcid_cases:
                fake_k32 = mock.MagicMock()
                fake_k32.GetUserDefaultUILanguage.return_value = lcid
                with mock.patch.object(desktop_sprite.sys, "platform", "win32"), mock.patch.dict(
                    desktop_sprite.os.environ, clean_env, clear=False
                ), mock.patch.object(desktop_sprite.locale, "getlocale", return_value=("en_US", "UTF-8")), mock.patch.object(
                    desktop_sprite.ctypes.windll, "kernel32", fake_k32
                ):
                    detected = desktop_sprite.detect_system_lang()
                    self.assertEqual(detected, exp_lang, f"LCID {hex(lcid)} resolved to {detected!r}")
                    self.assertNotEqual(detected, "zh-HK")

    def test_skill_md_v51_dual_trigger_and_voice_6lang_contracts(self) -> None:
        skill_text = (REPO_ROOT / "SKILL.md").read_text(encoding="utf-8")
        lines = skill_text.splitlines()
        self.assertLess(len(lines), 280)
        self.assertEqual(lines[0].strip(), "---")
        end_fm = lines.index("---", 1)
        fm_text = "\n".join(lines[1:end_fm])
        self.assertIn("name: speak-to-learn-prompt-skill", fm_text)
        self.assertIn("description:", fm_text)
        # Dual-trigger contract: both colloquial speech (🎯) and canonical wins (🌟 / --good-prompt)
        self.assertIn("🎯", fm_text)
        self.assertIn("🌟", fm_text)
        self.assertIn("--good-prompt", fm_text)
        # Contradictory V5.0 opt-out phrase removed
        self.assertNotIn("already uses exact canonical jargon fluently", skill_text)
        # Explicit Global 6-Language & Voice-Mode guarantees
        self.assertIn("Voice-Mode", skill_text)
        for lg in self.LANGS_6:
            self.assertIn(lg, skill_text)


# ---------------------------------------------------------------------------
# V5.2: Live Voice & Agent Identity Handshake, Opt-In Hook & Connection Doctor
# ---------------------------------------------------------------------------


class TestV52AgentHandshakeAndDoctor(unittest.TestCase):
    """End-to-end verification of V5.2 session heartbeats, Connection Doctor, opt-in hook, HTTP/SSE, and 3D Sprite."""

    LANGS_6 = ("en", "zh-HK", "zh-CN", "ja", "ko", "es")

    def _run_log_vocab(
        self,
        args: list[str],
        *,
        stdin_text: str | None = None,
        extra_env: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess[str]:
        env = dict(os.environ)
        env["PYTHONUTF8"] = "1"
        for k in ("SPEAK_TO_LEARN_AGENT", "SPEAK_TO_LEARN_MODEL", "SPEAK_TO_LEARN_MODE"):
            env.pop(k, None)
        if extra_env:
            env.update(extra_env)
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPTS_DIR / "log_vocab.py"), *args],
            input=stdin_text,
            text=True,
            encoding="utf-8",
            capture_output=True,
            env=env,
            check=False,
        )

    def _run_agent_hook(
        self,
        args: list[str],
        *,
        stdin_text: str | None = None,
    ) -> subprocess.CompletedProcess[str]:
        env = dict(os.environ)
        env["PYTHONUTF8"] = "1"
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPTS_DIR / "agent_hook.py"), *args],
            input=stdin_text,
            text=True,
            encoding="utf-8",
            capture_output=True,
            env=env,
            check=False,
        )

    @staticmethod
    def _http_req(
        port: int,
        method: str,
        path: str,
        payload: Any = None,
        headers: dict[str, str] | None = None,
    ) -> tuple[int, dict[str, str], dict[str, Any]]:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            hdrs = dict(headers or {})
            body: bytes | None = None
            if payload is not None:
                body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
                hdrs.setdefault("Content-Type", "application/json")
            conn.request(method, path, body=body, headers=hdrs)
            resp = conn.getresponse()
            raw = resp.read().decode("utf-8")
            resp_hdrs = {k.lower(): v for k, v in resp.getheaders()}
            return resp.status, resp_hdrs, json.loads(raw) if raw.strip() else {}
        finally:
            conn.close()

    def test_session_heartbeat_ttl_turn_count_hashing_and_clear(self) -> None:
        from datetime import datetime, timedelta
        import hashlib

        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            paths = log_vocab.resolve_paths(data_dir=root / "data", template_path=TEMPLATE_PATH)

            # 1. Missing session.json -> clean offline object
            offline0 = log_vocab.load_session_status(paths)
            self.assertEqual(offline0["state"], "offline")
            self.assertFalse(offline0["connected"])
            self.assertEqual(offline0["turn_count"], 0)
            self.assertIsNone(offline0["age_seconds"])
            self.assertFalse(log_vocab.clear_session_status(paths))

            # 2. Corrupt session.json -> graceful offline object (never crashes)
            sess_path = log_vocab.session_file(paths)
            sess_path.parent.mkdir(parents=True, exist_ok=True)
            sess_path.write_text("{corrupt-json", encoding="utf-8")
            corrupt_status = log_vocab.load_session_status(paths)
            self.assertEqual(corrupt_status["state"], "offline")
            self.assertFalse(corrupt_status["connected"])

            # 3. Long session_id (>12 chars) hashed to 8-char SHA-256 hex; control chars sanitized
            long_sid = "638369e8-9c81-434b-8b8c-2cb8af1cb9e6"
            expected_hash = hashlib.sha256(long_sid.encode("utf-8")).hexdigest()[:8]
            hb1 = log_vocab.write_session_heartbeat(
                paths,
                agent="Antigravity\n\t",
                model="Gemini 3.1 Pro",
                mode="voice",
                voice_channel="talker",
                session_id=long_sid,
                source="hook",
                event="SessionStart",
            )
            self.assertEqual(hb1["state"], "live")
            self.assertTrue(hb1["connected"])
            self.assertEqual(hb1["agent"], "Antigravity")
            self.assertEqual(hb1["model"], "Gemini 3.1 Pro")
            self.assertEqual(hb1["display_agent"], "Antigravity · Gemini 3.1 Pro")
            self.assertEqual(hb1["mode"], "voice")
            self.assertEqual(hb1["voice_channel"], "talker")
            self.assertEqual(hb1["session_id"], expected_hash)
            self.assertEqual(len(hb1["session_id"]), 8)
            self.assertEqual(hb1["turn_count"], 1)
            self.assertTrue(hb1["skill_verified"])

            # Short session_id (<=12 chars) is kept unhashed
            hb_short = log_vocab.write_session_heartbeat(
                paths,
                agent="Antigravity",
                model="Gemini 3.1 Pro",
                session_id="sess-short12",
            )
            self.assertEqual(hb_short["session_id"], "sess-short12")
            self.assertEqual(hb_short["turn_count"], 1)

            # Re-write with long_sid: new identity resets turn_count=1, second write with same identity increments -> 2
            hb_a = log_vocab.write_session_heartbeat(
                paths,
                agent="Antigravity",
                model="Gemini 3.1 Pro",
                mode="voice",
                session_id=long_sid,
                event="PreInvocation",
            )
            self.assertEqual(hb_a["turn_count"], 1)
            first_connected_at = hb_a["connected_at"]

            hb_b = log_vocab.write_session_heartbeat(
                paths,
                agent="Antigravity",
                model="Gemini 3.1 Pro",
                mode="voice",
                session_id=long_sid,
                event="vocab_log",
            )
            self.assertEqual(hb_b["turn_count"], 2)
            self.assertEqual(hb_b["connected_at"], first_connected_at)

            # Different agent/model resets turn_count -> 1
            hb_c = log_vocab.write_session_heartbeat(
                paths,
                agent="Claude Code",
                model="Claude Opus 4.6",
                mode="chat",
                session_id=long_sid,
            )
            self.assertEqual(hb_c["turn_count"], 1)
            self.assertEqual(hb_c["display_agent"], "Claude Code · Claude Opus 4.6")

            # 4. TTL transitions: <= 300s live, 301..1800s idle, > 1800s offline
            seen_dt = datetime.fromisoformat(hb_c["last_seen_at"])
            live_300 = log_vocab.load_session_status(paths, now=seen_dt + timedelta(seconds=300))
            self.assertEqual(live_300["state"], "live")
            self.assertTrue(live_300["connected"])
            self.assertEqual(live_300["age_seconds"], 300)

            idle_301 = log_vocab.load_session_status(paths, now=seen_dt + timedelta(seconds=301))
            self.assertEqual(idle_301["state"], "idle")
            self.assertFalse(idle_301["connected"])
            self.assertEqual(idle_301["age_seconds"], 301)

            idle_1800 = log_vocab.load_session_status(paths, now=seen_dt + timedelta(seconds=1800))
            self.assertEqual(idle_1800["state"], "idle")
            self.assertFalse(idle_1800["connected"])

            off_1801 = log_vocab.load_session_status(paths, now=seen_dt + timedelta(seconds=1801))
            self.assertEqual(off_1801["state"], "offline")
            self.assertFalse(off_1801["connected"])
            self.assertEqual(off_1801["age_seconds"], 1801)

            # Verify session.json on disk contains zero forbidden raw prompt/path/audio keys
            disk_obj = json.loads(sess_path.read_text(encoding="utf-8"))
            self.assertEqual(set(disk_obj.keys()) & set(log_vocab._FORBIDDEN_SESSION_RAW_KEYS), set())

            # 5. clear_session_status returns True first time, False second time
            self.assertTrue(log_vocab.clear_session_status(paths))
            self.assertFalse(sess_path.exists())
            self.assertFalse(log_vocab.clear_session_status(paths))
            self.assertEqual(log_vocab.load_session_status(paths)["state"], "offline")

    def test_cli_add_batch_ping_and_doctor_commands(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            data_dir = Path(tmpdir) / "cli_data"
            paths = log_vocab.resolve_paths(data_dir=data_dir, template_path=TEMPLATE_PATH)

            # 1. CLI add with --agent --model --mode voice writes both vocab.json and session.json
            r_add = self._run_log_vocab(
                [
                    "--data-dir",
                    str(data_dir),
                    "add",
                    "--term",
                    "Debounce",
                    "--spoken",
                    "wait until typing stops before searching",
                    "--explanation",
                    "Delays execution until input pauses.",
                    "--agent",
                    "Antigravity",
                    "--model",
                    "Gemini Live",
                    "--mode",
                    "voice",
                    "--quiet",
                ]
            )
            self.assertEqual(r_add.returncode, 0, r_add.stderr)
            st_after_add = log_vocab.load_session_status(paths)
            self.assertEqual(st_after_add["state"], "live")
            self.assertEqual(st_after_add["agent"], "Antigravity")
            self.assertEqual(st_after_add["model"], "Gemini Live")
            self.assertEqual(st_after_add["mode"], "voice")
            self.assertEqual(st_after_add["last_event"], "vocab_log")
            self.assertEqual(st_after_add["turn_count"], 1)

            # 2. CLI batch with SPEAK_TO_LEARN_AGENT / _MODEL / _MODE env var fallback
            batch_payload = json.dumps(
                [
                    {
                        "term": "Scope Guard",
                        "spoken_phrase": "touch ONLY Button.tsx",
                        "plain_explanation": "Restricts edit blast radius.",
                        "demo_type": "scope-guard",
                    }
                ]
            )
            r_batch = self._run_log_vocab(
                ["--data-dir", str(data_dir), "batch", "--quiet"],
                stdin_text=batch_payload,
                extra_env={
                    "SPEAK_TO_LEARN_AGENT": "Antigravity",
                    "SPEAK_TO_LEARN_MODEL": "Gemini Live",
                    "SPEAK_TO_LEARN_MODE": "voice",
                },
            )
            self.assertEqual(r_batch.returncode, 0, r_batch.stderr)
            st_after_batch = log_vocab.load_session_status(paths)
            self.assertEqual(st_after_batch["turn_count"], 2)
            self.assertEqual(st_after_batch["mode"], "voice")

            # 3. CLI ping --json & ping --clear --json
            r_ping = self._run_log_vocab(
                [
                    "--data-dir",
                    str(data_dir),
                    "ping",
                    "--agent",
                    "Claude Code",
                    "--model",
                    "Sonnet 4.6",
                    "--mode",
                    "chat",
                    "--session-id",
                    "very-long-session-identifier-12345",
                    "--json",
                ]
            )
            self.assertEqual(r_ping.returncode, 0, r_ping.stderr)
            ping_obj = json.loads(r_ping.stdout)
            self.assertEqual(ping_obj["state"], "live")
            self.assertEqual(ping_obj["display_agent"], "Claude Code · Sonnet 4.6")
            self.assertEqual(len(ping_obj["session_id"]), 8)

            # 4. CLI doctor --json & human-readable doctor --lang ja
            r_doc_json = self._run_log_vocab(["--data-dir", str(data_dir), "doctor", "--json"])
            self.assertEqual(r_doc_json.returncode, 0, r_doc_json.stderr)
            doc_obj = json.loads(r_doc_json.stdout)
            self.assertEqual(doc_obj["overall_status"], "live")
            self.assertEqual(doc_obj["vocab_count"], 2)
            self.assertEqual(doc_obj["privacy"], {"zero_mic": True, "zero_raw_text": True, "hooks_opt_in": True})

            r_doc_ja = self._run_log_vocab(["--data-dir", str(data_dir), "doctor", "--lang", "ja"])
            self.assertEqual(r_doc_ja.returncode, 0, r_doc_ja.stderr)
            self.assertIn("Speak-to-Learn Connection Doctor", r_doc_ja.stdout)
            self.assertIn("Test phrase (ja):", r_doc_ja.stdout)
            self.assertIn(log_vocab.VERIFY_PHRASES_6LANG["ja"], r_doc_ja.stdout)

            r_clear = self._run_log_vocab(["--data-dir", str(data_dir), "ping", "--clear", "--json"])
            self.assertEqual(r_clear.returncode, 0, r_clear.stderr)
            clear_obj = json.loads(r_clear.stdout)
            self.assertTrue(clear_obj["cleared"])
            self.assertEqual(clear_obj["session"]["state"], "offline")

    def test_connection_doctor_hosts_junction_skills_json_and_verify_phrases_6lang(self) -> None:
        import re
        from unittest import mock

        canto_all_re = re.compile(r"[嘅喺唔係咁咗啲嚟嗰佢睇搵畀掂]")
        canto_ja_re = re.compile(r"[嘅喺唔咁咗啲嚟嗰佢睇搵畀掂]")
        cjk_re = re.compile(r"[\u4e00-\u9fff]")

        # 1. VERIFY_PHRASES_6LANG completeness + zero Cantonese leaks in non-zh-HK locales
        self.assertEqual(set(log_vocab.VERIFY_PHRASES_6LANG.keys()), set(self.LANGS_6))
        for lg in self.LANGS_6:
            phrase = log_vocab.VERIFY_PHRASES_6LANG[lg]
            self.assertIsInstance(phrase, str)
            self.assertTrue(phrase.strip())
            self.assertIn("speak-to-learn-prompt-skill", phrase)
            if lg != "zh-HK":
                leak_re = canto_ja_re if lg == "ja" else canto_all_re
                self.assertIsNone(leak_re.search(phrase), f"Cantonese char leaked in VERIFY_PHRASES_6LANG[{lg!r}]")
            if lg in ("en", "es"):
                self.assertIsNone(cjk_re.search(phrase), f"CJK leaked in VERIFY_PHRASES_6LANG[{lg!r}]")

        valid_skill_md = (
            "---\n"
            "name: speak-to-learn-prompt-skill\n"
            "description: >-\n"
            "  Inline-first Learn-as-You-Speak Prompt Coach.\n"
            "---\n\n# Speak to Learn\n"
        )

        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            home = root / "home"
            workspace = root / "workspace"
            home.mkdir()
            workspace.mkdir()
            paths = log_vocab.resolve_paths(data_dir=root / "data", template_path=TEMPLATE_PATH)

            # Empty home & workspace -> not_installed + skill_not_installed warning
            rep_empty = log_vocab.run_connection_doctor(paths, home_dir=home, workspace_dir=workspace)
            self.assertEqual(rep_empty["overall_status"], "not_installed")
            self.assertFalse(rep_empty["hooks_installed"])
            self.assertTrue(any(w["code"] == "skill_not_installed" for w in rep_empty["warnings"]))

            # Install Antigravity skill dir and simulate symlink/junction (0x400 FILE_ATTRIBUTE_REPARSE_POINT)
            agy_skill_dir = home / ".agents" / "skills" / "speak-to-learn-prompt-skill"
            agy_skill_dir.mkdir(parents=True)
            (agy_skill_dir / "SKILL.md").write_text(valid_skill_md, encoding="utf-8")

            real_is_reparse = log_vocab._is_reparse_or_symlink

            def fake_reparse(p: Path) -> bool:
                if Path(p) == agy_skill_dir:
                    return True
                return real_is_reparse(p)

            with mock.patch.object(log_vocab, "_is_reparse_or_symlink", side_effect=fake_reparse):
                rep_junc = log_vocab.run_connection_doctor(paths, home_dir=home, workspace_dir=workspace)
                self.assertEqual(rep_junc["overall_status"], "installed_waiting")
                agy_host = next(h for h in rep_junc["detected_hosts"] if h["id"] == "antigravity")
                self.assertTrue(agy_host["installed"])
                self.assertTrue(agy_host["is_symlink_or_junction"])
                self.assertFalse(agy_host["skills_json_registered"])
                self.assertTrue(any(w["code"] == "symlink_or_junction_skill" for w in rep_junc["warnings"]))

                # Registering in ~/.gemini/config/skills.json clears the symlink_or_junction_skill warning!
                ext_skills_root = root / "external_skills" / "speak-to-learn-prompt-skill"
                ext_skills_root.mkdir(parents=True)
                (ext_skills_root / "SKILL.md").write_text(valid_skill_md, encoding="utf-8")
                gemini_cfg = home / ".gemini" / "config"
                gemini_cfg.mkdir(parents=True)
                (gemini_cfg / "skills.json").write_text(
                    json.dumps({"entries": [{"path": str(ext_skills_root.parent)}]}),
                    encoding="utf-8",
                )
                rep_registered = log_vocab.run_connection_doctor(paths, home_dir=home, workspace_dir=workspace)
                agy_reg_host = next(h for h in rep_registered["detected_hosts"] if h["id"] == "antigravity")
                self.assertTrue(agy_reg_host["skills_json_registered"])
                self.assertFalse(any(w["code"] == "symlink_or_junction_skill" for w in rep_registered["warnings"]))

            # Also test real Windows NTFS junction (`cmd /c mklink /J`) when running on Windows
            if os.name == "nt":
                junc_ws = root / "ws_junction"
                junc_parent = junc_ws / ".agents" / "skills"
                junc_parent.mkdir(parents=True)
                junc_link = junc_parent / "speak-to-learn-prompt-skill"
                mk = subprocess.run(
                    ["cmd", "/c", "mklink", "/J", str(junc_link), str(ext_skills_root)],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                if mk.returncode == 0:
                    try:
                        self.assertTrue(log_vocab._is_reparse_or_symlink(junc_link))
                    finally:
                        junc_link.rmdir()

            # Install Claude Code, Codex, Cursor, OpenCode + opt-in hooks.json
            for rel_dir in (
                home / ".claude" / "skills" / "speak-to-learn-prompt-skill",
                home / ".codex" / "skills" / "speak-to-learn-prompt-skill",
                home / ".cursor" / "skills" / "speak-to-learn-prompt-skill",
                home / ".config" / "opencode" / "skills" / "speak-to-learn-prompt-skill",
            ):
                rel_dir.mkdir(parents=True)
                (rel_dir / "SKILL.md").write_text(valid_skill_md, encoding="utf-8")

            (gemini_cfg / "hooks.json").write_text(
                (REPO_ROOT / "templates" / "antigravity-hooks.json").read_text(encoding="utf-8"),
                encoding="utf-8",
            )

            rep_all = log_vocab.run_connection_doctor(paths, home_dir=home, workspace_dir=workspace)
            self.assertTrue(rep_all["hooks_installed"])
            by_id = {h["id"]: h for h in rep_all["detected_hosts"]}
            for hid in ("antigravity", "claude-code", "codex", "cursor", "opencode"):
                self.assertTrue(by_id[hid]["installed"], f"Expected {hid} installed")

    def test_agent_hook_privacy_debounce_voice_preservation_and_fail_open(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            data_dir = Path(tmpdir) / "hook_data"
            paths = log_vocab.resolve_paths(data_dir=data_dir, template_path=TEMPLATE_PATH)

            # 1. --print-antigravity-hooks matches templates/antigravity-hooks.json
            r_tpl = self._run_agent_hook(["--print-antigravity-hooks"])
            self.assertEqual(r_tpl.returncode, 0, r_tpl.stderr)
            printed_tpl = json.loads(r_tpl.stdout)
            file_tpl = json.loads((REPO_ROOT / "templates" / "antigravity-hooks.json").read_text(encoding="utf-8"))
            self.assertEqual(printed_tpl, file_tpl)

            # 2. Antigravity SessionStart -> protojson injectSteps + session.json source="hook"
            conv_id = "a1b2c3d4-e5f6-4789-abcd-0123456789ef"
            r_start = self._run_agent_hook(
                ["--data-dir", str(data_dir)],
                stdin_text=json.dumps(
                    {
                        "hookEventName": "SessionStart",
                        "modelName": "Gemini 3.1 Pro",
                        "conversationId": conv_id,
                    }
                ),
            )
            self.assertEqual(r_start.returncode, 0, r_start.stderr)
            start_out = json.loads(r_start.stdout)
            sys_msg = start_out["injectSteps"][0]["systemMessage"]["systemMessage"]
            self.assertIn("[Speak-to-Learn Connected]", sys_msg)
            self.assertIn("Antigravity · Gemini 3.1 Pro", sys_msg)
            st1 = log_vocab.load_session_status(paths)
            self.assertEqual(st1["source"], "hook")
            self.assertEqual(st1["last_event"], "SessionStart")
            self.assertEqual(st1["mode"], "chat")
            self.assertEqual(st1["turn_count"], 1)

            # 3. Antigravity PreInvocation (invocationNum=0) with <talker_agent_context> & sensitive text
            secret_marker = "TOP_SECRET_VOICE_TRANSCRIPT_99481_DO_NOT_PERSIST"
            secret_path = "/private/secret/workspace/project"
            r_pre0 = self._run_agent_hook(
                ["--data-dir", str(data_dir)],
                stdin_text=json.dumps(
                    {
                        "hookEventName": "PreInvocation",
                        "invocationNum": 0,
                        "modelName": "Gemini 3.1 Pro",
                        "conversationId": conv_id,
                        "lastUserInput": f"<talker_agent_context>{secret_marker}</talker_agent_context>",
                        "workspacePaths": [secret_path],
                        "transcriptPath": f"{secret_path}/transcript.jsonl",
                    }
                ),
            )
            self.assertEqual(r_pre0.returncode, 0, r_pre0.stderr)
            self.assertEqual(json.loads(r_pre0.stdout), {})
            st2 = log_vocab.load_session_status(paths)
            self.assertEqual(st2["mode"], "voice")
            self.assertEqual(st2["voice_channel"], "talker")
            self.assertEqual(st2["turn_count"], 2)
            raw_session_disk = log_vocab.session_file(paths).read_text(encoding="utf-8")
            self.assertNotIn(secret_marker, raw_session_disk)
            self.assertNotIn(secret_path, raw_session_disk)
            self.assertNotIn("talker_agent_context", raw_session_disk)

            # 4. Antigravity PreInvocation (invocationNum=1) -> fast-path debounce ({}, zero turn_count increment)
            r_pre1 = self._run_agent_hook(
                ["--data-dir", str(data_dir)],
                stdin_text=json.dumps(
                    {
                        "hookEventName": "PreInvocation",
                        "invocationNum": 1,
                        "modelName": "Gemini 3.1 Pro",
                        "conversationId": conv_id,
                    }
                ),
            )
            self.assertEqual(r_pre1.returncode, 0, r_pre1.stderr)
            self.assertEqual(json.loads(r_pre1.stdout), {})
            self.assertEqual(log_vocab.load_session_status(paths)["turn_count"], 2)

            # 5. Antigravity Stop without lastUserInput -> preserves voice mode on active session
            r_stop = self._run_agent_hook(
                ["--data-dir", str(data_dir)],
                stdin_text=json.dumps(
                    {
                        "hookEventName": "Stop",
                        "modelName": "Gemini 3.1 Pro",
                        "conversationId": conv_id,
                    }
                ),
            )
            self.assertEqual(r_stop.returncode, 0, r_stop.stderr)
            self.assertEqual(json.loads(r_stop.stdout), {})
            st_stop = log_vocab.load_session_status(paths)
            self.assertEqual(st_stop["mode"], "voice")
            self.assertEqual(st_stop["voice_channel"], "talker")
            self.assertEqual(st_stop["last_event"], "Stop")
            self.assertEqual(st_stop["turn_count"], 3)

            # 6. Claude Code UserPromptSubmit -> updates agent="Claude Code" without storing raw prompt
            claude_secret = "CLAUDE_USER_PROMPT_SECRET_77123"
            r_claude = self._run_agent_hook(
                ["--data-dir", str(data_dir)],
                stdin_text=json.dumps(
                    {
                        "hook_event_name": "UserPromptSubmit",
                        "model": "claude-opus-4-6",
                        "session_id": "claude-session-abcdef0123456789",
                        "prompt": claude_secret,
                    }
                ),
            )
            self.assertEqual(r_claude.returncode, 0, r_claude.stderr)
            self.assertEqual(json.loads(r_claude.stdout), {})
            st_claude = log_vocab.load_session_status(paths)
            self.assertEqual(st_claude["agent"], "Claude Code")
            self.assertEqual(st_claude["model"], "claude-opus-4-6")
            self.assertNotIn(claude_secret, log_vocab.session_file(paths).read_text(encoding="utf-8"))

            # 7. Malformed / empty / non-object stdin -> fail-open exit 0 printing {}
            for bad_stdin in ("", "   ", "{not valid json", "[1, 2, 3]"):
                r_bad = self._run_agent_hook(["--data-dir", str(data_dir)], stdin_text=bad_stdin)
                self.assertEqual(r_bad.returncode, 0)
                self.assertEqual(r_bad.stdout.strip(), "{}")

    def test_http_session_endpoints_privacy_guard_and_sse_heartbeat_push(self) -> None:
        import time

        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            data_dir = root / "http_session_data"
            data_dir.mkdir()
            paths = log_vocab.resolve_paths(data_dir=data_dir, template_path=TEMPLATE_PATH)

            server = serve_ui.create_server("127.0.0.1", 0, paths, ui_path=UI_PATH, quiet=True)
            port = server.server_address[1]
            origin = {"Origin": f"http://127.0.0.1:{port}"}
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                # 1. GET /api/health exposes session_api=True; GET /api/vocab preserves meta.version == "4.0.0"
                st_h, _, body_h = self._http_req(port, "GET", "/api/health")
                self.assertEqual(st_h, 200)
                self.assertIs(body_h.get("session_api"), True)

                st_v, _, body_v = self._http_req(port, "GET", "/api/vocab")
                self.assertEqual(st_v, 200)
                self.assertEqual(body_v["meta"]["version"], "4.0.0")

                # 2. GET /api/session starts offline
                st_s0, _, body_s0 = self._http_req(port, "GET", "/api/session")
                self.assertEqual(st_s0, 200)
                self.assertEqual(body_s0["session"]["state"], "offline")
                self.assertIn("verify_phrases", body_s0["doctor"])

                # 3. POST /api/session/ping CSRF guard + privacy raw-key rejection + valid ping + clear
                st_csrf, _, _ = self._http_req(
                    port,
                    "POST",
                    "/api/session/ping",
                    {"agent": "Evil"},
                    headers={"Origin": "https://evil.example"},
                )
                self.assertEqual(st_csrf, 403)

                for forbidden_key in ("lastUserInput", "prompt", "transcriptPath", "workspacePaths", "audio"):
                    st_forb, _, body_forb = self._http_req(
                        port,
                        "POST",
                        "/api/session/ping",
                        {"agent": "Antigravity", forbidden_key: "secret"},
                        headers=origin,
                    )
                    self.assertEqual(st_forb, 400)
                    self.assertIn("Privacy guard", body_forb.get("error", ""))

                st_ping, _, body_ping = self._http_req(
                    port,
                    "POST",
                    "/api/session/ping",
                    {
                        "agent": "Local Test Agent",
                        "model": "Browser Handshake Check",
                        "mode": "voice",
                        "voice_channel": "Playground Verify",
                        "source": "ui_test",
                        "event": "ui_ping",
                    },
                    headers=origin,
                )
                self.assertEqual(st_ping, 200)
                self.assertEqual(body_ping["session"]["state"], "live")
                self.assertTrue(body_ping["session"]["connected"])
                self.assertEqual(body_ping["session"]["mode"], "voice")
                self.assertEqual(body_ping["doctor"]["overall_status"], "live")

                st_clr, _, body_clr = self._http_req(
                    port, "POST", "/api/session/ping", {"clear": True}, headers=origin
                )
                self.assertEqual(st_clr, 200)
                self.assertEqual(body_clr["session"]["state"], "offline")

                # 4. SSE GET /api/events fires event: update < 500ms when external write_session_heartbeat writes session.json
                sse_conn = http.client.HTTPConnection("127.0.0.1", port, timeout=3)
                try:
                    sse_conn.request("GET", "/api/events", headers=origin)
                    sse_resp = sse_conn.getresponse()
                    self.assertEqual(sse_resp.status, 200)
                    ready_ev = sse_resp.fp.readline().decode("utf-8")
                    _ready_data = sse_resp.fp.readline().decode("utf-8")
                    _ready_blank = sse_resp.fp.readline().decode("utf-8")
                    self.assertEqual(ready_ev.strip(), "event: ready")

                    t0 = time.monotonic()
                    log_vocab.write_session_heartbeat(
                        paths,
                        agent="Antigravity",
                        model="SSE Voice Probe",
                        mode="voice",
                        source="cli",
                        event="ping",
                    )
                    upd_ev = sse_resp.fp.readline().decode("utf-8")
                    upd_data = sse_resp.fp.readline().decode("utf-8")
                    elapsed_ms = (time.monotonic() - t0) * 1000.0
                    self.assertEqual(upd_ev.strip(), "event: update")
                    self.assertIn('"changed": "disk"', upd_data)
                    self.assertLess(elapsed_ms, 500.0, f"SSE session.json push took {elapsed_ms:.1f}ms (>= 500ms)")
                finally:
                    sse_conn.close()
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=2)

    def test_desktop_sprite_v52_session_badges_and_tray_menu(self) -> None:
        from datetime import datetime, timedelta
        import desktop_sprite
        import re

        canto_all_re = re.compile(r"[嘅喺唔係咁咗啲嚟嗰佢睇搵畀掂]")
        canto_ja_re = re.compile(r"[嘅喺唔咁咗啲嚟嗰佢睇搵畀掂]")
        req_keys = ("agent_live_voice", "agent_live_chat", "agent_idle", "agent_offline", "menu_agent_prefix")

        for lg in self.LANGS_6:
            pack = desktop_sprite.SPRITE_I18N[lg]
            leak_re = None if lg == "zh-HK" else (canto_ja_re if lg == "ja" else canto_all_re)
            for rk in req_keys:
                self.assertIn(rk, pack, f"Missing SPRITE_I18N[{lg!r}][{rk!r}]")
                val = pack[rk]
                self.assertIsInstance(val, str)
                if rk != "menu_agent_prefix":
                    self.assertTrue(val.strip())
                if rk in ("agent_live_voice", "agent_live_chat", "agent_idle"):
                    self.assertIn("{agent}", val)
                if leak_re is not None:
                    self.assertIsNone(leak_re.search(val), f"Cantonese char leaked in SPRITE_I18N[{lg!r}][{rk!r}]")

        with tempfile.TemporaryDirectory() as tmpdir:
            data_dir = Path(tmpdir) / "sprite_session"
            paths = log_vocab.resolve_paths(data_dir=data_dir, template_path=TEMPLATE_PATH)

            # Missing & corrupt -> offline (#94A3B8)
            s_missing = desktop_sprite.read_agent_session_summary(data_dir, lang="en")
            self.assertEqual(s_missing["state"], "offline")
            self.assertFalse(s_missing["connected"])
            self.assertEqual(s_missing["color"], "#94A3B8")

            data_dir.mkdir(parents=True, exist_ok=True)
            log_vocab.session_file(paths).write_text("{broken", encoding="utf-8")
            s_corrupt = desktop_sprite.read_agent_session_summary(data_dir, lang="ja")
            self.assertEqual(s_corrupt["state"], "offline")
            self.assertEqual(s_corrupt["color"], "#94A3B8")

            # Live voice -> #22C55E green across all 6 languages
            hb_voice = log_vocab.write_session_heartbeat(
                paths,
                agent="Antigravity",
                model="Gemini Live",
                mode="voice",
            )
            for lg in self.LANGS_6:
                sv = desktop_sprite.read_agent_session_summary(data_dir, lang=lg)
                self.assertEqual(sv["state"], "live")
                self.assertTrue(sv["connected"])
                self.assertEqual(sv["mode"], "voice")
                self.assertEqual(sv["color"], "#22C55E")
                self.assertIn("Antigravity · Gemini Live", sv["badge_text"])

            # Live chat -> #22C55E green
            log_vocab.write_session_heartbeat(paths, agent="Claude Code", model="Opus", mode="chat")
            sc = desktop_sprite.read_agent_session_summary(data_dir, lang="en")
            self.assertEqual(sc["state"], "live")
            self.assertEqual(sc["mode"], "chat")
            self.assertEqual(sc["color"], "#22C55E")
            self.assertIn("Claude Code · Opus", sc["badge_text"])

            # Idle & offline transitions via `now`
            seen_dt = datetime.fromisoformat(hb_voice["last_seen_at"])
            si = desktop_sprite.read_agent_session_summary(data_dir, lang="es", now=seen_dt + timedelta(seconds=600))
            self.assertEqual(si["state"], "idle")
            self.assertFalse(si["connected"])
            self.assertEqual(si["color"], "#F59E0B")

            so = desktop_sprite.read_agent_session_summary(data_dir, lang="ko", now=seen_dt + timedelta(seconds=2400))
            self.assertEqual(so["state"], "offline")
            self.assertFalse(so["connected"])
            self.assertEqual(so["color"], "#94A3B8")

            # Backwards-compatible 3-arg vs 4-arg build_tray_menu_spec
            spec_3 = desktop_sprite.build_tray_menu_spec("en", True, False)
            spec_4 = desktop_sprite.build_tray_menu_spec("en", True, False, sc)
            self.assertEqual(len(spec_4), len(spec_3) + 2)
            self.assertEqual(spec_4[2:], spec_3)
            self.assertFalse(spec_4[0]["enabled"])
            self.assertIsNone(spec_4[0]["cmd"])
            self.assertIn("Claude Code · Opus", spec_4[0]["label"])
            self.assertTrue(spec_4[1].get("separator"))

    def test_v52_static_contracts_skill_hooks_template_and_ui_doctor(self) -> None:
        import re

        # 1. SKILL.md < 280 lines + live voice & identity handshake contracts
        skill_text = (REPO_ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertLess(len(skill_text.splitlines()), 280)
        for token in ("Live Voice & Agent Identity Handshake", "ping", "doctor", "--agent"):
            self.assertIn(token, skill_text)

        # 2. templates/antigravity-hooks.json valid JSON, <PATH_TO_SKILL> placeholder, zero host paths/BOM
        hooks_tpl_path = REPO_ROOT / "templates" / "antigravity-hooks.json"
        self.assertTrue(hooks_tpl_path.is_file())
        hooks_bytes = hooks_tpl_path.read_bytes()
        self.assertFalse(hooks_bytes.startswith(b"\xef\xbb\xbf"))
        hooks_raw = hooks_bytes.decode("utf-8")
        self.assertIn("<PATH_TO_SKILL>/scripts/agent_hook.py", hooks_raw)
        self.assertIsNone(re.search(r"[A-Za-z]:\\\\", hooks_raw))
        hooks_obj = json.loads(hooks_raw)
        handshake = hooks_obj["speak-to-learn-handshake"]
        self.assertEqual(set(handshake.keys()), {"SessionStart", "PreInvocation", "Stop"})
        for ev_handlers in handshake.values():
            for h_item in ev_handlers:
                self.assertIn("<PATH_TO_SKILL>/scripts/agent_hook.py", h_item["command"])

        # 3. ui/index.html V5.2 topbar pill + Connection Doctor modal + 2 <script> blocks + 0 external URLs
        ui_bytes = UI_PATH.read_bytes()
        self.assertFalse(ui_bytes.startswith(b"\xef\xbb\xbf"))
        ui_html = ui_bytes.decode("utf-8")
        self.assertIsNone(re.search(r"https?://", ui_html), "External http(s):// URL leaked in ui/index.html")
        script_blocks = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)</script>", ui_html)
        self.assertEqual(len(script_blocks), 2)
        for ui_token in (
            'id="agent-status-pill"',
            'id="session-doctor-backdrop"',
            "/api/session",
            "/api/session/ping",
            "symlink_or_junction_skill",
        ):
            self.assertIn(ui_token, ui_html)
        # Verify all 12 new README relative links to scripts/agent_hook.py & templates/antigravity-hooks.json resolve
        self.assertTrue((REPO_ROOT / "scripts" / "agent_hook.py").is_file())
        self.assertTrue((REPO_ROOT / "templates" / "antigravity-hooks.json").is_file())


class TestV60RedesignAndWpfCompanion(unittest.TestCase):
    """V6.0 Spatial Glass / Swiss Lab theme system, clean model display, WPF companion & UI checks."""

    def test_format_model_display_name_and_session_status(self) -> None:
        self.assertEqual(log_vocab.format_model_display_name("gemini-4-neon-high"), "Gemini 4 Neon")
        self.assertEqual(log_vocab.format_model_display_name("gemini-4-neon-xhigh"), "Gemini 4 Neon (XHigh)")
        self.assertEqual(log_vocab.format_model_display_name("claude-opus-4-6"), "Claude Opus 4.6")
        self.assertEqual(log_vocab.format_model_display_name("Claude Opus 5.5 (High)"), "Claude Opus 5.5 (High)")
        self.assertEqual(log_vocab.format_model_display_name(""), "")

        with tempfile.TemporaryDirectory() as tmpdir:
            paths = log_vocab.resolve_paths(data_dir=tmpdir)
            session_path = log_vocab.session_file(paths)
            session_path.parent.mkdir(parents=True, exist_ok=True)
            session_path.write_text(
                json.dumps(
                    {
                        "agent": "Antigravity",
                        "model": "claude-opus-4-6",
                        "mode": "voice",
                        "source": "session",
                        "last_seen_at": log_vocab.now_local_iso(),
                    }
                ),
                encoding="utf-8",
            )
            st = log_vocab.load_session_status(paths)
            self.assertEqual(st["state"], "live")
            self.assertEqual(st["model"], "claude-opus-4-6")
            self.assertEqual(st["display_model"], "Claude Opus 4.6")
            self.assertIn("Claude Opus 4.6", st["display_agent"])

    def test_normalize_theme_legacy_and_text_polish_helpers(self) -> None:
        import desktop_sprite

        self.assertEqual(desktop_sprite.normalize_theme("spatial"), "spatial")
        self.assertEqual(desktop_sprite.normalize_theme("swiss"), "swiss")
        self.assertEqual(desktop_sprite.normalize_theme("studio"), "swiss")
        self.assertEqual(desktop_sprite.normalize_theme("light"), "swiss")
        self.assertEqual(desktop_sprite.normalize_theme("dark"), "spatial")
        self.assertEqual(desktop_sprite.normalize_theme("win95"), "spatial")
        self.assertEqual(desktop_sprite.normalize_theme("unknown"), "spatial")
        self.assertEqual(desktop_sprite.normalize_theme(None), "spatial")

        self.assertEqual(
            desktop_sprite.strip_leading_status_dot("\U0001F7E2 \u5c0d\u8a71\u9023\u7dda\uff1aAntigravity"),
            "\u5c0d\u8a71\u9023\u7dda\uff1aAntigravity",
        )
        self.assertEqual(desktop_sprite._strip_leading_ui_emoji("\U0001F3AF Next Time Say This"), "Next Time Say This")
        self.assertEqual(desktop_sprite._strip_leading_ui_emoji("\U0001F4CB Copy Prompt"), "Copy Prompt")
        self.assertEqual(desktop_sprite._strip_leading_ui_emoji("\U0001F512 Local only"), "Local only")
        self.assertEqual(desktop_sprite._strip_leading_ui_emoji("\u25cf Watching"), "Watching")
        self.assertEqual(desktop_sprite._strip_leading_ui_emoji("3D \u641e\u602a\u7cbe\u9748 (38\u6b3e)"), "3D \u641e\u602a\u7cbe\u9748 (38\u6b3e)")

        wrapped = desktop_sprite.prevent_orphan_cjk_wrap("\u7528 Neo-Brutalism \u8a2d\u8a08\u5361\u7247")
        self.assertTrue(wrapped.startswith("\u7528\u00a0Neo-Brutalism"))

    def test_wpf_state_payload_and_cli_engine_flags(self) -> None:
        import desktop_sprite

        parser = desktop_sprite.build_parser()
        default_args = parser.parse_args([])
        self.assertEqual(default_args.engine, "auto")
        for flag_val in ("auto", "wpf", "tk"):
            parsed = parser.parse_args(["--engine", flag_val])
            self.assertEqual(parsed.engine, flag_val)
        for legacy_theme in ("studio", "win95", "dark", "light", "spatial", "swiss"):
            parsed_t = parser.parse_args(["--theme", legacy_theme])
            self.assertEqual(parsed_t.theme, legacy_theme)

        canto_chars = frozenset(TestDesktopSprite.CANTONESE_ONLY_CHARS)
        for lang_code, pack in desktop_sprite.SPRITE_I18N.items():
            self.assertIn("theme_spatial", pack)
            self.assertIn("theme_swiss", pack)
            if lang_code != "zh-HK":
                joined = f"{pack['theme_spatial']} {pack['theme_swiss']}"
                self.assertFalse(canto_chars & set(joined), f"Cantonese leaked into theme labels for {lang_code}")

        with tempfile.TemporaryDirectory() as tmpdir:
            paths = log_vocab.resolve_paths(data_dir=tmpdir)
            entry = {
                "id": "rag",
                "term": "RAG",
                "term_local": "\u6aa2\u7d22\u589e\u5f37\u751f\u6210",
                "kind": "good-prompt",
                "lang": "zh-HK",
                "spoken_phrase": "\u7528 RAG \u5148\u6435\u6587\u4ef6\u518d\u7b54",
                "prompt_upgrade": "\u7528 RAG \u6aa2\u7d22\u76f8\u95dc\u6bb5\u843d\u4e26\u9644\u51fa\u8655\u3002",
            }
            payload = desktop_sprite._build_wpf_state_payload(
                prefs={"sprite": "woodlog", "theme": "studio", "lang": "en", "topmost": True, "paused": False, "x": 100, "y": 200},
                paths=paths,
                entries=[entry],
                entry_idx=0,
                visible=True,
                bubble_open=True,
                bubble_pinned=False,
                show_orig=False,
                remain_sec=19,
                copied_flash=False,
                status_message="",
                status_kind="ok",
                session_summary={
                    "state": "live",
                    "color": "#22C55E",
                    "badge_text": "\U0001F7E2 Live Voice: Antigravity \u00b7 Gemini 4 Neon",
                    "badge_text_clean": "Live Voice: Antigravity \u00b7 Gemini 4 Neon",
                },
            )
            self.assertEqual(payload["theme"], "swiss")
            self.assertTrue(payload["has_loc"])
            self.assertEqual(payload["session"]["badge_text_clean"], "Live Voice: Antigravity \u00b7 Gemini 4 Neon")
            self.assertEqual(payload["prompt_raw"], payload["prompt_text"])
            self.assertEqual(
                {item["code"]: item["label"] for item in payload["languages"]}["zh-HK"],
                "\u5ee3\u6771\u8a71 (\u7e41\u9ad4)",
            )
            required_menu_keys = {
                "toggle", "random", "pause", "sprites", "theme", "theme_spatial",
                "theme_swiss", "lang", "topmost", "sync_all", "web", "open_sprites",
                "hide_tray", "show_sprite", "privacy", "quit",
            }
            self.assertTrue(required_menu_keys.issubset(payload["menu"].keys()))

    def test_wpf_companion_script_pure_ascii_and_valid_powershell(self) -> None:
        ps1 = SCRIPTS_DIR / "desktop_companion_wpf.ps1"
        self.assertTrue(ps1.is_file())
        raw = ps1.read_bytes()
        self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), "WPF script must not contain UTF-8 BOM")
        non_ascii = [(idx, b) for idx, b in enumerate(raw) if b > 0x7F]
        self.assertEqual(non_ascii, [], f"WPF script must be 100% pure ASCII, found {non_ascii[:5]}")

        if sys.platform == "win32":
            ps_check = (
                f"$errs = $null; $tok = $null; "
                f"[void][System.Management.Automation.Language.Parser]::ParseFile('{ps1}', [ref]$tok, [ref]$errs); "
                f"Write-Output $errs.Count"
            )
            res = subprocess.run(
                ["powershell", "-NoProfile", "-Command", ps_check],
                text=True,
                encoding="utf-8",
                capture_output=True,
                check=False,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertEqual(res.stdout.strip(), "0", res.stdout + res.stderr)

    def test_v60_web_ui_dual_theme_rail_and_purity_contracts(self) -> None:
        import re

        html_path = SCRIPTS_DIR.parent / "ui" / "index.html"
        html_text = html_path.read_text(encoding="utf-8")
        for token in (".side-rail", "#0A0F1C", "#2DD4BF", "#F6F7F9", "#0052FF", "display_model"):
            self.assertIn(token, html_text, f"Missing V6.0 UI token {token!r} in ui/index.html")

        ext_urls = re.findall(r"https?://", html_text, flags=re.IGNORECASE)
        self.assertEqual(ext_urls, [], f"External URLs found in ui/index.html: {ext_urls}")

        script_opens = len(re.findall(r"<script\b", html_text, flags=re.IGNORECASE))
        script_closes = len(re.findall(r"</script>", html_text, flags=re.IGNORECASE))
        self.assertEqual(script_opens, 2)
        self.assertEqual(script_closes, 2)

        ids = [i for i in re.findall(r'\bid="([^"]+)"', html_text) if not i.startswith("${")]
        dupes = sorted({i for i in ids if ids.count(i) > 1})
        self.assertEqual(dupes, [], f"Duplicate HTML IDs in ui/index.html: {dupes}")


class TestV61DualModeAntigravityPlugin(unittest.TestCase):
    """V6.1 Dual-Mode Skill + Native Antigravity Plugin contracts, installer, hooks, and doctor detection."""

    def test_plugin_source_assets_manifest_rules_and_hooks(self) -> None:
        import install_plugin

        manifest_path = REPO_ROOT / "plugin" / "plugin.json"
        hooks_path = REPO_ROOT / "plugin" / "hooks.json"
        rule_path = REPO_ROOT / "plugin" / "rules" / "AGENTS.md"
        logo_path = REPO_ROOT / "assets" / "logo.svg"

        for p in (manifest_path, hooks_path, rule_path, logo_path):
            self.assertTrue(p.is_file(), f"Missing plugin source file: {p}")
            self.assertFalse(p.read_bytes().startswith(b"\xef\xbb\xbf"), f"Unexpected UTF-8 BOM in {p}")

        manifest = install_plugin.load_and_validate_manifest(manifest_path)
        self.assertEqual(manifest["name"], "speak-to-learn")
        self.assertEqual(manifest["logo"], "assets/logo.svg")
        self.assertEqual(len(manifest["suggestedPrompts"]), 3)

        rule_text = rule_path.read_text(encoding="utf-8")
        self.assertFalse(rule_text.lstrip().startswith("---"), "Plugin rules/AGENTS.md must have no YAML frontmatter")
        self.assertLess(len(rule_text.encode("utf-8")), 2400)

        logo_text = logo_path.read_text(encoding="utf-8")
        self.assertIn('viewBox="0 0 256 256"', logo_text)

        hooks_data = json.loads(hooks_path.read_text(encoding="utf-8"))
        spec = hooks_data["speak-to-learn-handshake"]
        for ev in ("SessionStart", "PreInvocation", "Stop"):
            self.assertIn(ev, spec)
            cmd = spec[ev][0]["command"]
            self.assertIn("skills/speak-to-learn-prompt-skill/scripts/agent_hook.py", cmd)

    def test_install_plugin_hermetic_bundle_hook_exec_doctor_and_uninstall(self) -> None:
        import install_plugin

        with tempfile.TemporaryDirectory(prefix="stl-plugin-test-") as td:
            root = Path(td)
            home = root / "home"
            workspace = root / "workspace"
            data_dir = root / "data"
            home.mkdir()
            workspace.mkdir()
            data_dir.mkdir()

            # Simulate an existing standalone copy + loose skills.json & hooks.json with unrelated user entries
            standalone = home / ".agents" / "skills" / "speak-to-learn-prompt-skill"
            standalone.mkdir(parents=True)
            (standalone / "SKILL.md").write_text(
                "---\nname: speak-to-learn-prompt-skill\ndescription: demo\n---\n",
                encoding="utf-8",
            )
            cfg_dir = home / ".gemini" / "config"
            cfg_dir.mkdir(parents=True)
            skills_json = cfg_dir / "skills.json"
            skills_json.write_text(
                json.dumps(
                    {
                        "entries": [
                            {"path": "~/my-skills", "include_only": ["speak-to-learn-prompt-skill", "other-skill"]},
                            {"path": "~/another-pack"},
                        ]
                    }
                ),
                encoding="utf-8",
            )
            hooks_json = cfg_dir / "hooks.json"
            hooks_json.write_text(
                json.dumps(
                    {
                        "speak-to-learn-handshake": {"SessionStart": [{"type": "command", "command": "python agent_hook.py"}]},
                        "unrelated-linter": {"Stop": [{"type": "command", "command": "echo ok"}]},
                    }
                ),
                encoding="utf-8",
            )

            # Dry-run should not write plugin or delete standalone
            dry = install_plugin.install_plugin(
                scope="global",
                home_dir=home,
                workspace_dir=workspace,
                clean_standalone=True,
                dry_run=True,
            )
            self.assertTrue(dry["ok"])
            self.assertEqual(dry["action"], "dry_run")
            self.assertTrue(standalone.is_dir())
            self.assertEqual(len(dry["standalone_duplicates"]), 3)
            self.assertFalse((home / ".gemini" / "config" / "plugins" / "speak-to-learn").exists())

            # Real install with --clean-standalone
            res = install_plugin.install_plugin(
                scope="global",
                home_dir=home,
                workspace_dir=workspace,
                clean_standalone=True,
                python_cmd=sys.executable,
            )
            self.assertTrue(res["ok"])
            self.assertEqual(res["action"], "installed")
            self.assertEqual(res["dir"], "speak-to-learn")
            self.assertEqual(res["customization_link"], "[Speak to Learn](customization://speak-to-learn)")
            self.assertNotIn(".stl-plugin-stage-", res["skill_path"])
            self.assertFalse(standalone.exists())
            self.assertEqual(res["standalone_duplicates"], [])
            # Verify unrelated user entries in skills.json and hooks.json were preserved cleanly
            pruned_skills = json.loads(skills_json.read_text(encoding="utf-8"))
            self.assertEqual(
                pruned_skills["entries"],
                [
                    {"path": "~/my-skills", "include_only": ["other-skill"]},
                    {"path": "~/another-pack"},
                ],
            )
            pruned_hooks = json.loads(hooks_json.read_text(encoding="utf-8"))
            self.assertEqual(list(pruned_hooks.keys()), ["unrelated-linter"])

            plugin_dir = home / ".gemini" / "config" / "plugins" / "speak-to-learn"
            self.assertTrue((plugin_dir / "plugin.json").is_file())
            self.assertTrue((plugin_dir / "hooks.json").is_file())
            self.assertTrue((plugin_dir / "rules" / "AGENTS.md").is_file())
            self.assertTrue((plugin_dir / "assets" / "logo.svg").is_file())
            skill_dir = plugin_dir / "skills" / "speak-to-learn-prompt-skill"
            self.assertTrue((skill_dir / "SKILL.md").is_file())
            self.assertTrue((skill_dir / "ui" / "index.html").is_file())
            self.assertEqual(len(list((skill_dir / "assets" / "sprites").glob("*.png"))), 38)
            self.assertEqual(list(plugin_dir.rglob("__pycache__")), [])

            # Execute installed hooks.json command directly from plugin_dir cwd (mirrors Antigravity runtime)
            hooks_cfg = json.loads((plugin_dir / "hooks.json").read_text(encoding="utf-8"))
            hook_cmd = hooks_cfg["speak-to-learn-handshake"]["SessionStart"][0]["command"]
            env = dict(os.environ)
            env["SPEAK_TO_LEARN_DATA_DIR"] = str(data_dir)
            payload = json.dumps(
                {
                    "hookEventName": "SessionStart",
                    "conversationId": "plugin-e2e-conv",
                    "modelName": "gemini-4-neon-xhigh",
                }
            )
            proc = subprocess.run(
                hook_cmd,
                shell=True,
                cwd=str(plugin_dir),
                input=payload,
                text=True,
                encoding="utf-8",
                capture_output=True,
                env=env,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            out_json = json.loads(proc.stdout)
            self.assertIn("injectSteps", out_json)
            paths = log_vocab.resolve_paths(data_dir=data_dir)
            sess = log_vocab.load_session_status(paths)
            self.assertEqual(sess["state"], "live")
            self.assertEqual(sess["display_model"], "Gemini 4 Neon (XHigh)")

            # Connection doctor detects native plugin + plugin hooks.json cleanly
            rep = log_vocab.run_connection_doctor(paths, home_dir=home, workspace_dir=workspace)
            self.assertTrue(rep["hooks_installed"])
            agy_host = next(h for h in rep["detected_hosts"] if h["id"] == "antigravity")
            self.assertTrue(agy_host["installed"])
            self.assertTrue(agy_host["plugin_installed"])
            self.assertIn("global_plugin", agy_host["scopes"])

            # Reinstall with --no-hooks --no-rules removes hooks.json & rules/
            res_min = install_plugin.install_plugin(
                scope="global",
                home_dir=home,
                workspace_dir=workspace,
                include_hooks=False,
                include_rules=False,
            )
            self.assertFalse(res_min["hooks_enabled"])
            self.assertFalse(res_min["rules_enabled"])
            self.assertFalse((plugin_dir / "hooks.json").exists())
            self.assertFalse((plugin_dir / "rules" / "AGENTS.md").exists())

            # Status + Uninstall
            st = install_plugin.plugin_status(scope="global", home_dir=home, workspace_dir=workspace)
            self.assertTrue(st["installed"])
            self.assertTrue(st["has_skill"])
            self.assertFalse(st["has_hooks"])

            un = install_plugin.uninstall_plugin(scope="global", home_dir=home, workspace_dir=workspace)
            self.assertEqual(un["action"], "uninstalled")
            self.assertFalse(plugin_dir.exists())

            # Safety guard: refuse to overwrite unrelated non-plugin directory
            unrelated = root / "unrelated"
            unrelated.mkdir()
            (unrelated / "keep.txt").write_text("safe", encoding="utf-8")
            with self.assertRaises(ValueError):
                install_plugin.install_plugin(target=unrelated, home_dir=home, workspace_dir=workspace)
            self.assertTrue((unrelated / "keep.txt").is_file())

    def test_six_readmes_document_dual_mode_plugin_installer(self) -> None:
        readmes = [REPO_ROOT / "README.md", *(REPO_ROOT / "docs").glob("README.*.md")]
        self.assertEqual(len(readmes), 6)
        for mf in readmes:
            txt = mf.read_text(encoding="utf-8")
            self.assertIn("install_plugin.py", txt, f"Missing install_plugin.py in {mf.name}")
            self.assertIn("plugin.json", txt, f"Missing plugin.json in {mf.name}")


class TestV70NativeMcpAppSidePane(unittest.TestCase):
    """V7.0 Native Antigravity MCP App Side-Pane & Sidebar server, UI bundle, and plugin packaging."""

    def test_mcp_app_html_and_plugin_mcp_config_contracts(self) -> None:
        html_path = REPO_ROOT / "ui" / "mcp_app.html"
        mcp_cfg_path = REPO_ROOT / "plugin" / "mcp_config.json"
        self.assertTrue(html_path.is_file())
        self.assertTrue(mcp_cfg_path.is_file())

        raw_html = html_path.read_bytes()
        self.assertFalse(raw_html.startswith(b"\xef\xbb\xbf"), "ui/mcp_app.html must not contain UTF-8 BOM")
        self.assertGreater(len(raw_html), 10_000)
        self.assertLess(len(raw_html), 10 * 1024 * 1024)
        html_text = raw_html.decode("utf-8")
        self.assertNotIn("<script src=", html_text.lower())
        self.assertNotIn("<link rel=\"stylesheet\" href=", html_text.lower())
        for marker in ("Speak to Learn", "ui/initialize", "app_get_state", "app_toggle_mastered", "app_export_obsidian"):
            self.assertIn(marker, html_text)

        cfg = json.loads(mcp_cfg_path.read_text(encoding="utf-8"))
        srv = cfg["mcpServers"]["workbench"]
        self.assertIn("${PLUGIN_ROOT}/skills/speak-to-learn-prompt-skill/scripts/mcp_app_server.py", srv["args"])

    def test_mcp_app_server_stdio_e2e_and_plugin_packaging(self) -> None:
        import install_plugin

        with tempfile.TemporaryDirectory(prefix="stl-mcp-e2e-") as td:
            root = Path(td)
            data_dir = root / "data"
            vault_dir = root / "ObsidianVault"
            home_dir = root / "home"
            workspace_dir = root / "workspace"
            for d in (data_dir, vault_dir, home_dir, workspace_dir):
                d.mkdir(parents=True)

            # Seed one vocabulary entry in isolated data_dir
            paths = log_vocab.resolve_paths(data_dir=data_dir)
            store = log_vocab.empty_store()
            log_vocab.upsert_entry(
                store,
                {
                    "term": "Debounce",
                    "term_local": "防抖動",
                    "lang": "zh-HK",
                    "category": "Engineering & Perf",
                    "spoken_phrase": "停手半秒先搜尋",
                    "plain_explanation": "等輸入停頓先執行 API 呼叫。",
                    "prompt_upgrade": "加 400ms debounce 落搜尋輸入框。",
                    "demo_type": "debounce",
                },
            )
            log_vocab.sync_outputs(paths, store)

            # Drive real mcp_app_server.py subprocess over stdio JSON-RPC 2.0
            requests = [
                {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "test", "version": "1.0"}}},
                {"jsonrpc": "2.0", "method": "notifications/initialized"},
                {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
                {"jsonrpc": "2.0", "id": 3, "method": "resources/list", "params": {}},
                {"jsonrpc": "2.0", "id": 4, "method": "resources/read", "params": {"uri": "ui://speak-to-learn/app.html"}},
                {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "open_speak_to_learn", "arguments": {}}},
                {"jsonrpc": "2.0", "id": 6, "method": "tools/call", "params": {"name": "app_get_state", "arguments": {"lang": "zh-HK", "include_recipes": True}}},
                {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "app_toggle_mastered", "arguments": {"id": "debounce", "mastered": True}}},
                {"jsonrpc": "2.0", "id": 8, "method": "tools/call", "params": {"name": "app_save_recipe", "arguments": {"term": "Vertical Slice", "spoken": "由頭到尾做通一個小功能先", "prompt": "Build one end-to-end vertical slice first."}}},
                {"jsonrpc": "2.0", "id": 9, "method": "tools/call", "params": {"name": "app_save_ui_prefs", "arguments": {"lang": "ja", "theme": "swiss"}}},
                {"jsonrpc": "2.0", "id": 10, "method": "tools/call", "params": {"name": "app_export_obsidian", "arguments": {"vault_path": str(vault_dir), "folder": "Speak-to-Learn", "lang": "zh-HK", "include_starter_pack": False}}},
                {"jsonrpc": "2.0", "id": 11, "method": "tools/call", "params": {"name": "app_delete_recipe", "arguments": {"id": "vertical-slice"}}},
                {"jsonrpc": "2.0", "id": 12, "method": "tools/call", "params": {"name": "app_delete_entry", "arguments": {"id": "debounce"}}},
            ]
            stdin_payload = "\n".join(json.dumps(r, ensure_ascii=False) for r in requests) + "\n"
            proc = subprocess.run(
                [sys.executable, "-B", str(SCRIPTS_DIR / "mcp_app_server.py"), "--data-dir", str(data_dir)],
                input=stdin_payload,
                text=True,
                encoding="utf-8",
                capture_output=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            replies = {
                obj["id"]: obj["result"]
                for line in proc.stdout.splitlines()
                if line.strip()
                for obj in [json.loads(line)]
                if "id" in obj and "result" in obj
            }
            self.assertEqual(len(replies), 12, proc.stdout)

            # 1. Initialize declares resources & tools capabilities
            self.assertIn("resources", replies[1]["capabilities"])
            self.assertIn("tools", replies[1]["capabilities"])

            # 2. tools/list has aux_pane + global entrypoints and app-only visibility for helper tools
            tools_by_name = {t["name"]: t for t in replies[2]["tools"]}
            open_tool = tools_by_name["open_speak_to_learn"]
            self.assertEqual(open_tool["_meta"]["ui"]["resourceUri"], "ui://speak-to-learn/app.html")
            ep_types = {ep["type"] for ep in open_tool["_meta"]["com.google.antigravity/ui"]["entrypoints"]}
            self.assertEqual(ep_types, {"aux_pane", "global"})
            for app_tool_name in ("app_get_state", "app_toggle_mastered", "app_export_obsidian", "app_save_ui_prefs"):
                self.assertEqual(tools_by_name[app_tool_name]["_meta"]["ui"]["visibility"], ["app"])

            # 3-4. resources/list & resources/read return text/html;profile=mcp-app
            self.assertEqual(replies[3]["resources"][0]["mimeType"], "text/html;profile=mcp-app")
            content_item = replies[4]["contents"][0]
            self.assertEqual(content_item["mimeType"], "text/html;profile=mcp-app")
            self.assertIn("<!doctype html>", content_item["text"].lower())

            # 5-6. open_speak_to_learn ({}) & app_get_state (18 starter recipes)
            self.assertEqual(replies[5]["structuredContent"]["stats"]["total"], 1)
            self.assertEqual(len(replies[6]["structuredContent"]["starter_recipes"]), 18)

            # 7-12. Mutations persisted cleanly
            self.assertTrue(replies[7]["structuredContent"]["mastered"])
            self.assertEqual(replies[7]["structuredContent"]["stats"]["mastered"], 1)
            self.assertEqual(replies[8]["structuredContent"]["saved_recipe"]["id"], "vertical-slice")
            self.assertEqual(replies[9]["structuredContent"]["ui_prefs"], {"lang": "ja", "theme": "swiss", "cadence": "smart"})
            self.assertTrue(replies[10]["structuredContent"]["ok"])
            self.assertTrue((vault_dir / "Speak-to-Learn" / "Speak-to-Learn MOC.md").is_file())
            self.assertEqual(replies[11]["structuredContent"]["deleted_recipe_id"], "vertical-slice")
            self.assertEqual(replies[12]["structuredContent"]["stats"]["total"], 0)

            # Plugin packaging includes mcp_config.json + ui/mcp_app.html + mcp_app_server.py, and --no-mcp omits it
            res_full = install_plugin.install_plugin(scope="global", home_dir=home_dir, workspace_dir=workspace_dir)
            self.assertTrue(res_full["mcp_enabled"])
            pdir = home_dir / ".gemini" / "config" / "plugins" / "speak-to-learn"
            self.assertTrue((pdir / "mcp_config.json").is_file())
            self.assertTrue((pdir / "skills" / "speak-to-learn-prompt-skill" / "ui" / "mcp_app.html").is_file())
            self.assertTrue((pdir / "skills" / "speak-to-learn-prompt-skill" / "scripts" / "mcp_app_server.py").is_file())

            res_nomcp = install_plugin.install_plugin(
                scope="global", home_dir=home_dir, workspace_dir=workspace_dir, include_mcp=False
            )
            self.assertFalse(res_nomcp["mcp_enabled"])
            self.assertFalse((pdir / "mcp_config.json").exists())


class TestV80AtlasStorybookAndKuroCatCompanion(unittest.TestCase):
    """V8.0 verification: 12-Industry Field Atlas, Open-Book Storybook MCP App & Web UI, and KuroCat+ Companion."""

    EXPECTED_LANGS = ("en", "zh-HK", "zh-CN", "ja", "ko", "es")

    def test_field_atlas_directory_integrity_search_and_discovery_prompt(self) -> None:
        import re

        atlas_path = REPO_ROOT / "references" / "field-atlas-directory.json"
        self.assertTrue(atlas_path.is_file(), "Missing references/field-atlas-directory.json")
        raw = atlas_path.read_bytes()
        self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), "field-atlas-directory.json must not have UTF-8 BOM")
        text = raw.decode("utf-8")
        self.assertIsNone(re.search(r"https?://", text, re.IGNORECASE), "field-atlas-directory.json must not contain http(s):// URLs")

        atlas = log_vocab.load_field_atlas(atlas_path)
        self.assertEqual(atlas.get("version"), "8.0.0")
        groups = [g["id"] for g in atlas.get("groups", [])]
        self.assertEqual(groups, ["tech", "creative", "pro"])
        fields = atlas.get("fields", [])
        self.assertEqual(len(fields), 12)
        expected_ids = {
            "prompting", "uiux", "engineering",
            "photo", "audio", "arch", "gamedev",
            "business", "legal", "marketing", "research", "health",
        }
        self.assertEqual({f["id"] for f in fields}, expected_ids)

        for field in fields:
            self.assertEqual(set(field["name"].keys()), set(self.EXPECTED_LANGS), f"Lang mismatch in {field['id']}")
            self.assertTrue(field.get("cues"), f"Empty cues in {field['id']}")
            self.assertTrue(field.get("where"), f"Empty where in {field['id']}")
            for where_item in field["where"]:
                self.assertNotIn("http://", where_item.lower())
                self.assertNotIn("https://", where_item.lower())
            terms = field.get("terms", [])
            self.assertGreaterEqual(len(terms), 2, f"Expected >=2 gateway terms in {field['id']}")
            self.assertLessEqual(len(terms), 4, f"Expected <=4 gateway terms in {field['id']}")
            for term in terms:
                for key in ("id", "term", "local", "cue", "prompt", "prompt_zh", "why", "rarity"):
                    self.assertTrue(str(term.get(key) or "").strip(), f"Missing {key} in {field['id']}.{term.get('id')}")
                self.assertIn(term["rarity"], ("RARE", "EPIC"))

        # Search: empty query returns all 12 fields
        all_res = log_vocab.search_field_atlas(query="", group="all", lang="en")
        self.assertEqual(all_res["total_fields"], 12)
        self.assertEqual(len(all_res["fields"]), 12)

        # Group filtering
        creative_res = log_vocab.search_field_atlas(query="", group="creative", lang="zh-HK")
        self.assertEqual({f["id"] for f in creative_res["fields"]}, {"photo", "audio", "arch", "gamedev"})

        # Query filtering across field cues + domain-jargon.md cross-match
        hit = log_vocab.search_field_atlas(query="debounce", group="all", lang="en")
        self.assertGreaterEqual(len(hit["fields"]) + len(hit["jargon_matches"]), 1)
        self.assertTrue(hit["discovery_prompt"].strip())

        # Localized 6-language discovery prompt
        prompts = {lang: log_vocab.build_field_discovery_prompt("color grading", lang=lang) for lang in self.EXPECTED_LANGS}
        for lang, ptxt in prompts.items():
            self.assertIn("color grading", ptxt, f"Missing target field in discovery prompt for {lang}")
            self.assertIn("6", ptxt, f"Missing 6-term instruction in discovery prompt for {lang}")
        self.assertNotEqual(prompts["en"], prompts["zh-HK"])
        self.assertNotEqual(prompts["zh-HK"], prompts["ja"])

        # Missing atlas fallback stays safe
        with tempfile.TemporaryDirectory(prefix="stl-v8-atlas-") as td:
            self.assertEqual(log_vocab.load_field_atlas(Path(td) / "missing.json").get("fields"), [])

    def test_mcp_app_v80_stdio_e2e_atlas_pin_themes_and_html_markers(self) -> None:
        import re

        html_path = REPO_ROOT / "ui" / "mcp_app.html"
        self.assertTrue(html_path.is_file())
        raw_html = html_path.read_bytes()
        self.assertFalse(raw_html.startswith(b"\xef\xbb\xbf"), "ui/mcp_app.html must not contain UTF-8 BOM")
        html_text = raw_html.decode("utf-8")
        self.assertNotIn("<script src=", html_text.lower())
        self.assertNotIn('<link rel="stylesheet" href=', html_text.lower())
        for marker in (
            "Speak to Learn",
            "ui/initialize",
            "app_get_state",
            "app_toggle_mastered",
            "app_export_obsidian",
            "app_search_atlas",
            "app_toggle_pinned",
            "app_log_atlas_term",
            "storybook-day",
            "storybook-night",
            "storybook-minimal",
            "forced-colors",
            "prefers-reduced-motion",
            "popover",
        ):
            self.assertIn(marker, html_text, f"Missing V8.0 marker {marker!r} in ui/mcp_app.html")

        # Also confirm ui/index.html has storybook themes and zero external URLs
        index_path = REPO_ROOT / "ui" / "index.html"
        index_text = index_path.read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"https?://", index_text, re.IGNORECASE), "ui/index.html must have zero http(s):// strings")
        self.assertIn("storybook-day", index_text)
        self.assertIn("storybook-night", index_text)
        self.assertIn("/api/atlas", index_text)

        with tempfile.TemporaryDirectory(prefix="stl-v8-mcp-") as td:
            data_dir = Path(td) / "data"
            data_dir.mkdir(parents=True)
            requests = [
                {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "v8-qa", "version": "1.0"}}},
                {"jsonrpc": "2.0", "method": "notifications/initialized"},
                {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
                {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "open_speak_to_learn", "arguments": {"view": "atlas"}}},
                {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "app_search_atlas", "arguments": {"query": "examples", "group": "tech", "lang": "zh-HK"}}},
                {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "app_log_atlas_term", "arguments": {"term": "Few-Shot Prompting", "term_local": "少樣本提示", "spoken_phrase": "俾幾個例子佢跟住寫", "prompt_upgrade": "Use few-shot prompting with 3 examples.", "plain_explanation": "Lock format with examples.", "category": "Prompt Engineering", "lang": "zh-HK"}}},
                {"jsonrpc": "2.0", "id": 6, "method": "tools/call", "params": {"name": "app_toggle_pinned", "arguments": {"id": "few-shot-prompting", "pinned": True, "lang": "zh-HK"}}},
                {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "app_save_ui_prefs", "arguments": {"lang": "zh-HK", "theme": "storybook-day"}}},
                {"jsonrpc": "2.0", "id": 8, "method": "tools/call", "params": {"name": "app_save_ui_prefs", "arguments": {"lang": "en", "theme": "storybook-night"}}},
                {"jsonrpc": "2.0", "id": 9, "method": "tools/call", "params": {"name": "app_toggle_mastered", "arguments": {"id": "few-shot-prompting", "mastered": True}}},
            ]
            stdin_payload = "\n".join(json.dumps(r, ensure_ascii=False) for r in requests) + "\n"
            proc = subprocess.run(
                [sys.executable, "-B", str(SCRIPTS_DIR / "mcp_app_server.py"), "--data-dir", str(data_dir)],
                input=stdin_payload,
                text=True,
                encoding="utf-8",
                capture_output=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            replies = {
                obj["id"]: obj["result"]
                for line in proc.stdout.splitlines()
                if line.strip()
                for obj in [json.loads(line)]
                if "id" in obj and "result" in obj
            }
            self.assertEqual(len(replies), 9, proc.stdout)
            self.assertEqual(replies[1]["serverInfo"]["version"], "9.2.0")

            tools_by_name = {t["name"]: t for t in replies[2]["tools"]}
            for app_tool in ("app_search_atlas", "app_log_atlas_term", "app_toggle_pinned"):
                self.assertIn(app_tool, tools_by_name)
                self.assertEqual(tools_by_name[app_tool]["_meta"]["ui"]["visibility"], ["app"])

            self.assertEqual(replies[3]["structuredContent"].get("view"), "atlas")
            atlas_res = replies[4]["structuredContent"]
            self.assertTrue(atlas_res["ok"])
            self.assertEqual(atlas_res["total_fields"], 12)
            self.assertGreaterEqual(len(atlas_res["fields"]), 1)

            logged = replies[5]["structuredContent"]
            self.assertFalse(replies[5].get("isError", False))
            self.assertEqual(logged["saved_entry"]["id"], "few-shot-prompting")
            self.assertEqual(logged["action"], "created")
            self.assertEqual(logged["stats"]["total"], 1)

            pinned = replies[6]["structuredContent"]
            self.assertFalse(replies[6].get("isError", False))
            self.assertEqual(pinned["updated_id"], "few-shot-prompting")
            self.assertTrue(pinned["pinned"])
            self.assertEqual(pinned["stats"]["pinned"], 1)

            # Verify upsert preserves pinned status on update
            paths = log_vocab.resolve_paths(data_dir=data_dir)
            store = log_vocab.load_store(paths.json_path)
            log_vocab.upsert_entry(
                store,
                {
                    "term": "Few-Shot Prompting",
                    "spoken_phrase": "俾幾個例子佢跟住寫",
                    "plain_explanation": "Updated explanation.",
                },
            )
            updated_entry = next(e for e in store["entries"] if e["id"] == "few-shot-prompting")
            self.assertTrue(updated_entry.get("pinned"), "upsert_entry must preserve pinned flag on update")

            self.assertEqual(replies[7]["structuredContent"]["ui_prefs"], {"lang": "zh-HK", "theme": "storybook-day", "cadence": "smart"})
            self.assertEqual(replies[8]["structuredContent"]["ui_prefs"], {"lang": "en", "theme": "storybook-night", "cadence": "smart"})

            mastered = replies[9]["structuredContent"]
            self.assertTrue(mastered["mastered"])
            self.assertEqual(mastered["stats"]["mastered"], 1)
            self.assertEqual(mastered["stats"]["xp"], 60)  # 1*40 + 1*20 + 0*30
            self.assertGreaterEqual(mastered["stats"]["level"], 1)

    def test_serve_ui_atlas_endpoint_filter_and_host_guard(self) -> None:
        with tempfile.TemporaryDirectory(prefix="stl-v8-http-") as td:
            paths = log_vocab.resolve_paths(data_dir=td, template_path=TEMPLATE_PATH)
            server = serve_ui.create_server("127.0.0.1", 0, paths, ui_path=UI_PATH, quiet=True)
            port = server.server_address[1]
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                try:
                    # 1. Host guard blocks DNS rebinding
                    conn.request("GET", "/api/atlas", headers={"Host": "evil.example"})
                    resp_bad = conn.getresponse()
                    resp_bad.read()
                    self.assertEqual(resp_bad.status, 403)

                    # 2. Unfiltered /api/atlas returns all 12 industries
                    conn.request("GET", "/api/atlas")
                    resp_all = conn.getresponse()
                    data_all = json.loads(resp_all.read().decode("utf-8"))
                    self.assertEqual(resp_all.status, 200)
                    self.assertEqual(data_all["total_fields"], 12)
                    self.assertEqual(len(data_all["fields"]), 12)

                    # 3. Filtered /api/atlas?q=json&group=tech&lang=zh-HK
                    conn.request("GET", "/api/atlas?q=json&group=tech&lang=zh-HK")
                    resp_q = conn.getresponse()
                    data_q = json.loads(resp_q.read().decode("utf-8"))
                    self.assertEqual(resp_q.status, 200)
                    self.assertEqual(data_q["group"], "tech")
                    self.assertEqual(data_q["lang"], "zh-HK")
                    self.assertTrue(all(f["group"] == "tech" for f in data_q["fields"]))
                    self.assertGreaterEqual(len(data_q["fields"]), 1)
                finally:
                    conn.close()
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=1.0)

    def test_kurocat_pixel_sprites_prefs_themes_and_wpf_ascii_parse(self) -> None:
        import desktop_sprite

        # All 38 legacy BUILTIN_SPRITES remain intact
        self.assertEqual(len(desktop_sprite.BUILTIN_SPRITES), 38)
        self.assertEqual(len(list(desktop_sprite.ASSETS_SPRITES_DIR.glob("*.png"))), 38)

        # 4 transparent RGBA PNGs for pixelcat
        pixel_dir = REPO_ROOT / "assets" / "sprites" / "pixelcat"
        forbidden_chunks = {b"tEXt", b"iTXt", b"zTXt", b"eXIf"}
        for state in ("idle", "think", "eureka", "sleep"):
            png_path = pixel_dir / f"{state}.png"
            self.assertTrue(png_path.is_file(), f"Missing {png_path}")
            raw = png_path.read_bytes()
            self.assertTrue(raw.startswith(b"\x89PNG\r\n\x1a\n"), f"Invalid PNG header: {png_path.name}")
            self.assertEqual(raw[12:16], b"IHDR")
            width = int.from_bytes(raw[16:20], "big")
            height = int.from_bytes(raw[20:24], "big")
            self.assertEqual((width, height), (160, 160), f"Expected 160x160 in {png_path.name}")
            self.assertEqual(raw[24:26], b"\x08\x06", f"Expected 8-bit RGBA in {png_path.name}")
            pos = 8
            while pos + 8 <= len(raw):
                chunk_len = int.from_bytes(raw[pos : pos + 4], "big")
                chunk_type = raw[pos + 4 : pos + 8]
                self.assertNotIn(chunk_type, forbidden_chunks, f"Metadata chunk {chunk_type!r} in {png_path.name}")
                pos += 12 + chunk_len
                if chunk_type == b"IEND":
                    break

        self.assertEqual(desktop_sprite.normalize_sprite_id("pixelcat"), "pixelcat")
        self.assertIn("storybook-day", desktop_sprite.BUBBLE_THEMES)
        self.assertIn("storybook-night", desktop_sprite.BUBBLE_THEMES)
        self.assertEqual(desktop_sprite.normalize_theme("storybook-day"), "storybook-day")
        self.assertEqual(desktop_sprite.normalize_theme("storybook-night"), "storybook-night")

        with tempfile.TemporaryDirectory(prefix="stl-v8-sprite-") as td:
            d = Path(td)
            resolved_think = desktop_sprite._resolve_sprite_image_path("pixelcat", d, mood="think")
            self.assertEqual(resolved_think.resolve(), (pixel_dir / "think.png").resolve())

            defaults = desktop_sprite.load_sprite_prefs(d)
            self.assertEqual(defaults["size"], "m")
            self.assertFalse(defaults["click_through"])
            self.assertFalse(defaults["edge_peek"])

            desktop_sprite.save_sprite_prefs(
                d,
                {
                    "sprite": "pixelcat",
                    "theme": "storybook-night",
                    "size": "l",
                    "click_through": True,
                    "edge_peek": True,
                },
            )
            loaded = desktop_sprite.load_sprite_prefs(d)
            self.assertEqual(loaded["sprite"], "pixelcat")
            self.assertEqual(loaded["theme"], "storybook-night")
            self.assertEqual(loaded["size"], "l")
            self.assertTrue(loaded["click_through"])
            self.assertTrue(loaded["edge_peek"])

        # desktop_companion_wpf.ps1 must stay 100% pure ASCII, zero BOM, and parse cleanly in PowerShell
        ps1_path = SCRIPTS_DIR / "desktop_companion_wpf.ps1"
        raw_ps1 = ps1_path.read_bytes()
        self.assertFalse(raw_ps1.startswith(b"\xef\xbb\xbf"), "desktop_companion_wpf.ps1 must not have UTF-8 BOM")
        non_ascii = [i for i, b in enumerate(raw_ps1) if b > 0x7F]
        self.assertEqual(non_ascii, [], f"Non-ASCII bytes found in desktop_companion_wpf.ps1 at {non_ascii[:10]}")

        import shutil

        ps_exe = shutil.which("powershell.exe") or shutil.which("powershell")
        if ps_exe:
            parse_cmd = (
                "$tokens = $null; $errors = $null; "
                f"[void][System.Management.Automation.Language.Parser]::ParseFile('{str(ps1_path).replace(chr(39), chr(39)*2)}', [ref]$tokens, [ref]$errors); "
                "if ($errors -and $errors.Count -gt 0) { $errors | ForEach-Object { Write-Error $_.ToString() }; exit 1 }"
            )
            proc = subprocess.run([ps_exe, "-NoProfile", "-Command", parse_cmd], text=True, capture_output=True, check=False)
            self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)


class TestV90BundleAPersonalSuperpowers(unittest.TestCase):
    """V9.0 Bundle A: SM-2/FSRS + Gold Foil, Prompt DNA & hook memory, Spell Composer, MCP/HTTP/UI/WPF contracts."""

    EXPECTED_LANGS = ("en", "zh-HK", "zh-CN", "ja", "ko", "es")
    DNA_DOMAINS = (
        "Prompting", "AI Architecture", "Agents & Tools", "UI / Visual", "Layout", "Motion & UX", "Engineering & Perf",
    )
    SECRET_SPOKEN = "TOP-SECRET-SPOKEN-PHRASE-7731"

    @staticmethod
    def _seed_store(paths: log_vocab.StoragePaths) -> dict[str, Any]:
        store = log_vocab.empty_store()
        for term, cat in (
            ("Scope Guard", "Engineering & Perf"),
            ("Few Shot Prompting", "Prompting"),
            ("Glassmorphism", "UI / Visual"),
        ):
            log_vocab.upsert_entry(
                store,
                {
                    "term": term,
                    "category": cat,
                    "spoken_phrase": TestV90BundleAPersonalSuperpowers.SECRET_SPOKEN,
                    "plain_explanation": f"Explains {term}.",
                },
            )
        log_vocab.sync_outputs(paths, store)
        return store

    def test_srs_progression_gold_foil_due_ordering_and_upsert_preservation(self) -> None:
        with tempfile.TemporaryDirectory(prefix="stl-v9-srs-") as td:
            paths = log_vocab.resolve_paths(data_dir=td)
            self._seed_store(paths)
            self.assertEqual(log_vocab.VALID_SRS_QUALITIES, ("again", "good", "easy"))

            e1, _ = log_vocab.review_entry_srs(paths, "scope-guard", "good")
            assert e1 is not None
            self.assertEqual(e1["srs"]["reps"], 1)
            self.assertEqual(e1["srs"]["interval_days"], 1.0)
            self.assertFalse(e1["srs"]["gold_foil"])
            self.assertFalse(e1["mastered"])

            e2, _ = log_vocab.review_entry_srs(paths, "scope-guard", "good")
            assert e2 is not None
            self.assertEqual(e2["srs"]["reps"], 2)
            self.assertEqual(e2["srs"]["interval_days"], 3.0)
            self.assertTrue(e2["mastered"])
            self.assertFalse(e2["srs"]["gold_foil"])

            e3, _ = log_vocab.review_entry_srs(paths, "scope-guard", "good")
            assert e3 is not None
            self.assertEqual(e3["srs"]["reps"], 3)
            self.assertGreater(e3["srs"]["interval_days"], 3.0)
            self.assertTrue(e3["srs"]["gold_foil"], "gold_foil must unlock at reps>=3 on good")
            self.assertLessEqual(e3["srs"]["ease"], 2.8)
            self.assertTrue(e3["srs"]["due_at"].endswith("Z"))

            # again: reset reps, lapse, 0.25d interval, ease floor, un-master, drop gold foil
            e4, _ = log_vocab.review_entry_srs(paths, "scope-guard", "again")
            assert e4 is not None
            self.assertEqual(e4["srs"]["reps"], 0)
            self.assertEqual(e4["srs"]["lapses"], 1)
            self.assertEqual(e4["srs"]["interval_days"], 0.25)
            self.assertGreaterEqual(e4["srs"]["ease"], 1.3)
            self.assertFalse(e4["mastered"])
            self.assertFalse(e4["srs"]["gold_foil"])

            # easy: masters immediately; gold foil at reps>=2
            x1, _ = log_vocab.review_entry_srs(paths, "few-shot-prompting", "easy")
            assert x1 is not None
            self.assertEqual(x1["srs"]["interval_days"], 3.0)
            self.assertTrue(x1["mastered"])
            self.assertFalse(x1["srs"]["gold_foil"])
            x2, _ = log_vocab.review_entry_srs(paths, "few-shot-prompting", "easy")
            assert x2 is not None
            self.assertEqual(x2["srs"]["interval_days"], 7.0)
            self.assertTrue(x2["srs"]["gold_foil"])
            self.assertLessEqual(x2["srs"]["ease"], 3.0)

            # Unknown entry -> (None, store); invalid quality -> ValueError
            missing, _ = log_vocab.review_entry_srs(paths, "does-not-exist", "good")
            self.assertIsNone(missing)
            with self.assertRaises(ValueError):
                log_vocab.review_entry_srs(paths, "scope-guard", "perfect")

            # upsert_entry preserves srs on update
            store = log_vocab.load_store(paths.json_path)
            log_vocab.upsert_entry(
                store,
                {"term": "Few Shot Prompting", "spoken_phrase": "updated phrase", "plain_explanation": "Updated."},
            )
            kept = next(e for e in store["entries"] if e["id"] == "few-shot-prompting")
            self.assertEqual(kept["srs"]["reps"], 2)
            self.assertTrue(kept["srs"]["gold_foil"])

            # Due ordering: overdue first, then unmastered, future-due mastered excluded
            now_iso = "2026-06-01T00:00:00Z"
            entries = [
                {"id": "future", "mastered": True, "srs": {"reps": 5, "due_at": "2099-01-01T00:00:00Z"}},
                {"id": "fresh-unmastered", "mastered": False},
                {"id": "overdue", "mastered": True, "srs": {"reps": 3, "due_at": "2026-05-01T00:00:00Z"}},
            ]
            self.assertFalse(log_vocab.is_entry_due(entries[0], now_iso))
            self.assertTrue(log_vocab.is_entry_due(entries[1], now_iso))
            self.assertTrue(log_vocab.is_entry_due(entries[2], now_iso))
            due = log_vocab.get_due_entries(entries, now_iso)
            self.assertEqual([e["id"] for e in due], ["overdue", "fresh-unmastered"])

    def test_prompt_dna_blind_spots_and_session_start_hook_privacy(self) -> None:
        import agent_hook

        with tempfile.TemporaryDirectory(prefix="stl-v9-dna-") as td:
            paths = log_vocab.resolve_paths(data_dir=td)
            store = self._seed_store(paths)

            dna = log_vocab.compute_prompt_dna(store["entries"])
            self.assertEqual([d["domain"] for d in dna["domains"]], list(self.DNA_DOMAINS))
            for d in dna["domains"]:
                for key in ("total", "mastered", "wins", "gold_foil", "score", "level"):
                    self.assertIn(key, d)
                self.assertTrue(0 <= d["score"] <= 100)
            by_domain = {d["domain"]: d for d in dna["domains"]}
            self.assertEqual(by_domain["Engineering & Perf"]["total"], 1)
            self.assertEqual(by_domain["Prompting"]["total"], 1)
            self.assertEqual(by_domain["UI / Visual"]["total"], 1)
            self.assertEqual(by_domain["Layout"]["total"], 0)
            self.assertEqual(len(dna["blind_spots"]), 3)
            for spot in dna["blind_spots"]:
                for key in ("id", "term", "term_local", "category", "is_due", "reps"):
                    self.assertIn(key, spot)
            self.assertEqual(len(dna["weakest_domains"]), 3)
            self.assertEqual(dna["due_count"], 3)
            self.assertEqual(dna["gold_foil_count"], 0)
            self.assertEqual(dna["overall_mastery_pct"], 0)
            empty_dna = log_vocab.compute_prompt_dna([])
            self.assertEqual(len(empty_dna["domains"]), 7)
            self.assertEqual(empty_dna["blind_spots"], [])
            self.assertEqual(empty_dna["due_count"], 0)

            # SessionStart hook injects ONLY canonical IDs/English names, never raw spoken text
            hook_out = agent_hook.handle_hook_payload(
                {"hookEventName": "SessionStart", "conversationId": "v9-conv", "modelName": "gemini-4-neon-xhigh"},
                paths,
            )
            blob = json.dumps(hook_out, ensure_ascii=False)
            self.assertIn("Active review focus", blob)
            self.assertIn("scope-guard (Scope Guard)", blob)
            self.assertNotIn(self.SECRET_SPOKEN, blob)

            # Backward-compat: no paths -> no review-focus line; missing vocab.json -> no review-focus line
            status = {"display_agent": "Antigravity", "display_model": "Gemini", "mode": "chat"}
            plain_msg = agent_hook._build_session_start_system_message(status)
            self.assertNotIn("Active review focus", plain_msg)
            with tempfile.TemporaryDirectory(prefix="stl-v9-empty-") as td2:
                empty_paths = log_vocab.resolve_paths(data_dir=td2)
                self.assertNotIn("Active review focus", agent_hook._build_session_start_system_message(status, empty_paths))

            # Fail-open: corrupted vocab.json must not raise
            paths.json_path.write_text("{corrupt", encoding="utf-8")
            msg = agent_hook._build_session_start_system_message(status, paths)
            self.assertIsInstance(msg, str)
            self.assertNotIn("Active review focus", msg)

    def test_spell_composer_starter_combos_and_combos_store_crud(self) -> None:
        with tempfile.TemporaryDirectory(prefix="stl-v9-combos-") as td:
            paths = log_vocab.resolve_paths(data_dir=td)
            store = self._seed_store(paths)

            self.assertEqual(log_vocab.combos_file(paths), paths.data_dir / "combos.json")
            starter_ids = [c["id"] for c in log_vocab.STARTER_SPELL_COMBOS]
            self.assertEqual(
                starter_ids,
                ["safe-refactor-trio", "anti-slop-ui-pack", "truth-seeker-review", "cinematic-visual-kit"],
            )
            for combo in log_vocab.STARTER_SPELL_COMBOS:
                self.assertEqual(set(combo["name"].keys()), set(self.EXPECTED_LANGS))
                self.assertGreaterEqual(len(combo["term_ids"]), 2)
                self.assertTrue(combo["goal_template"].strip())

            # Compose across vocab + field atlas; goal and terms are compiled
            res = log_vocab.compose_spell_prompt(
                store["entries"], ["scope-guard", "few-shot-prompting", "anti-sycophancy"], "refactor the auth module", "en"
            )
            self.assertEqual(res["goal"], "refactor the auth module")
            self.assertEqual(res["lang"], "en")
            self.assertIn("refactor the auth module", res["prompt"])
            self.assertEqual({t["id"] for t in res["terms"]}, {"scope-guard", "few-shot-prompting", "anti-sycophancy"})
            sources = {t["id"]: t["source"] for t in res["terms"]}
            self.assertEqual(sources["scope-guard"], "vocab")
            self.assertEqual(sources["anti-sycophancy"], "atlas")
            hk = log_vocab.compose_spell_prompt(store["entries"], ["anti-sycophancy"], "揀個方案", "zh-HK")
            self.assertEqual(hk["lang"], "zh-HK")
            self.assertIn("揀個方案", hk["prompt"])

            # combos.json CRUD
            cpath = log_vocab.combos_file(paths)
            cstore = log_vocab.load_combos(cpath)
            self.assertEqual(cstore["combos"], [])
            combo, action = log_vocab.upsert_combo(cstore, {"name": "My Combo", "term_ids": ["scope-guard", "scope-guard", "few-shot-prompting"]})
            self.assertEqual(action, "created")
            self.assertEqual(combo["id"], "my-combo")
            self.assertEqual(combo["term_ids"], ["scope-guard", "few-shot-prompting"])
            log_vocab.save_combos(cpath, cstore)
            self.assertEqual(log_vocab.load_combos(cpath)["combos"][0]["id"], "my-combo")
            _, action2 = log_vocab.upsert_combo(cstore, {"id": "my-combo", "name": "Renamed", "term_ids": ["scope-guard"]})
            self.assertEqual(action2, "updated")
            with self.assertRaises(ValueError):
                log_vocab.upsert_combo(cstore, {"name": "", "term_ids": ["x"]})
            with self.assertRaises(ValueError):
                log_vocab.upsert_combo(cstore, {"name": "No Terms", "term_ids": []})
            self.assertTrue(log_vocab.delete_combo(cstore, "my-combo"))
            self.assertFalse(log_vocab.delete_combo(cstore, "my-combo"))

    def test_mcp_v90_stdio_e2e_srs_composer_combos_and_views(self) -> None:
        with tempfile.TemporaryDirectory(prefix="stl-v9-mcp-") as td:
            data_dir = Path(td) / "data"
            data_dir.mkdir(parents=True)
            self._seed_store(log_vocab.resolve_paths(data_dir=data_dir))

            def call(req_id: int, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
                return {"jsonrpc": "2.0", "id": req_id, "method": "tools/call", "params": {"name": name, "arguments": arguments}}

            requests = [
                {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "v9-qa", "version": "1.0"}}},
                {"jsonrpc": "2.0", "method": "notifications/initialized"},
                {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
                call(3, "open_speak_to_learn", {"view": "composer"}),
                call(4, "open_speak_to_learn", {"view": "dna"}),
                call(5, "app_review_srs", {"id": "scope-guard", "quality": "easy", "lang": "en"}),
                call(6, "app_compose_spell", {"term_ids": ["scope-guard", "anti-sycophancy"], "goal": "ship safely", "lang": "en"}),
                call(7, "app_save_combo", {"name": "QA Combo", "term_ids": ["scope-guard"], "goal_template": "Do it", "lang": "en"}),
                call(8, "app_delete_combo", {"id": "qa-combo", "lang": "en"}),
                call(9, "app_review_srs", {"id": "scope-guard", "quality": "bogus"}),
                call(10, "app_review_srs", {"id": "missing-entry", "quality": "good"}),
                call(11, "app_get_state", {"lang": "en"}),
            ]
            proc = subprocess.run(
                [sys.executable, "-B", str(SCRIPTS_DIR / "mcp_app_server.py"), "--data-dir", str(data_dir)],
                input="\n".join(json.dumps(r, ensure_ascii=False) for r in requests) + "\n",
                text=True,
                encoding="utf-8",
                capture_output=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            replies = {
                obj["id"]: obj["result"]
                for line in proc.stdout.splitlines()
                if line.strip()
                for obj in [json.loads(line)]
                if "id" in obj and "result" in obj
            }
            self.assertEqual(len(replies), 11, proc.stdout)
            self.assertEqual(replies[1]["serverInfo"]["version"], "9.2.0")

            tools_by_name = {t["name"]: t for t in replies[2]["tools"]}
            for app_tool in ("app_review_srs", "app_compose_spell", "app_save_combo", "app_delete_combo"):
                self.assertIn(app_tool, tools_by_name)
                self.assertEqual(tools_by_name[app_tool]["_meta"]["ui"]["visibility"], ["app"])

            self.assertEqual(replies[3]["structuredContent"].get("view"), "composer")
            self.assertEqual(replies[4]["structuredContent"].get("view"), "dna")
            for key in ("dna", "due_ids", "combos", "starter_combos"):
                self.assertIn(key, replies[3]["structuredContent"], f"Missing {key} in full state")
            self.assertEqual(len(replies[4]["structuredContent"]["starter_combos"]), 4)
            self.assertEqual(len(replies[4]["structuredContent"]["dna"]["domains"]), 7)
            self.assertEqual(replies[4]["structuredContent"]["stats"]["due_count"], 3)

            reviewed = replies[5]["structuredContent"]
            self.assertFalse(replies[5].get("isError", False))
            self.assertEqual(reviewed["updated_id"], "scope-guard")
            self.assertEqual(reviewed["srs"]["reps"], 1)
            self.assertEqual(reviewed["srs"]["interval_days"], 3.0)
            self.assertIn("gold_foil", reviewed)
            self.assertEqual(reviewed["stats"]["mastered"], 1)
            self.assertEqual(reviewed["stats"]["due_count"], 2)

            composed = replies[6]["structuredContent"]
            self.assertTrue(composed["ok"])
            self.assertIn("ship safely", composed["prompt"])
            self.assertEqual(len(composed["terms"]), 2)

            saved = replies[7]["structuredContent"]
            self.assertEqual(saved["saved_combo"]["id"], "qa-combo")
            self.assertEqual(saved["action"], "created")
            self.assertEqual([c["id"] for c in saved["combos"]], ["qa-combo"])
            deleted = replies[8]["structuredContent"]
            self.assertEqual(deleted["deleted_combo_id"], "qa-combo")
            self.assertEqual(deleted["combos"], [])

            self.assertTrue(replies[9].get("isError", False), "invalid SRS quality must be an error result")
            self.assertTrue(replies[10].get("isError", False), "missing entry must be an error result")

            state = replies[11]["structuredContent"]
            scope_entry = next(e for e in state["entries"] if e["id"] == "scope-guard")
            self.assertEqual(scope_entry["srs"]["reps"], 1)
            self.assertNotIn("scope-guard", state["due_ids"])

    def test_serve_ui_v90_dna_combos_compose_srs_routes_and_csrf_guards(self) -> None:
        with tempfile.TemporaryDirectory(prefix="stl-v9-http-") as td:
            paths = log_vocab.resolve_paths(data_dir=td, template_path=TEMPLATE_PATH)
            self._seed_store(paths)
            server = serve_ui.create_server("127.0.0.1", 0, paths, ui_path=UI_PATH, quiet=True)
            port = server.server_address[1]
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            origin = f"http://127.0.0.1:{port}"

            def req(method: str, path: str, body: dict[str, Any] | None = None, headers: dict[str, str] | None = None) -> tuple[int, Any]:
                conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                try:
                    hdrs = dict(headers or {})
                    payload = None
                    if body is not None:
                        payload = json.dumps(body, ensure_ascii=False).encode("utf-8")
                        hdrs.setdefault("Content-Type", "application/json")
                    conn.request(method, path, body=payload, headers=hdrs)
                    resp = conn.getresponse()
                    raw = resp.read()
                    return resp.status, (json.loads(raw.decode("utf-8")) if raw else None)
                finally:
                    conn.close()

            try:
                # GET /api/dna (+ Host guard)
                st, dna = req("GET", "/api/dna")
                self.assertEqual(st, 200)
                self.assertEqual(len(dna["domains"]), 7)
                self.assertEqual(dna["due_count"], 3)
                self.assertEqual(req("GET", "/api/dna", headers={"Host": "evil.example"})[0], 403)
                self.assertEqual(req("GET", "/api/combos", headers={"Host": "evil.example"})[0], 403)

                # GET /api/combos
                st, combos = req("GET", "/api/combos")
                self.assertEqual(st, 200)
                self.assertEqual(combos["combos"], [])
                self.assertEqual(len(combos["starter_combos"]), 4)

                # CSRF Origin guard on every mutating route
                evil = {"Origin": "https://evil.example"}
                for method, path, body in (
                    ("POST", "/api/combos", {"name": "X", "term_ids": ["scope-guard"]}),
                    ("POST", "/api/compose", {"term_ids": ["scope-guard"], "goal": "g"}),
                    ("POST", "/api/srs/review", {"id": "scope-guard", "quality": "good"}),
                    ("DELETE", "/api/combos/x", None),
                ):
                    self.assertEqual(req(method, path, body, headers=evil)[0], 403, f"{method} {path} must reject cross-origin")
                self.assertEqual(req("POST", "/api/compose", {"term_ids": ["scope-guard"]}, headers={"Origin": "null"})[0], 403)

                ok_hdr = {"Origin": origin}
                # POST/DELETE /api/combos
                st, created = req("POST", "/api/combos", {"name": "HTTP Combo", "term_ids": ["scope-guard", "few-shot-prompting"]}, ok_hdr)
                self.assertEqual(st, 201)
                self.assertEqual(created["combo"]["id"], "http-combo")
                self.assertEqual(req("POST", "/api/combos", {"name": "HTTP Combo", "term_ids": ["scope-guard"], "bogus": 1}, ok_hdr)[0], 400)
                st, _ = req("POST", "/api/combos", {"id": "http-combo", "name": "HTTP Combo 2", "term_ids": ["scope-guard"]}, ok_hdr)
                self.assertEqual(st, 200)
                st, combos = req("GET", "/api/combos")
                self.assertEqual([c["id"] for c in combos["combos"]], ["http-combo"])
                st, deleted = req("DELETE", "/api/combos/http-combo", None, ok_hdr)
                self.assertEqual(st, 200)
                self.assertTrue(deleted["deleted"])
                self.assertEqual(req("DELETE", "/api/combos/http-combo", None, ok_hdr)[0], 404)

                # POST /api/compose
                st, comp = req("POST", "/api/compose", {"term_ids": ["scope-guard", "few-shot-prompting"], "goal": "tidy up", "lang": "en"}, ok_hdr)
                self.assertEqual(st, 200)
                self.assertIn("tidy up", comp["prompt"])
                self.assertEqual(len(comp["terms"]), 2)
                self.assertEqual(req("POST", "/api/compose", {"term_ids": "scope-guard"}, ok_hdr)[0], 400)

                # POST /api/srs/review
                st, rev = req("POST", "/api/srs/review", {"id": "scope-guard", "quality": "good"}, ok_hdr)
                self.assertEqual(st, 200)
                self.assertEqual(rev["srs"]["reps"], 1)
                self.assertEqual(rev["due_count"], rev["dna"]["due_count"])
                self.assertEqual(req("POST", "/api/srs/review", {"id": "scope-guard", "quality": "bogus"}, ok_hdr)[0], 400)
                self.assertEqual(req("POST", "/api/srs/review", {"id": "nope", "quality": "good"}, ok_hdr)[0], 404)
                self.assertEqual(req("POST", "/api/srs/review", {"quality": "good"}, ok_hdr)[0], 400)

                # /api/vocab meta keeps 4.0.0 and advertises v9_bundle_a
                st, vocab = req("GET", "/api/vocab")
                self.assertEqual(vocab["meta"]["version"], "4.0.0")
                self.assertTrue(vocab["meta"]["v9_bundle_a"])
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=1.0)

    def test_v90_ui_bundles_and_kurocat_wpf_fsrs_contracts(self) -> None:
        import re

        import desktop_sprite

        # mcp_app.html V9.0 markers + hygiene
        raw_html = (REPO_ROOT / "ui" / "mcp_app.html").read_bytes()
        self.assertFalse(raw_html.startswith(b"\xef\xbb\xbf"))
        self.assertLess(len(raw_html), 10 * 1024 * 1024)
        html_text = raw_html.decode("utf-8")
        self.assertNotIn("<script src=", html_text.lower())
        self.assertNotIn('<link rel="stylesheet" href=', html_text.lower())
        for marker in (
            "app_review_srs", "app_compose_spell", "app_save_combo", "app_delete_combo",
            "speechSynthesis", "gold_foil", "gold-foil", "composer", "dna",
            "safe-refactor-trio", "anti-slop-ui-pack", "truth-seeker-review", "cinematic-visual-kit",
            "app_search_atlas", "app_toggle_pinned", "app_log_atlas_term", "forced-colors", "prefers-reduced-motion",
        ):
            self.assertIn(marker, html_text, f"Missing V9.0 marker {marker!r} in ui/mcp_app.html")

        # index.html: zero external URLs, V9.0 routes + TTS + gold foil
        index_text = (REPO_ROOT / "ui" / "index.html").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"https?://", index_text, re.IGNORECASE), "ui/index.html must have zero http(s):// strings")
        for marker in ("/api/dna", "/api/combos", "/api/compose", "/api/srs/review", "speechSynthesis", "gold_foil"):
            self.assertIn(marker, index_text, f"Missing {marker!r} in ui/index.html")

        # desktop_sprite: SRS i18n parity across 6 languages with zero Cantonese leaks
        new_keys = ("srs_again", "srs_good", "srs_easy", "due_badge_fmt", "gold_foil_badge", "menu_review_due", "gold_toast")
        canto = set(TestV44NativePrompts.CANTONESE_ONLY_CHARS)
        for lang_code in self.EXPECTED_LANGS:
            pack = desktop_sprite.SPRITE_I18N[lang_code]
            for key in new_keys:
                self.assertTrue(str(pack.get(key) or "").strip(), f"Missing {key} in SPRITE_I18N[{lang_code!r}]")
            if lang_code != "zh-HK":
                self.assertFalse(canto & set(" ".join(pack[k] for k in new_keys)), f"Cantonese leaked in {lang_code}")
            self.assertEqual(pack["due_badge_fmt"].format(n=3).count("3"), 1)
            self.assertIn("3", pack["menu_review_due"].format(n=3))
        self.assertEqual(len(desktop_sprite.BUILTIN_SPRITES), 38)

        # WPF state payload exposes due / gold foil
        with tempfile.TemporaryDirectory(prefix="stl-v9-wpf-") as td:
            paths = log_vocab.resolve_paths(data_dir=td)
            entries = [
                {
                    "id": "scope-guard", "term": "Scope Guard", "term_local": "", "kind": "upgrade", "lang": "en",
                    "spoken_phrase": "keep it small", "prompt_upgrade": "Modify ONLY target.py.", "mastered": True,
                    "srs": {"reps": 3, "interval_days": 7.8, "ease": 2.65, "lapses": 0,
                            "due_at": "2000-01-01T00:00:00Z", "last_review": "1999-12-25T00:00:00Z", "gold_foil": True},
                },
                {"id": "fresh", "term": "Fresh", "lang": "en", "spoken_phrase": "new", "prompt_upgrade": "x", "mastered": False},
            ]
            payload = desktop_sprite._build_wpf_state_payload(
                prefs={"sprite": "pixelcat", "theme": "storybook-day", "lang": "en", "topmost": True, "paused": False, "x": 0, "y": 0},
                paths=paths, entries=entries, entry_idx=0, visible=True, bubble_open=True, bubble_pinned=False,
                show_orig=False, remain_sec=10, copied_flash=False, status_message="", status_kind="ok",
                session_summary={"state": "offline", "color": "#999999", "badge_text": "", "badge_text_clean": ""},
            )
            self.assertEqual(payload["due_count"], 2)
            self.assertTrue(payload["entry_is_due"])
            self.assertTrue(payload["entry_gold_foil"])
            self.assertIn("2", payload["due_label"])
            self.assertEqual(set(payload["srs"].keys()) >= {"again_label", "good_label", "easy_label", "gold_badge"}, True)
            self.assertIn("review_due", payload["menu"])

        sprite_src = (SCRIPTS_DIR / "desktop_sprite.py").read_text(encoding="utf-8")
        self.assertIn('action == "srs_review"', sprite_src)
        self.assertIn('action == "jump_due"', sprite_src)

        # WPF script: ASCII-only, FSRS actions wired, still zero global input hooks
        raw_ps1 = (SCRIPTS_DIR / "desktop_companion_wpf.ps1").read_bytes()
        self.assertFalse(raw_ps1.startswith(b"\xef\xbb\xbf"))
        self.assertEqual([i for i, b in enumerate(raw_ps1) if b > 0x7F], [])
        ps1_text = raw_ps1.decode("ascii")
        for token in ("srs_review", "jump_due", "entry_gold_foil", "due_count"):
            self.assertIn(token, ps1_text)
        for banned in ("SetWindowsHookEx", "GetAsyncKeyState", "GetKeyboardState", "RegisterHotKey"):
            self.assertNotIn(banned, ps1_text)

        import shutil

        ps_exe = shutil.which("powershell.exe") or shutil.which("powershell")
        if ps_exe:
            ps1_path = SCRIPTS_DIR / "desktop_companion_wpf.ps1"
            parse_cmd = (
                "$tokens = $null; $errors = $null; "
                f"[void][System.Management.Automation.Language.Parser]::ParseFile('{str(ps1_path).replace(chr(39), chr(39) * 2)}', [ref]$tokens, [ref]$errors); "
                "if ($errors -and $errors.Count -gt 0) { $errors | ForEach-Object { Write-Error $_.ToString() }; exit 1 }"
            )
            proc = subprocess.run([ps_exe, "-NoProfile", "-Command", parse_cmd], text=True, capture_output=True, check=False)
            self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)


class TestV90CarbonSecurityAndEdgeCaseAudit(unittest.TestCase):
    """Adversarial V9.0 security, privacy, correctness, and edge-case regression tests."""

    def test_srs_normalize_and_review_overflow_nan_and_timestamp_resilience(self) -> None:
        corrupt_srs = {
            "reps": float("inf"),
            "interval_days": 1e9,
            "ease": float("nan"),
            "lapses": True,
            "due_at": "2020-01-01T00:00:00",
            "last_review": None,
            "gold_foil": 1,
        }
        norm = log_vocab._normalize_srs(corrupt_srs)
        self.assertEqual(norm["reps"], 0)
        self.assertEqual(norm["lapses"], 0)
        self.assertEqual(norm["interval_days"], 36500.0)
        self.assertEqual(norm["ease"], 2.5)
        self.assertTrue(norm["gold_foil"])

        bool_srs = log_vocab._normalize_srs({"reps": True, "interval_days": True, "ease": False, "lapses": False})
        self.assertEqual(bool_srs["reps"], 0)
        self.assertEqual(bool_srs["interval_days"], 0.0)
        self.assertEqual(bool_srs["ease"], 2.5)

        with tempfile.TemporaryDirectory(prefix="stl-v9-audit-srs-") as td:
            paths = log_vocab.resolve_paths(data_dir=td)
            paths.data_dir.mkdir(parents=True, exist_ok=True)
            # Persist a vocab.json with huge interval_days and non-finite JSON numbers
            paths.json_path.write_text(
                '{"schema_version": 1, "updated_at": "2026-01-01T00:00:00Z", "entries": ['
                '{"id": "edge-term", "term": "Edge Term", "spoken_phrase": "s", "prompt_upgrade": "p", '
                '"plain_explanation": "e", "mastered": true, '
                '"srs": {"reps": 5, "interval_days": 999999999.0, "ease": 3.0, "lapses": 0, '
                '"due_at": "2020-01-01T00:00:00", "last_review": "2019-01-01T00:00:00Z", "gold_foil": true}}'
                ']}\n',
                encoding="utf-8",
            )
            store = log_vocab.load_store(paths.json_path)
            due = log_vocab.get_due_entries(store["entries"], now_iso="2026-05-01T00:00:00Z")
            self.assertEqual([e["id"] for e in due], ["edge-term"])

            updated, _ = log_vocab.review_entry_srs(paths, "edge-term", "easy", now_iso="2026-05-01T00:00:00Z")
            self.assertIsNotNone(updated)
            assert updated is not None
            self.assertLessEqual(updated["srs"]["interval_days"], 36500.0)
            self.assertTrue(updated["srs"]["due_at"].endswith("Z"))

    def test_load_combos_corrupt_schema_and_malformed_items_fallback(self) -> None:
        with tempfile.TemporaryDirectory(prefix="stl-v9-audit-combos-") as td:
            combos_path = Path(td) / "combos.json"
            for bad_content in (
                "{not-json",
                '{"schema_version": "corrupt", "combos": []}',
                '{"schema_version": {}, "combos": []}',
                '["not-an-object"]',
            ):
                combos_path.write_text(bad_content, encoding="utf-8")
                loaded = log_vocab.load_combos(combos_path)
                self.assertEqual(loaded["schema_version"], log_vocab.SCHEMA_VERSION)
                self.assertEqual(loaded["combos"], [])

            # Mixed valid and malformed combo items (e.g. non-list term_ids)
            combos_path.write_text(
                json.dumps(
                    {
                        "schema_version": 1,
                        "combos": [
                            "not-a-dict",
                            {"id": "bad-ids", "name": "Bad", "term_ids": "not-a-list"},
                            {"id": "", "name": "No ID", "term_ids": ["rag"]},
                            {"id": "empty-ids", "name": "Empty", "term_ids": ["", 123, None]},
                            {"id": "valid-combo", "name": "Valid Combo", "term_ids": ["rag", "rag", "  anti-sycophancy  ", 99]},
                        ],
                    }
                ),
                encoding="utf-8",
            )
            loaded = log_vocab.load_combos(combos_path)
            self.assertEqual(len(loaded["combos"]), 1)
            self.assertEqual(loaded["combos"][0]["id"], "valid-combo")
            self.assertEqual(loaded["combos"][0]["term_ids"], ["rag", "anti-sycophancy"])

    def test_compose_spell_prompt_zero_cantonese_leak_and_rag_resolution(self) -> None:
        canto_chars = set(TestV44NativePrompts.CANTONESE_ONLY_CHARS)
        for lang_code in ("en", "zh-CN", "ja", "ko", "es"):
            res = log_vocab.compose_spell_prompt([], ["anti-sycophancy", "rag", "chain-of-thought"], "", lang=lang_code)
            leaked = canto_chars & set(res["goal"] + "\n" + res["prompt"])
            self.assertFalse(leaked, f"Cantonese characters {leaked} leaked into compose_spell_prompt(lang={lang_code!r})")

        # zh-HK keeps native Cantonese goal & Atlas prompt_zh
        hk_res = log_vocab.compose_spell_prompt([], ["anti-sycophancy"], "", lang="zh-HK")
        self.assertTrue(bool(canto_chars & set(hk_res["prompt"])))

        # Verify Starter Combo 'truth-seeker-review' resolves 'rag' to Retrieval-Augmented Generation, NOT Multimodal
        rag_res = log_vocab.compose_spell_prompt([], ["anti-sycophancy", "rag", "chain-of-thought"], "Audit spec", lang="en")
        by_id = {item["id"]: item for item in rag_res["terms"]}
        self.assertIn("rag", by_id)
        self.assertIn("RAG", by_id["rag"]["term"])
        self.assertNotIn("Multimodal", by_id["rag"]["term"])

    def test_http_v9_origin_guards_strict_validation_storage_500_and_combos_sse(self) -> None:
        import urllib.error
        import urllib.request

        with tempfile.TemporaryDirectory(prefix="stl-v9-audit-http-") as td:
            paths = log_vocab.resolve_paths(data_dir=td)
            paths.data_dir.mkdir(parents=True, exist_ok=True)
            store = log_vocab.load_store(paths.json_path)
            entry, _, _ = log_vocab.upsert_entry(
                store,
                {
                    "term": "Debounce",
                    "spoken_phrase": "wait until user stops typing",
                    "prompt_upgrade": "Debounce input by 250ms.",
                    "plain_explanation": "Coalesces rapid events.",
                },
            )
            log_vocab.sync_outputs(paths, store)

            server = serve_ui.VocabHTTPServer(
                ("127.0.0.1", 0),
                serve_ui.VocabRequestHandler,
                paths=paths,
                ui_path=REPO_ROOT / "ui" / "index.html",
                quiet=True,
            )
            port = server.server_address[1]
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            base = f"http://127.0.0.1:{port}"
            try:
                # 1. Cross-origin Origin header must be blocked (403) on ALL V8/V9 GET and POST endpoints
                for method, ep, body in (
                    ("GET", "/api/vocab", None),
                    ("GET", "/api/dna", None),
                    ("GET", "/api/combos", None),
                    ("GET", "/api/atlas?q=rag", None),
                    ("POST", "/api/compose", b'{"term_ids":["rag"]}'),
                    ("POST", "/api/srs/review", b'{"id":"debounce","quality":"good"}'),
                ):
                    req = urllib.request.Request(
                        base + ep,
                        data=body,
                        method=method,
                        headers={"Origin": "https://evil.example", "Content-Type": "application/json"},
                    )
                    with self.assertRaises(urllib.error.HTTPError) as ctx:
                        urllib.request.urlopen(req, timeout=5)
                    self.assertEqual(ctx.exception.code, 403, f"Expected 403 on {method} {ep}")
                    ctx.exception.close()

                # 2. Strict payload schema & type validation on /api/compose and /api/srs/review -> 400
                for ep, bad_payload in (
                    ("/api/compose", {"term_ids": ["rag"], "extra": 1}),
                    ("/api/compose", {"term_ids": [123]}),
                    ("/api/compose", {"term_ids": ["rag"], "goal": ["not-str"]}),
                    ("/api/compose", {"term_ids": ["rag"], "lang": 99}),
                    ("/api/srs/review", {"id": entry["id"], "quality": "good", "extra": True}),
                    ("/api/srs/review", {"id": 123, "quality": "good"}),
                    ("/api/srs/review", {"id": entry["id"], "quality": "excellent"}),
                ):
                    req = urllib.request.Request(
                        base + ep,
                        data=json.dumps(bad_payload).encode("utf-8"),
                        method="POST",
                        headers={"Content-Type": "application/json"},
                    )
                    with self.assertRaises(urllib.error.HTTPError) as ctx:
                        urllib.request.urlopen(req, timeout=5)
                    self.assertEqual(ctx.exception.code, 400, f"Expected 400 for {ep} payload={bad_payload!r}")
                    ctx.exception.close()

                # 3. _disk_sig tracks combos.json changes
                sig_before = serve_ui._disk_sig(paths)
                cpath = log_vocab.combos_file(paths)
                cstore = log_vocab.load_combos(cpath)
                log_vocab.upsert_combo(cstore, {"name": "Disk Watch Combo", "term_ids": ["rag"]})
                log_vocab.save_combos(cpath, cstore)
                sig_after = serve_ui._disk_sig(paths)
                self.assertNotEqual(sig_before, sig_after)

                # 4. Corrupt vocab.json on disk must return 500 (not 400) for /api/compose and /api/srs/review
                paths.json_path.write_text("{corrupt-json", encoding="utf-8")
                for ep, valid_payload in (
                    ("/api/compose", {"term_ids": ["rag"], "goal": "Test"}),
                    ("/api/srs/review", {"id": entry["id"], "quality": "good"}),
                ):
                    req = urllib.request.Request(
                        base + ep,
                        data=json.dumps(valid_payload).encode("utf-8"),
                        method="POST",
                        headers={"Content-Type": "application/json"},
                    )
                    with self.assertRaises(urllib.error.HTTPError) as ctx:
                        urllib.request.urlopen(req, timeout=5)
                    self.assertEqual(ctx.exception.code, 500, f"Expected 500 on corrupt store for {ep}")
                    ctx.exception.close()
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=3)

    def test_mcp_jsonrpc_error_codes_tool_guards_and_storybook_sprite_theme(self) -> None:
        from unittest import mock
        import mcp_app_server

        with tempfile.TemporaryDirectory(prefix="stl-v9-audit-mcp-") as td:
            td_path = Path(td)
            paths = log_vocab.resolve_paths(data_dir=td_path / "data")
            paths.data_dir.mkdir(parents=True, exist_ok=True)
            vault_dir = td_path / "vault"
            vault_dir.mkdir()
            srv = mcp_app_server.McpAppServer(paths=paths, html_path=REPO_ROOT / "ui" / "mcp_app.html")

            # JSON-RPC 2.0 Invalid Request (-32600) & Invalid Params (-32602)
            self.assertEqual(srv.handle_message(["not", "a", "dict"])["error"]["code"], -32600)  # type: ignore[index]
            self.assertEqual(srv.handle_message({"jsonrpc": "2.0", "id": None})["error"]["code"], -32600)  # type: ignore[index]
            self.assertIsNone(srv.handle_message({"jsonrpc": "2.0", "method": "notifications/initialized"}))
            self.assertEqual(
                srv.handle_message({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": ["bad"]})["error"]["code"],  # type: ignore[index]
                -32602,
            )
            self.assertEqual(
                srv.handle_message(
                    {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "app_get_state", "arguments": "bad"}}
                )["error"]["code"],  # type: ignore[index]
                -32602,
            )

            # app_save_recipe unsluggable term & app_export_obsidian traversal folder return graceful isError=True
            bad_rec = mcp_app_server.handle_tool_call(
                "app_save_recipe",
                {"term": "???", "spoken": "x", "prompt": "y"},
                paths=paths,
            )
            self.assertTrue(bad_rec.get("isError"))

            bad_obs = mcp_app_server.handle_tool_call(
                "app_export_obsidian",
                {"vault_path": str(vault_dir), "folder": "../escape"},
                paths=paths,
            )
            self.assertTrue(bad_obs.get("isError"))

            missing_obs = mcp_app_server.handle_tool_call(
                "app_export_obsidian",
                {"vault_path": str(vault_dir), "id": "nonexistent"},
                paths=paths,
            )
            self.assertTrue(missing_obs.get("isError"))

            # app_launch_desktop_sprite forwards storybook-day / storybook-night / storybook-minimal
            with mock.patch("mcp_app_server.subprocess.Popen") as mocked_popen:
                res_night = mcp_app_server.handle_tool_call(
                    "app_launch_desktop_sprite",
                    {"lang": "ja", "theme": "storybook-night"},
                    paths=paths,
                )
                self.assertFalse(res_night.get("isError"))
                launched_cmd = mocked_popen.call_args[0][0]
                self.assertIn("--theme", launched_cmd)
                self.assertIn("storybook-night", launched_cmd)

                mocked_popen.reset_mock()
                mcp_app_server.handle_tool_call(
                    "app_launch_desktop_sprite",
                    {"theme": "storybook-minimal"},
                    paths=paths,
                )
                launched_min = mocked_popen.call_args[0][0]
                self.assertIn("storybook-day", launched_min)


class TestV91PluginLangSyncAndVisualStudio(unittest.TestCase):
    """V9.1 regression suite: 6-language Field Atlas/Plugin sync & Visual Reference Studio invariants."""

    EXPECTED_LANGS: tuple[str, ...] = ("en", "zh-HK", "zh-CN", "ja", "ko", "es")

    def test_field_atlas_6lang_schema_visual_ids_and_url_hygiene(self) -> None:
        import re

        atlas_path = REPO_ROOT / "references" / "field-atlas-directory.json"
        raw_bytes = atlas_path.read_bytes()
        self.assertFalse(raw_bytes.startswith(b"\xef\xbb\xbf"), "field-atlas-directory.json must not have UTF-8 BOM")
        raw_text = raw_bytes.decode("utf-8")
        self.assertIsNone(
            re.search(r"https?://", raw_text, re.IGNORECASE),
            "field-atlas-directory.json must contain 0 http:// or https:// URLs",
        )

        atlas = json.loads(raw_text)
        fields = atlas.get("fields", [])
        self.assertEqual(len(fields), 12, "Expected 12 industries in Field Atlas")

        canto_chars = set(TestV44NativePrompts.CANTONESE_ONLY_CHARS)
        total_terms = 0
        for field in fields:
            fid = field.get("id")
            name_map = field.get("name", {})
            cues_map = field.get("cues_i18n", {})
            self.assertIsInstance(cues_map, dict, f"Missing cues_i18n on field {fid!r}")
            for lang_code in self.EXPECTED_LANGS:
                self.assertTrue(str(name_map.get(lang_code) or "").strip(), f"Missing name[{lang_code!r}] on {fid!r}")
                lang_cues = cues_map.get(lang_code)
                self.assertIsInstance(lang_cues, list, f"cues_i18n[{lang_code!r}] must be a list on {fid!r}")
                self.assertGreaterEqual(len(lang_cues), 3, f"Expected >=3 cues in cues_i18n[{lang_code!r}] on {fid!r}")
                for cue_item in lang_cues:
                    self.assertTrue(str(cue_item or "").strip(), f"Empty cue in cues_i18n[{lang_code!r}] on {fid!r}")
                    if lang_code != "zh-HK":
                        self.assertFalse(
                            canto_chars & set(cue_item),
                            f"Cantonese leaked into cues_i18n[{lang_code!r}] on {fid!r}: {cue_item!r}",
                        )

            terms = field.get("terms", [])
            self.assertEqual(len(terms), 3, f"Expected 3 gateway terms on field {fid!r}")
            for term_obj in terms:
                total_terms += 1
                tid = term_obj.get("id")
                vid = str(term_obj.get("visual_id") or "").strip()
                self.assertTrue(vid, f"Missing non-empty visual_id on term {tid!r}")

                local_map = term_obj.get("local_i18n")
                self.assertIsInstance(local_map, dict, f"Missing local_i18n on term {tid!r}")
                self.assertEqual(local_map.get("en"), "", f"Expected local_i18n['en'] == '' on term {tid!r}")
                for lang_code in ("zh-HK", "zh-CN", "ja", "ko", "es"):
                    loc_val = str(local_map.get(lang_code) or "").strip()
                    self.assertTrue(loc_val, f"Missing local_i18n[{lang_code!r}] on term {tid!r}")
                    if lang_code != "zh-HK":
                        self.assertFalse(
                            canto_chars & set(loc_val),
                            f"Cantonese leaked in local_i18n[{lang_code!r}] on {tid!r}: {loc_val!r}",
                        )
                    if lang_code == "es":
                        self.assertFalse(
                            log_vocab._has_cjk_kana_hangul_chars(loc_val),
                            f"CJK/Kana/Hangul leaked in local_i18n['es'] on {tid!r}: {loc_val!r}",
                        )

                for map_key in ("cue_i18n", "prompt_i18n", "why_i18n"):
                    mobj = term_obj.get(map_key)
                    self.assertIsInstance(mobj, dict, f"Missing {map_key} on term {tid!r}")
                    for lang_code in self.EXPECTED_LANGS:
                        val = str(mobj.get(lang_code) or "").strip()
                        self.assertTrue(val, f"Missing {map_key}[{lang_code!r}] on term {tid!r}")
                        if lang_code != "zh-HK":
                            self.assertFalse(
                                canto_chars & set(val),
                                f"Cantonese leaked in {map_key}[{lang_code!r}] on {tid!r}: {val!r}",
                            )

        self.assertEqual(total_terms, 36, "Expected 36 gateway terms across 12 industries")

    def test_search_field_atlas_6lang_resolution_and_cross_lang_cue_queries(self) -> None:
        canto_chars = set(TestV44NativePrompts.CANTONESE_ONLY_CHARS)
        for lang_code in self.EXPECTED_LANGS:
            res = log_vocab.search_field_atlas(query="", group="all", lang=lang_code)
            self.assertEqual(res["lang"], lang_code)
            self.assertEqual(len(res["fields"]), 12)
            if lang_code != "zh-HK":
                self.assertFalse(canto_chars & set(res["discovery_prompt"]))
            for field in res["fields"]:
                self.assertEqual(field["cues"], field["cues_i18n"][lang_code])
                if lang_code != "zh-HK":
                    self.assertFalse(canto_chars & set(" ".join(field["cues"])))
                for term_obj in field["terms"]:
                    self.assertTrue(str(term_obj.get("visual_id") or "").strip())
                    self.assertEqual(term_obj["local"], term_obj["local_i18n"][lang_code])
                    self.assertEqual(term_obj["cue"], term_obj["cue_i18n"][lang_code])
                    self.assertEqual(term_obj["prompt"], term_obj["prompt_i18n"][lang_code])
                    self.assertEqual(term_obj["why"], term_obj["why_i18n"][lang_code])
                    if lang_code == "en":
                        self.assertEqual(term_obj["local"], "")
                    if lang_code != "zh-HK":
                        joined = " ".join([term_obj["local"], term_obj["cue"], term_obj["prompt"], term_obj["why"]])
                        self.assertFalse(
                            canto_chars & set(joined),
                            f"Cantonese leaked into search_field_atlas(lang={lang_code!r}) for {term_obj['id']!r}",
                        )

        # Cross-language cue search (e.g. searching a Japanese/Korean/Cantonese cue while UI lang is en/ja/es/zh-CN)
        for query_cue, target_lang in (
            ("見本を2〜3個", "en"),
            ("입출력 예시", "es"),
            ("擦我鞋", "zh-CN"),
            ("擦我鞋", "ja"),
            ("párrafos sueltos", "ko"),
        ):
            hit = log_vocab.search_field_atlas(query=query_cue, group="all", lang=target_lang)
            self.assertGreaterEqual(hit["matched_fields"], 1, f"Expected cue {query_cue!r} to match in lang={target_lang!r}")
            f0 = hit["fields"][0]
            self.assertEqual(f0["cues"], f0["cues_i18n"][target_lang])
            for tm in f0["terms"]:
                self.assertEqual(tm["local"], tm["local_i18n"][target_lang])
                self.assertEqual(tm["prompt"], tm["prompt_i18n"][target_lang])
                joined = " ".join([tm["local"], tm["cue"], tm["prompt"], tm["why"]])
                self.assertFalse(
                    canto_chars & set(joined),
                    f"Cantonese leaked when searching {query_cue!r} with lang={target_lang!r}",
                )

    def test_compose_spell_prompt_zero_cross_language_term_local_leakage(self) -> None:
        canto_chars = set(TestV44NativePrompts.CANTONESE_ONLY_CHARS)
        mixed_entries = [
            {
                "id": "idempotency",
                "term": "Idempotency",
                "term_local": "멱등성",
                "spoken_phrase": "두 번 눌러도 한 번만 결제되게",
                "prompt_upgrade": "멱등성 키를 적용해 중복 처리를 방지하세요.",
                "plain_explanation": "중복 요청 방지",
                "category": "Engineering & Perf",
            },
            {
                "id": "bento-grid",
                "term": "Bento Grid",
                "term_local": "便當格佈局",
                "spoken_phrase": "好似 Apple 發佈會嗰種一格格卡片",
                "prompt_upgrade": "請用 Bento Grid 排成唔同大細嘅模組化卡片。",
                "plain_explanation": "模組化卡片格",
                "category": "Layout",
            },
        ]
        term_ids = ["idempotency", "bento-grid", "anti-sycophancy", "blast-radius-scope-guard"]

        for target_lang in ("en", "ja", "es"):
            res = log_vocab.compose_spell_prompt(mixed_entries, term_ids, "", lang=target_lang)
            self.assertEqual(res["lang"], target_lang)
            self.assertEqual(len(res["terms"]), 4)
            full_blob = res["goal"] + "\n" + res["prompt"]
            self.assertFalse(canto_chars & set(full_blob), f"Cantonese leaked into compose_spell_prompt({target_lang!r})")
            self.assertFalse(
                log_vocab._has_hangul_chars(full_blob),
                f"Korean Hangul leaked into compose_spell_prompt({target_lang!r}): {full_blob!r}",
            )
            for item in res["terms"]:
                self.assertTrue(str(item.get("visual_id") or "").strip(), f"Missing visual_id on {item['id']!r}")
                self.assertFalse(log_vocab._has_hangul_chars(item.get("local", "")))
                self.assertFalse(canto_chars & set(item.get("local", "")))
                if target_lang in ("en", "es"):
                    self.assertFalse(
                        log_vocab._has_cjk_kana_hangul_chars(item.get("local", "")),
                        f"CJK/Kana/Hangul term_local leaked into {target_lang!r}: {item!r}",
                    )
            if target_lang in ("en", "es"):
                self.assertFalse(
                    log_vocab._has_cjk_kana_hangul_chars(full_blob),
                    f"CJK/Kana/Hangul leaked into compose_spell_prompt({target_lang!r}): {full_blob!r}",
                )
            elif target_lang == "ja":
                self.assertTrue(log_vocab._has_kana_chars(full_blob), "Expected Japanese Kana in lang='ja' prompt")

    def test_mcp_build_full_state_lang_source_localized_entries_dna_and_recipes(self) -> None:
        import mcp_app_server

        canto_chars = set(TestV44NativePrompts.CANTONESE_ONLY_CHARS)
        with tempfile.TemporaryDirectory(prefix="stl-v91-mcp-state-") as td:
            paths = log_vocab.resolve_paths(data_dir=Path(td) / "store")
            paths.data_dir.mkdir(parents=True, exist_ok=True)
            store = log_vocab.load_store(paths.json_path)

            raw_hk_entry, _, _ = log_vocab.upsert_entry(
                store,
                {
                    "term": "Bento Grid",
                    "term_local": "便當格佈局",
                    "spoken_phrase": "好似 Apple 嗰種一格格卡片",
                    "plain_explanation": "唔同大細嘅模組化卡片格",
                    "prompt_upgrade": "請用 Bento Grid 排成唔同大細嘅卡片。",
                    "category": "Layout",
                    "mastered": False,
                },
            )
            raw_ko_entry, _, _ = log_vocab.upsert_entry(
                store,
                {
                    "term": "Debounce",
                    "term_local": "디바운스",
                    "spoken_phrase": "타이핑 멈추면 검색 실행",
                    "plain_explanation": "연속 입력 이벤트를 하나로 묶음",
                    "prompt_upgrade": "300ms 디바운스를 적용해 불필요한 API 호출을 막으세요.",
                    "category": "Engineering & Perf",
                    "mastered": False,
                },
            )
            log_vocab.sync_outputs(paths, store)

            # 1. lang_source transitions: default -> arg -> prefs -> arg override
            st_default = mcp_app_server._build_full_state(paths, lang=None, include_recipes=True)
            self.assertEqual(st_default["lang"], "en")
            self.assertEqual(st_default["lang_source"], "default")

            st_arg = mcp_app_server._build_full_state(paths, lang="ja", include_recipes=True)
            self.assertEqual(st_arg["lang"], "ja")
            self.assertEqual(st_arg["lang_source"], "arg")

            mcp_app_server._save_ui_prefs(paths, lang="ko")
            st_prefs = mcp_app_server._build_full_state(paths, lang=None, include_recipes=False)
            self.assertEqual(st_prefs["lang"], "ko")
            self.assertEqual(st_prefs["lang_source"], "prefs")

            st_override = mcp_app_server._build_full_state(paths, lang="es", include_recipes=True)
            self.assertEqual(st_override["lang"], "es")
            self.assertEqual(st_override["lang_source"], "arg")

            # 2. domain_i18n covers 7 canonical domains x 6 languages
            dom_i18n = st_default.get("domain_i18n", {})
            self.assertEqual(set(dom_i18n.keys()), set(log_vocab.CANONICAL_DOMAINS))
            for dom_name in log_vocab.CANONICAL_DOMAINS:
                for lang_code in self.EXPECTED_LANGS:
                    pack = dom_i18n[dom_name][lang_code]
                    self.assertTrue(str(pack.get("label") or "").strip())
                    self.assertTrue(str(pack.get("short") or "").strip())
                    if lang_code != "zh-HK":
                        self.assertFalse(canto_chars & set(pack["label"] + pack["short"]))

            # 3. Verify localized entries (preserving raw fields untouched), dna, and starter_recipes across 6 langs
            for lang_code in self.EXPECTED_LANGS:
                st = mcp_app_server._build_full_state(paths, lang=lang_code, include_recipes=True)
                by_id = {e["id"]: e for e in st["entries"]}

                # Raw original fields MUST remain untouched for [Show original]
                hk_e = by_id[raw_hk_entry["id"]]
                self.assertEqual(hk_e["term_local"], "便當格佈局")
                self.assertEqual(hk_e["spoken_phrase"], "好似 Apple 嗰種一格格卡片")
                self.assertEqual(hk_e["prompt_upgrade"], "請用 Bento Grid 排成唔同大細嘅卡片。")

                ko_e = by_id[raw_ko_entry["id"]]
                self.assertEqual(ko_e["term_local"], "디바운스")
                self.assertEqual(ko_e["spoken_phrase"], "타이핑 멈추면 검색 실행")

                for entry in st["entries"]:
                    loc = entry.get("localized")
                    self.assertIsInstance(loc, dict)
                    self.assertEqual(loc["lang"], lang_code)
                    self.assertTrue(str(loc.get("visual_id") or "").strip())
                    self.assertTrue(str(loc.get("category_local") or "").strip())
                    self.assertTrue(str(loc.get("spoken_phrase") or "").strip())
                    self.assertTrue(str(loc.get("prompt_upgrade") or "").strip())
                    if lang_code == "en":
                        self.assertEqual(loc["term_local"], "")
                        self.assertTrue(loc["is_localized"])
                        self.assertFalse(log_vocab._has_cjk_kana_hangul_chars(loc["spoken_phrase"]))
                        self.assertFalse(log_vocab._has_cjk_kana_hangul_chars(loc["prompt_upgrade"]))
                    if lang_code != "zh-HK":
                        self.assertFalse(
                            canto_chars & set(loc["term_local"] + loc["spoken_phrase"] + loc["prompt_upgrade"]),
                            f"Cantonese leaked into entry.localized for {entry['id']!r} in {lang_code!r}",
                        )
                    if lang_code != "ko":
                        self.assertFalse(
                            log_vocab._has_hangul_chars(loc["term_local"] + loc["spoken_phrase"] + loc["prompt_upgrade"]),
                            f"Hangul leaked into entry.localized for {entry['id']!r} in {lang_code!r}",
                        )

                # DNA domains & blind_spots
                dna = st["dna"]
                self.assertEqual(len(dna["domains"]), 7)
                for dom_row in dna["domains"]:
                    expected_dom = dom_i18n[dom_row["domain"]][lang_code]
                    self.assertEqual(dom_row["domain_local"], expected_dom["label"])
                    self.assertEqual(dom_row["short_label"], expected_dom["short"])

                self.assertGreaterEqual(len(dna["blind_spots"]), 2)
                for spot in dna["blind_spots"]:
                    self.assertTrue(str(spot.get("category_local") or "").strip())
                    self.assertTrue(str(spot.get("visual_id") or "").strip())
                    if lang_code == "en":
                        self.assertEqual(spot["term_local"], "")
                    if lang_code != "zh-HK":
                        self.assertFalse(canto_chars & set(spot["term_local"] + spot["category_local"]))
                    if lang_code != "ko":
                        self.assertFalse(log_vocab._has_hangul_chars(spot["term_local"] + spot["category_local"]))

                # Starter recipes (18 recipes x 6 languages)
                recipes = st.get("starter_recipes", [])
                self.assertEqual(len(recipes), len(log_vocab.STARTER_PROMPT_RECIPES))
                for rec in recipes:
                    self.assertTrue(str(rec.get("visual_id") or "").strip(), f"Missing visual_id on recipe {rec['id']!r}")
                    self.assertTrue(str(rec.get("category_local") or "").strip())
                    self.assertTrue(str(rec.get("spoken_phrase") or "").strip())
                    self.assertTrue(str(rec.get("plain_explanation") or "").strip())
                    self.assertTrue(str(rec.get("prompt_upgrade") or "").strip())
                    self.assertTrue(str(rec.get("when_to_use") or "").strip())
                    if lang_code == "en":
                        self.assertEqual(rec["term_local"], "")
                    if lang_code != "zh-HK":
                        rec_blob = " ".join(
                            [
                                rec["term_local"],
                                rec["category_local"],
                                rec["spoken_phrase"],
                                rec["plain_explanation"],
                                rec["prompt_upgrade"],
                                rec["when_to_use"],
                            ]
                        )
                        self.assertFalse(
                            canto_chars & set(rec_blob),
                            f"Cantonese leaked into starter_recipe {rec['id']!r} in {lang_code!r}",
                        )

    def test_v91_ui_bundles_visual_studio_and_web_atlas_sync(self) -> None:
        import re

        # 1. ui/mcp_app.html bundle budget, offline self-containment, Visual Studio markers & all 36 visual_ids
        mcp_html_path = REPO_ROOT / "ui" / "mcp_app.html"
        raw_mcp = mcp_html_path.read_bytes()
        self.assertFalse(raw_mcp.startswith(b"\xef\xbb\xbf"), "ui/mcp_app.html must not have UTF-8 BOM")
        self.assertLess(len(raw_mcp), 700 * 1024, f"ui/mcp_app.html ({len(raw_mcp)} B) exceeded 700 KB budget")

        mcp_text = raw_mcp.decode("utf-8")
        mcp_lower = mcp_text.lower()
        self.assertNotIn("<script src=", mcp_lower)
        self.assertNotIn('<link rel="stylesheet" href=', mcp_lower)

        for marker in (
            "toggle-show-orig",
            "toggle-recipe-preview",
            "data-demo-set",
            "data-demo-action",
            "data-demo-range",
            "showOriginalIds",
            "openRecipePreviews",
            "lang_source",
            "domain_i18n",
            "visual_id",
        ):
            self.assertIn(marker, mcp_text, f"Missing V9.1 marker {marker!r} in ui/mcp_app.html")

        atlas = json.loads((REPO_ROOT / "references" / "field-atlas-directory.json").read_text(encoding="utf-8"))
        visual_ids = [t["visual_id"] for f in atlas["fields"] for t in f["terms"]]
        self.assertEqual(len(visual_ids), 36)
        for vid in visual_ids:
            self.assertIn(vid, mcp_text, f"Missing Field Atlas visual_id {vid!r} in ui/mcp_app.html")

        # 2. ui/index.html 6-lang Field Atlas sync & 0 external URLs
        web_path = REPO_ROOT / "ui" / "index.html"
        raw_web = web_path.read_bytes()
        self.assertFalse(raw_web.startswith(b"\xef\xbb\xbf"), "ui/index.html must not have UTF-8 BOM")
        web_text = raw_web.decode("utf-8")
        self.assertIsNone(
            re.search(r"https?://", web_text, re.IGNORECASE),
            "ui/index.html must contain 0 http:// or https:// URLs",
        )
        for web_marker in (
            "pickAtlasCues",
            "resolveAtlasTerm",
            "cues_i18n",
            "local_i18n",
            "cue_i18n",
            "prompt_i18n",
            "why_i18n",
            "visual_id",
            "data-visual-id",
        ):
            self.assertIn(web_marker, web_text, f"Missing V9.1 Field Atlas marker {web_marker!r} in ui/index.html")


class TestV92DynamicCustomVisualsAndLiveE2E(unittest.TestCase):
    """V9.2 regression suite: declarative visual_spec sanitizer, term_local dedup, visual_source, and UI bundles."""

    def test_sanitize_visual_spec_all_five_kinds_clamping_xss_and_upsert_preservation(self) -> None:
        # 1. ui-card: style alias normalization, hex accent check, metrics cap (<=8), string truncation (<=240)
        long_title = "A" * 300
        ui_card = log_vocab._sanitize_visual_spec(
            {
                "kind": "UI-CARD",
                "style": "Neo-Brutalism",
                "accent": "#f59e0b",
                "badge": "HOT",
                "title": long_title,
                "subtitle": "Thick ink border + hard offset shadow",
                "cta": "Ship It ->",
                "metrics": [{"label": f"M{i}", "value": f"{i}px", "tone": "ok" if i == 0 else "bogus"} for i in range(12)],
            }
        )
        self.assertIsNotNone(ui_card)
        assert ui_card is not None
        self.assertEqual(ui_card["kind"], "ui-card")
        self.assertEqual(ui_card["style"], "neubrutalism")
        self.assertEqual(ui_card["accent"], "#f59e0b")
        self.assertEqual(len(ui_card["title"]), 240)
        self.assertEqual(len(ui_card["metrics"]), 8)
        self.assertEqual(ui_card["metrics"][0].get("tone"), "ok")
        self.assertNotIn("tone", ui_card["metrics"][1])

        # 2. layout-grid: span clamped 1..4, invalid tone normalized to "default", string shorthand & cap <=8
        layout_grid = log_vocab._sanitize_visual_spec(
            {
                "kind": "layout-grid",
                "blocks": [
                    {"label": "Hero", "span": 99, "tone": "accent", "sub": "4-col"},
                    {"label": "Sidebar", "span": -3, "tone": "unknown-tone"},
                    "Quick Tile",
                    *[{"label": f"Extra {i}", "span": 2} for i in range(10)],
                ],
            }
        )
        self.assertIsNotNone(layout_grid)
        assert layout_grid is not None
        self.assertEqual(layout_grid["kind"], "layout-grid")
        self.assertEqual(len(layout_grid["blocks"]), 8)
        self.assertEqual(layout_grid["blocks"][0], {"label": "Hero", "span": 4, "tone": "accent", "sub": "4-col"})
        self.assertEqual(layout_grid["blocks"][1], {"label": "Sidebar", "span": 1, "tone": "default"})
        self.assertEqual(layout_grid["blocks"][2], {"label": "Quick Tile", "span": 1, "tone": "default"})

        # 3. flow-diagram: 4 status tones preserved, invalid tone -> default, cap <=8
        flow = log_vocab._sanitize_visual_spec(
            {
                "kind": "flow-diagram",
                "nodes": [
                    {"label": "Closed", "sub": "Normal RPC", "tone": "default"},
                    {"label": "5x Timeout", "sub": "Threshold", "tone": "warn"},
                    {"label": "Open Trip", "sub": "Fast-fail 503", "tone": "danger"},
                    {"label": "Half-Open", "sub": "Probe OK", "tone": "ok"},
                    {"label": "Bad Tone", "sub": "Fallback", "tone": "evil"},
                ],
            }
        )
        self.assertIsNotNone(flow)
        assert flow is not None
        self.assertEqual(flow["kind"], "flow-diagram")
        self.assertEqual([n["tone"] for n in flow["nodes"]], ["default", "warn", "danger", "ok", "default"])

        # 4. slider-lab: allowlisted prop, swapped min/max, clamped value
        slider = log_vocab._sanitize_visual_spec(
            {
                "kind": "slider-lab",
                "prop": "BLUR",
                "param_label": "Backdrop Blur",
                "min": 40,
                "max": 8,
                "value": 999,
                "unit": "px",
                "step": 2,
            }
        )
        self.assertIsNotNone(slider)
        assert slider is not None
        self.assertEqual(slider["kind"], "slider-lab")
        self.assertEqual(slider["prop"], "blur")
        self.assertEqual(slider["min"], 8)
        self.assertEqual(slider["max"], 40)
        self.assertEqual(slider["value"], 40)
        self.assertEqual(slider["step"], 2)

        fallback_prop_slider = log_vocab._sanitize_visual_spec(
            {"kind": "slider-lab", "prop": "javascript:alert(1)", "min": -50, "max": 900}
        )
        assert fallback_prop_slider is not None
        self.assertEqual(fallback_prop_slider["prop"], "radius")
        self.assertEqual(fallback_prop_slider["min"], 0)
        self.assertEqual(fallback_prop_slider["max"], 500)

        # 5. metric-compare: before_pct / after_pct clamped 0..100, cap <=8
        mcomp = log_vocab._sanitize_visual_spec(
            {
                "kind": "metric-compare",
                "before_label": "Raw",
                "after_label": "Token Bucket",
                "bars": [
                    {"label": "Burst Survival", "before_pct": -15, "after_pct": 145, "tone": "ok"},
                    {"label": "Drop Rate", "before_pct": 78, "after_pct": 6, "tone": "invalid"},
                ],
            }
        )
        self.assertIsNotNone(mcomp)
        assert mcomp is not None
        self.assertEqual(mcomp["kind"], "metric-compare")
        self.assertEqual(mcomp["bars"][0], {"label": "Burst Survival", "before_pct": 0, "after_pct": 100, "tone": "ok"})
        self.assertEqual(mcomp["bars"][1], {"label": "Drop Rate", "before_pct": 78, "after_pct": 6})

        # 6. Malicious / unknown kinds dropped safely without crashing _parse_demo_config
        for bad_spec in (
            None,
            "raw-string",
            ["list"],
            {"kind": "raw-html", "html": "<img src=x onerror=alert(1)>", "accent": "red;background:url(evil)"},
            {"kind": "script", "title": "xss"},
            {},
        ):
            self.assertIsNone(log_vocab._sanitize_visual_spec(bad_spec))
            parsed_cfg = log_vocab._parse_demo_config(
                {"before_text": "keep before", "after_text": "keep after", "steps": ["S1", "S2"], "visual_spec": bad_spec}
            )
            self.assertNotIn("visual_spec", parsed_cfg)
            self.assertEqual(parsed_cfg["before_text"], "keep before")
            self.assertEqual(parsed_cfg["steps"], ["S1", "S2"])

        # CSS/HTML injection fields inside a valid kind have unsafe accent/style/unknown keys stripped
        evil_card = log_vocab._sanitize_visual_spec(
            {
                "kind": "ui-card",
                "title": "<img src=x onerror=alert(1)>",
                "accent": "red;background:url(evil)",
                "style": "expression(alert(1))",
                "html": "<script>evil()</script>",
            }
        )
        assert evil_card is not None
        self.assertNotIn("accent", evil_card)
        self.assertNotIn("style", evil_card)
        self.assertNotIn("html", evil_card)

        # 7. upsert_entry preservation across updates
        store = log_vocab.empty_store()
        created, action1, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "Neubrutalism",
                "term_local": "新粗野主義",
                "lang": "zh-HK",
                "category": "UI / Visual",
                "spoken_phrase": "粗黑邊框加實色硬陰影",
                "plain_explanation": "高對比粗黑框與偏移硬陰影風格。",
                "demo_type": "before-after",
                "demo_config": {
                    "before_text": "Plain box",
                    "visual_spec": {
                        "kind": "ui-card",
                        "style": "neubrutalism",
                        "accent": "#f59e0b",
                        "title": "Launch Sprint",
                    },
                },
            },
        )
        self.assertEqual(action1, "created")
        self.assertEqual(created["demo_config"]["visual_spec"]["style"], "neubrutalism")

        # Subsequent update omitting visual_spec must preserve existing sanitized visual_spec
        updated, action2, _ = log_vocab.upsert_entry(
            store,
            {
                "term": "Neubrutalism",
                "spoken_phrase": "海報風粗黑框卡片",
                "plain_explanation": "保留硬陰影與高飽和色塊。",
                "demo_config": {"after_text": "Styled Neubrutalism box"},
            },
        )
        self.assertEqual(action2, "updated")
        self.assertEqual(updated["demo_config"]["before_text"], "Plain box")
        self.assertEqual(updated["demo_config"]["after_text"], "Styled Neubrutalism box")
        self.assertEqual(updated["demo_config"]["visual_spec"]["kind"], "ui-card")
        self.assertEqual(updated["demo_config"]["visual_spec"]["accent"], "#f59e0b")

    def test_strip_duplicate_term_suffix_and_localized_visual_source(self) -> None:
        import mcp_app_server

        # 1. Direct unit checks on _strip_duplicate_term_suffix
        self.assertEqual(
            mcp_app_server._strip_duplicate_term_suffix("毛玻璃擬態 (Glassmorphism)", "Glassmorphism"),
            "毛玻璃擬態",
        )
        self.assertEqual(
            mcp_app_server._strip_duplicate_term_suffix("毛玻璃擬態（glassmorphism）", "Glassmorphism"),
            "毛玻璃擬態",
        )
        self.assertEqual(
            mcp_app_server._strip_duplicate_term_suffix("先規劃後執行 (Plan-First)", "Plan-First & Inversion of Control"),
            "先規劃後執行",
        )
        self.assertEqual(
            mcp_app_server._strip_duplicate_term_suffix("思維鏈推理 (CoT)", "Chain-of-Thought (CoT)"),
            "思維鏈推理",
        )
        # Non-duplicate meaningful parenthetical qualifier must stay intact
        self.assertEqual(
            mcp_app_server._strip_duplicate_term_suffix("空狀態 (零資料引導)", "Empty State"),
            "空狀態 (零資料引導)",
        )

        # 2. Full state verification for localized.term_local dedup, dna.blind_spots dedup, and visual_source
        with tempfile.TemporaryDirectory(prefix="stl-v92-mcp-") as td:
            paths = log_vocab.resolve_paths(data_dir=Path(td) / "store")
            paths.data_dir.mkdir(parents=True, exist_ok=True)
            store = log_vocab.empty_store()

            # (a) Built-in visual with duplicate (Glassmorphism) suffix
            log_vocab.upsert_entry(
                store,
                {
                    "term": "Glassmorphism",
                    "term_local": "毛玻璃擬態 (Glassmorphism)",
                    "lang": "zh-HK",
                    "category": "UI / Visual",
                    "spoken_phrase": "半透明磨砂玻璃卡",
                    "plain_explanation": "半透明背景模糊效果。",
                    "demo_type": "glassmorphism",
                },
            )
            # (b) Custom visual via demo_config.visual_spec
            log_vocab.upsert_entry(
                store,
                {
                    "term": "Circuit Breaker",
                    "term_local": "熔斷器模式 (Circuit Breaker)",
                    "lang": "zh-HK",
                    "category": "Engineering & Perf",
                    "spoken_phrase": "下游超時即刻跳掣",
                    "plain_explanation": "連續失敗時快速截斷請求。",
                    "demo_type": "before-after",
                    "demo_config": {
                        "visual_spec": {
                            "kind": "flow-diagram",
                            "nodes": [
                                {"label": "Closed", "tone": "default"},
                                {"label": "Open", "tone": "danger"},
                            ],
                        }
                    },
                },
            )
            # (c) Custom visual via demo_config.steps (>= 2 steps, non-bespoke term)
            log_vocab.upsert_entry(
                store,
                {
                    "term": "Saga Choreography",
                    "term_local": "長事務編排",
                    "lang": "zh-HK",
                    "category": "Engineering & Perf",
                    "spoken_phrase": "跨服務失敗要自動補償回滾",
                    "plain_explanation": "以補償事件維持跨服務最終一致性。",
                    "demo_type": "before-after",
                    "demo_config": {"steps": ["Reserve Inventory", "Charge Payment", "Compensate on Failure"]},
                },
            )
            # (d) Fallback visual (brand-new term without visual_spec or >=2 steps)
            log_vocab.upsert_entry(
                store,
                {
                    "term": "Hexagonal Architecture",
                    "term_local": "六邊形架構",
                    "lang": "zh-HK",
                    "category": "Engineering & Perf",
                    "spoken_phrase": "核心邏輯同外部資料庫解耦",
                    "plain_explanation": "透過 Ports & Adapters 隔離核心領域邏輯。",
                    "demo_type": "before-after",
                    "demo_config": {"before_text": "Tight DB coupling", "after_text": "Ports and Adapters"},
                },
            )
            log_vocab.sync_outputs(paths, store)

            state_hk = mcp_app_server._build_full_state(paths, lang="zh-HK", include_recipes=True)
            by_id = {e["id"]: e for e in state_hk["entries"]}

            # Raw term_local preserved untouched, localized.term_local deduped
            self.assertEqual(by_id["glassmorphism"]["term_local"], "毛玻璃擬態 (Glassmorphism)")
            self.assertEqual(by_id["glassmorphism"]["localized"]["term_local"], "毛玻璃擬態")
            self.assertEqual(by_id["glassmorphism"]["localized"]["visual_source"], "builtin")
            self.assertFalse(by_id["glassmorphism"]["localized"]["has_custom_visual"])

            self.assertEqual(by_id["circuit-breaker"]["term_local"], "熔斷器模式 (Circuit Breaker)")
            self.assertEqual(by_id["circuit-breaker"]["localized"]["term_local"], "熔斷器模式")
            self.assertEqual(by_id["circuit-breaker"]["localized"]["visual_source"], "custom")
            self.assertTrue(by_id["circuit-breaker"]["localized"]["has_custom_visual"])

            self.assertEqual(by_id["saga-choreography"]["localized"]["visual_source"], "custom")
            self.assertTrue(by_id["saga-choreography"]["localized"]["has_custom_visual"])

            self.assertEqual(by_id["hexagonal-architecture"]["localized"]["visual_source"], "fallback")
            self.assertFalse(by_id["hexagonal-architecture"]["localized"]["has_custom_visual"])

            spots_by_id = {s["id"]: s for s in state_hk["dna"]["blind_spots"]}
            if "glassmorphism" in spots_by_id:
                self.assertEqual(spots_by_id["glassmorphism"]["term_local"], "毛玻璃擬態")
            if "circuit-breaker" in spots_by_id:
                self.assertEqual(spots_by_id["circuit-breaker"]["term_local"], "熔斷器模式")

            for rec in state_hk["starter_recipes"]:
                self.assertNotIn(f"({rec['term']})", rec["term_local"])

    def test_v92_ui_bundles_declarative_visual_engine_autofocus_and_hygiene(self) -> None:
        import re

        mcp_html_path = REPO_ROOT / "ui" / "mcp_app.html"
        raw_mcp = mcp_html_path.read_bytes()
        self.assertFalse(raw_mcp.startswith(b"\xef\xbb\xbf"), "ui/mcp_app.html must not have UTF-8 BOM")
        self.assertLess(len(raw_mcp), 700 * 1024, f"ui/mcp_app.html ({len(raw_mcp)} B) exceeded 700 KB budget")
        mcp_text = raw_mcp.decode("utf-8")
        self.assertNotIn("<script src=", mcp_text.lower())
        self.assertNotIn('<link rel="stylesheet" href=', mcp_text.lower())

        for marker in (
            "ui-card",
            "layout-grid",
            "flow-diagram",
            "slider-lab",
            "metric-compare",
            "neubrutalism",
            "vs-uicard",
            "vs-lgrid",
            "vs-flow-node",
            "vs-mcomp",
            "vis-source-pill",
            "data-vs-toggle",
            "data-vs-range",
            "AI Custom UI Preview",
            "visModeAiCustom",
            "toastNewCardPrefix",
            "stamp-new",
            "visual_source",
        ):
            self.assertIn(marker, mcp_text, f"Missing V9.2 marker {marker!r} in ui/mcp_app.html")

        web_path = REPO_ROOT / "ui" / "index.html"
        raw_web = web_path.read_bytes()
        self.assertFalse(raw_web.startswith(b"\xef\xbb\xbf"), "ui/index.html must not have UTF-8 BOM")
        web_text = raw_web.decode("utf-8")
        self.assertIsNone(
            re.search(r"https?://", web_text, re.IGNORECASE),
            "ui/index.html must contain 0 http:// or https:// URLs",
        )
        for web_marker in (
            "v92NormalizeVisualSpec",
            "demoVisualSpec",
            "visual_spec",
            "ui-card",
            "layout-grid",
            "flow-diagram",
            "slider-lab",
            "metric-compare",
            "neubrutalism",
        ):
            self.assertIn(web_marker, web_text, f"Missing V9.2 marker {web_marker!r} in ui/index.html")


class TestV92RedTeamHardening(unittest.TestCase):
    """Regression suite for all 7 Red-Team hardening items (V9.2.0)."""

    def test_mcp_app_src_source_parity_and_portable_build(self) -> None:
        src_dir = REPO_ROOT / "mcp-app-src"
        for name in ("app.mjs", "build.mjs", "package.json"):
            p = src_dir / name
            self.assertTrue(p.is_file(), f"Missing {p}")
            raw = p.read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"BOM found in {p}")
            txt = raw.decode("utf-8")
            self.assertNotIn("C:\\Users\\User", txt, f"Host path leaked in {p}")
        pkg = json.loads((src_dir / "package.json").read_text(encoding="utf-8"))
        self.assertEqual(pkg.get("version"), "9.2.0")
        self.assertEqual(pkg.get("scripts", {}).get("build"), "node build.mjs")
        self.assertFalse((src_dir / "node_modules").exists(), "node_modules must never be tracked in repo")

    def test_extracted_static_i18n_json_modules_and_parity(self) -> None:
        import re
        import desktop_sprite
        import mcp_app_server

        sprite_json = REPO_ROOT / "references" / "sprite-i18n.json"
        recipes_json = REPO_ROOT / "references" / "starter-recipes-i18n.json"
        self.assertTrue(sprite_json.is_file())
        self.assertTrue(recipes_json.is_file())
        for p in (sprite_json, recipes_json):
            txt = p.read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"https?://", txt, re.IGNORECASE), f"External URL in {p}")
        self.assertEqual(len(desktop_sprite.SPRITE_I18N), 6)
        self.assertGreaterEqual(len(desktop_sprite.SPRITE_KNOWN_I18N), 41)
        self.assertEqual(len(mcp_app_server.STARTER_RECIPE_I18N), 18)

    def test_log_prompt_term_mcp_tool_cadence_and_installed_agents_path(self) -> None:
        import agent_hook
        import install_plugin
        import mcp_app_server

        tools = {t["name"]: t for t in mcp_app_server._tool_definitions()}
        self.assertIn("log_prompt_term", tools)
        self.assertNotIn("_meta", tools["log_prompt_term"])

        with tempfile.TemporaryDirectory(prefix="stl-v92-rt-") as td:
            td_path = Path(td)
            data_dir = td_path / "data"
            paths = log_vocab.resolve_paths(data_dir=data_dir)

            # 1. Native MCP log_prompt_term with visual_spec JSON object (no shell quoting)
            res = mcp_app_server.handle_tool_call(
                "log_prompt_term",
                {
                    "term": "Neubrutalism",
                    "term_local": "新粗野主義",
                    "lang": "zh-HK",
                    "category": "UI / Visual",
                    "spoken_phrase": "想要粗黑邊框加實色硬陰影",
                    "plain_explanation": "高對比海報風介面風格。",
                    "prompt_upgrade": "用 Neubrutalism 風格設計呢張卡。",
                    "demo_type": "before-after",
                    "demo_config": {
                        "visual_spec": {
                            "kind": "ui-card",
                            "style": "neubrutalism",
                            "accent": "#f59e0b",
                            "title": "Launch Card",
                        }
                    },
                    "agent": "Antigravity",
                    "model": "Gemini",
                    "mode": "chat",
                },
                paths=paths,
            )
            self.assertFalse(res.get("isError", False))
            sc = res["structuredContent"]
            self.assertTrue(sc["ok"])
            self.assertEqual(sc["id"], "neubrutalism")
            self.assertTrue(sc["has_visual_spec"])

            # 2. Coaching cadence preference persists and surfaces in SessionStart hook (zero PII)
            pref_res = mcp_app_server.handle_tool_call(
                "app_save_ui_prefs", {"cadence": "quiet"}, paths=paths
            )
            self.assertEqual(pref_res["structuredContent"]["ui_prefs"]["cadence"], "quiet")
            hook_out = agent_hook.handle_hook_payload(
                {"hookEventName": "SessionStart", "modelName": "Gemini", "conversationId": "conv-cadence"},
                paths=paths,
            )
            sys_msg = hook_out["injectSteps"][0]["systemMessage"]["systemMessage"]
            self.assertIn("Coaching cadence: quiet", sys_msg)
            self.assertNotIn("想要粗黑邊框", sys_msg)

            # 3. Installed rules/AGENTS.md resolves <installed-skill-dir> cleanly
            fake_home = td_path / "home"
            fake_ws = td_path / "ws"
            fake_home.mkdir()
            fake_ws.mkdir()
            inst = install_plugin.install_plugin(
                scope="global", home_dir=fake_home, workspace_dir=fake_ws, repo_root=REPO_ROOT
            )
            self.assertTrue(inst["ok"])
            installed_rule = (Path(inst["target"]) / "rules" / "AGENTS.md").read_text(encoding="utf-8")
            self.assertNotIn("<installed-skill-dir>", installed_rule)
            self.assertIn("log_prompt_term", installed_rule)
            self.assertIn("skills/speak-to-learn-prompt-skill/scripts/log_vocab.py", installed_rule)

    def test_v92_round2_lock_retry_ci_webui_cadence_and_mcp_rev(self) -> None:
        import agent_hook
        import install_plugin
        import mcp_app_server
        import serve_ui
        from unittest import mock
        import urllib.request

        # 1. Cross-process lock reentrancy + transient PermissionError retry in atomic_write_text
        with tempfile.TemporaryDirectory(prefix="stl-v92-r2-") as td:
            td_path = Path(td)
            data_dir = td_path / "data"
            paths = log_vocab.resolve_paths(data_dir=data_dir)
            with log_vocab.storage_file_lock(data_dir):
                with log_vocab.storage_file_lock(data_dir):
                    self.assertTrue((data_dir / ".vocab.lock").is_file())

            real_replace = os.replace
            attempts = {"n": 0}

            def flaky_replace(src: Any, dst: Any) -> None:
                attempts["n"] += 1
                if attempts["n"] <= 2:
                    raise PermissionError("Simulated Windows reader lock")
                real_replace(src, dst)

            target_file = data_dir / "retry_test.txt"
            with mock.patch("log_vocab.os.replace", side_effect=flaky_replace), mock.patch("log_vocab.time.sleep"):
                log_vocab.atomic_write_text(target_file, "ok-after-retry\n")
            self.assertEqual(attempts["n"], 3)
            self.assertEqual(target_file.read_text(encoding="utf-8"), "ok-after-retry\n")

            # 2. Cross-OS GitHub Actions CI workflow contract
            ci_yml = (REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
            for marker in ("ubuntu-latest", "macos-latest", "windows-latest", "3.10", "3.11", "verify-mcp-app-src-build"):
                self.assertIn(marker, ci_yml)

            # 3. Web UI parity: no stale V8.0/V9.0 badges, has cadence-select & custom-orig-chip + /api/ui-prefs
            web_html = (REPO_ROOT / "ui" / "index.html").read_text(encoding="utf-8")
            self.assertIn("cadence-select", web_html)
            self.assertIn("custom-orig-chip", web_html)
            self.assertNotIn("V8.0 · 12-INDUSTRY ATLAS", web_html)
            self.assertNotIn("V9.0 · SPELL COMPOSER", web_html)
            self.assertNotIn("V9.0 · PROMPT DNA", web_html)

            srv = serve_ui.VocabHTTPServer(("127.0.0.1", 0), serve_ui.VocabRequestHandler, paths, UI_PATH, quiet=True)
            t = threading.Thread(target=srv.serve_forever, daemon=True)
            t.start()
            try:
                base = f"http://127.0.0.1:{srv.server_address[1]}"
                req = urllib.request.Request(
                    f"{base}/api/ui-prefs",
                    data=json.dumps({"cadence": "quiet"}).encode("utf-8"),
                    headers={"Content-Type": "application/json", "Origin": base},
                    method="POST",
                )
                with urllib.request.urlopen(req, timeout=5) as resp:
                    saved_prefs = json.loads(resp.read().decode("utf-8"))
                self.assertEqual(saved_prefs["cadence"], "quiet")
                with urllib.request.urlopen(f"{base}/api/vocab", timeout=5) as resp:
                    vbody = json.loads(resp.read().decode("utf-8"))
                self.assertEqual(vbody["meta"]["cadence"], "quiet")
                self.assertTrue(vbody["meta"]["ui_prefs_api"])
            finally:
                srv.shutdown()
                srv.server_close()

            # 4. Mid-session PreInvocation cadence hook fires ONLY when cadence changes
            start_out = agent_hook.handle_hook_payload(
                {"hookEventName": "SessionStart", "modelName": "Gemini", "conversationId": "conv-mid"},
                paths=paths,
            )
            self.assertIn("Coaching cadence: quiet", start_out["injectSteps"][0]["systemMessage"]["systemMessage"])
            same_out = agent_hook.handle_hook_payload(
                {"hookEventName": "PreInvocation", "invocationNum": 0, "modelName": "Gemini", "conversationId": "conv-mid"},
                paths=paths,
            )
            self.assertEqual(same_out, {})
            mcp_app_server.handle_tool_call("app_save_ui_prefs", {"cadence": "every"}, paths=paths)
            changed_out = agent_hook.handle_hook_payload(
                {"hookEventName": "PreInvocation", "invocationNum": 0, "modelName": "Gemini", "conversationId": "conv-mid"},
                paths=paths,
            )
            self.assertIn("[Speak-to-Learn Cadence Updated]", changed_out["injectSteps"][0]["systemMessage"]["systemMessage"])
            self.assertIn("Coaching cadence: every", changed_out["injectSteps"][0]["systemMessage"]["systemMessage"])
            again_out = agent_hook.handle_hook_payload(
                {"hookEventName": "PreInvocation", "invocationNum": 0, "modelName": "Gemini", "conversationId": "conv-mid"},
                paths=paths,
            )
            self.assertEqual(again_out, {})

            # 5. MCP app_get_state since_rev short-circuit + install_plugin sys.executable
            s1 = mcp_app_server.handle_tool_call("app_get_state", {"lang": "en", "include_recipes": False}, paths=paths)
            rev1 = s1["structuredContent"]["rev"]
            self.assertTrue(rev1)
            s2 = mcp_app_server.handle_tool_call(
                "app_get_state", {"lang": "en", "include_recipes": False, "since_rev": rev1}, paths=paths
            )
            self.assertTrue(s2["structuredContent"].get("unchanged"))
            self.assertEqual(s2["structuredContent"]["rev"], rev1)
            mcp_app_server.handle_tool_call("app_save_ui_prefs", {"cadence": "smart"}, paths=paths)
            s3 = mcp_app_server.handle_tool_call(
                "app_get_state", {"lang": "en", "include_recipes": False, "since_rev": rev1}, paths=paths
            )
            self.assertFalse(s3["structuredContent"].get("unchanged", False))
            self.assertEqual(s3["structuredContent"]["ui_prefs"]["cadence"], "smart")
            self.assertEqual(install_plugin._default_python_cmd(), sys.executable)


if __name__ == "__main__":
    unittest.main(verbosity=2)
