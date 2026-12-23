#!/usr/bin/env python3
"""Deterministic Marketing ROI, Funnel Metrics, Data Hygiene, and Budget Scenario Engine.

Zero external dependencies (Python 3 stdlib only).
Enforces strict marketing analytics guardrails:
1. Activity-type aware funnel metrics with explicit numerator, denominator, and formula.
2. Strict separation between ROAS (attributed_revenue / media_spend) and
   Attributed Contribution Profit ROI ((attributed_contribution_profit - total_marketing_cost) / total_marketing_cost).
3. Refuses to compute Profit ROI when margin/contribution profit data is missing.
4. Refuses to report Incremental ROI unless a control group / incrementality experiment is present.
5. Detects duplicate orders, refunds, missing attribution windows, small samples (excluded from deterministic ranking),
   currency conversion, and promo discount double-counting risks.
6. Supports Low / Base / High pre-campaign budget scenario forecasting.

Usage:
  python3 scripts/roi_calc.py <input.json>
  python3 scripts/roi_calc.py --self-test
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

SMALL_SAMPLE_CONVERSIONS_MIN = 10


def _r2(v: float | None) -> float | None:
    return round(float(v), 2) if v is not None else None


def _r4(v: float | None) -> float | None:
    return round(float(v), 4) if v is not None else None


def _safe_div(num: float, den: float) -> float | None:
    if den <= 0:
        return None
    return num / den


def analyze_channel(ch: dict[str, Any], base_currency: str = "CNY") -> dict[str, Any]:
    """Compute cleaned metrics, ROAS, gated Profit ROI, and hygiene flags for one channel/campaign."""
    name = str(ch.get("name", "Unnamed Channel"))
    activity_type = str(ch.get("activity_type", "paid_ads"))
    fx = float(ch.get("fx_rate_to_base", 1.0))
    if fx <= 0:
        raise ValueError(f"Channel '{name}' has invalid fx_rate_to_base: {fx}")

    warnings: list[str] = []
    if fx != 1.0:
        src_cur = ch.get("currency", "FOREIGN")
        warnings.append(f"币种换算：由 {src_cur} 按汇率 {fx} 换算为基准币种 {base_currency}。")

    # Cost aggregation (converted to base currency)
    media_spend = float(ch.get("media_spend", 0.0)) * fx
    creative_cost = float(ch.get("creative_cost", 0.0)) * fx
    commission_cost = float(ch.get("commission_cost", 0.0)) * fx
    execution_cost = float(ch.get("execution_cost", 0.0)) * fx
    promo_subsidy_cost = float(ch.get("promo_subsidy_cost", 0.0)) * fx

    revenue_already_net_of_discount = bool(ch.get("revenue_already_net_of_discount", True))
    discount_included_in_promo_subsidy = bool(ch.get("discount_included_in_promo_subsidy", False))
    if revenue_already_net_of_discount and discount_included_in_promo_subsidy and promo_subsidy_cost > 0:
        warnings.append(
            "重复计费高危预警：归因收入已按折后净收入口径统计，同时 promo_subsidy_cost 中又包含同一笔折扣让利，请剔除重复计费项。"
        )

    total_marketing_cost = (
        media_spend + creative_cost + commission_cost + execution_cost + promo_subsidy_cost
    )

    # Raw volume & hygiene cleaning
    impressions = float(ch.get("impressions", 0.0))
    sent = float(ch.get("sent", 0.0))
    delivered = float(ch.get("delivered", 0.0))
    opens = float(ch.get("opens", 0.0))
    registrations = float(ch.get("registrations", 0.0))
    attendees = float(ch.get("attendees", 0.0))
    clicks = float(ch.get("clicks", 0.0))

    raw_leads = float(ch.get("leads", 0.0))
    duplicate_leads = float(ch.get("duplicate_leads", 0.0))
    valid_leads = max(0.0, raw_leads - duplicate_leads)
    if duplicate_leads > 0:
        warnings.append(f"线索去重：原始线索 {int(raw_leads)} 条，剔除重复线索 {int(duplicate_leads)} 条，有效线索 {int(valid_leads)} 条。")

    raw_orders = float(ch.get("orders", 0.0))
    duplicate_orders = float(ch.get("duplicate_orders", 0.0))
    refunded_orders = float(ch.get("refunded_orders", 0.0))
    net_orders = max(0.0, raw_orders - duplicate_orders - refunded_orders)
    if duplicate_orders > 0 or refunded_orders > 0:
        warnings.append(
            f"订单清洗：原始订单 {int(raw_orders)}，去重 {int(duplicate_orders)}，扣减退款 {int(refunded_orders)}，净有效订单 {int(net_orders)}。"
        )

    new_customers = float(ch.get("new_customers", 0.0))
    raw_revenue = float(ch.get("attributed_revenue", 0.0)) * fx
    duplicate_revenue = float(ch.get("duplicate_revenue", 0.0)) * fx
    refunded_revenue = float(ch.get("refunded_revenue", 0.0)) * fx
    net_attributed_revenue = max(0.0, raw_revenue - duplicate_revenue - refunded_revenue)

    # Attribution completeness & small sample guardrails
    attribution_window = ch.get("attribution_window")
    source_tracking_complete = bool(ch.get("source_tracking_complete", True))
    comparable = True
    if not attribution_window or not source_tracking_complete:
        comparable = False
        warnings.append("归因不完整：缺少归因窗口或来源标识不完整，标记为不可直接横向比较。")

    primary_conversions = net_orders if net_orders > 0 else valid_leads
    is_small_sample = primary_conversions < SMALL_SAMPLE_CONVERSIONS_MIN
    if is_small_sample:
        warnings.append(
            f"小样本预警：有效核心转化数为 {int(primary_conversions)}（< {SMALL_SAMPLE_CONVERSIONS_MIN}），波动风险高，暂不参与确定性排名。"
        )

    # Funnel metrics (activity-type aware)
    metrics: dict[str, Any] = {}
    if activity_type in ("paid_ads", "content_social", "promo", "saas_app") and impressions > 0:
        ctr = _safe_div(clicks, impressions)
        cpm = _safe_div(media_spend * 1000.0, impressions)
        metrics["CTR_pct"] = {"value": _r2(ctr * 100.0) if ctr is not None else None, "formula": "点击 / 曝光 × 100%"}
        metrics["CPM"] = {"value": _r2(cpm), "formula": "媒体花费 / 曝光 × 1000"}
    if activity_type == "email_sms" and sent > 0:
        deliv_rate = _safe_div(delivered, sent)
        open_rate = _safe_div(opens, delivered) if delivered > 0 else None
        click_rate = _safe_div(clicks, delivered) if delivered > 0 else None
        metrics["delivery_rate_pct"] = {"value": _r2(deliv_rate * 100.0) if deliv_rate is not None else None, "formula": "送达 / 发送 × 100%"}
        if open_rate is not None:
            metrics["open_rate_pct"] = {"value": _r2(open_rate * 100.0), "formula": "打开 / 送达 × 100%"}
        if click_rate is not None:
            metrics["email_ctr_pct"] = {"value": _r2(click_rate * 100.0), "formula": "点击 / 送达 × 100%"}
    if activity_type == "offline_event" and registrations > 0:
        att_rate = _safe_div(attendees, registrations)
        lead_rate = _safe_div(valid_leads, attendees) if attendees > 0 else None
        metrics["attendance_rate_pct"] = {"value": _r2(att_rate * 100.0) if att_rate is not None else None, "formula": "到场 / 报名 × 100%"}
        if lead_rate is not None:
            metrics["attendee_to_lead_cvr_pct"] = {"value": _r2(lead_rate * 100.0), "formula": "有效线索 / 到场 × 100%"}

    if clicks > 0 and media_spend > 0:
        metrics["CPC"] = {"value": _r2(_safe_div(media_spend, clicks)), "formula": "媒体花费 / 点击"}
    if clicks > 0 and primary_conversions > 0:
        cvr = _safe_div(primary_conversions, clicks)
        stage_label = "有效订单/点击" if net_orders > 0 else "有效线索/点击"
        metrics["CVR_pct"] = {"value": _r2(cvr * 100.0) if cvr is not None else None, "formula": f"{stage_label} × 100%"}

    if valid_leads > 0:
        metrics["CPL"] = {"value": _r2(_safe_div(total_marketing_cost, valid_leads)), "formula": "总营销投入 / 有效线索"}
    if net_orders > 0:
        metrics["CPA"] = {"value": _r2(_safe_div(total_marketing_cost, net_orders)), "formula": "总营销投入 / 净归因订单"}
    if new_customers > 0:
        cac = _safe_div(total_marketing_cost, new_customers)
        metrics["CAC"] = {"value": _r2(cac), "formula": "总营销投入 / 新增客户数"}
        monthly_cm_per_cust = ch.get("monthly_contribution_per_customer")
        if cac is not None and monthly_cm_per_cust is not None and float(monthly_cm_per_cust) > 0:
            metrics["payback_months"] = {
                "value": _r2(cac / (float(monthly_cm_per_cust) * fx)),
                "formula": "CAC / 单客月贡献利润",
            }

    # ROAS (strictly attributed revenue / media spend)
    roas = _safe_div(net_attributed_revenue, media_spend) if (net_attributed_revenue > 0 and media_spend > 0) else None
    mer = _safe_div(net_attributed_revenue, total_marketing_cost) if (net_attributed_revenue > 0 and total_marketing_cost > 0) else None

    # Strict Profit ROI Gate
    attributed_contribution_profit: float | None = None
    if ch.get("attributed_contribution_profit") is not None:
        attributed_contribution_profit = float(ch["attributed_contribution_profit"]) * fx
    elif ch.get("contribution_margin_rate") is not None and net_attributed_revenue > 0:
        attributed_contribution_profit = net_attributed_revenue * float(ch["contribution_margin_rate"])

    if attributed_contribution_profit is not None and total_marketing_cost > 0:
        profit_roi_pct: float | None = ((attributed_contribution_profit - total_marketing_cost) / total_marketing_cost) * 100.0
        net_profit_contribution: float | None = attributed_contribution_profit - total_marketing_cost
    else:
        profit_roi_pct = None
        net_profit_contribution = None
        warnings.append("缺失毛利/贡献利润数据：仅输出收入、成本或 ROAS，不输出归因贡献利润 ROI。")

    # Strict Incrementality Gate
    has_control_group = bool(ch.get("has_control_group", False))
    inc_profit = ch.get("incremental_contribution_profit")
    if has_control_group and inc_profit is not None and total_marketing_cost > 0:
        incremental_roi_pct: float | None = ((float(inc_profit) * fx - total_marketing_cost) / total_marketing_cost) * 100.0
    else:
        incremental_roi_pct = None

    return {
        "name": name,
        "activity_type": activity_type,
        "currency": base_currency,
        "attribution_window": attribution_window or "未提供",
        "comparable": comparable,
        "rankable": comparable and not is_small_sample,
        "is_small_sample": is_small_sample,
        "costs": {
            "media_spend": _r2(media_spend),
            "creative_cost": _r2(creative_cost),
            "commission_cost": _r2(commission_cost),
            "execution_cost": _r2(execution_cost),
            "promo_subsidy_cost": _r2(promo_subsidy_cost),
            "total_marketing_cost": _r2(total_marketing_cost),
        },
        "cleaned_outcomes": {
            "valid_leads": int(valid_leads),
            "net_orders": int(net_orders),
            "new_customers": int(new_customers),
            "net_attributed_revenue": _r2(net_attributed_revenue),
            "attributed_contribution_profit": _r2(attributed_contribution_profit),
            "net_profit_contribution": _r2(net_profit_contribution),
        },
        "returns": {
            "ROAS": {"value": _r2(roas), "formula": "净归因收入 / 媒体花费（收入倍数，非利润ROI）"},
            "MER": {"value": _r2(mer), "formula": "净归因收入 / 总营销投入"},
            "attributed_contribution_profit_ROI_pct": {
                "value": _r2(profit_roi_pct),
                "formula": "(归因贡献利润 - 总营销投入) / 总营销投入 × 100%",
            },
            "incremental_ROI_pct": {
                "value": _r2(incremental_roi_pct),
                "formula": "(对照组增量贡献利润 - 总营销投入) / 总营销投入 × 100%（仅限实验口径）",
            },
        },
        "funnel_metrics": metrics,
        "warnings": warnings,
    }


def forecast_budget(cfg: dict[str, Any]) -> dict[str, Any]:
    """Generate Low / Base / High pre-campaign budget scenarios ([预测/假设])."""
    currency = str(cfg.get("currency", "CNY"))
    channels = cfg.get("channels", [])
    multipliers = cfg.get(
        "scenario_multipliers",
        {
            "low_conservative": {"cpc_mult": 1.20, "cvr_mult": 0.80},
            "base": {"cpc_mult": 1.00, "cvr_mult": 1.00},
            "high_optimistic": {"cpc_mult": 0.85, "cvr_mult": 1.20},
        },
    )

    scenarios_out: dict[str, Any] = {}
    for scen_name, mult in multipliers.items():
        cpc_m = float(mult["cpc_mult"])
        cvr_m = float(mult["cvr_mult"])
        total_budget = 0.0
        total_clicks = 0.0
        total_conv = 0.0
        total_rev = 0.0
        total_cm = 0.0
        has_all_rev = True
        has_all_cm = True
        ch_rows = []

        for ch in channels:
            b = float(ch["budget"])
            cpc = float(ch["base_cpc"]) * cpc_m
            cvr = float(ch["base_cvr"]) * cvr_m
            clicks = b / cpc if cpc > 0 else 0.0
            conv = clicks * cvr
            cost_per_conv = _safe_div(b, conv)

            aov = ch.get("aov")
            cm_rate = ch.get("contribution_margin_rate")
            rev = conv * float(aov) if aov is not None else None
            cm = rev * float(cm_rate) if (rev is not None and cm_rate is not None) else None
            if rev is None:
                has_all_rev = False
            if cm is None:
                has_all_cm = False

            total_budget += b
            total_clicks += clicks
            total_conv += conv
            if rev is not None:
                total_rev += rev
            if cm is not None:
                total_cm += cm

            ch_rows.append({
                "name": ch["name"],
                "data_basis": ch.get("data_basis", "假设"),
                "budget": _r2(b),
                "assumed_cpc": _r2(cpc),
                "assumed_cvr_pct": _r2(cvr * 100.0),
                "est_clicks": round(clicks),
                "est_conversions": round(conv, 1),
                "est_cost_per_conversion": _r2(cost_per_conv),
                "est_attributed_revenue": _r2(rev),
                "est_ROAS": _r2(_safe_div(rev, b)) if rev is not None else None,
                "est_profit_ROI_pct": _r2(((cm - b) / b) * 100.0) if (cm is not None and b > 0) else None,
            })

        scenarios_out[scen_name] = {
            "label": "[预测/假设]",
            "total_budget": _r2(total_budget),
            "est_total_clicks": round(total_clicks),
            "est_total_conversions": round(total_conv, 1),
            "est_blended_cost_per_conversion": _r2(_safe_div(total_budget, total_conv)),
            "est_total_revenue": _r2(total_rev) if has_all_rev else None,
            "est_blended_ROAS": _r2(_safe_div(total_rev, total_budget)) if has_all_rev else None,
            "est_blended_profit_ROI_pct": (
                _r2(((total_cm - total_budget) / total_budget) * 100.0)
                if (has_all_cm and total_budget > 0)
                else None
            ),
            "channels": ch_rows,
        }

    return {"mode": "forecast", "currency": currency, "scenarios": scenarios_out}


def evaluate_payload(payload: dict[str, Any]) -> dict[str, Any]:
    mode = payload.get("mode", "review")
    if mode == "forecast":
        return forecast_budget(payload)

    base_currency = str(payload.get("currency", "CNY"))
    results = [analyze_channel(c, base_currency=base_currency) for c in payload.get("channels", [])]

    rankable = [r for r in results if r["rankable"]]
    excluded = [r["name"] for r in results if not r["rankable"]]

    # Rank by Profit ROI if all rankable have it, else by ROAS, else by lowest CPA/CPL
    if rankable and all(r["returns"]["attributed_contribution_profit_ROI_pct"]["value"] is not None for r in rankable):
        ranking_metric = "attributed_contribution_profit_ROI_pct"
        ranked = sorted(rankable, key=lambda x: x["returns"]["attributed_contribution_profit_ROI_pct"]["value"], reverse=True)
    elif rankable and all(r["returns"]["ROAS"]["value"] is not None for r in rankable):
        ranking_metric = "ROAS"
        ranked = sorted(rankable, key=lambda x: x["returns"]["ROAS"]["value"], reverse=True)
    else:
        ranking_metric = "manual_review_required"
        ranked = rankable

    return {
        "mode": "review",
        "currency": base_currency,
        "channels": results,
        "ranking": {
            "metric": ranking_metric,
            "ranked_channels": [r["name"] for r in ranked],
            "excluded_from_ranking": excluded,
        },
    }


def _run_self_test() -> int:
    # 1. Review with Profit ROI, missing profit channel, small sample, refund/dedup, and offline/email non-ad metrics
    review_payload = {
        "mode": "review",
        "currency": "CNY",
        "channels": [
            {
                "name": "搜索广告A",
                "activity_type": "paid_ads",
                "attribution_window": "7天点击",
                "media_spend": 10000,
                "creative_cost": 2000,
                "impressions": 200000,
                "clicks": 4000,
                "orders": 110,
                "duplicate_orders": 5,
                "refunded_orders": 5,
                "attributed_revenue": 55000,
                "duplicate_revenue": 2500,
                "refunded_revenue": 2500,
                "contribution_margin_rate": 0.40,
            },
            {
                "name": "信息流广告B(无利润数据)",
                "activity_type": "paid_ads",
                "attribution_window": "7天点击",
                "media_spend": 10000,
                "impressions": 400000,
                "clicks": 3200,
                "orders": 40,
                "attributed_revenue": 28000,
            },
            {
                "name": "达人测试C(小样本)",
                "activity_type": "paid_ads",
                "attribution_window": "7天点击",
                "media_spend": 1000,
                "impressions": 20000,
                "clicks": 300,
                "orders": 3,
                "attributed_revenue": 4500,
                "contribution_margin_rate": 0.40,
            },
            {
                "name": "线下沙龙D(非广告指标)",
                "activity_type": "offline_event",
                "attribution_window": "活动现场扫码归因",
                "execution_cost": 8000,
                "registrations": 100,
                "attendees": 70,
                "leads": 28,
            },
        ],
    }
    rev = evaluate_payload(review_payload)
    ch_a, ch_b, ch_c, ch_d = rev["channels"]
    # ch_a: net_orders=100, net_rev=50000, media=10000 -> ROAS=5.0; total_cost=12000, CM=20000 -> ROI=(20000-12000)/12000=66.67%
    assert ch_a["cleaned_outcomes"]["net_orders"] == 100
    assert ch_a["cleaned_outcomes"]["net_attributed_revenue"] == 50000.0
    assert ch_a["returns"]["ROAS"]["value"] == 5.0
    assert ch_a["returns"]["attributed_contribution_profit_ROI_pct"]["value"] == 66.67
    assert ch_a["returns"]["incremental_ROI_pct"]["value"] is None
    # ch_b: missing profit -> ROAS=2.8, Profit ROI MUST be None
    assert ch_b["returns"]["ROAS"]["value"] == 2.8
    assert ch_b["returns"]["attributed_contribution_profit_ROI_pct"]["value"] is None
    # ch_c: small sample -> excluded from ranking
    assert ch_c["rankable"] is False
    assert "达人测试C(小样本)" in rev["ranking"]["excluded_from_ranking"]
    # ch_d: offline event -> attendance rate 70%, no CPM
    assert ch_d["funnel_metrics"]["attendance_rate_pct"]["value"] == 70.0
    assert "CPM" not in ch_d["funnel_metrics"]

    # 2. Forecast mode (50,000 RMB budget, Low / Base / High)
    fc = evaluate_payload({
        "mode": "forecast",
        "currency": "CNY",
        "channels": [
            {"name": "搜索线索", "budget": 30000, "base_cpc": 10.0, "base_cvr": 0.05, "data_basis": "假设"},
            {"name": "社媒线索", "budget": 20000, "base_cpc": 5.0, "base_cvr": 0.02, "data_basis": "假设"},
        ],
    })
    assert fc["scenarios"]["base"]["total_budget"] == 50000.0
    assert fc["scenarios"]["base"]["est_total_conversions"] == 230.0
    assert fc["scenarios"]["low_conservative"]["est_total_conversions"] < fc["scenarios"]["base"]["est_total_conversions"]
    assert fc["scenarios"]["high_optimistic"]["est_total_conversions"] > fc["scenarios"]["base"]["est_total_conversions"]

    print("SELF-TEST PASSED: review(dedup/refund/ROAS-vs-ROI/missing-profit-gate/small-sample/offline-metrics) & forecast(Low/Base/High) all verified.")
    return 0


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/roi_calc.py <input.json | --self-test>", file=sys.stderr)
        return 2
    if sys.argv[1] == "--self-test":
        return _run_self_test()

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"File not found: {path}", file=sys.stderr)
        return 2
    payload = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(evaluate_payload(payload), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
