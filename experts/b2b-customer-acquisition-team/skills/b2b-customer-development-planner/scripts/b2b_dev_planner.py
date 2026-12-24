#!/usr/bin/env python3
"""B2B Customer Development Planner deterministic engine (stdlib only).

Subcommands:
  1. funnel-plan      Reverse-engineer B2B funnel targets & check team capacity / sales cycle lag.
  2. segment-accounts Aggregate Contacts into Accounts, apply Negative ICP & 5-dim scoring.
  3. cold-start       Generate zero-list / zero-CRM Week-1 & multi-week execution skeleton.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


# Default pilot conversion assumptions (Low / Base / High) by B2B motion.
# Used ONLY when historical rates are missing, and always labeled as pilot_assumption.
MOTION_BENCHMARKS: Dict[str, Dict[str, Any]] = {
    "export_manufacturing": {
        "label": "外贸出口 / 工业制造",
        "default_cycle_days": 120,
        "contacts_per_account": 2.5,
        "recommended_channels": ["商务邮件", "WhatsApp/电话", "LinkedIn", "行业展会/寄样"],
        "rates": {
            "low":  {"reply": 0.04, "meeting": 0.25, "sql": 0.45, "proposal": 0.55, "win": 0.20},
            "base": {"reply": 0.08, "meeting": 0.35, "sql": 0.55, "proposal": 0.65, "win": 0.28},
            "high": {"reply": 0.12, "meeting": 0.45, "sql": 0.65, "proposal": 0.75, "win": 0.35},
        },
        "sourcing_channels": [
            "目标国海关进出口提单数据与历史采购记录",
            "垂直工业/机械行业展会参展商及专业买家名录",
            "目标市场行业协会与认证企业目录",
            "LinkedIn 公司主页与采购/工程负责人公开资料",
        ],
    },
    "b2b_saas": {
        "label": "B2B SaaS / 软件订阅",
        "default_cycle_days": 60,
        "contacts_per_account": 2.0,
        "recommended_channels": ["入站线索响应", "定制邮件", "LinkedIn", "电话/在线演示"],
        "rates": {
            "low":  {"reply": 0.05, "meeting": 0.25, "sql": 0.50, "proposal": 0.60, "win": 0.20},
            "base": {"reply": 0.10, "meeting": 0.32, "sql": 0.60, "proposal": 0.70, "win": 0.25},
            "high": {"reply": 0.15, "meeting": 0.40, "sql": 0.70, "proposal": 0.80, "win": 0.30},
        },
        "sourcing_channels": [
            "官网试用/白皮书/预约演示入站线索",
            "融资、关键岗位招聘与技术栈变更等触发信号榜单",
            "垂直软件评测目录与行业社群",
            "LinkedIn 决策人与业务负责人公开主页",
        ],
    },
    "enterprise_services": {
        "label": "企业服务 / 专业咨询与外包",
        "default_cycle_days": 75,
        "contacts_per_account": 2.0,
        "recommended_channels": ["老客/生态伙伴引荐", "行业活动/专题诊断", "微信/电话", "定制邮件"],
        "rates": {
            "low":  {"reply": 0.08, "meeting": 0.30, "sql": 0.50, "proposal": 0.60, "win": 0.25},
            "base": {"reply": 0.12, "meeting": 0.40, "sql": 0.60, "proposal": 0.70, "win": 0.32},
            "high": {"reply": 0.18, "meeting": 0.50, "sql": 0.70, "proposal": 0.80, "win": 0.40},
        },
        "sourcing_channels": [
            "老客户转介绍与上下游生态伙伴（律所/财税/系统集成商）引荐",
            "垂直行业峰会、沙龙与公开招投标/采购公告",
            "企业工商信息与细分行业协会会员名录",
            "目标企业高管公开专栏与行业访谈",
        ],
    },
    "wholesale_channel": {
        "label": "批发分销 / 渠道合作",
        "default_cycle_days": 45,
        "contacts_per_account": 1.5,
        "recommended_channels": ["电话预约", "微信/即时通讯", "线下拜访/订货会", "样品寄送"],
        "rates": {
            "low":  {"reply": 0.08, "meeting": 0.30, "sql": 0.45, "proposal": 0.50, "win": 0.25},
            "base": {"reply": 0.14, "meeting": 0.40, "sql": 0.55, "proposal": 0.60, "win": 0.32},
            "high": {"reply": 0.20, "meeting": 0.50, "sql": 0.65, "proposal": 0.70, "win": 0.40},
        },
        "sourcing_channels": [
            "目标区域经销商、批发市场与商超门店名录",
            "行业订货会、糖酒会/广交会等渠道招商展",
            "区域产业带地图与同品类互补品牌渠道网络",
            "现有合作渠道商的跨区同行转介绍",
        ],
    },
}

DEFAULT_WEIGHTS = {
    "icp_fit": 0.30,
    "buying_signal": 0.25,
    "potential_value": 0.20,
    "timing": 0.15,
    "data_confidence": 0.10,
}

ROLE_CAPACITY_DEFAULTS = {
    # Max new accounts researched & prospected per rep per week
    "dedicated_sdr": {"tier1_focus": 25, "balanced": 45, "high_volume": 60},
    "full_cycle_ae": {"tier1_focus": 12, "balanced": 20, "high_volume": 30},
}


def _safe_div(num: float, den: float) -> float:
    if den <= 0:
        raise ValueError(f"Conversion rate or denominator must be > 0, got {den}")
    return num / den


def _compute_single_scenario(
    target_type: str,
    target_value: float,
    acv: float,
    rates: Dict[str, float],
    contacts_per_account: float,
    period_weeks: float,
    team_size: int,
    max_weekly_accounts_per_rep: float,
) -> Dict[str, Any]:
    for key in ("reply", "meeting", "sql", "proposal", "win"):
        val = float(rates[key])
        if not (0 < val <= 1.0):
            raise ValueError(f"Rate '{key}' must be in (0, 1], got {val}")

    if target_type == "revenue":
        if acv <= 0:
            raise ValueError("acv must be > 0 when target_type is 'revenue'")
        deals = math.ceil(_safe_div(target_value, acv))
        proposals = math.ceil(_safe_div(deals, rates["win"]))
        sqls = math.ceil(_safe_div(proposals, rates["proposal"]))
        implied_revenue = round(deals * acv, 2)
    elif target_type == "deals":
        deals = math.ceil(target_value)
        proposals = math.ceil(_safe_div(deals, rates["win"]))
        sqls = math.ceil(_safe_div(proposals, rates["proposal"]))
        implied_revenue = round(deals * acv, 2) if acv > 0 else None
    elif target_type == "sqls":
        sqls = math.ceil(target_value)
        proposals = round(sqls * rates["proposal"], 1)
        deals = round(proposals * rates["win"], 1)
        implied_revenue = round(deals * acv, 2) if acv > 0 else None
    else:
        raise ValueError(f"Unsupported target_type: {target_type}")

    meetings = math.ceil(_safe_div(sqls, rates["sql"]))
    replies = math.ceil(_safe_div(meetings, rates["meeting"]))
    contacted_accounts = math.ceil(_safe_div(replies, rates["reply"]))
    # Add 15% buffer for bounce / invalid contacts / disqualified during S0 research
    target_accounts_pool = math.ceil(contacted_accounts * 1.15)
    contacts_needed = math.ceil(contacted_accounts * contacts_per_account)

    weekly_accounts_total = round(contacted_accounts / period_weeks, 1)
    weekly_accounts_per_rep = round(weekly_accounts_total / team_size, 1)
    weekly_contacts_per_rep = round((contacts_needed / period_weeks) / team_size, 1)
    capacity_utilization_pct = round((weekly_accounts_per_rep / max_weekly_accounts_per_rep) * 100, 1)

    if capacity_utilization_pct <= 90:
        capacity_status = "OK"
    elif capacity_utilization_pct <= 110:
        capacity_status = "TIGHT"
    else:
        capacity_status = "OVERLOADED"

    sql_to_win_rate = rates["proposal"] * rates["win"]
    pipeline_coverage_multiple = round(1.0 / sql_to_win_rate, 2)
    required_pipeline_value = round(sqls * acv, 2) if acv > 0 else None

    return {
        "rates_used": rates,
        "funnel_targets": {
            "target_accounts_pool_with_15pct_buffer": target_accounts_pool,
            "contacted_accounts": contacted_accounts,
            "contacts_needed": contacts_needed,
            "replied_accounts": replies,
            "discovery_meetings": meetings,
            "sql_opportunities": sqls,
            "proposals_or_samples": proposals,
            "closed_won_deals": deals,
            "implied_revenue": implied_revenue,
        },
        "workload_and_capacity": {
            "period_weeks": period_weeks,
            "team_size": team_size,
            "weekly_accounts_total": weekly_accounts_total,
            "weekly_accounts_per_rep": weekly_accounts_per_rep,
            "weekly_contacts_per_rep": weekly_contacts_per_rep,
            "max_weekly_accounts_per_rep": max_weekly_accounts_per_rep,
            "capacity_utilization_pct": capacity_utilization_pct,
            "capacity_status": capacity_status,
            "weekly_account_gap_total": max(
                0.0, round(weekly_accounts_total - team_size * max_weekly_accounts_per_rep, 1)
            ),
        },
        "pipeline_metrics": {
            "sql_to_win_rate": round(sql_to_win_rate, 4),
            "pipeline_coverage_multiple": pipeline_coverage_multiple,
            "required_pipeline_value": required_pipeline_value,
        },
    }


def run_funnel_plan(payload: Dict[str, Any]) -> Dict[str, Any]:
    business_model = str(payload.get("business_model", "b2b")).strip().lower()
    if business_model == "b2c":
        return {
            "status": "out_of_scope",
            "reason": "本 Skill 仅适用于 B2B 企业客户开发，不用于 B2C 消费者营销。",
            "suggested_pivot": "若您计划开发 B 端分销商、团购客户、企业福利采购或渠道合作伙伴，请调整为 B2B 渠道合作模式后重新测算。",
        }

    motion = str(payload.get("motion", "b2b_saas")).strip().lower()
    if motion not in MOTION_BENCHMARKS:
        raise ValueError(f"Unknown motion: {motion}. Choose from {', '.join(MOTION_BENCHMARKS)}")
    bench = MOTION_BENCHMARKS[motion]

    target_type = str(payload.get("target_type", "sqls")).strip().lower()
    target_value = float(payload.get("target_value", 0))
    if target_value <= 0:
        raise ValueError("target_value must be > 0")

    currency = str(payload.get("currency", "CNY"))
    acv = float(payload.get("acv", 0))
    period_days = int(payload.get("period_days", 30))
    period_weeks = max(1.0, round(period_days / 7.0, 2))
    sales_cycle_days = int(payload.get("sales_cycle_days", bench["default_cycle_days"]))
    team_size = int(payload.get("team_size", 1))
    if period_days <= 0 or sales_cycle_days <= 0 or team_size <= 0:
        raise ValueError("period_days, sales_cycle_days and team_size must be > 0")
    rep_role = str(payload.get("rep_role", "full_cycle_ae")).strip().lower()
    outreach_intensity = str(payload.get("outreach_intensity", "balanced")).strip().lower()
    contacts_per_account = float(payload.get("contacts_per_account", bench["contacts_per_account"]))

    default_cap = ROLE_CAPACITY_DEFAULTS.get(rep_role, ROLE_CAPACITY_DEFAULTS["full_cycle_ae"]).get(
        outreach_intensity, 20
    )
    max_weekly_accounts_per_rep = float(payload.get("max_weekly_accounts_per_rep", default_cap))

    if max_weekly_accounts_per_rep <= 0 or contacts_per_account <= 0:
        raise ValueError("max_weekly_accounts_per_rep and contacts_per_account must be > 0")
    hist = payload.get("historical_rates") or {}
    for key, value in hist.items():
        if value is not None and not 0 < float(value) <= 1:
            raise ValueError(f"historical rate {key} must be in (0, 1]")
    required_rate_keys = ("reply", "meeting", "sql", "proposal", "win")
    has_full_history = all(k in hist and hist[k] is not None for k in required_rate_keys)

    scenarios: Dict[str, Any] = {}
    if has_full_history:
        data_basis = "actual_history"
        actual_rates = {k: float(hist[k]) for k in required_rate_keys}
        scenarios["actual"] = _compute_single_scenario(
            target_type, target_value, acv, actual_rates, contacts_per_account,
            period_weeks, team_size, max_weekly_accounts_per_rep
        )
        primary_key = "actual"
    else:
        data_basis = "pilot_assumption"
        for lvl in ("low", "base", "high"):
            merged = dict(bench["rates"][lvl])
            for k in required_rate_keys:
                if k in hist and hist[k] is not None:
                    merged[k] = float(hist[k])
            scenarios[lvl] = _compute_single_scenario(
                target_type, target_value, acv, merged, contacts_per_account,
                period_weeks, team_size, max_weekly_accounts_per_rep
            )
        primary_key = "base"

    warnings: List[str] = []
    adjustment_levers: List[str] = []

    if data_basis == "pilot_assumption":
        warnings.append(
            "当前缺少完整历史转化率，已按该销售模式的试运行假设区间（Low / Base / High）测算；请勿将其当作既定预测，建议试运行 2-4 周后用实测数据替换。"
        )

    cycle_lag_warning = False
    if target_type in ("revenue", "deals") and sales_cycle_days > period_days:
        cycle_lag_warning = True
        warnings.append(
            f"销售周期滞后提示：平均销售周期（{sales_cycle_days} 天）大于本次计划周期（{period_days} 天）。本期新开发的账户主要在后续周期成交，本期成交目标需主要依赖在途商机（Existing Pipeline），本期新开发应以先导指标（核验账户、有效会议、SQL）为主考核。"
        )

    primary_cap = scenarios[primary_key]["workload_and_capacity"]
    if primary_cap["capacity_status"] == "OVERLOADED":
        warnings.append(
            f"团队容量超载预警：按基准方案每周需开发 {primary_cap['weekly_accounts_per_rep']} 家企业/人，超过健康上限 {primary_cap['max_weekly_accounts_per_rep']} 家/人（负荷率 {primary_cap['capacity_utilization_pct']}%），每周总缺口 {primary_cap['weekly_account_gap_total']} 家企业。"
        )
        adjustment_levers.extend([
            "聚焦高匹配 Tier 1 细分市场或提高目标客单价（ACV），降低所需触达账户总数。",
            "引入高转化路径（入站线索、老客/伙伴引荐、展会约见），减少纯冷外联占比。",
            f"将本期目标按实际产能上限（约 {int(team_size * max_weekly_accounts_per_rep * period_weeks)} 家触达企业）下调，或延长周期 / 增配前端开发人力。",
        ])
    elif primary_cap["capacity_status"] == "TIGHT":
        warnings.append(
            f"团队容量偏紧：负荷率为 {primary_cap['capacity_utilization_pct']}%，建议优先保障 Tier 1 账户质量并严格执行停止条件，避免低价值账户占用时间。"
        )

    return {
        "status": "ok",
        "motion": motion,
        "motion_label": bench["label"],
        "recommended_channels": bench["recommended_channels"],
        "data_basis": data_basis,
        "inputs_summary": {
            "target_type": target_type,
            "target_value": target_value,
            "currency": currency,
            "acv": acv,
            "period_days": period_days,
            "sales_cycle_days": sales_cycle_days,
            "team_size": team_size,
            "rep_role": rep_role,
            "contacts_per_account": contacts_per_account,
        },
        "cycle_lag_detected": cycle_lag_warning,
        "scenarios": scenarios,
        "warnings": warnings,
        "adjustment_levers": adjustment_levers,
    }


def _norm_str(val: Any) -> str:
    return "" if val is None else str(val).strip()


def _norm_key(val: Any) -> str:
    return _norm_str(val).lower().replace("https://", "").replace("http://", "").replace("www.", "").strip("/")


def _to_float(val: Any, default: float = 0.0) -> float:
    try:
        s = _norm_str(val).replace(",", "")
        if not s:
            return default
        return float(s)
    except (ValueError, TypeError):
        return default


def _score_to_0_5(val: Any, default: float = 2.5) -> float:
    x = _to_float(val, default)
    return max(0.0, min(5.0, x))


def _load_records(path: Path) -> List[Dict[str, Any]]:
    suffix = path.suffix.lower()
    if suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, list):
            return data
        raise ValueError("JSON input for segment-accounts must be a list of records.")
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def run_segment_accounts(
    records: List[Dict[str, Any]],
    config: Dict[str, Any],
) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    weights = dict(DEFAULT_WEIGHTS)
    if isinstance(config.get("weights"), dict):
        for k, v in config["weights"].items():
            if k in weights:
                weights[k] = float(v)
    weight_sum = sum(weights.values())
    if weight_sum <= 0:
        raise ValueError("Sum of scoring weights must be > 0")
    weights = {k: v / weight_sum for k, v in weights.items()}

    tier1_min = float(config.get("tier1_min", 75.0))
    tier2_min = float(config.get("tier2_min", 50.0))
    excluded_industries = {s.strip().lower() for s in config.get("excluded_industries", []) if s}
    excluded_regions = {s.strip().lower() for s in config.get("excluded_regions", []) if s}
    min_employees = int(config.get("min_employees", 0))
    target_acv = float(config.get("target_acv", 50000.0))

    # Step 1: Strictly aggregate Contact rows into unique Account entities
    grouped: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for idx, row in enumerate(records, start=1):
        acc_id = _norm_str(row.get("account_id"))
        domain = _norm_key(row.get("domain") or row.get("website"))
        company = _norm_str(row.get("company_name") or row.get("account_name"))
        key = acc_id.lower() if acc_id else (domain if domain else company.lower())
        if not key:
            key = f"unknown_account_{idx}"
        grouped[key].append(row)

    segmented_accounts: List[Dict[str, Any]] = []
    tier_counts: Dict[str, int] = defaultdict(int)
    total_contacts_raw = len(records)

    for seq, (_, rows) in enumerate(grouped.items(), start=1):
        first = rows[0]
        account_id = _norm_str(first.get("account_id")) or f"ACC-{seq:04d}"
        company_name = _norm_str(first.get("company_name") or first.get("account_name")) or "Unknown Company"
        domain = _norm_key(first.get("domain") or first.get("website"))
        industry = _norm_str(first.get("industry"))
        region = _norm_str(first.get("country_region") or first.get("region"))
        employees = int(_to_float(first.get("employees") or first.get("company_size"), 0))
        estimated_acv = max((_to_float(r.get("estimated_acv"), 0.0) for r in rows), default=0.0)

        # Contact-level aggregation
        contact_names = []
        buying_roles = set()
        verified_contacts = 0
        unverified_contacts = 0
        seen_contacts = set()
        for r in rows:
            cname = _norm_str(r.get("contact_name") or r.get("full_name"))
            identity = (_norm_str(r.get("contact_id")).lower()
                        or _norm_str(r.get("email")).lower()
                        or _norm_str(r.get("phone")).lower()
                        or (f"name:{cname.lower()}" if cname else ""))
            if identity and identity in seen_contacts:
                continue
            if identity:
                seen_contacts.add(identity)
            if cname:
                contact_names.append(cname)
            role = _norm_str(r.get("buying_role") or r.get("job_title"))
            if role:
                buying_roles.add(role)
            vstatus = _norm_str(r.get("verification_status")).lower()
            has_channel = bool(_norm_str(r.get("email") or r.get("phone") or r.get("channel_info")))
            if identity and vstatus in ("verified", "valid", "yes", "true", "已核验") and has_channel:
                verified_contacts += 1
            else:
                unverified_contacts += 1

        # Hard disqualifier check
        disq_reasons: List[str] = []
        for row in rows:
            if _norm_str(row.get("disqualified")).lower() in ("true", "yes", "1", "是"):
                reason = _norm_str(row.get("disqualified_reason")) or "Marked disqualified in source"
                if reason not in disq_reasons:
                    disq_reasons.append(reason)
        # A contact-level opt-out must never be used for outreach.
        opted_out = {"true", "yes", "1", "是"}
        if any(_norm_str(r.get("do_not_contact")).lower() in opted_out
               or _norm_str(r.get("opt_out")).lower() in opted_out for r in rows):
            disq_reasons.append("存在拒绝联系记录，暂停该企业自动触达并人工核查")
        for row in rows:
            row_industry = _norm_str(row.get("industry"))
            row_region = _norm_str(row.get("country_region") or row.get("region"))
            for value, excluded, label in ((row_industry, excluded_industries, "industry"),
                                           (row_region, excluded_regions, "region")):
                reason = f"Excluded {label}: {value}"
                if value.lower() in excluded and reason not in disq_reasons:
                    disq_reasons.append(reason)
        if min_employees > 0 and 0 < employees < min_employees:
            disq_reasons.append(f"Below min employees ({employees} < {min_employees})")

        # 5-dimension scoring (0-5 scale each -> normalized 0-100)
        def score_for(field, default):
            values = [r.get(field) for r in rows if _norm_str(r.get(field)) != ""]
            return max((_score_to_0_5(v, default) for v in values), default=default)
        s_fit = score_for("icp_fit_score", 3.0)
        s_signal = score_for("signal_score", 2.0)
        if any(_norm_str(r.get("value_score")) for r in rows):
            s_value = score_for("value_score", 2.5)
        elif estimated_acv > 0 and target_acv > 0:
            ratio = estimated_acv / target_acv
            s_value = 5.0 if ratio >= 1.5 else (4.0 if ratio >= 1.0 else (3.0 if ratio >= 0.6 else 1.5))
        else:
            s_value = 2.0
        s_timing = score_for("timing_score", 2.5)

        # Data confidence automatically reflects verification reality
        if any(_norm_str(r.get("confidence_score")) for r in rows):
            s_conf = score_for("confidence_score", 2.0)
        else:
            if verified_contacts >= 2:
                s_conf = 5.0
            elif verified_contacts == 1:
                s_conf = 4.0
            elif domain and contact_names:
                s_conf = 2.0
            else:
                s_conf = 1.0

        total_score = round(
            (
                s_fit * weights["icp_fit"]
                + s_signal * weights["buying_signal"]
                + s_value * weights["potential_value"]
                + s_timing * weights["timing"]
                + s_conf * weights["data_confidence"]
            )
            * 20.0,
            1,
        )

        if disq_reasons:
            tier = "Disqualified"
            recommended_action = "停止开发并记录排除原因"
        elif total_score >= tier1_min:
            tier = "Tier 1"
            recommended_action = (
                "立即进入 Tier 1 多线程定制触达"
                if verified_contacts > 0
                else "优先核验决策人联系方式后进入 Tier 1 定制触达"
            )
        elif total_score >= tier2_min:
            tier = "Tier 2"
            recommended_action = (
                "进入 Tier 2 半个性化多渠道节奏"
                if verified_contacts > 0
                else "先补全并核验 1-2 位联系人再进入 Tier 2 节奏"
            )
        else:
            tier = "Tier 3"
            recommended_action = "放入轻量验证或长期培育池，不占用 Tier 1 人工精耕"

        tier_counts[tier] += 1
        rationale = (
            f"排除原因: {'; '.join(disq_reasons)}"
            if disq_reasons
            else f"匹配{s_fit}/5, 信号{s_signal}/5, 价值{s_value}/5, 时机{s_timing}/5, 可信度{s_conf}/5 (已核验联系人:{verified_contacts}/{len(rows)})"
        )

        segmented_accounts.append({
            "account_id": account_id,
            "company_name": company_name,
            "domain": domain,
            "industry": industry,
            "country_region": region,
            "employees": employees,
            "estimated_acv": estimated_acv,
            "contact_count": len(seen_contacts),
            "verified_contacts": verified_contacts,
            "unverified_contacts": unverified_contacts,
            "buying_roles_covered": "; ".join(sorted(buying_roles)),
            "icp_score": 0.0 if disq_reasons else total_score,
            "tier": tier,
            "rationale": rationale,
            "recommended_next_action": recommended_action,
        })

    # Sort: Tier 1 -> Tier 2 -> Tier 3 -> Disqualified, then descending score
    tier_rank = {"Tier 1": 1, "Tier 2": 2, "Tier 3": 3, "Disqualified": 4}
    segmented_accounts.sort(key=lambda x: (tier_rank.get(x["tier"], 9), -x["icp_score"], x["company_name"]))

    summary = {
        "status": "ok",
        "raw_contact_rows": total_contacts_raw,
        "unique_accounts": len(segmented_accounts),
        "deduped_multi_contact_rows": total_contacts_raw - len(segmented_accounts),
        "tier_distribution": {
            "Tier 1": tier_counts["Tier 1"],
            "Tier 2": tier_counts["Tier 2"],
            "Tier 3": tier_counts["Tier 3"],
            "Disqualified": tier_counts["Disqualified"],
        },
        "accounts_missing_verified_contact": sum(
            1 for a in segmented_accounts if a["tier"] != "Disqualified" and a["verified_contacts"] == 0
        ),
        "weights_used": weights,
    }
    return segmented_accounts, summary


def run_cold_start(motion: str, weeks: int, product: str, goal: str) -> Dict[str, Any]:
    if motion.lower() == "b2c":
        return {
            "status": "out_of_scope",
            "reason": "本 Skill 仅适用于 B2B 企业客户开发，不用于 B2C 消费者营销。",
        }
    motion_key = motion.lower() if motion.lower() in MOTION_BENCHMARKS else "b2b_saas"
    bench = MOTION_BENCHMARKS[motion_key]
    weeks = max(2, min(12, weeks))

    first_week_tasks = [
        {
            "day": "Day 1",
            "task": "明确待验证 ICP 假设、硬性排除条件并建好双层跟进表（Account + Contact）",
            "target": "1 份 ICP/排除规则 + 1 份空白跟进表",
            "channels": "内部对齐 / 表格",
            "completion_criteria": "明确 3 个以上核心特征与至少 3 条硬性排除条件",
            "metric": "规则与字段表完备率 100%",
        },
        {
            "day": "Day 2",
            "task": "从公开渠道收集首批候选企业并完成三步核验（经营状态/角色/渠道）",
            "target": "筛选并核验 20-30 家候选 Account（零编造）",
            "channels": " / ".join(bench["sourcing_channels"][:2]),
            "completion_criteria": "每家 Account 至少标注 1-2 位目标角色及 verification_status",
            "metric": "已核验 Account 数、信息核验率",
        },
        {
            "day": "Day 3",
            "task": "按五维规则分层并完成 Tier 1 账户个性化切入点研究",
            "target": "产出首批 Tier 1（8-12 家）与 Tier 2（12-18 家）队列",
            "channels": "企业官网 / 行业动态 / 公开资料",
            "completion_criteria": "每家 Tier 1 记录 1 条具体采购信号或痛点切入依据",
            "metric": "Tier 1 准备完成数",
        },
        {
            "day": "Day 4",
            "task": "启动首轮多渠道触达并遵守目标地区时区与合规要求",
            "target": "完成首批 20 家企业 Day 1 触达",
            "channels": " + ".join(bench["recommended_channels"][:3]),
            "completion_criteria": "全部触达记录写入 last_touch_date 与 touch_count",
            "metric": "有效触达企业数、退信/失效率",
        },
        {
            "day": "Day 5",
            "task": "首周反馈复盘与名单/切入角度首轮校准",
            "target": "输出第 2 周优化动作并补充下一批 20-30 家名单",
            "channels": "周复盘表",
            "completion_criteria": "定位退信原因、汇总首周回复与异议、调整第 2 周节奏",
            "metric": "实质回复率、有效通话/会议预约数",
        },
    ]

    weekly_roadmap = [
        {"week": 1, "focus": "ICP 假设锁定 + 首批 20-30 家核验名单 + 启动首轮多渠道触达"},
        {"week": 2, "focus": "执行第 2-4 触点跟进 + 补充第 2 批核验名单 + 推进首批需求探索沟通"},
        {"week": 3, "focus": "根据前两周回复率/会议率淘汰低效细分行业 + 推进首批 SQL 与方案/寄样"},
        {"week": 4, "focus": "完成首月真实转化率核算（替换试运行假设）+ 固化团队 SOP 与下月目标"},
    ]
    for w in range(5, weeks + 1):
        weekly_roadmap.append({
            "week": w,
            "focus": f"第 {w} 周滚动扩量：维持核验名单补给、清理停滞商机并按实测转化率优化渠道配比",
        })

    return {
        "status": "ok",
        "mode": "cold_start_no_list_no_crm",
        "no_fabricated_entities": True,
        "product_context": product or "待补充具体产品/服务介绍",
        "goal_context": goal or "待补充具体开发目标",
        "motion": motion_key,
        "motion_label": bench["label"],
        "recommended_channels": bench["recommended_channels"],
        "clarifying_questions_before_scaling": [
            "目标客户主要集中在哪些国家/地区与细分行业？",
            "产品大致客单价（首单或年合约额）和常见成交周期是多少？",
            "当前参与开发的有几人（全职开发还是兼顾交付）？有哪些可直接使用的渠道或展会/伙伴资源？",
        ],
        "sourcing_and_verification_sop": {
            "public_sources": bench["sourcing_channels"],
            "three_step_verification": [
                "1. 核验企业实体仍在正常经营（官网/工商/社媒活跃度）且未命中排除项",
                "2. 核验目标联系人在职状态与采购职责（Decision Maker / Champion / Evaluator）",
                "3. 核验至少 1 条合规可达联系渠道并如实标记 verified 或 unverified",
            ],
        },
        "first_week_action_plan": first_week_tasks,
        "multi_week_roadmap": weekly_roadmap[:weeks],
        "blank_tracker_columns": [
            "account_id", "company_name", "domain", "country_region", "industry",
            "tier", "icp_score", "contact_id", "contact_name", "job_title",
            "buying_role", "preferred_channel", "verification_status",
            "sales_stage", "last_touch_date", "touch_count", "next_step", "next_step_date",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="B2B Customer Development Planner Engine")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_funnel = sub.add_parser("funnel-plan", help="Compute B2B funnel targets and capacity check")
    p_funnel.add_argument("--input", required=True, help="Path to JSON input file")
    p_funnel.add_argument("--output", help="Optional path to write JSON result")

    p_seg = sub.add_parser("segment-accounts", help="Aggregate Contacts to Accounts and score tiers")
    p_seg.add_argument("--input", required=True, help="Path to CSV or JSON leads file")
    p_seg.add_argument("--config", help="Optional path to segmentation config JSON")
    p_seg.add_argument("--output", required=True, help="Path to write segmented CSV or JSON")
    p_seg.add_argument("--summary", help="Optional path to write summary JSON")

    p_cold = sub.add_parser("cold-start", help="Generate zero-list / zero-CRM cold-start plan")
    p_cold.add_argument("--motion", default="b2b_saas", help="Sales motion key")
    p_cold.add_argument("--weeks", type=int, default=4, help="Number of weeks (2-12)")
    p_cold.add_argument("--product", default="", help="Short product description")
    p_cold.add_argument("--goal", default="", help="Short development goal")
    p_cold.add_argument("--output", help="Optional path to write JSON result")

    args = parser.parse_args()

    if args.cmd == "funnel-plan":
        payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
        res = run_funnel_plan(payload)
        out_text = json.dumps(res, ensure_ascii=False, indent=2)
        if args.output:
            Path(args.output).write_text(out_text, encoding="utf-8")
        else:
            print(out_text)
        return 0

    if args.cmd == "segment-accounts":
        records = _load_records(Path(args.input))
        cfg = json.loads(Path(args.config).read_text(encoding="utf-8")) if args.config else {}
        accounts, summary = run_segment_accounts(records, cfg)
        out_path = Path(args.output)
        if out_path.suffix.lower() == ".json":
            out_path.write_text(json.dumps(accounts, ensure_ascii=False, indent=2), encoding="utf-8")
        else:
            fieldnames = list(accounts[0].keys()) if accounts else []
            with out_path.open("w", encoding="utf-8-sig", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                if fieldnames:
                    writer.writeheader()
                    writer.writerows(accounts)
        summary_text = json.dumps(summary, ensure_ascii=False, indent=2)
        if args.summary:
            Path(args.summary).write_text(summary_text, encoding="utf-8")
        else:
            print(summary_text)
        return 0

    if args.cmd == "cold-start":
        res = run_cold_start(args.motion, args.weeks, args.product, args.goal)
        out_text = json.dumps(res, ensure_ascii=False, indent=2)
        if args.output:
            Path(args.output).write_text(out_text, encoding="utf-8")
        else:
            print(out_text)
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
