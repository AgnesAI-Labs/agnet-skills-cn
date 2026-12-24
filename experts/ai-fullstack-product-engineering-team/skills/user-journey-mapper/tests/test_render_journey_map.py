#!/usr/bin/env python3
"""Automated verification & regression test suite for S010 user-journey-mapper."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "render_journey_map.py"
FIXTURES = ROOT / "tests" / "fixtures"
SKILL_MD = ROOT / "SKILL.md"


def run_cli(args):
    proc = subprocess.run(
        [sys.executable, str(SCRIPT)] + args,
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout


class TestUserJourneyMapper(unittest.TestCase):
    def test_01_digital_onboarding_html_svg_md_and_emotion(self):
        with tempfile.TemporaryDirectory() as tmp:
            h = Path(tmp) / "out.html"
            s = Path(tmp) / "out.svg"
            m = Path(tmp) / "out.md"
            res = json.loads(run_cli([
                "render", "--input", str(FIXTURES / "digital_onboarding.json"),
                "--html", str(h), "--svg", str(s), "--md", str(m),
            ]))
            self.assertEqual(res["status"], "rendered")
            self.assertTrue(res["audit"]["views_enabled"]["emotion_curve"])
            self.assertFalse(res["audit"]["views_enabled"]["service_blueprint"])
            html_txt = h.read_text(encoding="utf-8")
            self.assertIn("新用户注册到首次完成核心任务旅程图", html_txt)
            self.assertIn("情绪曲线", html_txt)
            self.assertIn("★ 关键时刻", html_txt)
            self.assertNotIn('<div class="assumption-banner">', html_txt)
            self.assertIn("<svg", s.read_text(encoding="utf-8"))
            self.assertIn("| 阶段 |", m.read_text(encoding="utf-8"))

    def test_02_offline_service_blueprint_and_as_is_to_be(self):
        with tempfile.TemporaryDirectory() as tmp:
            h = Path(tmp) / "bp.html"
            res = json.loads(run_cli([
                "render", "--input", str(FIXTURES / "offline_store_blueprint.json"),
                "--html", str(h),
            ]))
            self.assertTrue(res["audit"]["views_enabled"]["service_blueprint"])
            self.assertTrue(res["audit"]["views_enabled"]["as_is_to_be"])
            txt = h.read_text(encoding="utf-8")
            self.assertIn("前台互动 (Frontstage)", txt)
            self.assertIn("后台支持 (Backstage)", txt)
            self.assertIn("To-be 目标体验与改造", txt)

    def test_03_b2b_long_journey_and_stage_modification_rerender(self):
        data = json.loads((FIXTURES / "b2b_long_journey.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            h1 = Path(tmp) / "long1.html"
            res1 = json.loads(run_cli([
                "render", "--input", str(FIXTURES / "b2b_long_journey.json"),
                "--html", str(h1),
            ]))
            self.assertEqual(res1["audit"]["stage_count"], 7)
            self.assertTrue(res1["audit"]["views_enabled"]["long_journey_nav"])
            self.assertFalse(res1["audit"]["views_enabled"]["emotion_curve"])
            self.assertIn("阶段快速定位", h1.read_text(encoding="utf-8"))

            # Modify stages (add S8) and re-render to verify stability
            data["stages"].append({
                "id": "S8", "name": "口碑转介绍", "user_goal": "推荐同行使用",
                "actions": [{"text": "参与案例分享", "evidence_level": "assumption"}],
                "touchpoints": ["客户社群"], "pain_points": [],
                "opportunities": [{"text": "建立老客推荐激励", "priority": "P2"}],
            })
            p2 = Path(tmp) / "long2.json"
            p2.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            h2 = Path(tmp) / "long2.html"
            res2 = json.loads(run_cli(["render", "--input", str(p2), "--html", str(h2)]))
            self.assertEqual(res2["audit"]["stage_count"], 8)
            self.assertIn("口碑转介绍", h2.read_text(encoding="utf-8"))

    def test_04_assumption_draft_no_fabricated_emotion(self):
        with tempfile.TemporaryDirectory() as tmp:
            h = Path(tmp) / "emp.html"
            s = Path(tmp) / "emp.svg"
            res = json.loads(run_cli([
                "render", "--input", str(FIXTURES / "assumption_no_emotion.json"),
                "--html", str(h), "--svg", str(s),
            ]))
            self.assertTrue(res["audit"]["is_assumption_draft"])
            self.assertFalse(res["audit"]["views_enabled"]["emotion_curve"])
            txt = h.read_text(encoding="utf-8")
            self.assertIn("假设版初稿（Assumption Draft）", txt)
            self.assertIn("未提供情绪依据，已隐藏", txt)
            self.assertIn("待验证假设与下一步研究问题", txt)

    def test_05_agnes_packaging_and_skill_md_hygiene(self):
        text = SKILL_MD.read_text(encoding="utf-8")
        self.assertLess(len(text.splitlines()), 500)
        self.assertNotIn("—", text)
        self.assertNotIn("–", text)
        self.assertIn('author: "kiki 77 (debraday885-lab)"', text)
        self.assertIn('version: "1.0.0"', text)
        self.assertIn("本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。", text)
        self.assertTrue((ROOT / "README.md").exists())
        self.assertTrue((ROOT / "LICENSE").exists())
        self.assertTrue((ROOT / "schemas" / "journey-data.json").exists())
        self.assertTrue((ROOT / "templates" / "journey-map.html").exists())



    def test_06_qa_regressions_gap_invalid_and_parity(self):
        """Regression tests for P0/P1/P2 root-cause fixes found in independent Agent QA."""
        import copy, sys, xml.etree.ElementTree as ET
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
        import render_journey_map as mod

        # 1. Intermediate missing emotion score must NOT bridge a line across the gap
        data = {
            "meta": {
                "title": "内部入职 | 含特殊字符 <script>alert(1)</script>",
                "journey_type": "employee",
                "mode": "as_is_to_be",
                "is_assumption_draft": False,
                "persona": {
                    "name": "新入职工程师",
                    "scenario": "入职首周 IT 与 HR 办理",
                    "goal": "顺利完成入职并进入开发",
                    "scope_start": "收到 Offer",
                    "scope_end": "完成首周任务",
                },
                "show_emotion_curve": True,
                "show_service_blueprint": True,
            },
            "stages": [
                {
                    "id": "S1", "name": "Offer确认", "actors": ["HRBP", "候选人"],
                    "user_goal": "确认入职时间",
                    "actions": [{"text": "签字 | 提交材料", "evidence_level": "evidence"}],
                    "touchpoints": ["邮件"],
                    "emotion": {"score": 4, "label": "期待", "evidence_level": "evidence"},
                    "pain_points": [{"text": f"痛点{i}", "severity": "medium", "breakpoint_type": "wait", "evidence_level": "evidence"} for i in range(1, 8)],
                    "frontstage": ["HR发邮件"], "backstage": ["建档"], "support_processes": ["HRIS"],
                    "opportunities": [{"text": "在线引导", "priority": "P1"}],
                    "to_be": {"experience_change": "一站式确认", "enabling_actions": "上线入职门户"},
                },
                {
                    "id": "S2", "name": "电脑申领", "actors": ["IT支持"],
                    "user_goal": "领取电脑",
                    "actions": [{"text": "等待配发", "evidence_level": "inference"}],
                    "touchpoints": ["工单"],
                    "emotion": {"score": None, "label": "暂未采集"},
                    "pain_points": [],
                    "opportunities": [],
                },
                {
                    "id": "S3", "name": "权限开通", "actors": ["IT支持", "主管"],
                    "user_goal": "开通代码库权限",
                    "actions": [{"text": "提交权限单", "evidence_level": "evidence"}],
                    "touchpoints": ["OA"],
                    "emotion": {"score": 2, "label": "等待焦急", "evidence_level": "evidence"},
                    "pain_points": [],
                    "opportunities": [],
                },
            ],
            "prioritized_opportunities": [
                {"rank": 1, "stage_ref": "S99", "opportunity": "悬空引用测试", "impact": "high", "effort": "low", "evidence_level": "inference", "metrics": ["耗时"]}
            ],
        }
        aud = mod.run_audit(data)
        self.assertEqual(aud["status"], "ok")
        # Dangling stage_ref S99 must produce warning
        self.assertTrue(any("S99" in w for w in aud["warnings"]))
        # evidence_counts must include emotion & prioritized_opportunities
        self.assertGreaterEqual(aud["evidence_counts"]["evidence"], 10)

        html_out = mod.render_html(data)
        svg_out = mod.render_svg(data)
        md_out = mod.render_markdown(data)

        # XSS escaped & SVG valid XML
        self.assertNotIn("<script>alert(1)</script>", html_out)
        self.assertNotIn("<script>alert(1)</script>", svg_out)
        ET.fromstring(svg_out)

        # Intermediate gap S1(score=4) -> S2(None) -> S3(score=2) must have ZERO emotion connecting lines
        self.assertNotIn('stroke="#0F766E" stroke-width="2.5"', svg_out)
        self.assertNotIn('stroke="#4F46E5" stroke-width="2.5"', svg_out)
        self.assertNotIn('stroke-width="3" stroke-linecap="round"', html_out)
        self.assertIn("暂未采集", html_out)
        self.assertIn("暂未采集", svg_out)

        # SVG parity: Service Blueprint + To-be + overflow notice + actors
        self.assertIn("前台互动", svg_out)
        self.assertIn("To-be 目标体验", svg_out)
        self.assertIn("详见 HTML", svg_out)
        self.assertIn("HRBP", svg_out)

        # Markdown parity & pipe escaping
        self.assertIn("签字 \| 提交材料", md_out)
        self.assertIn("情绪 (1-5)", md_out)
        self.assertIn("前台互动", md_out)
        self.assertIn("To-be 目标体验", md_out)
        self.assertIn("优先改进机会排序", md_out)

        # 2. Invalid non-numeric score & <2 stages must NOT crash audit
        bad = copy.deepcopy(data)
        bad["stages"] = [bad["stages"][0]]
        bad["stages"][0]["emotion"]["score"] = "not_a_number"
        bad_aud = mod.run_audit(bad)
        self.assertEqual(bad_aud["status"], "invalid")
        self.assertTrue(any("至少需要 2 个旅程阶段" in e for e in bad_aud["errors"]))
        self.assertTrue(any("非有效数字" in e for e in bad_aud["errors"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
