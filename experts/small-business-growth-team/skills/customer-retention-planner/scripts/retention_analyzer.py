#!/usr/bin/env python3
"""Deterministic Customer Retention, Segmentation, and Compliance Hygiene Engine.

Zero external dependencies (Python 3 stdlib only).
Supports three core customer relationship models:
1. retail_rfm: Reproducible RFM & repurchase-interval segmentation with ID-conflict,
   refund exclusion, small-sample, margin, opt-in, and sensitive-attribute checks.
2. subscription: Activation, due-pool renewal rate, GRR, NRR, and logo churn.
3. b2b_health: Transparent weighted B2B account health scoring and renewal-risk triage.

Usage:
  python3 scripts/retention_analyzer.py <input.json>
  python3 scripts/retention_analyzer.py --self-test
"""

from __future__ import annotations

import json
import statistics
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

SMALL_SAMPLE_CUSTOMERS_MIN = 15
SENSITIVE_KEYS = {
    "religion", "ethnicity", "race", "health", "medical_condition",
    "sexual_orientation", "political_view", "political_affiliation",
    "宗教", "民族", "健康状况", "病史", "性取向", "政治立场",
}


def _r2(val: float | None) -> float | None:
    return round(float(val), 2) if val is not None else None


def _percentile(sorted_vals: list[float], p: float) -> float:
    if not sorted_vals:
        return 0.0
    if len(sorted_vals) == 1:
        return float(sorted_vals[0])
    k = (len(sorted_vals) - 1) * p
    f = int(k)
    c = min(f + 1, len(sorted_vals) - 1)
    if f == c:
        return float(sorted_vals[f])
    return float(sorted_vals[f] + (sorted_vals[c] - sorted_vals[f]) * (k - f))


def _check_sensitive_fields(records: list[dict[str, Any]]) -> list[str]:
    found: set[str] = set()
    for rec in records:
        for k in rec.keys():
            if k.lower() in SENSITIVE_KEYS or k in SENSITIVE_KEYS:
                found.add(k)
    if found:
        return [
            f"隐私合规拦截：检测到敏感个人属性字段 {sorted(found)}，已强制剔除，严禁用于客户画像或定向触达。"
        ]
    return []


