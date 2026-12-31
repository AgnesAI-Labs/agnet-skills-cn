#!/usr/bin/env python3
"""Unit & regression tests for S013 ai-knowledge-base-planner."""

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
FIXTURES = ROOT / "tests" / "fixtures"
sys.path.insert(0, str(SCRIPTS))

import inspect_sample_chunks as isc
import validate_kb_plan as vkp


class TestKbPlanner(unittest.TestCase):
    def _load(self, name: str):
        return json.loads((FIXTURES / name).read_text(encoding="utf-8"))

    def test_01_enterprise_perm_kb_valid_and_exports(self):
        data = self._load("enterprise_perm_kb.json")
        res = vkp.run_validate(data)
        self.assertEqual(res["status"], "ok")
        self.assertEqual(res["errors"], [])
        # Enterprise fixture has daily S3 + version_conflict -> warns to add stale_version case
        self.assertTrue(any("stale_version" in w for w in res["warnings"]))

        ing = vkp.build_ingestion_mmd(data)
        qry = vkp.build_query_mmd(data)
        csv_txt = vkp.build_eval_csv(data)
        self.assertIn("flowchart LR", ing)
        self.assertIn("webhook (daily)", ing)
        self.assertIn("原子切换 active", ing)
        self.assertIn("失败死信队列", ing)
        self.assertIn("撤权/删除高优同步", ing)
        self.assertIn("源权限二次校验", qry)
        self.assertIn("防存在性探测", qry)
        self.assertIn("permission_denied", csv_txt)

    def test_02_personal_light_route_ok_and_pruned_mermaid(self):
        data = self._load("personal_pdf_kb.json")
        res = vkp.run_validate(data)
        self.assertEqual(res["status"], "ok")
        self.assertEqual(res["warnings"], [])

        # P1 regression: personal direct_context Mermaid omits ACL/revocation/DLQ bloat
        ing = vkp.build_ingestion_mmd(data)
        qry = vkp.build_query_mmd(data)
        self.assertIn("长上下文直塞", ing)
        self.assertNotIn("撤权/删除高优同步", ing)
        self.assertNotIn("前置过滤", qry)
        self.assertNotIn("防存在性探测", qry)

        # Over-engineering nudge for personal + dedicated_hybrid_rerank
        heavy = copy.deepcopy(data)
        heavy["meta"]["route"] = "dedicated_hybrid_rerank"
        res_heavy = vkp.run_validate(heavy)
        self.assertTrue(any("精简提示" in w for w in res_heavy["warnings"]))

    def test_03_permission_blockers_and_warnings(self):
        data = self._load("enterprise_perm_kb.json")
        # Prompt-only filter MUST be a blocking error
        bad = copy.deepcopy(data)
        bad["permissions_and_sync"]["filter_stage"] = "prompt_only"
        res_bad = vkp.run_validate(bad)
        self.assertEqual(res_bad["status"], "invalid")
        self.assertTrue(any("安全阻断" in e for e in res_bad["errors"]))

        # P1-2 regression: unknown + prompt_only MUST also be a blocking error
        unk_po = copy.deepcopy(data)
        unk_po["meta"]["permission_model"] = "unknown"
        unk_po["permissions_and_sync"]["filter_stage"] = "prompt_only"
        res_unk_po = vkp.run_validate(unk_po)
        self.assertEqual(res_unk_po["status"], "invalid")
        self.assertTrue(any("安全阻断" in e for e in res_unk_po["errors"]))

        # Empty evaluation_cases in ACL mode MUST STILL warn about permission_denied
        miss = copy.deepcopy(data)
        miss["permissions_and_sync"]["revocation_strategy"] = ""
        miss["permissions_and_sync"]["secondary_source_check"] = False
        miss["pipeline"]["metadata_fields"] = ["doc_id"]
        miss["evaluation_cases"] = []
        res_miss = vkp.run_validate(miss)
        for needle in ["tenant_id", "acl_tags", "revocation_strategy", "secondary_source_check", "permission_denied"]:
            self.assertTrue(any(needle in w for w in res_miss["warnings"]), f"Missing warning for {needle}")

    def test_04_types_dups_dangling_and_csv_injection(self):
        res_list = vkp.run_validate(["not", "dict"])
        self.assertEqual(res_list["status"], "invalid")

        res_types = vkp.run_validate({
            "meta": {"title": ["not-a-str"]},
            "sources": "bad",
            "pipeline": "bad",
            "permissions_and_sync": "bad",
            "evaluation_cases": "bad",
            "risks": "bad",
        })
        self.assertEqual(res_types["status"], "invalid")
        self.assertTrue(any("meta.title 必须是字符串" in e for e in res_types["errors"]))
        for k in ["sources", "pipeline", "permissions_and_sync", "evaluation_cases", "risks"]:
            self.assertTrue(any(f"字段 {k}" in e for e in res_types["errors"]))

        # P2-1 regression: dangling expected_sources caught even when sources is empty
        res_empty_src = vkp.run_validate({
            "meta": {"title": "测试", "project_mode": "greenfield"},
            "sources": [],
            "evaluation_cases": [{"id": "E1", "expected_sources": ["S999"]}],
        })
        self.assertEqual(res_empty_src["status"], "invalid")
        self.assertTrue(any("S999" in e for e in res_empty_src["errors"]))

        # Duplicate IDs & dangling source ref
        data = self._load("enterprise_perm_kb.json")
        data["sources"].append(copy.deepcopy(data["sources"][0]))
        data["evaluation_cases"][0]["expected_sources"] = ["S_NON_EXIST"]
        res_dup = vkp.run_validate(data)
        self.assertEqual(res_dup["status"], "invalid")
        self.assertTrue(any("sources ID 重复" in e for e in res_dup["errors"]))
        self.assertTrue(any("S_NON_EXIST" in e for e in res_dup["errors"]))

        # CSV formula injection safety
        inj_data = self._load("personal_pdf_kb.json")
        inj_data["evaluation_cases"][0]["question"] = "=CMD|' /C calc'!A0"
        csv_txt = vkp.build_eval_csv(inj_data)
        self.assertIn("'=CMD", csv_txt)

    def test_05_non_ascii_mermaid_ids_and_valid_html_entities(self):
        self.assertNotEqual(vkp._mmd_id("制度库"), vkp._mmd_id("合同库"))
        lbl = vkp._mmd_label('A | "B" <script> `D`;E\nF')
        # P1-1 regression: &lt; and &gt; keep ASCII semicolons while user ; becomes full-width
        self.assertIn("&lt;script&gt;", lbl)
        self.assertIn("；E", lbl)
        for forbidden in ['"', "<script>", "`"]:
            self.assertNotIn(forbidden, lbl)

    def test_06_sample_chunk_inspector_and_code_fence(self):
        sample = "# 差旅制度\n\n## 住宿\n一线城市住宿标准。\n```python\n# 这不是标题\nx = 1\n```\n" + ("补充条款。" * 25) + "\n\n## 交通\n高铁二等座。"
        r_head = isc.inspect_chunks(sample, mode="heading", oversized_threshold=100)
        # Code comment "# 这不是标题" MUST NOT create a new heading chunk
        self.assertEqual(r_head["chunk_count"], 2)
        self.assertEqual(r_head["preview"][0]["title_path"], "差旅制度 > 住宿")
        self.assertTrue(any("超长块" in w for w in r_head["warnings"]))

        r_win = isc.inspect_chunks(sample, mode="window", chunk_size=60, overlap=10)
        self.assertGreaterEqual(r_win["chunk_count"], 2)

        r_para = isc.inspect_chunks(sample, mode="paragraph", chunk_size=80)
        self.assertGreaterEqual(r_para["chunk_count"], 2)

    def test_07_agnes_packaging_and_skill_md_hygiene(self):
        skill_md = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertLess(len(skill_md.splitlines()), 500)
        self.assertNotIn("—", skill_md)
        self.assertNotIn("–", skill_md)
        self.assertIn("本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。采用 MIT License，许可证全文见本包 LICENSE。", skill_md)
        lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Copyright (c) 2026 kiki 77 (debraday885-lab)", lic)
        self.assertTrue((ROOT / "README.md").exists())
        self.assertTrue((ROOT / "templates" / "source-inventory.xlsx").exists())


if __name__ == "__main__":
    unittest.main()
