#!/usr/bin/env python3
"""Deterministic business profit, break-even, and scenario calculation engine.

Zero external dependencies (Python 3 stdlib only).
Guarantees exact arithmetic, strict 4-tier profit separation, negative-contribution
protection, and transparent formula traceability.

Usage:
  python3 scripts/profit_calc.py <input.json>
  python3 scripts/profit_calc.py --self-test
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any


def _r2(val: float) -> float:
    return round(float(val), 2)


def _r4(val: float) -> float:
    return round(float(val), 4)


def calculate_scenario(cfg: dict[str, Any]) -> dict[str, Any]:
    """Calculate unit economics, 4-tier profit, and break-even for one scenario."""
    name = str(cfg.get("name", "Default Scenario"))
    currency = str(cfg.get("currency", "CNY"))
    unit_label = str(cfg.get("unit", "件"))
    period = str(cfg.get("period", "月"))

    list_price = float(cfg["list_price"])
    discount_rate = float(cfg.get("discount_rate", 0.0))  # 0.10 means 10% off (9折)
    refund_rate = float(cfg.get("refund_rate", 0.0))      # 0.05 means 5% refunded
    price_includes_tax = bool(cfg.get("price_includes_tax", False))
    exclude_tax = bool(cfg.get("exclude_tax", False))
    tax_rate = float(cfg.get("tax_rate", 0.0))

    quantity = float(cfg.get("quantity", 0.0))
    direct_unit_cost = float(cfg.get("direct_unit_cost", 0.0))
    other_variable_unit_cost = float(cfg.get("other_variable_unit_cost", 0.0))
    variable_rate_on_discounted = float(cfg.get("variable_rate_on_discounted", 0.0))
    variable_rate_on_net = float(cfg.get("variable_rate_on_net", 0.0))
    refund_loss_per_refunded_unit = float(cfg.get("refund_loss_per_refunded_unit", 0.0))

    raw_fixed_costs = float(cfg.get("fixed_costs", 0.0))
    fixed_period_divisor = float(cfg.get("fixed_cost_period_divisor", 1.0))
    fixed_fx_rate = float(cfg.get("fixed_cost_fx_rate", 1.0))
    if fixed_period_divisor <= 0 or fixed_fx_rate <= 0:
        raise ValueError("fixed_cost_period_divisor and fixed_cost_fx_rate must be > 0.")

    # Normalize fixed costs to target period and currency
    fixed_costs = (raw_fixed_costs * fixed_fx_rate) / fixed_period_divisor

    target_profit = cfg.get("target_profit")
    all_costs_complete = bool(cfg.get("all_costs_complete", False))
    income_tax_rate = cfg.get("income_tax_rate")
    missing_costs = list(cfg.get("missing_costs", []))
    cac = cfg.get("cac")

    warnings: list[str] = []
    if missing_costs:
        warnings.append(
            f"未计入成本项（当前结果仅反映已知成本口径）: {', '.join(str(x) for x in missing_costs)}"
        )
    if fixed_period_divisor != 1.0 or fixed_fx_rate != 1.0:
        warnings.append(
            f"已执行固定成本口径换算: 原始固定成本 {raw_fixed_costs} × 汇率 {fixed_fx_rate} / 周期除数 {fixed_period_divisor} = {_r2(fixed_costs)} {currency}/{period}"
        )

    # Unit revenue calculations
    discounted_unit_price = list_price * (1.0 - discount_rate)
    net_unit_revenue_pre_tax_adj = discounted_unit_price * (1.0 - refund_rate)
    if price_includes_tax and exclude_tax and tax_rate > 0:
        unit_net_revenue = net_unit_revenue_pre_tax_adj / (1.0 + tax_rate)
    else:
        unit_net_revenue = net_unit_revenue_pre_tax_adj

    # Unit variable costs
    # Note: refunded units may incur non-recoverable loss; surviving units incur direct cost
    effective_direct_unit_cost = direct_unit_cost * (1.0 - refund_rate) if cfg.get("refund_restocks_direct_cost", False) else direct_unit_cost
    unit_var_commission = (
        discounted_unit_price * variable_rate_on_discounted
        + unit_net_revenue * variable_rate_on_net
    )
    unit_refund_loss = refund_rate * refund_loss_per_refunded_unit
    unit_other_variable_cost = other_variable_unit_cost + unit_var_commission + unit_refund_loss
    unit_total_variable_cost = effective_direct_unit_cost + unit_other_variable_cost

    # Unit profits
    unit_gross_profit = unit_net_revenue - effective_direct_unit_cost
    unit_contribution_margin = unit_net_revenue - unit_total_variable_cost

    # Period totals
    gross_revenue = list_price * quantity
    net_revenue = unit_net_revenue * quantity
    total_direct_cost = effective_direct_unit_cost * quantity
    total_other_variable_cost = unit_other_variable_cost * quantity
    total_variable_cost = unit_total_variable_cost * quantity

    gross_profit = net_revenue - total_direct_cost
    contribution_margin = net_revenue - total_variable_cost
    operating_profit_known_costs = contribution_margin - fixed_costs

    gross_margin_pct = (gross_profit / net_revenue * 100.0) if net_revenue > 0 else (
        (unit_gross_profit / unit_net_revenue * 100.0) if unit_net_revenue > 0 else 0.0
    )
    contribution_margin_pct = (contribution_margin / net_revenue * 100.0) if net_revenue > 0 else (
        (unit_contribution_margin / unit_net_revenue * 100.0) if unit_net_revenue > 0 else 0.0
    )
    operating_margin_pct = (operating_profit_known_costs / net_revenue * 100.0) if net_revenue > 0 else None

    # Tier 4: Net Profit (strictly gated)
    if all_costs_complete and income_tax_rate is not None:
        itr = float(income_tax_rate)
        tax_amount = max(0.0, operating_profit_known_costs) * itr
        net_profit: float | None = operating_profit_known_costs - tax_amount
    else:
        net_profit = None
        warnings.append("未提供完整期间费用及所得税口径，未计算财务报表净利润（仅输出毛利、贡献利润及已知费用下经营利润）。")

    # Break-even analysis & negative contribution guard
    if unit_contribution_margin <= 0:
        break_even_possible = False
        break_even_units = None
        break_even_units_ceil = None
        break_even_revenue = None
        target_profit_units = None
        target_profit_units_ceil = None
        min_net_price_to_cover_var = unit_total_variable_cost
        warnings.append(
            f"高危预警[负贡献]：单位贡献利润为 {_r2(unit_contribution_margin)} {currency}/{unit_label} (<=0)，"
            f"每多卖1{unit_label}都在扩大亏损，不存在正数保本销量。需将单位净收入提升至 > {_r2(min_net_price_to_cover_var)} {currency} "
            f"或将单位变动成本压降至 < {_r2(unit_net_revenue)} {currency}。"
        )
    else:
        break_even_possible = True
        break_even_units = fixed_costs / unit_contribution_margin
        break_even_units_ceil = math.ceil(break_even_units)
        break_even_revenue = break_even_units * unit_net_revenue
        if target_profit is not None:
            tp = float(target_profit)
            target_profit_units = (fixed_costs + tp) / unit_contribution_margin
            target_profit_units_ceil = math.ceil(target_profit_units)
        else:
            target_profit_units = None
            target_profit_units_ceil = None

    # Optional subscription CAC payback
    cac_payback_periods = None
    if cac is not None and unit_contribution_margin > 0:
        cac_payback_periods = float(cac) / unit_contribution_margin

    return {
        "name": name,
        "scope": {"currency": currency, "unit": unit_label, "period": period},
        "unit_economics": {
            "list_price": _r2(list_price),
            "discounted_unit_price": _r2(discounted_unit_price),
            "unit_net_revenue": _r2(unit_net_revenue),
            "unit_direct_cost": _r2(effective_direct_unit_cost),
            "unit_other_variable_cost": _r2(unit_other_variable_cost),
            "unit_total_variable_cost": _r2(unit_total_variable_cost),
            "unit_gross_profit": _r2(unit_gross_profit),
            "unit_contribution_margin": _r2(unit_contribution_margin),
            "gross_margin_pct": _r2(gross_margin_pct),
            "contribution_margin_pct": _r2(contribution_margin_pct),
            "cac_payback_periods": _r2(cac_payback_periods) if cac_payback_periods is not None else None,
        },
        "period_totals": {
            "quantity": quantity,
            "gross_revenue": _r2(gross_revenue),
            "net_revenue": _r2(net_revenue),
            "total_direct_cost": _r2(total_direct_cost),
            "total_other_variable_cost": _r2(total_other_variable_cost),
            "total_variable_cost": _r2(total_variable_cost),
            "fixed_costs": _r2(fixed_costs),
            "gross_profit": _r2(gross_profit),
            "contribution_margin": _r2(contribution_margin),
            "operating_profit_known_costs": _r2(operating_profit_known_costs),
            "operating_margin_pct": _r2(operating_margin_pct) if operating_margin_pct is not None else None,
            "net_profit": _r2(net_profit) if net_profit is not None else None,
        },
        "break_even": {
            "possible": break_even_possible,
            "units_exact": _r4(break_even_units) if break_even_units is not None else None,
            "units_ceil": break_even_units_ceil,
            "revenue": _r2(break_even_revenue) if break_even_revenue is not None else None,
            "target_profit_units_exact": _r4(target_profit_units) if target_profit_units is not None else None,
            "target_profit_units_ceil": target_profit_units_ceil,
        },
        "warnings": warnings,
    }


def evaluate_payload(payload: dict[str, Any]) -> dict[str, Any]:
    """Evaluate single scenario or compare multiple scenarios against Scenario 1."""
    if "scenarios" in payload:
        results = [calculate_scenario(s) for s in payload["scenarios"]]
        base_cm = results[0]["unit_economics"]["unit_contribution_margin"] if results else 0.0
        for idx, res in enumerate(results):
            cm = res["unit_economics"]["unit_contribution_margin"]
            if idx == 0:
                res["vs_base_required_volume_change_pct"] = 0.0
            elif base_cm > 0 and cm > 0:
                res["vs_base_required_volume_change_pct"] = _r2((base_cm / cm - 1.0) * 100.0)
            else:
                res["vs_base_required_volume_change_pct"] = None
        return {"mode": "comparison", "results": results}
    return {"mode": "single", "result": calculate_scenario(payload)}


def _run_self_test() -> int:
    # 1. Classic break-even (TC01): price 80, direct cost 42, fixed 20000 -> unit CM=38, BE=526.3158 -> ceil 527
    tc01 = calculate_scenario({
        "name": "TC01_商品快算保本",
        "list_price": 80,
        "direct_unit_cost": 42,
        "fixed_costs": 20000,
        "quantity": 600,
        "missing_costs": ["平台佣金", "物流费", "税费"],
    })
    assert tc01["unit_economics"]["unit_contribution_margin"] == 38.0
    assert tc01["break_even"]["units_ceil"] == 527
    assert tc01["period_totals"]["operating_profit_known_costs"] == 2800.0
    assert tc01["period_totals"]["net_profit"] is None

    # 2. Multi-price comparison with discount & commission (TC02)
    tc02 = evaluate_payload({
        "scenarios": [
            {"name": "方案A_79元", "list_price": 79, "direct_unit_cost": 35, "variable_rate_on_discounted": 0.08, "other_variable_unit_cost": 5, "fixed_costs": 15000, "quantity": 500},
            {"name": "方案B_89元", "list_price": 89, "direct_unit_cost": 35, "variable_rate_on_discounted": 0.08, "other_variable_unit_cost": 5, "fixed_costs": 15000, "quantity": 500},
            {"name": "方案C_99元打9折", "list_price": 99, "discount_rate": 0.10, "direct_unit_cost": 35, "variable_rate_on_discounted": 0.08, "other_variable_unit_cost": 5, "fixed_costs": 15000, "quantity": 500},
        ]
    })
    assert len(tc02["results"]) == 3
    assert tc02["results"][1]["vs_base_required_volume_change_pct"] < 0  # higher price tolerates volume drop

    # 3. SaaS subscription unit economics (TC03)
    tc03 = calculate_scenario({
        "name": "TC03_SaaS订阅",
        "currency": "USD",
        "unit": "客",
        "period": "月",
        "list_price": 29,
        "direct_unit_cost": 4.5,
        "other_variable_unit_cost": 1.5,
        "fixed_costs": 9200,
        "quantity": 500,
        "cac": 92,
    })
    assert tc03["unit_economics"]["unit_contribution_margin"] == 23.0
    assert tc03["break_even"]["units_ceil"] == 400
    assert tc03["unit_economics"]["cac_payback_periods"] == 4.0

    # 4. Negative contribution interception (TC06)
    tc06 = calculate_scenario({
        "name": "TC06_负贡献拦截",
        "list_price": 100,
        "discount_rate": 0.40,  # 60 net
        "direct_unit_cost": 52,
        "variable_rate_on_discounted": 0.10,  # 6 commission
        "other_variable_unit_cost": 5,  # 63 total var > 60
        "fixed_costs": 10000,
        "quantity": 200,
    })
    assert tc06["break_even"]["possible"] is False
    assert tc06["break_even"]["units_ceil"] is None
    assert any("负贡献" in w for w in tc06["warnings"])

    # 5. Period & currency normalization (TC07): annual RMB fixed 120000 -> monthly USD @ 1/7.2
    tc07 = calculate_scenario({
        "name": "TC07_跨币种跨周期换算",
        "currency": "USD",
        "unit": "客",
        "period": "月",
        "list_price": 50,
        "direct_unit_cost": 10,
        "fixed_costs": 120000,
        "fixed_cost_period_divisor": 12,
        "fixed_cost_fx_rate": 1 / 7.2,
        "quantity": 100,
    })
    assert abs(tc07["period_totals"]["fixed_costs"] - 1388.89) < 0.02
    assert tc07["break_even"]["units_ceil"] == 35

    print("SELF-TEST PASSED: TC01(break-even), TC02(multi-price), TC03(SaaS), TC06(negative-CM guard), TC07(FX/period normalization) all verified.")
    return 0


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/profit_calc.py <input.json | --self-test>", file=sys.stderr)
        return 2
    if sys.argv[1] == "--self-test":
        return _run_self_test()

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"File not found: {path}", file=sys.stderr)
        return 2
    payload = json.loads(path.read_text(encoding="utf-8"))
    output = evaluate_payload(payload)
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