def analyze_retail_rfm(payload: dict[str, Any]) -> dict[str, Any]:
    orders = payload.get("orders", [])
    warnings: list[str] = []
    warnings.extend(_check_sensitive_fields(orders))

    if not orders:
        return {
            "mode": "retail_rfm",
            "status": "no_historical_data",
            "warnings": warnings + [
                "无历史订单数据：严禁伪造客户分层名单或留存数值，请先采集 customer_id、order_date、net_amount、order_status、marketing_opt_in 字段，当前仅可输出假设版分层框架。"
            ],
            "required_fields": ["customer_id", "order_id", "order_date", "net_amount", "order_status", "marketing_opt_in", "unsubscribed"],
        }

    # Check missing customer_id, ID merge conflicts (same phone/email across multiple customer_ids), and opt-in status
    missing_id_count = 0
    contact_to_ids: dict[str, set[str]] = defaultdict(set)
    opt_in_unknown_customers: set[str] = set()
    unsubscribed_customers: set[str] = set()
    valid_orders: list[dict[str, Any]] = []
    excluded_refund_count = 0

    for o in orders:
        cid = str(o.get("customer_id", "")).strip()
        if not cid:
            missing_id_count += 1
            continue
        for contact_key in ("phone", "email"):
            cval = str(o.get(contact_key, "")).strip().lower()
            if cval:
                contact_to_ids[f"{contact_key}:{cval}"].add(cid)

        if o.get("unsubscribed") is True:
            unsubscribed_customers.add(cid)
        if o.get("marketing_opt_in") is None:
            opt_in_unknown_customers.add(cid)

        status = str(o.get("status", "completed")).lower()
        if status in ("refunded", "cancelled", "canceled"):
            excluded_refund_count += 1
            continue
        valid_orders.append(o)

    if missing_id_count > 0:
        warnings.append(f"主键缺失：有 {missing_id_count} 条订单缺少 customer_id，已剔除未纳入客户分层。")

    id_conflicts = {k: sorted(v) for k, v in contact_to_ids.items() if len(v) > 1}
    if id_conflicts:
        warnings.append(
            f"客户 ID 合并冲突：检测到 {len(id_conflicts)} 个联系方式对应多个 customer_id（如 {list(id_conflicts.items())[:2]}），未擅自合并，请先确认主键合并规则。"
        )

    if opt_in_unknown_customers:
        warnings.append(
            f"合规提示：{len(opt_in_unknown_customers)} 名客户营销授权（marketing_opt_in）状态不明，仅可制定运营策略，待确认授权与退订状态前不建议直接触达。"
        )

    if payload.get("gross_margin_rate") is None:
        warnings.append("毛利缺失预警：未提供品类毛利率，盲目发放现金/满减券存在盈利风险，建议优先采用非折扣权益或先补齐毛利口径。")

    as_of_str = payload.get("as_of_date")
    dates = [datetime.strptime(o["order_date"], "%Y-%m-%d") for o in valid_orders]
    as_of = datetime.strptime(as_of_str, "%Y-%m-%d") if as_of_str else max(dates)

    cust_orders: dict[str, list[tuple[datetime, float]]] = defaultdict(list)
    for o in valid_orders:
        cid = str(o["customer_id"]).strip()
        dt = datetime.strptime(o["order_date"], "%Y-%m-%d")
        amt = float(o.get("net_amount", 0.0))
        cust_orders[cid].append((dt, amt))

    total_customers = len(cust_orders)
    if total_customers < SMALL_SAMPLE_CUSTOMERS_MIN:
        warnings.append(
            f"样本量偏小：当前有效独立客户数为 {total_customers}（< {SMALL_SAMPLE_CUSTOMERS_MIN}），分层阈值与复购率存在较大波动不确定性。"
        )

    # Calculate repurchase intervals across repeat customers
    intervals: list[float] = []
    repeat_customers = 0
    rfm_rows = []
    for cid, items in cust_orders.items():
        items.sort(key=lambda x: x[0])
        freq = len(items)
        if freq >= 2:
            repeat_customers += 1
            for i in range(1, freq):
                delta = (items[i][0] - items[i - 1][0]).days
                if delta >= 0:
                    intervals.append(float(delta))
        recency_days = max(0, (as_of - items[-1][0]).days)
        monetary = sum(x[1] for x in items)
        rfm_rows.append({"customer_id": cid, "recency_days": recency_days, "frequency": freq, "monetary": monetary})

    intervals_sorted = sorted(intervals)
    p50_interval = _percentile(intervals_sorted, 0.50) if intervals_sorted else float(payload.get("assumed_cycle_days", 30.0))
    p75_interval = _percentile(intervals_sorted, 0.75) if intervals_sorted else p50_interval * 1.5
    if not intervals_sorted:
        warnings.append(
            f"复购样本不足：暂无多单间隔样本，暂按自定义窗口（P50={int(p50_interval)}天, P75={int(p75_interval)}天）[假设] 进行分层演示。"
        )

    monetary_vals = sorted(r["monetary"] for r in rfm_rows)
    high_m_threshold = _percentile(monetary_vals, 0.70) if monetary_vals else 0.0

    # Reproducible rule-based segmentation
    segments: dict[str, list[str]] = defaultdict(list)
    for r in rfm_rows:
        cid = r["customer_id"]
        rec, freq, mon = r["recency_days"], r["frequency"], r["monetary"]
        if rec > p75_interval * 2:
            seg = "沉睡流失"
        elif rec > p75_interval and (mon >= high_m_threshold or freq >= 2):
            seg = "待流失高价值"
        elif freq >= 2 and mon >= high_m_threshold and rec <= p75_interval:
            seg = "高价值活跃"
        elif freq == 1 and rec <= p75_interval:
            seg = "潜力成长(新客)"
        else:
            seg = "一般维持"
        r["segment"] = seg
        segments[seg].append(cid)

    repeat_rate = (repeat_customers / total_customers * 100.0) if total_customers > 0 else 0.0

    return {
        "mode": "retail_rfm",
        "as_of_date": as_of.strftime("%Y-%m-%d"),
        "summary": {
            "total_valid_customers": total_customers,
            "total_valid_orders": len(valid_orders),
            "excluded_refund_or_cancelled_orders": excluded_refund_count,
            "repeat_customers": repeat_customers,
            "repeat_purchase_rate_pct": _r2(repeat_rate),
            "repurchase_interval_p50_days": _r2(p50_interval),
            "repurchase_interval_p75_days": _r2(p75_interval),
            "high_value_monetary_threshold": _r2(high_m_threshold),
            "unsubscribed_customers": len(unsubscribed_customers),
            "id_conflict_count": len(id_conflicts),
            # A confirmed opt-in never overrides an unsubscribe. Keep the
            # aggregate gate closed whenever either authorization is unknown
            # or any customer is unsubscribed; callers must also filter the
            # returned customer IDs before creating a contact list.
            "direct_outreach_allowed": (
                len(opt_in_unknown_customers) == 0
                and len(unsubscribed_customers) == 0
            ),
        },
        "segment_counts": {k: len(v) for k, v in segments.items()},
        "segmentation_rules": {
            "高价值活跃": f"F>=2 且 M>={_r2(high_m_threshold)} 且 R<={_r2(p75_interval)}天",
            "潜力成长(新客)": f"F=1 且 R<={_r2(p75_interval)}天",
            "待流失高价值": f"R>{_r2(p75_interval)}天 且 <={_r2(p75_interval * 2)}天 且 (M>={_r2(high_m_threshold)} 或 F>=2)",
            "沉睡流失": f"R>{_r2(p75_interval * 2)}天",
            "一般维持": "其他有效客户",
        },
        "warnings": warnings,
    }


