#!/usr/bin/env python3
"""B2B Acquisition Data Analysis deterministic engine (stdlib only).

Subcommands:
  1. analyze-detail   Deduplicate multi-touch/multi-contact/cross-channel records,
                      compute channel-appropriate funnel & CPL/CP-SQL/CAC metrics,
                      flag small samples & immature cohorts, and diagnose bottlenecks.
  2. analyze-summary  Validate and compute supported metrics from aggregated summary JSON
                      without fabricating missing fields or inferring CAC.
  3. export-template  Output standard data collection schema when no data is available.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple


OUTBOUND_TYPES = {"outbound", "cold_email", "cold_call", "linkedin_outbound", "social_outbound", "whatsapp_outbound"}
INBOUND_TYPES = {"inbound", "website", "website_form", "ads", "sem", "seo", "content", "trial"}
EVENT_TYPES = {"event", "trade_show", "webinar", "offline_event", "conference"}
REFERRAL_TYPES = {"referral", "referral_channel", "partner", "channel"}


def _norm(val: Any) -> str:
    return "" if val is None else str(val).strip()


def _norm_key(val: Any) -> str:
    return _norm(val).lower().replace("https://", "").replace("http://", "").replace("www.", "").strip("/")


def _to_bool_int(val: Any) -> Optional[int]:
    s = _norm(val).lower()
    if s == "":
        return None
    if s in ("1", "true", "yes", "y", "是", "t"):
        return 1
    if s in ("0", "false", "no", "n", "否", "f"):
        return 0
    try:
        return 1 if float(s) > 0 else 0
    except ValueError:
        return None


def _to_float(val: Any) -> Optional[float]:
    s = _norm(val).replace(",", "")
    if s == "":
        return None
    try:
        return float(s)
    except ValueError:
        return None


def _parse_date(val: Any) -> Optional[date]:
    s = _norm(val)
    if not s:
        return None
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%Y-%m-%d %H:%M:%S", "%Y/%m/%d %H:%M:%S"):
        try:
            return datetime.strptime(s[:19], fmt).date()
        except ValueError:
            continue
    return None


def _classify_channel_type(row: Dict[str, Any]) -> Tuple[str, str]:
    raw_ch = _norm(row.get("channel"))
    raw_type = _norm(row.get("channel_type")).lower()
    if not raw_ch and not raw_type:
        return "unknown", "unknown"
    ch = raw_ch if raw_ch else raw_type
    probe = raw_type if raw_type else raw_ch.lower()
    # Prefer exact categories before fuzzy matching (trade_show contains "ad").
    for types, label in ((OUTBOUND_TYPES, "outbound"), (INBOUND_TYPES, "inbound"),
                         (EVENT_TYPES, "event"), (REFERRAL_TYPES, "referral_channel")):
        if probe in types:
            return ch, label
    if probe in OUTBOUND_TYPES or "outbound" in probe or "cold" in probe or "开发信" in probe:
        return ch, "outbound"
    if probe in INBOUND_TYPES or "inbound" in probe or "官网" in probe or "询盘" in probe or "ad" in probe:
        return ch, "inbound"
    if probe in EVENT_TYPES or "event" in probe or "show" in probe or "展会" in probe:
        return ch, "event"
    if probe in REFERRAL_TYPES or "referral" in probe or "转介绍" in probe or "渠道" in probe:
        return ch, "referral_channel"
    if probe in ("unknown", "未知", "none", "unattributed"):
        return "unknown", "unknown"
    return ch, "other"


def _metric(
    numerator: Optional[float],
    denominator: Optional[float],
    grain: str,
    formula: str,
    note: str = "",
    as_pct: bool = True,
) -> Dict[str, Any]:
    if numerator is None or denominator is None:
        return {
            "status": "not_computable",
            "value": None,
            "numerator": numerator,
            "denominator": denominator,
            "grain": grain,
            "formula": formula,
            "note": note or "缺少必要字段，无法计算",
        }
    if denominator <= 0:
        return {
            "status": "not_computable",
            "value": None,
            "numerator": numerator,
            "denominator": denominator,
            "grain": grain,
            "formula": formula,
            "note": note or "分母为 0，无法计算",
        }
    if as_pct and not 0 <= numerator <= denominator:
        return {"status": "not_computable", "value": None, "numerator": numerator,
                "denominator": denominator, "grain": grain, "formula": formula,
                "note": "分子超出分母范围，请核对阶段口径与同一批客户。"}
    val = round(numerator / denominator, 4) if as_pct else round(numerator / denominator, 2)
    return {
        "status": "ok",
        "value": val,
        "numerator": numerator,
        "denominator": denominator,
        "grain": grain,
        "formula": formula,
        "note": note,
    }


def _load_rows(path: Path) -> List[Dict[str, Any]]:
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, list):
            return data
        raise ValueError("JSON detail input must be a list of records.")
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def _extract_keys(row: Dict[str, Any], idx: int) -> Tuple[str, str, Optional[str]]:
    acc_id = _norm(row.get("account_id"))
    domain = _norm_key(row.get("domain") or row.get("website"))
    comp = _norm(row.get("company_name") or row.get("account_name"))
    account_key = acc_id.lower() if acc_id else (domain if domain else comp.lower())
    if not account_key:
        account_key = f"unknown_account_{idx}"

    con_id = _norm(row.get("contact_id"))
    email = _norm(row.get("email")).lower()
    cname = _norm(row.get("contact_name") or row.get("full_name")).lower()
    contact_key = con_id.lower() if con_id else (email if email else (f"{account_key}::{cname}" if cname else f"unknown_contact_{idx}"))

    deal_id = _norm(row.get("deal_id") or row.get("opportunity_id")) or None
    return account_key, contact_key, deal_id


def _aggregate_subset(
    rows: List[Dict[str, Any]],
    present_cols: Set[str],
    channel_type: str,
    spend: Optional[float],
    as_of: date,
    sales_cycle_days: int,
    min_sample_contacts: int = 30,
    min_closed_deals: int = 5,
) -> Dict[str, Any]:
    touches = len(rows)
    has_sent = "sent" in present_cols and any(_to_bool_int(r.get("sent")) is not None for r in rows)
    has_delivered = "delivered" in present_cols and any(_to_bool_int(r.get("delivered")) is not None for r in rows)
    has_bounced = "bounced" in present_cols and any(_to_bool_int(r.get("bounced")) is not None for r in rows)
    has_replied = "replied" in present_cols and any(_to_bool_int(r.get("replied")) is not None for r in rows)
    has_pos = "positive_reply" in present_cols and any(_to_bool_int(r.get("positive_reply")) is not None for r in rows)
    has_mql = "mql" in present_cols and any(_to_bool_int(r.get("mql")) is not None for r in rows)
    has_mb = "meeting_booked" in present_cols and any(_to_bool_int(r.get("meeting_booked")) is not None for r in rows)
    has_mh = "meeting_held" in present_cols and any(_to_bool_int(r.get("meeting_held")) is not None for r in rows)
    has_sql = "sql" in present_cols and any(_to_bool_int(r.get("sql")) is not None for r in rows)
    has_closed = "deal_closed" in present_cols and any(_to_bool_int(r.get("deal_closed")) is not None for r in rows)
    has_won = "deal_won" in present_cols and any(_to_bool_int(r.get("deal_won")) is not None for r in rows)
    has_rev = "revenue" in present_cols and any(_to_float(r.get("revenue")) is not None for r in rows)

    sent_touches = sum(1 for r in rows if _to_bool_int(r.get("sent")) == 1) if has_sent else None
    delivered_touches = sum(1 for r in rows if _to_bool_int(r.get("delivered")) == 1) if has_delivered else None
    bounced_touches = sum(1 for r in rows if _to_bool_int(r.get("bounced")) == 1) if has_bounced else None

    contacts: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))
    accounts: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))
    deals: Dict[str, Dict[str, Any]] = {}
    dates: List[date] = []
    lead_ids: Set[str] = set()
    lead_status: Dict[str, Set[int]] = defaultdict(set)
    customer_status: Dict[str, Set[int]] = defaultdict(set)
    missing_lead_id = False
    new_customers: Set[str] = set()
    reply_known: Set[str] = set()
    reply_unknown: Set[str] = set()
    flag_known: Dict[str, Set[str]] = defaultdict(set)
    flag_unknown: Dict[str, Set[str]] = defaultdict(set)
    sql_known: Set[str] = set()
    sql_unknown: Set[str] = set()
    missing_deal_id = False

    for idx, r in enumerate(rows):
        ak, ck, dk = _extract_keys(r, idx)
        # Include entities with no positive events in all denominators.
        contacts[ck]
        accounts[ak]
        lead_id = _norm(r.get("lead_id"))
        if lead_id:
            lead_ids.add(lead_id)
            mql_value = _to_bool_int(r.get("mql"))
            if mql_value is not None:
                lead_status[lead_id].add(mql_value)
        else:
            missing_lead_id = True
        customer_value = _to_bool_int(r.get("new_customer"))
        if customer_value is not None:
            customer_status[ak].add(customer_value)
        if customer_value == 1:
            new_customers.add(ak)
        for flag in ("replied", "positive_reply", "meeting_booked", "meeting_held"):
            value = _to_bool_int(r.get(flag))
            (flag_unknown if value is None else flag_known)[flag].add(ck)
        reply_flag = _to_bool_int(r.get("replied"))
        (reply_unknown if reply_flag is None else reply_known).add(ck)
        sql_flag = _to_bool_int(r.get("sql"))
        (sql_unknown if sql_flag is None else sql_known).add(ak)
        dt = _parse_date(r.get("event_date"))
        if dt:
            dates.append(dt)

        for flag in ("sent", "delivered", "bounced", "replied", "positive_reply", "mql", "meeting_booked", "meeting_held", "sql", "deal_closed", "deal_won"):
            if _to_bool_int(r.get(flag)) == 1:
                contacts[ck][flag] = 1
                accounts[ak][flag] = 1

        # Opportunity-level dedup (avoid counting same deal multiple times across multi-touch rows)
        is_opp_row = any(_to_bool_int(r.get(f)) == 1 for f in ("sql", "deal_closed", "deal_won"))
        if is_opp_row:
            if not dk:
                missing_deal_id = True
                continue
            opp_key = dk
            if opp_key not in deals:
                deals[opp_key] = {"sql": 0, "closed": 0, "won": 0, "revenue": 0.0}
            if _to_bool_int(r.get("sql")) == 1:
                deals[opp_key]["sql"] = 1
            if _to_bool_int(r.get("deal_closed")) == 1:
                deals[opp_key]["closed"] = 1
            if _to_bool_int(r.get("deal_won")) == 1:
                deals[opp_key]["won"] = 1
                deals[opp_key]["closed"] = 1
                rev = _to_float(r.get("revenue")) or 0.0
                if rev > deals[opp_key]["revenue"]:
                    deals[opp_key]["revenue"] = rev

    uniq_contacts = len(contacts)
    uniq_accounts = len(accounts)
    sent_contacts = sum(1 for c in contacts.values() if c["sent"] == 1) if has_sent else None
    delivered_contacts = sum(1 for c in contacts.values() if c["delivered"] == 1) if has_delivered else None
    replied_contacts = sum(1 for c in contacts.values() if c["replied"] == 1) if has_replied else None
    pos_contacts = sum(1 for c in contacts.values() if c["positive_reply"] == 1) if has_pos else None
    mql_contacts = sum(1 for c in contacts.values() if c["mql"] == 1) if has_mql else None
    mb_contacts = sum(1 for c in contacts.values() if c["meeting_booked"] == 1) if has_mb else None
    mh_contacts = sum(1 for c in contacts.values() if c["meeting_held"] == 1) if has_mh else None

    mb_accounts = sum(1 for a in accounts.values() if a["meeting_booked"] == 1) if has_mb else None
    mh_accounts = sum(1 for a in accounts.values() if a["meeting_held"] == 1) if has_mh else None
    sql_accounts = sum(1 for a in accounts.values() if a["sql"] == 1) if has_sql else None
    won_accounts = sum(1 for a in accounts.values() if a["deal_won"] == 1) if has_won else None

    closed_deals = sum(1 for d in deals.values() if d["closed"] == 1) if has_closed else None
    won_deals = sum(1 for d in deals.values() if d["won"] == 1) if has_won else None
    total_revenue = round(sum(d["revenue"] for d in deals.values() if d["won"] == 1), 2) if has_rev else None

    metrics: Dict[str, Any] = {}
    notes: List[str] = []
    if missing_deal_id:
        closed_deals = won_deals = total_revenue = None
        notes.append("部分商机缺少 deal_id，无法可靠去重，商机指标暂不计算。")
    # For a conversion, count only members of the denominator cohort.
    delivered_keys = {k for k, v in contacts.items() if v["delivered"]}
    replied_keys = {k for k, v in contacts.items() if v["replied"]}
    meeting_accounts = {k for k, v in accounts.items() if v["meeting_held"]}
    sql_keys = {k for k, v in accounts.items() if v["sql"]}
    if delivered_keys:
        unknown_replies = (reply_unknown - reply_known - replied_keys) & delivered_keys
        replied_contacts = None if unknown_replies else len(replied_keys & delivered_keys)
        if unknown_replies:
            notes.append("部分已送达联系人的回复状态未知，回复率暂不计算。")
    def cohort_count(flag: str, cohort: Set[str]) -> Optional[int]:
        positives = {k for k, v in contacts.items() if v[flag]}
        if ((flag_unknown[flag] - flag_known[flag] - positives) & cohort):
            return None
        return len(positives & cohort)
    positive_on_delivered = cohort_count("positive_reply", delivered_keys) if delivered_keys else None
    booked_on_delivered = cohort_count("meeting_booked", delivered_keys) if delivered_keys else None
    booked_keys = {k for k, v in contacts.items() if v["meeting_booked"]}
    held_on_booked = cohort_count("meeting_held", booked_keys) if has_mh else None
    post_meeting_sql = (None if (sql_unknown - sql_known - sql_keys) & meeting_accounts
                        else len(sql_keys & meeting_accounts)) if has_sql else None

    complete_leads = bool(lead_ids) and not missing_lead_id
    complete_customers = bool(accounts) and all(k in customer_status for k in accounts)
    mql_leads = sum(1 for k in lead_ids if 1 in lead_status[k])
    complete_mql = complete_leads and all(k in lead_status for k in lead_ids)
    if not complete_leads:
        notes.append("部分记录缺少线索 ID，无法可靠计算完整线索成本及线索转化率。")
    if not complete_customers:
        notes.append("部分企业缺少新增客户状态，CAC 暂不可计算。")
    if channel_type == "outbound":
        metrics["delivery_rate"] = _metric(delivered_touches, sent_touches, "touch", "delivered_touches / sent_touches")
        metrics["bounce_rate"] = _metric(bounced_touches, sent_touches, "touch", "bounced_touches / sent_touches")

        if has_delivered and delivered_contacts and delivered_contacts > 0:
            reply_den = delivered_contacts
            reply_den_label = "delivered_unique_contacts"
            reply_note = ""
        elif has_sent and sent_contacts and sent_contacts > 0:
            reply_den = sent_contacts
            reply_den_label = "sent_unique_contacts"
            reply_note = "sent_denominator_fallback: 缺少送达字段，已降级为独立发送联系人分母，不可与送达口径直接横比"
            notes.append(reply_note)
        else:
            reply_den = None
            reply_den_label = "delivered_unique_contacts"
            reply_note = "缺少送达与发送分母字段"

        metrics["unique_contact_reply_rate"] = _metric(
            replied_contacts, reply_den, "unique_contact", f"replied_unique_contacts / {reply_den_label}", reply_note
        )
        metrics["positive_reply_rate_on_delivered"] = _metric(
            positive_on_delivered if reply_den_label == "delivered_unique_contacts" else pos_contacts,
            reply_den, "unique_contact", f"positive_reply_unique_contacts / {reply_den_label}", reply_note
        )
        metrics["positive_share_of_replies"] = _metric(
            pos_contacts, replied_contacts, "unique_contact", "positive_reply_unique_contacts / replied_unique_contacts",
            "辅助口径：正向回复占全部回复比例"
        )
        metrics["meeting_booked_rate_contact"] = _metric(
            booked_on_delivered if reply_den_label == "delivered_unique_contacts" else mb_contacts,
            reply_den, "unique_contact", f"meeting_booked_unique_contacts / {reply_den_label}", reply_note
        )
        metrics["meeting_held_rate"] = _metric(
            held_on_booked, mb_contacts, "unique_contact", "held_and_booked_contacts / meeting_booked_contacts"
        )
        metrics["account_sql_rate"] = _metric(
            sql_accounts, uniq_accounts, "unique_account", "sql_unique_accounts / contacted_unique_accounts"
        )
        metrics["post_meeting_sql_rate"] = _metric(
            post_meeting_sql, mh_accounts, "unique_account", "sql_and_meeting_accounts / meeting_held_unique_accounts"
        )
    else:
        # Inbound / Event / Referral / Unknown
        metrics["lead_to_mql_rate"] = _metric(
            mql_leads if complete_mql else None, len(lead_ids) if complete_leads else None,
            "lead", "distinct_mql_leads / distinct_leads", "需完整 lead_id 与 MQL 状态。")
        metrics["account_sql_rate"] = _metric(sql_accounts, uniq_accounts, "unique_account", "sql_unique_accounts / unique_accounts")
        if has_mb and has_mh:
            metrics["meeting_held_rate"] = _metric(held_on_booked, mb_contacts, "unique_contact", "held_and_booked_contacts / meeting_booked_contacts")

    metrics["win_rate_on_closed_deals"] = _metric(
        won_deals, closed_deals, "opportunity", "closed_won_deals / closed_deals (excluding open deals)"
    )

    # Cost metrics (strict separation of CPL, CP-SQL, CAC)
    cost_metrics = {
        "spend": spend,
        "cpl": _metric(spend, len(lead_ids) if complete_leads else None, "lead", "spend / distinct_lead_ids", as_pct=False),
        "cp_sql": _metric(spend, sql_accounts, "unique_account", "spend / sql_unique_accounts", as_pct=False),
        "cac": _metric(
            spend,
            len(new_customers) if complete_customers else None,
            "new_customer",
            "spend / distinct_new_customers",
            "需要同周期新增客户数与费用，不能用线索或赢单数替代。",
            as_pct=False,
        ),
        "revenue_to_spend_ratio": _metric(total_revenue, spend, "opportunity", "closed_won_revenue / spend", as_pct=False),
    }

    # Maturity & small-sample flags
    latest_date = max(dates) if dates else None
    earliest_date = min(dates) if dates else None
    days_since_latest = (as_of - latest_date).days if latest_date else None
    immature_for_win = days_since_latest is not None and days_since_latest < sales_cycle_days

    denom_for_sample = (delivered_contacts if (channel_type == "outbound" and delivered_contacts is not None) else uniq_contacts)
    flags: List[str] = []
    if denom_for_sample < min_sample_contacts:
        flags.append(f"small_sample_front_end (n={denom_for_sample} < {min_sample_contacts}，不做确定性排名)")
    if closed_deals is not None and closed_deals < min_closed_deals:
        flags.append(f"small_sample_closed_deals (closed={closed_deals} < {min_closed_deals}，赢单率/CAC高方差)")
    if immature_for_win:
        flags.append(f"immature_cohort (最晚事件距截止日 {days_since_latest} 天 < 销售周期 {sales_cycle_days} 天，存在延迟转化)")

    return {
        "channel_type": channel_type,
        "date_range": {
            "earliest": earliest_date.isoformat() if earliest_date else None,
            "latest": latest_date.isoformat() if latest_date else None,
            "days_since_latest": days_since_latest,
        },
        "counts_by_grain": {
            "touches": touches,
            "unique_contacts": uniq_contacts,
            "unique_accounts": uniq_accounts,
            "avg_touches_per_contact": round(touches / uniq_contacts, 2) if uniq_contacts else 0.0,
            "avg_contacts_per_account": round(uniq_contacts / uniq_accounts, 2) if uniq_accounts else 0.0,
            "sent_touches": sent_touches,
            "delivered_touches": delivered_touches,
            "bounced_touches": bounced_touches,
            "delivered_unique_contacts": delivered_contacts,
            "replied_unique_contacts": replied_contacts,
            "positive_reply_unique_contacts": pos_contacts,
            "mql_unique_contacts": mql_contacts,
            "meeting_booked_contacts": mb_contacts,
            "meeting_held_contacts": mh_contacts,
            "sql_unique_accounts": sql_accounts,
            "closed_deals": closed_deals,
            "won_deals": won_deals,
            "won_unique_accounts": won_accounts,
            "total_won_revenue": total_revenue,
        },
        "funnel_metrics": metrics,
        "cost_metrics": cost_metrics,
        "reliability_flags": flags,
        "notes": notes,
    }


def _diagnose_bottlenecks(by_channel: Dict[str, Any]) -> List[Dict[str, str]]:
    findings: List[Dict[str, str]] = []
    for ch, data in by_channel.items():
        fm = data["funnel_metrics"]
        ctype = data["channel_type"]
        if ctype == "outbound":
            br = fm.get("bounce_rate", {}).get("value")
            if br is not None and br > 0.03:
                findings.append({
                    "channel": ch,
                    "bottleneck_type": "名单与送达质量问题",
                    "evidence": f"退信率为 {round(br * 100, 1)}%（超过 3% 警戒线）",
                    "hypothesis_to_test": "加强联系人三步核验并检查发信域名认证后，预计可降低退信并提升有效触达基数",
                })
            rr = fm.get("unique_contact_reply_rate", {}).get("value")
            pr = fm.get("positive_reply_rate_on_delivered", {}).get("value")
            if rr is not None and rr < 0.05:
                findings.append({
                    "channel": ch,
                    "bottleneck_type": "触达响应与价值主张问题",
                    "evidence": f"独立联系人回复率仅 {round(rr * 100, 1)}%",
                    "hypothesis_to_test": "在同客群内做单变量 A/B 测试（更换痛点钩子或增加多渠道触点），验证是否提升有效回复",
                })
            elif pr is not None and rr is not None and rr > 0 and (pr / rr) < 0.30:
                findings.append({
                    "channel": ch,
                    "bottleneck_type": "客群匹配（ICP）问题",
                    "evidence": f"总回复率 {round(rr * 100, 1)}%，但正向回复仅占全部回复的 {round((pr / rr) * 100, 1)}%",
                    "hypothesis_to_test": "收窄目标行业/规模并增加硬性排除条件，验证能否提升正向回复占比",
                })
        mh = fm.get("meeting_held_rate", {}).get("value")
        if mh is not None and mh < 0.70:
            findings.append({
                "channel": ch,
                "bottleneck_type": "会议质量与邀约门槛问题",
                "evidence": f"会议举行率为 {round(mh * 100, 1)}%（爽约率偏高）",
                "hypothesis_to_test": "增加会前议程确认与 24h/2h 双提醒机制，观察举行率变化",
            })
        wr = fm.get("win_rate_on_closed_deals", {}).get("value")
        cd = data["counts_by_grain"].get("closed_deals") or 0
        if wr is not None and cd >= 5 and wr < 0.15:
            findings.append({
                "channel": ch,
                "bottleneck_type": "后端销售推进问题",
                "evidence": f"已关闭商机赢单率为 {round(wr * 100, 1)}%（closed={cd}）",
                "hypothesis_to_test": "按丢单原因复盘报价、认证或多线程覆盖不足，针对性调整 S4/S5 推进动作",
            })
    return findings


def run_analyze_detail(
    rows: List[Dict[str, Any]],
    costs: Dict[str, float],
    group_by: List[str],
    as_of: date,
    sales_cycle_days: int,
) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    if not rows:
        return {"status": "no_data", "message": "输入明细为空，请使用 export-template 获取标准采集模板。"}, []

    future_rows = sum(1 for r in rows if (_parse_date(r.get("event_date")) or date.min) > as_of)
    rows = [r for r in rows if (_parse_date(r.get("event_date")) or date.min) <= as_of]
    if not rows:
        return {"status": "no_data", "message": "截止日期前没有可分析的记录。"}, []
    present_cols: Set[str] = set()
    for r in rows:
        for k, v in r.items():
            if _norm(v) != "":
                present_cols.add(k)

    global_warnings: List[str] = []
    if future_rows:
        global_warnings.append(f"已排除截止日期之后的 {future_rows} 条记录。")
    if any(_parse_date(r.get("event_date")) is None for r in rows):
        global_warnings.append("部分记录缺少有效事件日期，无法确认其是否属于分析周期。")
    if "opened" in present_cols or "open_count" in present_cols:
        global_warnings.append(
            "检测到打开率字段（opened/open_count）：受邮件隐私保护（MPP）与安全网关预加载影响，本分析不将打开率作为核心成效判断指标。"
        )

    # Split rows by channel & track cross-channel account overlap
    channel_rows: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    channel_types: Dict[str, str] = {}
    account_channels: Dict[str, Set[str]] = defaultdict(set)
    account_clean_map: Dict[str, Dict[str, Any]] = {}
    all_contacts: Set[str] = set()

    for idx, r in enumerate(rows):
        ch, ctype = _classify_channel_type(r)
        channel_rows[ch].append(r)
        channel_types[ch] = ctype
        ak, ck, _ = _extract_keys(r, idx)
        all_contacts.add(ck)
        account_channels[ak].add(ch)
        if ak not in account_clean_map:
            account_clean_map[ak] = {
                "account_key": ak,
                "company_name": _norm(r.get("company_name") or r.get("account_name")),
                "country_region": _norm(r.get("country_region")),
                "industry": _norm(r.get("industry")),
                "channels": set(),
                "touches": 0,
                "contacts": set(),
                "sql": 0,
                "deal_won": 0,
                "revenue": 0.0,
            }
        rec = account_clean_map[ak]
        rec["channels"].add(ch)
        rec["touches"] += 1
        rec["contacts"].add(ck)
        if _to_bool_int(r.get("sql")) == 1:
            rec["sql"] = 1
        if _to_bool_int(r.get("deal_won")) == 1:
            rec["deal_won"] = 1
            rev = _to_float(r.get("revenue")) or 0.0
            if rev > rec["revenue"]:
                rec["revenue"] = rev

    overlap_accounts = [ak for ak, chs in account_channels.items() if len(chs) >= 2]
    if overlap_accounts:
        global_warnings.append(
            f"检测到 {len(overlap_accounts)} 家企业跨多个渠道重复出现；全盘统计已按 Account 去重，分渠道收入与赢单不可直接简单相加。"
        )
    if "unknown" in channel_rows:
        global_warnings.append(
            f"存在 {len(channel_rows['unknown'])} 条缺少渠道来源的记录，已单列为 unknown 渠道，未强行归因。"
        )

    by_channel: Dict[str, Any] = {}
    for ch, subset in sorted(channel_rows.items()):
        by_channel[ch] = _aggregate_subset(
            subset, present_cols, channel_types[ch], costs.get(ch), as_of, sales_cycle_days
        )

    # First observed touch is a proxy when acquisition date is unavailable.
    first_touch: Dict[str, date] = {}
    for idx, r in enumerate(rows):
        ak = _extract_keys(r, idx)[0]
        dt = _parse_date(r.get("event_date"))
        if dt and (ak not in first_touch or dt < first_touch[ak]):
            first_touch[ak] = dt
    # Optional multi-dimensional breakdowns
    breakdowns: Dict[str, Dict[str, Any]] = {}
    for dim in group_by:
        dim = dim.strip()
        if not dim or dim == "channel":
            continue
        grouped: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        for row_index, r in enumerate(rows):
            if dim == "cohort_month":
                dt = _parse_date(r.get("event_date"))
                # Cohorts are anchored to the first observed touch per account.
                dt = first_touch.get(_extract_keys(r, row_index)[0])
                val = dt.strftime("%Y-%m") if dt else "unknown_date"
            else:
                val = _norm(r.get(dim)) or "unknown"
            grouped[val].append(r)
        breakdowns[dim] = {}
        for gval, gsub in sorted(grouped.items()):
            # Pick dominant channel_type in slice
            ctypes = [_classify_channel_type(x)[1] for x in gsub]
            dom_ctype = "outbound" if all(c == "outbound" for c in ctypes) else "mixed"
            breakdowns[dim][gval] = _aggregate_subset(
                gsub, present_cols, dom_ctype, None, as_of, sales_cycle_days
            )

    clean_export = [
        {
            "account_key": v["account_key"],
            "company_name": v["company_name"],
            "country_region": v["country_region"],
            "industry": v["industry"],
            "channels": "; ".join(sorted(v["channels"])),
            "is_cross_channel_overlap": "yes" if len(v["channels"]) >= 2 else "no",
            "touch_count": v["touches"],
            "unique_contact_count": len(v["contacts"]),
            "has_sql": v["sql"],
            "has_deal_won": v["deal_won"],
            "won_revenue": round(v["revenue"], 2),
        }
        for v in sorted(account_clean_map.values(), key=lambda x: (-x["deal_won"], -x["sql"], -x["touches"]))
    ]

    report = {
        "status": "ok",
        "analysis_window": {
            "as_of_date": as_of.isoformat(),
            "sales_cycle_days": sales_cycle_days,
        },
        "data_quality_summary": {
            "raw_rows_touches": len(rows),
            "unique_contacts_total": len(all_contacts),
            "unique_accounts_total": len(account_clean_map),
            "cross_channel_overlap_accounts": len(overlap_accounts),
            "channels_detected": sorted(channel_rows.keys()),
            "present_columns": sorted(present_cols),
        },
        "global_warnings": global_warnings,
        "by_channel": by_channel,
        "breakdowns": breakdowns,
        "bottleneck_diagnostics": _diagnose_bottlenecks(by_channel),
        "causality_disclaimer": "以上分组与渠道对比均基于观察性历史记录，差异可能受客群构成、名单质量、时机或销售人员差异影响；请将优化建议作为待验证假设进入下一轮对照测试，不直接等同于因果结论。",
    }
    return report, clean_export


def run_analyze_summary(payload: Dict[str, Any]) -> Dict[str, Any]:
    channels = payload.get("channels") or []
    if not channels:
        return {"status": "no_data", "message": "汇总输入中缺少 channels 列表。"}

    results: Dict[str, Any] = {}
    for item in channels:
        name = _norm(item.get("channel")) or "unknown"
        ctype = _norm(item.get("channel_type")).lower() or "unknown"
        sent = _to_float(item.get("sent"))
        delivered = _to_float(item.get("delivered"))
        bounced = _to_float(item.get("bounced"))
        leads = _to_float(item.get("leads"))
        replied = _to_float(item.get("replied"))
        pos = _to_float(item.get("positive_reply"))
        mb = _to_float(item.get("meeting_booked"))
        mh = _to_float(item.get("meeting_held"))
        sqls = _to_float(item.get("sql"))
        closed = _to_float(item.get("deal_closed"))
        won = _to_float(item.get("deal_won"))
        spend = _to_float(item.get("spend"))
        revenue = _to_float(item.get("revenue"))

        limitations: List[str] = ["仅提供汇总数据时无法核验一人多次触达、同企业多联系人或跨渠道去重情况。"]
        m: Dict[str, Any] = {}
        if ctype == "outbound":
            m["delivery_rate"] = _metric(delivered, sent, "summary_touch", "delivered / sent")
            m["bounce_rate"] = _metric(bounced, sent, "summary_touch", "bounced / sent")
            denom = delivered if delivered is not None else sent
            dnote = "" if delivered is not None else "sent_denominator_fallback: 缺少送达量，已使用发送量作为分母"
            if delivered is None and sent is not None:
                limitations.append("缺少送达量，回复率已标注为发送口径，不可与送达口径直接横比。")
            m["reply_rate"] = _metric(replied, denom, "summary_contact", "replied / delivered_or_sent", dnote)
            m["positive_reply_rate"] = _metric(pos, denom, "summary_contact", "positive_reply / delivered_or_sent", dnote)
        else:
            base_n = leads
            m["lead_to_sql_rate"] = _metric(sqls, base_n, "summary_lead", "sql / leads")

        m["meeting_held_rate"] = _metric(mh, mb, "summary_meeting", "meeting_held / meeting_booked")
        m["win_rate"] = _metric(won, closed, "summary_opportunity", "deal_won / deal_closed")

        cost_base = leads
        new_customers = _to_float(item.get("new_customers"))
        c = {
            "cpl": _metric(spend, cost_base, "summary_lead", "spend / leads", as_pct=False),
            "cp_sql": _metric(spend, sqls, "summary_sql", "spend / sql", as_pct=False),
            "cac": _metric(spend, new_customers, "summary_new_customer", "spend / new_customers", "需提供同周期新增客户数", as_pct=False),
            "revenue_to_spend_ratio": _metric(revenue, spend, "summary_revenue", "revenue / spend", as_pct=False),
        }
        if spend is None:
            limitations.append("缺少费用数据，CPL / CP-SQL / CAC 均标为不可计算。")
        elif new_customers is None or new_customers <= 0:
            limitations.append("新增客户数缺失或为 0，CAC 不可计算（不以 CPL 替代）。")

        results[name] = {
            "channel_type": ctype,
            "metrics": m,
            "cost_metrics": c,
            "limitations": limitations,
        }
    return {"status": "ok", "mode": "summary_only", "by_channel": results}


def run_export_template(scope: str) -> Dict[str, Any]:
    return {
        "status": "ok",
        "mode": "no_data_collection_template",
        "scope": scope,
        "no_fabricated_analysis": True,
        "required_columns": [
            "event_date", "channel", "channel_type", "campaign_id",
            "account_id", "company_name", "contact_id", "email",
            "country_region", "industry", "icp_tier", "owner",
        ],
        "outbound_event_columns": ["sent", "delivered", "bounced", "replied", "positive_reply", "meeting_booked", "meeting_held", "sql", "deal_id", "deal_closed", "deal_won", "revenue"],
        "inbound_event_columns": ["mql", "meeting_booked", "meeting_held", "sql", "deal_id", "deal_closed", "deal_won", "revenue"],
        "cost_table_columns": ["channel", "period_start", "period_end", "spend", "currency", "cost_scope"],
        "uncomputable_without_data": [
            "送达率与退信率（需 sent / delivered / bounced）",
            "独立联系人回复率与正向回复率（需 contact_id / delivered / replied / positive_reply）",
            "去重账户级 SQL 转化率（需 account_id / sql）",
            "CPL / CP-SQL / CAC（需同周期渠道费用与对应线索/SQL/赢单数）",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="B2B Acquisition Data Analysis Engine")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_det = sub.add_parser("analyze-detail", help="Analyze raw acquisition detail CSV/JSON")
    p_det.add_argument("--input", required=True, help="Path to detail CSV or JSON")
    p_det.add_argument("--costs", help="Optional path to channel spend JSON map {channel: spend}")
    p_det.add_argument("--group-by", default="country_region,industry", help="Comma-separated dimensions")
    p_det.add_argument("--as-of", default=date.today().isoformat(), help="Analysis cutoff date YYYY-MM-DD")
    p_det.add_argument("--sales-cycle-days", type=int, default=60, help="Average sales cycle days")
    p_det.add_argument("--output", help="Optional path to write JSON report")
    p_det.add_argument("--export-clean", help="Optional path to write deduplicated account-level CSV")

    p_sum = sub.add_parser("analyze-summary", help="Analyze aggregated summary JSON")
    p_sum.add_argument("--input", required=True, help="Path to summary JSON")
    p_sum.add_argument("--output", help="Optional path to write JSON output")

    p_tpl = sub.add_parser("export-template", help="Export collection schema when no data exists")
    p_tpl.add_argument("--scope", default="mixed", choices=["outbound", "inbound", "mixed"])
    p_tpl.add_argument("--output", help="Optional path to write JSON schema")

    args = parser.parse_args()

    if args.cmd == "analyze-detail":
        rows = _load_rows(Path(args.input))
        costs = json.loads(Path(args.costs).read_text(encoding="utf-8")) if args.costs else {}
        dims = [d.strip() for d in args.group_by.split(",") if d.strip()]
        as_of = _parse_date(args.as_of)
        if as_of is None or args.sales_cycle_days <= 0:
            parser.error("--as-of must be a valid date and --sales-cycle-days must be > 0")
        report, clean_rows = run_analyze_detail(rows, costs, dims, as_of, args.sales_cycle_days)
        out_text = json.dumps(report, ensure_ascii=False, indent=2)
        if args.output:
            Path(args.output).write_text(out_text, encoding="utf-8")
        else:
            print(out_text)
        if args.export_clean and clean_rows:
            out_csv = Path(args.export_clean)
            with out_csv.open("w", encoding="utf-8-sig", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=list(clean_rows[0].keys()))
                writer.writeheader()
                writer.writerows(clean_rows)
        return 0

    if args.cmd == "analyze-summary":
        payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
        res = run_analyze_summary(payload)
        out_text = json.dumps(res, ensure_ascii=False, indent=2)
        if args.output:
            Path(args.output).write_text(out_text, encoding="utf-8")
        else:
            print(out_text)
        return 0

    if args.cmd == "export-template":
        res = run_export_template(args.scope)
        out_text = json.dumps(res, ensure_ascii=False, indent=2)
        if args.output:
            Path(args.output).write_text(out_text, encoding="utf-8")
        else:
            print(out_text)
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
