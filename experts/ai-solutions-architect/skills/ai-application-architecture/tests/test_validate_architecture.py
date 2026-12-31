#!/usr/bin/env python3
"""Unit & regression tests for S012 ai-application-architecture."""

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
FIXTURES = ROOT / "tests" / "fixtures"
sys.path.insert(0, str(SCRIPTS))
import validate_architecture as va


class TestValidateArchitecture(unittest.TestCase):
    def _load(self, name: str):
        return json.loads((FIXTURES / name).read_text(encoding="utf-8"))

    def test_01_enterprise_rag_validate_and_exports(self):
        data = self._load("enterprise_rag_kb.json")
        res = va.run_validate(data)
        self.assertEqual(res["status"], "ok")
        self.assertEqual(res["errors"], [])
        # P0-1 regression: F4 sends confidential data to external API -> must warn
        self.assertTrue(any("高风险安全提示" in w and "F4" in w for w in res["warnings"]))

        ctx_mmd = va.build_system_context_mmd(data)
        comp_mmd = va.build_component_diagram_mmd(data)
        seq_mmd = va.build_sequence_mmd(data["sequence_diagrams"][0], {c["id"]: c["name"] for c in data["components"]})
        md_txt = va.render_markdown_summary(data)

        self.assertIn("flowchart LR", ctx_mmd)
        self.assertIn("flowchart TB", comp_mmd)
        self.assertIn("sequenceDiagram", seq_mmd)
        # P1-4 regression: return steps present in SEQ_ASK
        self.assertIn("C_MODEL-->>C_RAG", seq_mmd)
        self.assertIn("C_RAG-->>C_API", seq_mmd)
        # P1-2 regression: export-md includes all key sections & disclaimer
        for expected in [
            "可行性与成本风险评估",
            "信任边界划分",
            "关键数据流",
            "关键时序图索引",
            "PostgreSQL + pgvector",
            "AI 质量与效果评估",
            "结构校验通过不代表架构本身正确",
        ]:
            self.assertIn(expected, md_txt)

    def test_02_brownfield_change_type_enforcement(self):
        data = self._load("brownfield_crm_ai.json")
        res = va.run_validate(data)
        self.assertEqual(res["status"], "ok")
        comp_mmd = va.build_component_diagram_mmd(data)
        self.assertIn("[KEEP]", comp_mmd)
        self.assertIn("[MODIFY]", comp_mmd)
        self.assertIn("[ADD]", comp_mmd)

        # P1-1 regression: system-context keeps USER node even when external API exists
        ctx_mmd = va.build_system_context_mmd(data)
        self.assertIn('USER["用户 / 终端"]', ctx_mmd)
        self.assertIn("SYS -->|\"受控调用\"| C_LLM", ctx_mmd)

        # Missing change_type in brownfield triggers warning
        missing = copy.deepcopy(data)
        del missing["components"][0]["change_type"]
        res_missing = va.run_validate(missing)
        self.assertEqual(res_missing["status"], "ok")
        self.assertTrue(any("change_type" in w for w in res_missing["warnings"]))

        # Invalid change_type in brownfield MUST be an error (same as greenfield)
        bad = copy.deepcopy(data)
        bad["components"][0]["change_type"] = "delete_all"
        res_bad = va.run_validate(bad)
        self.assertEqual(res_bad["status"], "invalid")
        self.assertTrue(any("delete_all" in e for e in res_bad["errors"]))

    def test_03_dangling_refs_and_trust_boundary_warning(self):
        data = self._load("enterprise_rag_kb.json")
        d = copy.deepcopy(data)
        d["flows"].append({"id": "F_BAD", "from": "C_MODEL", "to": "C_DB", "label": "外部直连核心库", "sync_mode": "sync"})
        d["api_contracts"][0]["component_id"] = "C_NON_EXISTENT"
        res = va.run_validate(d)
        self.assertEqual(res["status"], "invalid")
        self.assertTrue(any("C_NON_EXISTENT" in e for e in res["errors"]))
        self.assertTrue(any("直连敏感数据区" in w for w in res["warnings"]))

        # Cross-boundary with empty security_controls triggers warning
        d2 = copy.deepcopy(data)
        d2["security_controls"] = []
        res2 = va.run_validate(d2)
        self.assertTrue(any("security_controls 为空" in w for w in res2["warnings"]))

    def test_04_special_chars_and_invalid_types(self):
        data = self._load("enterprise_rag_kb.json")
        data["components"][0]["name"] = '前端 | "带引号" <script> `code`;x\n第二行'
        comp_mmd = va.build_component_diagram_mmd(data)
        self.assertNotIn("<script>", comp_mmd)
        self.assertNotIn("`code`", comp_mmd)
        self.assertNotIn(";x", comp_mmd)
        md_txt = va.render_markdown_summary(data)
        self.assertIn("前端 \\|", md_txt)

        res_list = va.run_validate(["not", "a", "dict"])
        self.assertEqual(res_list["status"], "invalid")

        # P1 regression: wrong container types reported explicitly instead of swallowed
        res_types = va.run_validate({
            "meta": "bad",
            "components": {"not": "list"},
            "flows": "bad",
            "risks": "bad",
            "feasibility_and_cost": "bad",
        })
        self.assertEqual(res_types["status"], "invalid")
        for k in ["meta", "components", "flows", "risks", "feasibility_and_cost"]:
            self.assertTrue(any(f"字段 {k}" in e for e in res_types["errors"]), f"Missing type error for {k}")

    def test_05_non_ascii_mermaid_id_no_collision(self):
        id_a = va._mmd_id("网关")
        id_b = va._mmd_id("模型")
        self.assertNotEqual(id_a, id_b)
        seq_a = va._mmd_id("时序一")
        seq_b = va._mmd_id("时序二")
        self.assertNotEqual(seq_a, seq_b)

    def test_06_duplicate_ids_and_enum_warnings_and_missing_zones(self):
        data = {
            "meta": {"title": "重复与枚举测试", "project_mode": "greenfield", "scale_tier": "mvp", "execution_pattern": "multi_agent"},
            "components": [
                {"id": "C1", "name": "A", "zone_id": "Z_MISSING"},
                {"id": "C2", "name": "B"},
            ],
            "flows": [{"id": "F1", "from": "C1", "to": "C2", "sync_mode": "weird", "data_classification": "secret"}],
            "sequence_diagrams": [{"id": "SEQ1", "steps": []}, {"id": "SEQ1", "steps": []}],
            "api_contracts": [{"id": "API1", "component_id": "C1"}, {"id": "API1", "component_id": "C2"}],
            "adrs": [{"id": "ADR-1", "title": "x"}, {"id": "ADR-1", "title": "y"}],
            "risks": [{"id": "R1", "severity": "ultra"}, {"id": "R1", "severity": "low"}],
            "ai_quality_controls": [{"layer": "fake_layer", "metric_or_check": "m"}],
        }
        res = va.run_validate(data)
        self.assertEqual(res["status"], "invalid")
        for label in ["sequence_diagrams ID 重复：SEQ1", "api_contracts ID 重复：API1", "adrs ID 重复：ADR-1", "risks ID 重复：R1"]:
            self.assertIn(label, res["errors"])
        for substr in ["未定义 trust_zones", "fake_layer", "ultra", "weird", "secret", "multi_agent"]:
            self.assertTrue(any(substr in w for w in res["warnings"]), f"Missing warning for {substr}")

    def test_07_agnes_packaging_and_skill_md_hygiene(self):
        skill_md = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        lines = skill_md.splitlines()
        self.assertLess(len(lines), 500)
        self.assertNotIn("—", skill_md)
        self.assertNotIn("–", skill_md)
        self.assertIn("本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。采用 MIT License，许可证全文见本包 LICENSE。", skill_md)
        lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Copyright (c) 2026 kiki 77 (debraday885-lab)", lic)
        self.assertTrue((ROOT / "README.md").exists())

    def test_08_validate_output_creates_missing_parent_directory(self):
        data = self._load("enterprise_rag_kb.json")
        with tempfile.TemporaryDirectory() as td:
            input_path = Path(td) / "input.json"
            input_path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            out = Path(td) / "new" / "nested" / "validate-report.json"
            self.assertFalse(out.parent.exists())
            res = subprocess.run(
                [sys.executable, str(SCRIPTS / "validate_architecture.py"), "validate", "--input", str(input_path), "--output", str(out)],
                capture_output=True, text=True,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertTrue(out.exists())
            self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["status"], "ok")


if __name__ == "__main__":
    unittest.main()