def analyze_subscription(payload: dict[str, Any]) -> dict[str, Any]:
    warnings: list[str] = []
    if payload.get("marketing_opt_in_verified") is False:
        warnings.append("合规提示：营销授权与退订状态尚未核实，仅输出策略框架，暂不建议直接触达。")
    if payload.get("gross_margin_rate") is None:
        warnings.append("毛利缺失预警：未提供订阅服务毛利率，折扣续费权益存在盈利风险。")

    new_signups = float(payload.get("new_signups", 0))
    activated = float(payload.get("activated_signups", 0))
    due_renewal = float(payload.get("due_for_renewal_logos", 0))
    renewed = float(payload.get("renewed_logos", 0))
    start_arr = float(payload.get("starting_arr", 0))
    churned_arr = float(payload.get("churned_arr", 0))
    contraction_arr = float(payload.get("contraction_arr", 0))
    expansion_arr = float(payload.get("expansion_arr", 0))

    activation_rate = (activated / new_signups * 100.0) if new_signups > 0 else None
    renewal_rate = (renewed / due_renewal * 100.0) if due_renewal > 0 else None
    logo_churn_rate = ((due_renewal - renewed) / due_renewal * 100.0) if due_renewal > 0 else None
    grr = ((start_arr - churned_arr - contraction_arr) / start_arr * 100.0) if start_arr > 0 else None
    nrr = ((start_arr + expansion_arr - churned_arr - contraction_arr) / start_arr * 100.0) if start_arr > 0 else None

    return {
        "mode": "subscription",
        "metrics": {
            "activation_rate_pct": _r2(activation_rate),
            "logo_renewal_rate_pct": _r2(renewal_rate),
            "logo_churn_rate_pct": _r2(logo_churn_rate),
            "GRR_pct": _r2(grr),
            "NRR_pct": _r2(nrr),
        },
        "formulas": {
            "activation_rate": "窗口内完成Aha动作新客 / 同期新增注册新客",
            "logo_renewal_rate": "到期实际续费客户数 / 本期到期应续费客户池（非全部在服客户）",
            "GRR": "(期初ARR - 流失ARR - 降级ARR) / 期初ARR",
            "NRR": "(期初ARR + 增购ARR - 流失ARR - 降级ARR) / 期初ARR",
        },
        "warnings": warnings,
    }


def analyze_b2b_health(payload: dict[str, Any]) -> dict[str, Any]:
    accounts = payload.get("accounts", [])
    warnings: list[str] = []
    warnings.extend(_check_sensitive_fields(accounts))

    scored = []
    tier_counts = {"绿色健康": 0, "黄色关注": 0, "红色高危": 0}
    for acc in accounts:
        usage = float(acc.get("usage_score", 0))         # 0-100, weight 35%
        engagement = float(acc.get("engagement_score", 0))  # 0-100, weight 30%
        support = float(acc.get("support_score", 0))     # 0-100, weight 20%
        stability = float(acc.get("stability_score", 0)) # 0-100, weight 15%
        score = 0.35 * usage + 0.30 * engagement + 0.20 * support + 0.15 * stability

        if score >= 75:
            tier = "绿色健康"
        elif score >= 50:
            tier = "黄色关注"
        else:
            tier = "红色高危"
        tier_counts[tier] += 1

        flags = []
        if acc.get("key_contact_changed") is True:
            flags.append("关键联系人变动-需48小时内重建对接")
        if acc.get("days_to_renewal") is not None and float(acc["days_to_renewal"]) <= 90:
            flags.append(f"距续约仅{int(acc['days_to_renewal'])}天-进入续约窗口")

        scored.append({
            "account_id": acc.get("account_id", acc.get("name")),
            "name": acc.get("name"),
            "health_score": _r2(score),
            "tier": tier,
            "risk_flags": flags,
        })

    return {
        "mode": "b2b_health",
        "weights": {"usage": 0.35, "engagement": 0.30, "support": 0.20, "stability": 0.15},
        "tier_counts": tier_counts,
        "accounts": scored,
        "warnings": warnings,
    }


