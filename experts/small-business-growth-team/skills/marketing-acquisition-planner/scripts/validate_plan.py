#!/usr/bin/env python3
"""Deterministic validator for structured marketing acquisition plans.

Checks acceptance criteria:
1. Budget line items sum strictly to total_budget (within 0.01) and percentages sum to 100% (within 0.1%).
2. Every action item includes all 6 mandatory fields:
   target_audience (对象), channel (渠道), timeline (时间),
   resource_owner (资源/负责人), cta (CTA), metric (指标).
3. Facts and assumptions are explicitly separated; when has_historical_data is False,
   assumptions must be present and historical performance facts must not be fabricated.
4. Platform rules, when referenced, include source and updated_at metadata.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

REQUIRED_ACTION_FIELDS = (
    "target_audience",
    "channel",
    "timeline",
    "resource_owner",
    "cta",
    "metric",
)


def validate_plan(plan: dict[str, Any]) -> list[str]:
    """Return a list of validation error messages (empty list means pass)."""
    errors: list[str] = []

    # 1. Budget reconciliation
    budget = plan.get("budget")
    if not isinstance(budget, dict):
        errors.append("Missing or invalid 'budget' object.")
    else:
        total_budget = budget.get("total")
        items = budget.get("items", [])
        if not isinstance(total_budget, (int, float)) or total_budget < 0:
            errors.append("'budget.total' must be a non-negative number.")
        elif not isinstance(items, list) or not items:
            errors.append("'budget.items' must be a non-empty list.")
        else:
            item_sum = 0.0
            pct_sum = 0.0
            has_pct = False
            for idx, item in enumerate(items, start=1):
                amount = item.get("amount")
                if not isinstance(amount, (int, float)) or amount < 0:
                    errors.append(f"budget.items[{idx}].amount must be a non-negative number.")
                else:
                    item_sum += float(amount)
                if "percentage" in item and item["percentage"] is not None:
                    has_pct = True
                    pct = item["percentage"]
                    if not isinstance(pct, (int, float)) or pct < 0:
                        errors.append(f"budget.items[{idx}].percentage must be a non-negative number.")
                    else:
                        pct_sum += float(pct)

            if abs(item_sum - float(total_budget)) > 0.01:
                errors.append(
                    f"Budget mismatch: sum of items ({item_sum:.2f}) != total ({float(total_budget):.2f})."
                )
            if has_pct and abs(pct_sum - 100.0) > 0.1:
                errors.append(f"Budget percentage mismatch: sum ({pct_sum:.2f}%) != 100.00%.")

    # 2. Six-element action completeness
    actions = plan.get("actions")
    if not isinstance(actions, list) or not actions:
        errors.append("Missing or empty 'actions' list.")
    else:
        for idx, action in enumerate(actions, start=1):
            if not isinstance(action, dict):
                errors.append(f"actions[{idx}] must be an object.")
                continue
            for field in REQUIRED_ACTION_FIELDS:
                val = action.get(field)
                if not isinstance(val, str) or not val.strip():
                    errors.append(f"actions[{idx}] missing required non-empty field '{field}'.")

    # 3. Fact vs assumption separation
    has_historical_data = plan.get("has_historical_data")
    facts = plan.get("facts")
    assumptions = plan.get("assumptions")
    if not isinstance(facts, list):
        errors.append("'facts' must be a list.")
    if not isinstance(assumptions, list):
        errors.append("'assumptions' must be a list.")
    if has_historical_data is False:
        if not assumptions:
            errors.append("When has_historical_data is false, 'assumptions' must not be empty.")
        if isinstance(facts, list):
            for idx, fact in enumerate(facts, start=1):
                if isinstance(fact, dict) and fact.get("category") == "historical_performance":
                    errors.append(
                        f"facts[{idx}] claims historical_performance while has_historical_data is false."
                    )

    # 4. Platform rule citations (if any)
    platform_rules = plan.get("platform_rules", [])
    if platform_rules is not None:
        if not isinstance(platform_rules, list):
            errors.append("'platform_rules' must be a list when provided.")
        else:
            for idx, rule in enumerate(platform_rules, start=1):
                if not isinstance(rule, dict):
                    errors.append(f"platform_rules[{idx}] must be an object.")
                    continue
                if not str(rule.get("source", "")).strip():
                    errors.append(f"platform_rules[{idx}] missing 'source'.")
                if not str(rule.get("updated_at", "")).strip():
                    errors.append(f"platform_rules[{idx}] missing 'updated_at'.")

    return errors


def _run_self_test() -> int:
    valid_plan = {
        "has_historical_data": False,
        "facts": [
            {"category": "input", "statement": "总预算 5000 元，开业推广周期 14 天"}
        ],
        "assumptions": [
            {"metric": "到店核销率", "value": "15%-25%", "basis": "无历史数据，首周测试校准"}
        ],
        "budget": {
            "total": 5000,
            "items": [
                {"name": "同城本地推测试", "amount": 2000, "percentage": 40.0},
                {"name": "开业物料与异业体验券", "amount": 2000, "percentage": 40.0},
                {"name": "复盘机动金", "amount": 1000, "percentage": 20.0},
            ],
        },
        "actions": [
            {
                "target_audience": "门店周边1公里社区居民与白领",
                "channel": "本地异业合作+门口立牌",
                "timeline": "第1周（开业前3天至开业第4天）",
                "resource_owner": "店长 + 2名店员，物料费2000元",
                "cta": "扫码领取9.9元招牌面包体验券并添加企微",
                "metric": "领券数、到店核销率、企微添加数",
            }
        ],
        "platform_rules": [
            {
                "platform": "本地生活平台",
                "rule": "新店团购佣金与推广门槛以官方后台最新规则为准",
                "source": "平台官方商家帮助中心（待实时核实）",
                "updated_at": "2026-12",
            }
        ],
    }

    invalid_plan = {
        "has_historical_data": False,
        "facts": [{"category": "historical_performance", "statement": "历史转化率 8%"}],
        "assumptions": [],
        "budget": {
            "total": 5000,
            "items": [
                {"name": "渠道A", "amount": 3000, "percentage": 50.0},
                {"name": "渠道B", "amount": 1500, "percentage": 30.0},
            ],
        },
        "actions": [
            {
                "target_audience": "所有人",
                "channel": "信息流",
                "timeline": "",
                "resource_owner": "运营",
                "cta": "",
                "metric": "曝光",
            }
        ],
        "platform_rules": [{"platform": "某平台", "rule": "限流规则"}],
    }

    valid_errors = validate_plan(valid_plan)
    invalid_errors = validate_plan(invalid_plan)

    if valid_errors:
        print(f"SELF-TEST FAILED: valid_plan had errors: {valid_errors}", file=sys.stderr)
        return 1
    if len(invalid_errors) < 6:
        print(
            f"SELF-TEST FAILED: invalid_plan expected >=6 errors, got {len(invalid_errors)}: {invalid_errors}",
            file=sys.stderr,
        )
        return 1

    print(f"SELF-TEST PASSED: valid_plan=0 errors, invalid_plan={len(invalid_errors)} errors caught.")
    return 0


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/validate_plan.py <plan.json | --self-test>", file=sys.stderr)
        return 2

    if sys.argv[1] == "--self-test":
        return _run_self_test()

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"File not found: {path}", file=sys.stderr)
        return 2

    data = json.loads(path.read_text(encoding="utf-8"))
    errors = validate_plan(data)
    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"- {err}")
        return 1

    print("VALIDATION PASSED: budget, 6-element actions, fact/assumption separation, and rule citations OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