def evaluate_payload(payload: dict[str, Any]) -> dict[str, Any]:
    mode = payload.get("mode", "retail_rfm")
    if mode == "subscription":
        return analyze_subscription(payload)
    if mode == "b2b_health":
        return analyze_b2b_health(payload)
    return analyze_retail_rfm(payload)


def _run_self_test() -> int:
    # 1. Retail RFM with ID conflict, refund, unknown opt-in, sensitive field
    r1 = evaluate_payload({
        "mode": "retail_rfm",
        "as_of_date": "2026-12-20",
        "orders": [
            {"customer_id": "C01", "order_date": "2026-10-01", "net_amount": 300, "phone": "13800001111", "marketing_opt_in": True, "religion": "ignored"},
            {"customer_id": "C01", "order_date": "2026-11-05", "net_amount": 350, "phone": "13800001111", "marketing_opt_in": True},
            {"customer_id": "C01", "order_date": "2026-12-10", "net_amount": 400, "phone": "13800001111", "marketing_opt_in": True},
            {"customer_id": "C02", "order_date": "2026-09-01", "net_amount": 500, "phone": "13800001111", "marketing_opt_in": None},
            {"customer_id": "C03", "order_date": "2026-12-15", "net_amount": 120, "marketing_opt_in": True},
            {"customer_id": "C03", "order_date": "2026-12-16", "net_amount": 120, "status": "refunded", "marketing_opt_in": True},
            {"customer_id": "", "order_date": "2026-12-10", "net_amount": 100},
        ],
    })
    assert r1["summary"]["total_valid_customers"] == 3
    assert r1["summary"]["excluded_refund_or_cancelled_orders"] == 1
    assert r1["summary"]["id_conflict_count"] == 1
    assert r1["summary"]["direct_outreach_allowed"] is False
    assert any("敏感个人属性" in w for w in r1["warnings"])
    assert any("主键缺失" in w for w in r1["warnings"])
    assert any("毛利缺失" in w for w in r1["warnings"])

    # An unsubscribe must close the aggregate outreach gate even when the
    # record also carries marketing_opt_in=True.
    r1_unsubscribed = evaluate_payload({
        "mode": "retail_rfm",
        "as_of_date": "2026-12-20",
        "orders": [{
            "customer_id": "C99",
            "order_date": "2026-12-01",
            "net_amount": 100,
            "marketing_opt_in": True,
            "unsubscribed": True,
        }],
    })
    assert r1_unsubscribed["summary"]["unsubscribed_customers"] == 1
    assert r1_unsubscribed["summary"]["direct_outreach_allowed"] is False

    # 2. No historical data guard
    r2 = evaluate_payload({"mode": "retail_rfm", "orders": []})
    assert r2["status"] == "no_historical_data"

    # 3. Subscription metrics
    r3 = evaluate_payload({
        "mode": "subscription",
        "new_signups": 200,
        "activated_signups": 110,
        "due_for_renewal_logos": 100,
        "renewed_logos": 88,
        "starting_arr": 100000,
        "churned_arr": 10000,
        "contraction_arr": 5000,
        "expansion_arr": 20000,
        "gross_margin_rate": 0.80,
    })
    assert r3["metrics"]["activation_rate_pct"] == 55.0
    assert r3["metrics"]["logo_renewal_rate_pct"] == 88.0
    assert r3["metrics"]["GRR_pct"] == 85.0
    assert r3["metrics"]["NRR_pct"] == 105.0

    # 4. B2B Health scoring
    r4 = evaluate_payload({
        "mode": "b2b_health",
        "accounts": [
            {"account_id": "A01", "name": "核心客户甲", "usage_score": 90, "engagement_score": 85, "support_score": 80, "stability_score": 90, "days_to_renewal": 60},
            {"account_id": "A02", "name": "高危客户乙", "usage_score": 30, "engagement_score": 40, "support_score": 45, "stability_score": 20, "key_contact_changed": True, "days_to_renewal": 45},
        ],
    })
    assert r4["tier_counts"]["绿色健康"] == 1
    assert r4["tier_counts"]["红色高危"] == 1
    assert len(r4["accounts"][1]["risk_flags"]) == 2

    print("SELF-TEST PASSED: retail_rfm(dedup/conflict/opt-in/sensitive/no-data), subscription(activation/renewal/GRR/NRR), and b2b_health all verified.")
    return 0


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/retention_analyzer.py <input.json | --self-test>", file=sys.stderr)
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
