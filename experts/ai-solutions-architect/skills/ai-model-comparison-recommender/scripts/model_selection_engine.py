#!/usr/bin/env python3
"""Deterministic AI Model Selection Engine for S011 (ai-model-comparison-recommender).

Subcommands:
  1. audit       Validate evidence tiers, source freshness, hard-constraint integrity,
                 protocol consistency, type/numeric safety, FX & billing hygiene.
  2. score       Compute hard-constraint filtering, weighted ranking (with optional
                 multi-task subtask grouping), selection-level API/audio/image/
                 subscription/local-GPU cost & VRAM estimates, and sensitivity flips.
  3. export-xlsx Generate a 5-sheet dynamic-formula Excel decision workbook (.xlsx)
                 with formula-injection protection and cross-sheet live formulas.
  4. export-md   Generate task evaluation plan (evaluation-plan.md) and/or ADR
                 decision record (decision-record.md).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


EVIDENCE_LEVELS = {
    "live_benchmark": "本次同条件实测",
    "official_doc": "官方一手文档",
    "public_benchmark": "第三方公开评测",
    "historical_note": "历史经验/过往记录",
}

ACCESS_TYPE_LABELS = {
    "cloud_api": "云端 API",
    "consumer_subscription": "个人订阅套餐",
    "open_weights_local": "开源权重本地/私有部署",
    "managed_vpc": "托管专有云/VPC",
}

QUANT_BYTES = {
    32: 4.0,
    16: 2.0,
    8: 1.0,
    6: 0.78,
    4: 0.55,
    3: 0.42,
    2: 0.30,
}


def _norm(val: Any) -> str:
    return str(val or "").strip()


def _clean_single_line(val: Any) -> str:
    return _norm(val).replace("\r\n", " ").replace("\n", " ").replace("\r", " ")


def _md_esc(val: Any) -> str:
    return _clean_single_line(val).replace("|", "\\|")


def _xl_safe_text(val: Any) -> str:
    """Prevent Excel formula injection on untrusted/user-supplied text cells."""
    s = str(val if val is not None else "")
    if s and s[0] in ("=", "+", "-", "@", "\t", "\r"):
        return "'" + s
    return s


def _to_float(val: Any) -> Optional[float]:
    if val is None or isinstance(val, bool):
        return None
    try:
        num = float(val)
    except (TypeError, ValueError):
        return None
    return num if math.isfinite(num) else None


def _parse_date(val: Any) -> Optional[dt.date]:
    s = _norm(val)
    if not s:
        return None
    try:
        return dt.date.fromisoformat(s[:10])
    except ValueError:
        return None


def _quant_bytes_per_param(quant_bits: Any) -> float:
    q_raw = _to_float(quant_bits)
    q_bits = int(q_raw) if q_raw is not None and q_raw > 0 else 4
    return QUANT_BYTES.get(q_bits, round(max(0.25, q_bits / 8.0 * 1.1), 4))


def _safe_kv_factor(local_hw: Any) -> float:
    if not isinstance(local_hw, dict):
        return 1.25
    kv = _to_float(local_hw.get("kv_overhead_factor"))
    return kv if (kv is not None and kv > 0) else 1.25


def _estimate_vram_gb(local_hw: Any) -> Optional[float]:
    if not isinstance(local_hw, dict):
        return None
    params_b = _to_float(local_hw.get("params_billion"))
    if params_b is None or params_b <= 0:
        return None
    bpp = _quant_bytes_per_param(local_hw.get("quant_bits"))
    kv = _safe_kv_factor(local_hw)
    return round(params_b * bpp * kv, 2)


def _fx_multiplier(cand_currency: str, base_currency: str, fx_rate_to_usd: float) -> float:
    c_cur = _norm(cand_currency).upper() or _norm(base_currency).upper() or "USD"
    b_cur = _norm(base_currency).upper() or "USD"
    if c_cur == b_cur:
        return 1.0
    rate = fx_rate_to_usd if (fx_rate_to_usd and fx_rate_to_usd > 0) else 1.0
    # Convention: fx_rate_to_usd = units of base_currency per 1 USD (e.g., 7.2 CNY per 1 USD)
    if c_cur == "USD" and b_cur != "USD":
        return rate
    if b_cur == "USD" and c_cur != "USD":
        return 1.0 / rate
    return 1.0


def _evaluate_candidate_cost(cand: Dict[str, Any], workload: Dict[str, Any], meta: Dict[str, Any]) -> Dict[str, Any]:
    access_type = _norm(cand.get("access_type")).lower()
    billing_unit = _norm(cand.get("billing_unit")).lower()
    pricing = cand.get("pricing") if isinstance(cand.get("pricing"), dict) else {}
    local_hw = cand.get("local_hardware") if isinstance(cand.get("local_hardware"), dict) else {}

    base_cur = _norm(meta.get("currency")).upper() or "USD"
    fx_rate = _to_float(meta.get("fx_rate_to_usd")) or 1.0
    cand_cur = _norm(pricing.get("currency")).upper() or base_cur
    fx_mult = _fx_multiplier(cand_cur, base_cur, fx_rate)

    n_req = max(0.0, _to_float(workload.get("monthly_requests")) or 0.0)
    avg_in = max(0.0, _to_float(workload.get("avg_input_tokens")) or 0.0)
    avg_out = max(0.0, _to_float(workload.get("avg_output_tokens")) or 0.0)
    cache_rate = max(0.0, min(1.0, _to_float(workload.get("prompt_cache_hit_rate")) or 0.0))
    batch_ratio = max(0.0, min(1.0, _to_float(workload.get("batch_ratio")) or 0.0))

    vram_gb = _estimate_vram_gb(local_hw)
    result: Dict[str, Any] = {
        "access_type": access_type,
        "fx_multiplier": fx_mult,
        "monthly_cost": None,
        "cost_per_request": None,
        "cost_per_request_raw": None,
        "estimated_vram_gb": vram_gb,
        "cost_basis": "",
    }

    if access_type == "consumer_subscription":
        sub_fee = _to_float(pricing.get("monthly_subscription_fee"))
        if sub_fee is not None:
            result["monthly_cost"] = round(sub_fee * fx_mult, 2)
        result["cost_basis"] = "个人固定月费订阅"
        return result

    if access_type == "open_weights_local":
        rate = _to_float(pricing.get("gpu_hourly_rate"))
        hrs = _to_float(pricing.get("estimated_gpu_hours_per_month"))
        if rate is not None and hrs is not None:
            m_cost = round(rate * hrs * fx_mult, 2)
            result["monthly_cost"] = m_cost
            if n_req > 0:
                cpr_raw = m_cost / n_req
                result["cost_per_request_raw"] = cpr_raw
                result["cost_per_request"] = round(cpr_raw, 6)
            result["cost_basis"] = f"本地/专有GPU估算 ({rate:g}/h x {hrs:g}h)"
        elif billing_unit == "free_local":
            result["monthly_cost"] = 0.0
            result["cost_basis"] = "本地已有硬件免费权重（未计折旧）"
        else:
            result["cost_basis"] = "开源权重（未填GPU折旧/租用单价）"
        return result

    # Audio per-minute billing
    if billing_unit == "per_minute_audio":
        p_min = _to_float(pricing.get("price_per_minute"))
        m_mins = _to_float(workload.get("monthly_audio_minutes"))
        if p_min is not None and m_mins is not None:
            m_cost = round(p_min * m_mins * fx_mult, 2)
            result["monthly_cost"] = m_cost
            result["cost_basis"] = f"按音频分钟估算 ({p_min:g}/min x {m_mins:g}min)"
            return result

    # Image per-image billing
    if billing_unit == "per_image":
        p_img = _to_float(pricing.get("price_per_image"))
        m_imgs = _to_float(workload.get("monthly_images"))
        if p_img is not None and m_imgs is not None:
            m_cost = round(p_img * m_imgs * fx_mult, 2)
            result["monthly_cost"] = m_cost
            result["cost_basis"] = f"按生成图片张数估算 ({p_img:g}/img x {m_imgs:g}张)"
            return result

    # Cloud API or Managed VPC token billing (works cleanly even when monthly_requests == 0)
    p_in = _to_float(pricing.get("input_per_1m"))
    p_out = _to_float(pricing.get("output_per_1m"))
    if p_in is not None and p_out is not None:
        p_cache = _to_float(pricing.get("cached_input_per_1m"))
        if p_cache is None:
            p_cache = p_in
        b_disc = _to_float(pricing.get("batch_discount"))
        if b_disc is None or not (0.0 < b_disc <= 1.0):
            b_disc = 1.0
        cpr_rt = (
            (avg_in * (1.0 - cache_rate) / 1_000_000.0) * p_in
            + (avg_in * cache_rate / 1_000_000.0) * p_cache
            + (avg_out / 1_000_000.0) * p_out
        ) * fx_mult
        cpr_raw = cpr_rt * (1.0 - batch_ratio + batch_ratio * b_disc)
        total = cpr_raw * n_req
        result["monthly_cost"] = round(total, 2)
        result["cost_per_request_raw"] = cpr_raw
        result["cost_per_request"] = round(cpr_raw, 6)
        result["cost_basis"] = "API按Token估算(含缓存与批处理)"
    elif _to_float(pricing.get("monthly_subscription_fee")) is not None:
        result["monthly_cost"] = round(float(pricing["monthly_subscription_fee"]) * fx_mult, 2)
        result["cost_basis"] = "固定套餐估算"
    else:
        result["cost_basis"] = "价格待核实或非Token计费"
    return result


def _check_hard_constraints(
    cand: Dict[str, Any],
    hard_constraints: List[Dict[str, Any]],
    workload: Dict[str, Any],
) -> Tuple[bool, List[str]]:
    failed: List[str] = []
    hc_res = cand.get("hard_constraint_results") if isinstance(cand.get("hard_constraint_results"), dict) else {}
    for hc in hard_constraints:
        if not isinstance(hc, dict):
            continue
        hid = _norm(hc.get("id"))
        if not hid:
            continue
        entry = hc_res.get(hid)
        if not isinstance(entry, dict) or not isinstance(entry.get("passed"), bool):
            failed.append(f"{hid}: 未核验该硬约束")
        elif entry.get("passed") is False:
            reason = _norm(entry.get("reason")) or _norm(hc.get("name")) or hid
            failed.append(f"{hid}: {reason}")

    # Automatic VRAM check if local deployment and hardware limit specified
    avail_vram = _to_float(workload.get("available_vram_gb"))
    if _norm(cand.get("access_type")).lower() == "open_weights_local" and avail_vram is not None and avail_vram > 0:
        est_vram = _estimate_vram_gb(cand.get("local_hardware") or {})
        if est_vram is not None and est_vram > avail_vram:
            msg = f"VRAM超限: 估算需 {est_vram}GB > 可用 {avail_vram:g}GB"
            if not any("VRAM" in f or "显存" in f for f in failed):
                failed.append(msg)

    return (len(failed) == 0), failed


def _weighted_score(scores: Any, criteria: List[Dict[str, Any]], weight_overrides: Optional[Dict[str, float]] = None) -> float:
    if not isinstance(scores, dict):
        return 0.0
    raw_weights: Dict[str, float] = {}
    for cr in criteria:
        if not isinstance(cr, dict):
            continue
        cid = _norm(cr.get("id"))
        w = _to_float(cr.get("weight")) or 0.0
        if weight_overrides and cid in weight_overrides:
            ov = _to_float(weight_overrides[cid])
            if ov is not None and ov >= 0:
                w = ov
        raw_weights[cid] = w
    total_w = sum(raw_weights.values())
    if total_w <= 0:
        return 0.0
    acc = 0.0
    for cid, w in raw_weights.items():
        sv = _to_float(scores.get(cid)) or 0.0
        acc += sv * (w / total_w)
    return round(acc, 3)


def run_audit(data: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(data, dict):
        return {
            "status": "invalid",
            "candidate_count": 0,
            "eligible_count": 0,
            "errors": ["顶层 JSON 必须是对象（object）"],
            "warnings": [],
        }

    meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
    profile = data.get("task_profile") if isinstance(data.get("task_profile"), dict) else {}
    workload = profile.get("workload") if isinstance(profile.get("workload"), dict) else {}
    hcs = data.get("hard_constraints") if isinstance(data.get("hard_constraints"), list) else []
    criteria = data.get("scoring_criteria") if isinstance(data.get("scoring_criteria"), list) else []
    cands = data.get("candidates") if isinstance(data.get("candidates"), list) else []

    errors: List[str] = []
    warnings: List[str] = []

    if not _norm(meta.get("title")):
        errors.append("缺少必填字段 meta.title")
    as_of = _parse_date(meta.get("as_of_date"))
    if as_of is None:
        errors.append("缺少或非法的 meta.as_of_date（应为 YYYY-MM-DD）")
    if not _norm(profile.get("business_goal")):
        errors.append("缺少必填字段 task_profile.business_goal")
    if len(cands) < 1:
        errors.append("candidates 不能为空，至少需要 1 个候选模型")
    elif len(cands) < 2:
        warnings.append("当前仅包含 1 个候选模型，建议至少提供 2 个候选以便同口径对比")

    # Validate workload non-negative numeric fields
    for wk_key in ("monthly_requests", "avg_input_tokens", "avg_output_tokens", "available_vram_gb", "monthly_audio_minutes", "monthly_images"):
        if wk_key in workload and workload[wk_key] is not None:
            wv = _to_float(workload[wk_key])
            if wv is None or wv < 0:
                errors.append(f"workload.{wk_key} 值 {workload[wk_key]!r} 非法（必须为非负有限数字）")

    raw_stale = meta.get("stale_threshold_days")
    if raw_stale is None:
        stale_days = 90
    else:
        sv_days = _to_float(raw_stale)
        if sv_days is None or sv_days < 0:
            errors.append(f"meta.stale_threshold_days 值 {raw_stale!r} 非法")
            stale_days = 90
        else:
            stale_days = int(sv_days)

    has_live_creds = bool(meta.get("has_live_credentials"))
    base_cur = _norm(meta.get("currency")).upper() or "USD"
    fx_rate = _to_float(meta.get("fx_rate_to_usd"))

    # Criteria weight validation
    crit_ids: set = set()
    weight_sum = 0.0
    if not criteria:
        errors.append("scoring_criteria 不能为空")
    for idx, cr in enumerate(criteria, start=1):
        if not isinstance(cr, dict):
            errors.append(f"scoring_criteria[{idx}] 必须是对象")
            continue
        cid = _norm(cr.get("id"))
        w = _to_float(cr.get("weight"))
        if not cid:
            errors.append(f"scoring_criteria[{idx}] 缺少 id")
        elif cid in crit_ids:
            errors.append(f"评分维度 id 重复：{cid}")
        else:
            crit_ids.add(cid)
        if w is None or w < 0:
            errors.append(f"评分维度 {cid or idx} 权重非法（应为非负有限数字）")
        else:
            weight_sum += w
    if criteria and abs(weight_sum - 1.0) > 0.02:
        warnings.append(f"评分维度权重之和为 {weight_sum:.3f}（非 1.0），score 计算时将自动归一化")

    hc_ids: List[str] = []
    seen_hc_ids: set = set()
    for hc in hcs:
        if isinstance(hc, dict):
            hid = _norm(hc.get("id"))
            if hid in seen_hc_ids:
                errors.append(f"硬约束 ID 重复：{hid}")
            elif hid:
                seen_hc_ids.add(hid)
                hc_ids.append(hid)

    seen_cand_ids: set = set()
    live_protocols: set = set()
    other_protocols: set = set()
    eligible_count = 0
    evidence_breakdown = {k: 0 for k in EVIDENCE_LEVELS}
    evidence_breakdown["unlabeled"] = 0

    for idx, cand in enumerate(cands, start=1):
        if not isinstance(cand, dict):
            errors.append(f"candidates[{idx}] 必须是对象")
            continue
        mid = _norm(cand.get("id")) or f"M{idx}"
        if mid in seen_cand_ids:
            errors.append(f"候选模型 ID 重复：{mid}")
        seen_cand_ids.add(mid)

        # Strict container type checks
        for dict_field in ("scores", "pricing", "local_hardware", "hard_constraint_results", "benchmark_execution"):
            if dict_field in cand and cand[dict_field] is not None and not isinstance(cand[dict_field], dict):
                errors.append(f"候选 {mid} 字段 {dict_field} 必须是对象（dict）")
        if "sources" in cand and cand["sources"] is not None and not isinstance(cand["sources"], list):
            errors.append(f"候选 {mid} 字段 sources 必须是数组（list）")

        if not _norm(cand.get("name")):
            errors.append(f"候选 {mid} 缺少 name")
        if not _norm(cand.get("version")):
            warnings.append(f"候选 {mid} 未填写具体 version，建议补充官方模型版本标识")

        status = _norm(cand.get("status")).lower()
        role = _norm(cand.get("recommended_role")).lower()
        if status == "deprecated":
            if role == "primary":
                errors.append(f"候选 {mid} 状态为 deprecated（已弃用），不得作为 primary 主选推荐")
            elif role in ("backup", "specialist"):
                warnings.append(f"候选 {mid} 状态为 deprecated（已弃用），设为 {role} 时须注明停服日期与替代计划")
        elif status == "unverified":
            warnings.append(f"候选 {mid} 状态为 unverified，请在最终建议中标明[待核实]与条件性推荐")

        # Pricing numeric & currency validation
        pricing = cand.get("pricing") if isinstance(cand.get("pricing"), dict) else {}
        cand_cur = _norm(pricing.get("currency")).upper() or base_cur
        if cand_cur != base_cur:
            if fx_rate is None or fx_rate <= 0 or (set([cand_cur, base_cur]) == {"USD", "CNY"} and abs(fx_rate - 1.0) < 1e-6):
                errors.append(
                    f"候选 {mid} 计价币种为 {cand_cur}，与基准币种 {base_cur} 不一致，但未提供有效 meta.fx_rate_to_usd 汇率"
                )
        for pkey in ("input_per_1m", "output_per_1m", "cached_input_per_1m", "batch_discount", "monthly_subscription_fee", "gpu_hourly_rate", "estimated_gpu_hours_per_month", "price_per_minute", "price_per_image"):
            if pkey in pricing and pricing[pkey] is not None:
                pv = _to_float(pricing[pkey])
                if pv is None or pv < 0:
                    errors.append(f"候选 {mid} pricing.{pkey} 值 {pricing[pkey]!r} 非法（必须为非负有限数字）")

        # Billing unit mixing check
        atype = _norm(cand.get("access_type")).lower()
        bunit = _norm(cand.get("billing_unit")).lower()
        if atype == "consumer_subscription" and bunit == "per_1m_tokens":
            errors.append(f"候选 {mid} 为个人订阅套餐（consumer_subscription），不得将计费单位混标为 per_1m_tokens")
        if atype == "cloud_api" and bunit == "monthly_subscription":
            warnings.append(f"候选 {mid} 为云端 API，但 billing_unit 标为 monthly_subscription，请核实是否混用个人套餐与 API 计费")

        # Evidence level & live benchmark integrity
        ev = _norm(cand.get("evidence_level")).lower()
        if ev in EVIDENCE_LEVELS:
            evidence_breakdown[ev] += 1
        else:
            evidence_breakdown["unlabeled"] += 1
            warnings.append(f"候选 {mid} 未标注合法 evidence_level（应为 {', '.join(EVIDENCE_LEVELS.keys())}）")

        proto = _norm(cand.get("test_protocol_id"))
        if ev == "live_benchmark":
            bexec = cand.get("benchmark_execution") if isinstance(cand.get("benchmark_execution"), dict) else {}
            scnt = _to_float(bexec.get("sample_count")) or 0
            if not has_live_creds or not bexec.get("executed") or scnt <= 0:
                errors.append(
                    f"候选 {mid} 标注为 live_benchmark（本次实测），但未具备授权凭据或未记录实际执行（executed=true 且 sample_count>0），严禁伪称实测"
                )
            if not proto:
                warnings.append(f"候选 {mid} 为 live_benchmark，建议填写 test_protocol_id 以保证同条件对比")
            else:
                live_protocols.add(proto)
        elif proto:
            other_protocols.add(proto)

        # Sources freshness check
        sources = cand.get("sources") if isinstance(cand.get("sources"), list) else []
        if not sources:
            warnings.append(f"候选 {mid} 缺少 sources 来源记录，建议补充官方文档或公开评测来源及 verified_at 日期")
        else:
            for s_idx, src in enumerate(sources, start=1):
                if not isinstance(src, dict):
                    continue
                vdate = _parse_date(src.get("verified_at"))
                if vdate is None:
                    warnings.append(f"候选 {mid} 来源 #{s_idx} 缺少有效 verified_at 日期（YYYY-MM-DD）")
                elif as_of is not None:
                    delta = (as_of - vdate).days
                    if delta > stale_days:
                        warnings.append(
                            f"候选 {mid} 来源 #{s_idx}（{_norm(src.get('label'))}）核对日期为 {vdate.isoformat()}，已超过 {stale_days} 天（间隔 {delta} 天），建议重新核实动态信息"
                        )
                if _norm(src.get("status")).lower() == "unverified":
                    warnings.append(f"候选 {mid} 来源 #{s_idx} 标注为 unverified，需提示用户[待核实]")

        # Score validation (distinguish missing None vs invalid non-numeric/NaN)
        scores = cand.get("scores") if isinstance(cand.get("scores"), dict) else {}
        for cid in crit_ids:
            if cid not in scores or scores[cid] is None:
                warnings.append(f"候选 {mid} 缺少维度 {cid} 的评分")
            else:
                sv = _to_float(scores.get(cid))
                if sv is None:
                    errors.append(f"候选 {mid} 维度 {cid} 评分 {scores.get(cid)!r} 非有效数字（应为 1-5 有限数值）")
                elif not (1.0 <= sv <= 5.0):
                    errors.append(f"候选 {mid} 维度 {cid} 评分 {sv} 超出 1-5 范围")

        # Hard constraint completeness & gate check
        hc_res = cand.get("hard_constraint_results") if isinstance(cand.get("hard_constraint_results"), dict) else {}
        missing_hcs = [hid for hid in hc_ids if hid not in hc_res]
        if missing_hcs:
            warnings.append(f"候选 {mid} 未填写硬约束结果：{', '.join(missing_hcs)}，门控阶段将按未核验/不通过处理")

        passed_hc, failed_reasons = _check_hard_constraints(cand, hcs, workload)
        if passed_hc:
            eligible_count += 1
        elif role == "primary":
            errors.append(f"候选 {mid} 未通过硬约束（{'; '.join(failed_reasons)}），严禁设为 primary 主选推荐")

    if len(live_protocols) > 1:
        errors.append(
            f"本次实测候选包含多个不同的 test_protocol_id（{', '.join(sorted(live_protocols))}），测试条件不一致时严禁直接排名"
        )
    if len(other_protocols) > 1:
        warnings.append(
            f"公开/历史评测候选包含不同的 test_protocol_id（{', '.join(sorted(other_protocols))}），对比时请注意口径差异"
        )

    if len(cands) > 0 and eligible_count == 0:
        warnings.append("所有候选模型均未通过硬约束！严禁为凑数强行推荐，须明确告知缺口并给出约束放宽路径")

    # Check primary role consistency with computed rank 1 (only when no fatal errors)
    if not errors and eligible_count > 0:
        has_subtasks = any(isinstance(c, dict) and _norm(c.get("subtask")) for c in cands)
        if not has_subtasks:
            sc_preview = run_score(data)
            top_id = sc_preview.get("baseline_top")
            for cand in cands:
                if isinstance(cand, dict) and _norm(cand.get("recommended_role")).lower() == "primary":
                    mid = _norm(cand.get("id"))
                    if top_id and mid != top_id:
                        warnings.append(
                            f"候选 {mid} 标注为 primary 主选，但按当前权重计算排名第 1 为 {top_id}，请核对权重设置或补充架构取舍说明"
                        )

    return {
        "status": "ok" if not errors else "invalid",
        "candidate_count": len(cands),
        "eligible_count": eligible_count,
        "evidence_breakdown": evidence_breakdown,
        "errors": errors,
        "warnings": warnings,
    }


def run_score(data: Dict[str, Any]) -> Dict[str, Any]:
    meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
    profile = data.get("task_profile") if isinstance(data.get("task_profile"), dict) else {}
    workload = profile.get("workload") if isinstance(profile.get("workload"), dict) else {}
    hcs = data.get("hard_constraints") if isinstance(data.get("hard_constraints"), list) else []
    criteria = data.get("scoring_criteria") if isinstance(data.get("scoring_criteria"), list) else []
    cands = data.get("candidates") if isinstance(data.get("candidates"), list) else []

    evaluated: List[Dict[str, Any]] = []
    for idx, cand in enumerate(cands, start=1):
        if not isinstance(cand, dict):
            continue
        mid = _norm(cand.get("id")) or f"M{idx}"
        passed_hc, failed_reasons = _check_hard_constraints(cand, hcs, workload)
        cost_info = _evaluate_candidate_cost(cand, workload, meta)
        w_score = _weighted_score(cand.get("scores") or {}, criteria)
        evaluated.append({
            "id": mid,
            "name": _norm(cand.get("name")),
            "provider": _norm(cand.get("provider")),
            "version": _norm(cand.get("version")),
            "subtask": _norm(cand.get("subtask")) or None,
            "access_type": _norm(cand.get("access_type")),
            "evidence_level": _norm(cand.get("evidence_level")),
            "eligible": passed_hc,
            "failed_constraints": failed_reasons,
            "weighted_score": w_score,
            "monthly_cost": cost_info["monthly_cost"],
            "cost_per_request": cost_info["cost_per_request"],
            "cost_per_request_raw": cost_info["cost_per_request_raw"],
            "estimated_vram_gb": cost_info["estimated_vram_gb"],
            "cost_basis": cost_info["cost_basis"],
            "recommended_role": _norm(cand.get("recommended_role")),
        })

    # Rank eligible candidates (global + optional per-subtask grouping for multi_model_combo)
    eligible_sorted = sorted(
        [e for e in evaluated if e["eligible"]],
        key=lambda x: (-x["weighted_score"], x["monthly_cost"] if x["monthly_cost"] is not None else float("inf")),
    )
    rank_map = {e["id"]: r for r, e in enumerate(eligible_sorted, start=1)}
    for e in evaluated:
        e["rank"] = rank_map.get(e["id"])

    subtask_rankings: Dict[str, Any] = {}
    has_subtasks = any(e["subtask"] for e in evaluated)
    if has_subtasks:
        groups: Dict[str, List[Dict[str, Any]]] = {}
        for e in evaluated:
            key = e["subtask"] or "未分组子任务"
            groups.setdefault(key, []).append(e)
        for st_name, items in groups.items():
            st_elig = sorted(
                [x for x in items if x["eligible"]],
                key=lambda x: (-x["weighted_score"], x["monthly_cost"] if x["monthly_cost"] is not None else float("inf")),
            )
            subtask_rankings[st_name] = {
                "top_id": st_elig[0]["id"] if st_elig else None,
                "top_name": st_elig[0]["name"] if st_elig else None,
                "backup_id": st_elig[1]["id"] if len(st_elig) > 1 else None,
                "eligible_count": len(st_elig),
                "top_monthly_cost": st_elig[0]["monthly_cost"] if st_elig else None,
            }

    baseline_top = eligible_sorted[0]["id"] if eligible_sorted else None
    baseline_top_name = eligible_sorted[0]["name"] if eligible_sorted else None

    # Subscription vs API breakeven analysis (uses unrounded cpr_raw + current monthly_requests context)
    n_req_cur = max(0.0, _to_float(workload.get("monthly_requests")) or 0.0)
    currency = _norm(meta.get("currency")).upper() or "USD"
    breakeven_notes: List[Dict[str, Any]] = []
    subs = [e for e in evaluated if e["access_type"] == "consumer_subscription" and e["monthly_cost"] is not None]
    apis = [e for e in evaluated if e["access_type"] in ("cloud_api", "managed_vpc") and e.get("cost_per_request_raw") and e["cost_per_request_raw"] > 0]
    for s in subs:
        for a in apis:
            sub_fee = s["monthly_cost"]
            cpr_raw = a["cost_per_request_raw"]
            if sub_fee <= 0:
                be_reqs = 0
                interp = f"订阅方案 ({s['name']}) 为免费版（月费 0 {currency}），纯费用角度免费版始终更省；如需编程自动化或超出免费配额再考虑 API ({a['name']})"
            else:
                be_reqs = int(math.floor(sub_fee / cpr_raw))
                api_cur_cost = round(cpr_raw * n_req_cur, 2)
                if n_req_cur > 0:
                    if api_cur_cost < sub_fee:
                        cur_cmp = f"按当前月请求 {int(n_req_cur)} 次测算，API 约 {api_cur_cost:.2f} {currency}，比订阅省 {sub_fee - api_cur_cost:.2f} {currency}/月"
                    elif api_cur_cost > sub_fee:
                        cur_cmp = f"按当前月请求 {int(n_req_cur)} 次测算，订阅 ({sub_fee:.2f} {currency}) 比 API ({api_cur_cost:.2f} {currency}) 省 {api_cur_cost - sub_fee:.2f} {currency}/月"
                    else:
                        cur_cmp = f"按当前月请求 {int(n_req_cur)} 次测算，两者月费用基本持平（约 {sub_fee:.2f} {currency}）"
                else:
                    cur_cmp = "当前未设定月请求量（按单次理论 Token 成本测算平衡点）"
                interp = f"月请求量低于约 {be_reqs} 次时 API ({a['name']}) 更省钱，高于该频次且无需编程接口时订阅 ({s['name']}) 更划算；{cur_cmp}"
            breakeven_notes.append({
                "subscription_id": s["id"],
                "subscription_name": s["name"],
                "api_id": a["id"],
                "api_name": a["name"],
                "subscription_monthly_fee": sub_fee,
                "api_cost_per_request": a["cost_per_request"],
                "breakeven_monthly_requests": be_reqs,
                "interpretation": interp,
            })

    # Sensitivity analysis (strict budget check never lets unpriced None candidates win)
    raw_scenarios = data.get("sensitivity_scenarios") if isinstance(data.get("sensitivity_scenarios"), list) else []
    if not raw_scenarios:
        raw_scenarios = [
            {"id": "AUTO_S1", "name": "预算敏感（成本权重提升至 55%）", "weight_overrides": {"cost": 0.55, "quality": 0.20}},
            {"id": "AUTO_S2", "name": "质量优先（质量权重提升至 60%）", "weight_overrides": {"quality": 0.60, "cost": 0.10}},
        ]

    sensitivity_results: List[Dict[str, Any]] = []
    for sc in raw_scenarios:
        if not isinstance(sc, dict):
            continue
        overrides = sc.get("weight_overrides") if isinstance(sc.get("weight_overrides"), dict) else None
        max_cost = _to_float(sc.get("max_monthly_cost"))
        req_local = bool(sc.get("require_local"))

        sc_rows = []
        skipped_unpriced: List[str] = []
        for cand, base in zip([c for c in cands if isinstance(c, dict)], evaluated):
            if not base["eligible"]:
                continue
            if req_local and base["access_type"] != "open_weights_local":
                continue
            if max_cost is not None:
                if base["monthly_cost"] is None:
                    skipped_unpriced.append(base["id"])
                    continue
                if base["monthly_cost"] > max_cost:
                    continue
            sc_score = _weighted_score(cand.get("scores") or {}, criteria, overrides)
            sc_rows.append({"id": base["id"], "name": base["name"], "score": sc_score, "monthly_cost": base["monthly_cost"]})

        sc_rows.sort(key=lambda x: (-x["score"], x["monthly_cost"] if x["monthly_cost"] is not None else float("inf")))
        sc_top = sc_rows[0]["id"] if sc_rows else None
        sc_top_name = sc_rows[0]["name"] if sc_rows else None
        flipped = sc_top != baseline_top
        extra = f"（已排除成本未核实候选：{', '.join(skipped_unpriced)}）" if skipped_unpriced else ""
        if sc_top is None:
            reason = f"该约束下无满足条件的候选模型，需调整预算、部署方式或补充新候选{extra}"
        elif flipped:
            reason = f"主选由 {baseline_top} ({baseline_top_name}) 切换为 {sc_top} ({sc_top_name})，得分 {sc_rows[0]['score']}{extra}"
        else:
            reason = f"主选保持 {baseline_top} ({baseline_top_name}) 不变，得分 {sc_rows[0]['score']}{extra}"

        sensitivity_results.append({
            "id": _norm(sc.get("id")),
            "name": _norm(sc.get("name")),
            "baseline_top": baseline_top,
            "scenario_top": sc_top,
            "scenario_top_name": sc_top_name,
            "flipped": flipped,
            "reason": reason,
        })

    # Clean internal helper field before returning
    public_rankings = [{k: v for k, v in e.items() if k != "cost_per_request_raw"} for e in evaluated]

    return {
        "title": _norm(meta.get("title")),
        "as_of_date": _norm(meta.get("as_of_date")),
        "currency": currency,
        "baseline_top": baseline_top,
        "baseline_top_name": baseline_top_name,
        "eligible_count": len(eligible_sorted),
        "total_candidates": len(public_rankings),
        "rankings": public_rankings,
        "subtask_rankings": subtask_rankings if has_subtasks else None,
        "subscription_vs_api_breakeven": breakeven_notes,
        "sensitivity_analysis": sensitivity_results,
    }


def export_xlsx(data: Dict[str, Any], out_path: Path) -> None:
    import openpyxl
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    score_res = run_score(data)
    meta = data.get("meta") or {}
    profile = data.get("task_profile") or {}
    workload = profile.get("workload") or {}
    hcs = data.get("hard_constraints") or []
    criteria = data.get("scoring_criteria") or []
    cands = [c for c in (data.get("candidates") or []) if isinstance(c, dict)]
    routing = data.get("routing_strategy") or {}
    triggers = data.get("reevaluation_triggers") or []

    wb = openpyxl.Workbook()
    currency = _norm(meta.get("currency")).upper() or "USD"
    cur_fmt = "¥#,##0.00" if currency == "CNY" else "$#,##0.00"
    fx_rate = _to_float(meta.get("fx_rate_to_usd")) or 1.0

    navy_fill = PatternFill("solid", fgColor="0F172A")
    sub_fill = PatternFill("solid", fgColor="E2E8F0")
    zebra_fill = PatternFill("solid", fgColor="F8FAFC")
    pass_fill = PatternFill("solid", fgColor="DCFCE7")
    fail_fill = PatternFill("solid", fgColor="FEE2E2")
    input_fill = PatternFill("solid", fgColor="EFF6FF")

    title_font = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
    head_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    sec_font = Font(name="Calibri", size=11, bold=True, color="0F172A")
    body_font = Font(name="Calibri", size=10.5, color="1E293B")
    bold_font = Font(name="Calibri", size=10.5, bold=True, color="0F172A")

    thin = Side(style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    def style_header(ws, row_idx: int, col_count: int):
        for c in range(1, col_count + 1):
            cell = ws.cell(row_idx, c)
            cell.fill = navy_fill
            cell.font = head_font
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = border
        ws.row_dimensions[row_idx].height = 28

    def style_banner(ws, text: str, col_span: int):
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=col_span)
        c = ws.cell(1, 1, _xl_safe_text(text))
        c.fill = navy_fill
        c.font = title_font
        c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        ws.row_dimensions[1].height = 32

    # ------------------------------------------------------------------
    # Sheet 1: 1_任务画像与硬约束
    # ------------------------------------------------------------------
    ws1 = wb.active
    ws1.title = "1_任务画像与硬约束"
    style_banner(ws1, f"AI 模型选型决策工作簿 — {_clean_single_line(meta.get('title'))}", 4)

    ws1.cell(3, 1, "一、任务画像与核心工作负载参数（蓝色单元格为下游成本公式联动输入）").font = sec_font
    profile_rows = [
        ("分析基准日期", _xl_safe_text(_norm(meta.get("as_of_date"))), "选型模式", _xl_safe_text(_norm(meta.get("mode")))),
        ("任务类别", _xl_safe_text(_norm(meta.get("task_category"))), "使用角色", _xl_safe_text(_norm(profile.get("user_role")))),
        ("核心业务目标", _xl_safe_text(_norm(profile.get("business_goal"))), "部署/使用地区", _xl_safe_text(_norm(profile.get("region")))),
        ("输入/输出模态", _xl_safe_text(f"{', '.join(profile.get('input_modalities') or [])} -> {', '.join(profile.get('output_modalities') or [])}"), "数据敏感级别", _xl_safe_text(_norm(profile.get("data_sensitivity")))),
        ("部署偏好", _xl_safe_text(_norm(profile.get("deployment_preference"))), "计价币种 / 汇率", _xl_safe_text(f"{currency} (FX={fx_rate:g})")),
        ("月请求量（次）", _to_float(workload.get("monthly_requests")) or 0, "平均输入 Token", _to_float(workload.get("avg_input_tokens")) or 0),
        ("平均输出 Token", _to_float(workload.get("avg_output_tokens")) or 0, "Prompt Cache 命中率", _to_float(workload.get("prompt_cache_hit_rate")) or 0.0),
        ("批处理（Batch）占比", _to_float(workload.get("batch_ratio")) or 0.0, "可用单机显存（GB）", _to_float(workload.get("available_vram_gb")) or 0),
    ]
    for offset, (k1, v1, k2, v2) in enumerate(profile_rows, start=4):
        ws1.cell(offset, 1, k1).font = bold_font
        ws1.cell(offset, 2, v1).font = body_font
        ws1.cell(offset, 3, k2).font = bold_font
        ws1.cell(offset, 4, v2).font = body_font
        for col in range(1, 5):
            cell = ws1.cell(offset, col)
            cell.border = border
            cell.alignment = Alignment(vertical="center", wrap_text=True)
            if col in (1, 3):
                cell.fill = sub_fill
            elif offset >= 9:
                cell.fill = input_fill
        ws1.row_dimensions[offset].height = 24
    ws1.cell(9, 2).number_format = "#,##0"
    ws1.cell(9, 4).number_format = "#,##0"
    ws1.cell(10, 2).number_format = "#,##0"
    ws1.cell(10, 4).number_format = "0.0%"
    ws1.cell(11, 2).number_format = "0.0%"
    ws1.cell(11, 4).number_format = "0.0"

    ws1.cell(13, 1, "二、硬约束门控清单（不满足任一项即自动淘汰）").font = sec_font
    for c, h in enumerate(["约束ID", "硬约束名称", "约束类别", "可核验阈值"], start=1):
        ws1.cell(14, c, h)
    style_header(ws1, 14, 4)
    for idx, hc in enumerate(hcs, start=15):
        vals = [_xl_safe_text(_norm(hc.get("id"))), _xl_safe_text(_norm(hc.get("name"))), _xl_safe_text(_norm(hc.get("type"))), _xl_safe_text(_norm(hc.get("threshold")))]
        for c, v in enumerate(vals, start=1):
            cell = ws1.cell(idx, c, v)
            cell.font = body_font
            cell.border = border
            cell.alignment = Alignment(vertical="center", wrap_text=True)
            if idx % 2 == 1:
                cell.fill = zebra_fill
        ws1.row_dimensions[idx].height = 24

    for col, w in [(1, 24), (2, 38), (3, 24), (4, 38)]:
        ws1.column_dimensions[get_column_letter(col)].width = w
    ws1.freeze_panes = "A4"

    # ------------------------------------------------------------------
    # Sheet 2: 2_候选模型与证据核对
    # ------------------------------------------------------------------
    ws2 = wb.create_sheet("2_候选模型与证据核对")
    headers2 = [
        "候选ID", "模型/服务全称", "厂商", "具体版本", "状态", "接入形态",
        "上下文窗口", "许可证", "隐私与数据政策", "证据级别", "最近核对日期",
        "来源摘要", "硬约束状态", "不通过原因/风险提示"
    ]
    style_banner(ws2, "候选模型动态规格与证据来源核对表", len(headers2))
    for c, h in enumerate(headers2, start=1):
        ws2.cell(3, c, h)
    style_header(ws2, 3, len(headers2))

    eval_map = {r["id"]: r for r in score_res["rankings"]}
    for r_idx, cand in enumerate(cands, start=4):
        mid = _norm(cand.get("id"))
        ev_r = eval_map.get(mid, {})
        srcs = cand.get("sources") if isinstance(cand.get("sources"), list) else []
        vdates = [s.get("verified_at") for s in srcs if isinstance(s, dict) and s.get("verified_at")]
        latest_v = max(vdates) if vdates else "待核实"
        src_txt = "; ".join(_norm(s.get("label")) for s in srcs if isinstance(s, dict)) or "未提供来源"
        hc_txt = "PASS" if ev_r.get("eligible") else "ELIMINATED"
        fail_txt = "; ".join(ev_r.get("failed_constraints") or []) or "—"

        ctx_num = _to_float(cand.get("context_window"))
        vals = [
            _xl_safe_text(mid), _xl_safe_text(_norm(cand.get("name"))), _xl_safe_text(_norm(cand.get("provider"))),
            _xl_safe_text(_norm(cand.get("version"))), _xl_safe_text(_norm(cand.get("status"))),
            _xl_safe_text(ACCESS_TYPE_LABELS.get(_norm(cand.get("access_type")).lower(), _norm(cand.get("access_type")))),
            ctx_num if ctx_num is not None else "—", _xl_safe_text(_norm(cand.get("license"))),
            _xl_safe_text(_norm(cand.get("privacy_policy"))),
            _xl_safe_text(EVIDENCE_LEVELS.get(_norm(cand.get("evidence_level")).lower(), _norm(cand.get("evidence_level")))),
            _xl_safe_text(latest_v), _xl_safe_text(src_txt), hc_txt, _xl_safe_text(fail_txt)
        ]
        for c, v in enumerate(vals, start=1):
            cell = ws2.cell(r_idx, c, v)
            cell.font = body_font
            cell.border = border
            cell.alignment = Alignment(vertical="center", wrap_text=True)
            if c == 13:
                cell.fill = pass_fill if hc_txt == "PASS" else fail_fill
                cell.font = bold_font
                cell.alignment = Alignment(horizontal="center", vertical="center")
            elif r_idx % 2 == 1:
                cell.fill = zebra_fill
        if isinstance(vals[6], (int, float)):
            ws2.cell(r_idx, 7).number_format = "#,##0"
        ws2.row_dimensions[r_idx].height = 34

    for col, w in enumerate([10, 26, 14, 20, 11, 18, 13, 18, 28, 16, 13, 28, 13, 28], start=1):
        ws2.column_dimensions[get_column_letter(col)].width = w
    ws2.freeze_panes = "C4"

    # ------------------------------------------------------------------
    # Sheet 3: 3_加权评分矩阵 (Dynamic SUMPRODUCT + IF + RANK formulas)
    # ------------------------------------------------------------------
    ws3 = wb.create_sheet("3_加权评分矩阵")
    num_crit = len(criteria)
    col_raw = 3 + num_crit
    col_gate = col_raw + 1
    col_eff = col_gate + 1
    col_rank = col_eff + 1
    style_banner(ws3, "同口径加权评分矩阵（全动态 Excel 公式联动）", col_rank)

    ws3.cell(3, 1, "候选ID")
    ws3.cell(3, 2, "模型/服务全称")
    for ci, cr in enumerate(criteria, start=3):
        ws3.cell(3, ci, _xl_safe_text(_norm(cr.get("name")) or _norm(cr.get("id"))))
    ws3.cell(3, col_raw, "原始加权分")
    ws3.cell(3, col_gate, "硬约束门控")
    ws3.cell(3, col_eff, "有效综合分")
    ws3.cell(3, col_rank, "综合排名")
    style_header(ws3, 3, col_rank)

    ws3.cell(4, 1, "权重")
    ws3.cell(4, 2, "维度权重（自动归一化）")
    first_c_ltr = get_column_letter(3)
    last_c_ltr = get_column_letter(2 + num_crit)
    for ci, cr in enumerate(criteria, start=3):
        c_cell = ws3.cell(4, ci, _to_float(cr.get("weight")) or 0.0)
        c_cell.number_format = "0.0%"
        c_cell.fill = input_fill
    ws3.cell(4, col_raw, f"=SUM({first_c_ltr}4:{last_c_ltr}4)").number_format = "0.0%"
    ws3.cell(4, col_gate, "联动Sheet2")
    ws3.cell(4, col_eff, "淘汰记0")
    ws3.cell(4, col_rank, "仅排通过项")
    for c in range(1, col_rank + 1):
        cell = ws3.cell(4, c)
        cell.font = bold_font
        cell.border = border
        cell.alignment = Alignment(horizontal="center", vertical="center")
        if c not in range(3, 3 + num_crit):
            cell.fill = sub_fill
    ws3.row_dimensions[4].height = 24

    first_cand_row = 5
    last_cand_row = first_cand_row + len(cands) - 1
    eff_ltr = get_column_letter(col_eff)
    gate_ltr = get_column_letter(col_gate)
    raw_ltr = get_column_letter(col_raw)
    rank_ltr = get_column_letter(col_rank)

    for idx, cand in enumerate(cands):
        r = first_cand_row + idx
        s2_row = 4 + idx
        ws3.cell(r, 1, f"='2_候选模型与证据核对'!A{s2_row}")
        ws3.cell(r, 2, f"='2_候选模型与证据核对'!B{s2_row}")
        sc_map = cand.get("scores") if isinstance(cand.get("scores"), dict) else {}
        for ci, cr in enumerate(criteria, start=3):
            cid = _norm(cr.get("id"))
            val = _to_float(sc_map.get(cid))
            cell = ws3.cell(r, ci, val if val is not None else 0.0)
            cell.number_format = "0.0"
        ws3.cell(r, col_raw, f"=IF(SUM(${first_c_ltr}$4:${last_c_ltr}$4)>0,SUMPRODUCT({first_c_ltr}{r}:{last_c_ltr}{r},${first_c_ltr}$4:${last_c_ltr}$4)/SUM(${first_c_ltr}$4:${last_c_ltr}$4),0)")
        ws3.cell(r, col_raw).number_format = "0.00"
        ws3.cell(r, col_gate, f"='2_候选模型与证据核对'!M{s2_row}")
        ws3.cell(r, col_eff, f'=IF({gate_ltr}{r}="PASS",{raw_ltr}{r},0)')
        ws3.cell(r, col_eff).number_format = "0.00"
        ws3.cell(r, col_rank, f'=IF({gate_ltr}{r}="PASS",RANK({eff_ltr}{r},${eff_ltr}${first_cand_row}:${eff_ltr}${last_cand_row},0),"淘汰")')

        for c in range(1, col_rank + 1):
            cell = ws3.cell(r, c)
            cell.font = bold_font if c in (col_eff, col_rank) else body_font
            cell.border = border
            cell.alignment = Alignment(horizontal="left" if c == 2 else "center", vertical="center")
            if r % 2 == 1:
                cell.fill = zebra_fill
        ws3.row_dimensions[r].height = 24

    ws3.column_dimensions["A"].width = 10
    ws3.column_dimensions["B"].width = 28
    for c in range(3, col_rank + 1):
        ws3.column_dimensions[get_column_letter(c)].width = 16
    ws3.freeze_panes = "C5"

    # ------------------------------------------------------------------
    # Sheet 4: 4_成本与部署测算 (Synced FX, VRAM helper & Sheet 1 inputs)
    # ------------------------------------------------------------------
    ws4 = wb.create_sheet("4_成本与部署测算")
    headers4 = [
        "候选ID", "模型/服务全称", "接入形态", "输入单价(/1M)", "缓存单价(/1M)", "输出单价(/1M)",
        "批处理折后系数", "订阅月费", "GPU时租/折旧", "月GPU小时数", "参数量(B)", "量化字节",
        "估算显存(GB)", "选型级月成本", "单次请求估算成本"
    ]
    style_banner(ws4, f"选型级成本与本地显存测算表（联动 Sheet1 工作负载，已折算为基准币种：{currency}）", len(headers4))
    for c, h in enumerate(headers4, start=1):
        ws4.cell(3, c, h)
    style_header(ws4, 3, len(headers4))

    for idx, cand in enumerate(cands):
        r = 4 + idx
        s2_row = 4 + idx
        pricing = cand.get("pricing") if isinstance(cand.get("pricing"), dict) else {}
        lhw = cand.get("local_hardware") if isinstance(cand.get("local_hardware"), dict) else {}
        atype = _norm(cand.get("access_type")).lower()
        cand_cur = _norm(pricing.get("currency")).upper() or currency
        fx_m = _fx_multiplier(cand_cur, currency, fx_rate)

        p_in = (_to_float(pricing.get("input_per_1m")) or 0.0) * fx_m
        p_cache_raw = _to_float(pricing.get("cached_input_per_1m"))
        p_cache = (p_cache_raw * fx_m) if p_cache_raw is not None else p_in
        p_out = (_to_float(pricing.get("output_per_1m")) or 0.0) * fx_m
        b_disc = _to_float(pricing.get("batch_discount"))
        if b_disc is None or not (0.0 < b_disc <= 1.0):
            b_disc = 1.0
        sub_fee = (_to_float(pricing.get("monthly_subscription_fee")) or 0.0) * fx_m
        gpu_rate = (_to_float(pricing.get("gpu_hourly_rate")) or 0.0) * fx_m
        gpu_hrs = _to_float(pricing.get("estimated_gpu_hours_per_month")) or 0.0
        params_b = _to_float(lhw.get("params_billion")) or 0.0
        q_bytes = _quant_bytes_per_param(lhw.get("quant_bits")) if params_b > 0 else 0.0
        kv_f = _safe_kv_factor(lhw)

        ws4.cell(r, 1, f"='2_候选模型与证据核对'!A{s2_row}")
        ws4.cell(r, 2, f"='2_候选模型与证据核对'!B{s2_row}")
        ws4.cell(r, 3, _xl_safe_text(atype))
        ws4.cell(r, 4, round(p_in, 6)).number_format = cur_fmt
        ws4.cell(r, 5, round(p_cache, 6)).number_format = cur_fmt
        ws4.cell(r, 6, round(p_out, 6)).number_format = cur_fmt
        ws4.cell(r, 7, b_disc).number_format = "0.00"
        ws4.cell(r, 8, round(sub_fee, 2)).number_format = cur_fmt
        ws4.cell(r, 9, round(gpu_rate, 4)).number_format = cur_fmt
        ws4.cell(r, 10, gpu_hrs).number_format = "#,##0"
        ws4.cell(r, 11, params_b).number_format = "0.0"
        ws4.cell(r, 12, q_bytes).number_format = "0.0000"
        ws4.cell(r, 13, f"=IF(K{r}>0,ROUND(K{r}*L{r}*{kv_f},2),0)").number_format = "0.00"
        ws4.cell(
            r, 14,
            f'=IF(C{r}="consumer_subscription",H{r},'
            f'IF(C{r}="open_weights_local",I{r}*J{r},'
            f'(((\'1_任务画像与硬约束\'!$B$9*\'1_任务画像与硬约束\'!$D$9*(1-\'1_任务画像与硬约束\'!$D$10))/1000000)*D{r}'
            f'+((\'1_任务画像与硬约束\'!$B$9*\'1_任务画像与硬约束\'!$D$9*\'1_任务画像与硬约束\'!$D$10)/1000000)*E{r}'
            f'+((\'1_任务画像与硬约束\'!$B$9*\'1_任务画像与硬约束\'!$B$10)/1000000)*F{r})'
            f'*(1-\'1_任务画像与硬约束\'!$B$11+\'1_任务画像与硬约束\'!$B$11*G{r})))'
        ).number_format = cur_fmt
        ws4.cell(
            r, 15,
            f'=IF(AND(\'1_任务画像与硬约束\'!$B$9>0,C{r}<>"consumer_subscription"),N{r}/\'1_任务画像与硬约束\'!$B$9,0)'
        ).number_format = "0.00000"

        for c in range(1, len(headers4) + 1):
            cell = ws4.cell(r, c)
            cell.font = bold_font if c in (13, 14) else body_font
            cell.border = border
            cell.alignment = Alignment(horizontal="left" if c == 2 else "center", vertical="center")
            if r % 2 == 1:
                cell.fill = zebra_fill
        ws4.row_dimensions[r].height = 24

    for col, w in enumerate([10, 26, 20, 14, 14, 14, 14, 12, 13, 12, 11, 10, 13, 15, 16], start=1):
        ws4.column_dimensions[get_column_letter(col)].width = w
    ws4.freeze_panes = "C4"

    # ------------------------------------------------------------------
    # Sheet 5: 5_决策与敏感性分析 (Dynamic INDEX/MATCH for baseline top)
    # ------------------------------------------------------------------
    ws5 = wb.create_sheet("5_决策与敏感性分析")
    style_banner(ws5, "最终选型建议、约束敏感性翻转与复测触发条件", 5)

    ws5.cell(3, 1, "一、基准选型结论摘要（主选与计数实时联动 Sheet2/Sheet3）").font = sec_font
    top_formula = (
        f'=IF(B5=0,"无合格候选（全部未通过硬约束，严禁强推）",'
        f'IFERROR(INDEX(\'3_加权评分矩阵\'!B{first_cand_row}:B{last_cand_row},'
        f'MATCH(1,\'3_加权评分矩阵\'!{rank_ltr}{first_cand_row}:{rank_ltr}{last_cand_row},0)),"无合格候选"))'
    )
    if score_res["eligible_count"] == 0:
        routing_text = "当前无候选通过硬约束，原路由规则已暂停；请先放宽硬件/预算/部署约束或补充新候选。"
    else:
        routing_text = "; ".join(routing.get("rules") or ["主选满足核心任务；备选用于限流或故障降级"])

    summary_rows = [
        ("当前基准主选（动态）", top_formula),
        ("通过硬约束候选数", f'=COUNTIF(\'2_候选模型与证据核对\'!M4:M{3 + len(cands)},"PASS")'),
        ("淘汰候选数", f'=COUNTIF(\'2_候选模型与证据核对\'!M4:M{3 + len(cands)},"ELIMINATED")'),
        ("多模型路由模式", _xl_safe_text(_norm(routing.get("pattern")) or "single_model")),
        ("路由/降级规则", _xl_safe_text(routing_text)),
    ]
    for offset, (k, v) in enumerate(summary_rows, start=4):
        ws5.cell(offset, 1, k).font = bold_font
        ws5.cell(offset, 1).fill = sub_fill
        ws5.cell(offset, 1).border = border
        ws5.merge_cells(start_row=offset, start_column=2, end_row=offset, end_column=5)
        vc = ws5.cell(offset, 2, v)
        vc.font = bold_font if offset == 4 else body_font
        vc.alignment = Alignment(vertical="center", wrap_text=True)
        for c in range(2, 6):
            ws5.cell(offset, c).border = border
        ws5.row_dimensions[offset].height = 26

    ws5.cell(10, 1, "二、约束变化敏感性分析（导出快照；若修改 Sheet3 权重请重跑 score 更新）").font = sec_font
    for c, h in enumerate(["场景ID", "约束变化场景", "基准主选", "变化后主选", "是否翻转与原因说明"], start=1):
        ws5.cell(11, c, h)
    style_header(ws5, 11, 5)

    cur_r = 12
    for item in score_res["sensitivity_analysis"]:
        vals = [
            _xl_safe_text(item["id"]),
            _xl_safe_text(item["name"]),
            _xl_safe_text(item["baseline_top"] or "无"),
            _xl_safe_text(item["scenario_top"] or "无"),
            _xl_safe_text(f"[{'翻转' if item['flipped'] else '维持'}] {item['reason']}"),
        ]
        for c, v in enumerate(vals, start=1):
            cell = ws5.cell(cur_r, c, v)
            cell.font = body_font
            cell.border = border
            cell.alignment = Alignment(vertical="center", wrap_text=True)
            if c == 5 and item["flipped"]:
                cell.fill = fail_fill
        ws5.row_dimensions[cur_r].height = 28
        cur_r += 1

    cur_r += 1
    ws5.cell(cur_r, 1, "三、重新评估与复测触发条件").font = sec_font
    cur_r += 1
    for t_idx, trig in enumerate(triggers, start=1):
        ws5.cell(cur_r, 1, f"T{t_idx}").font = bold_font
        ws5.cell(cur_r, 1).fill = sub_fill
        ws5.cell(cur_r, 1).border = border
        ws5.merge_cells(start_row=cur_r, start_column=2, end_row=cur_r, end_column=5)
        tc = ws5.cell(cur_r, 2, _xl_safe_text(_norm(trig)))
        tc.font = body_font
        tc.alignment = Alignment(vertical="center", wrap_text=True)
        for c in range(2, 6):
            ws5.cell(cur_r, c).border = border
        ws5.row_dimensions[cur_r].height = 24
        cur_r += 1

    for col, w in [(1, 22), (2, 32), (3, 16), (4, 16), (5, 48)]:
        ws5.column_dimensions[get_column_letter(col)].width = w
    ws5.freeze_panes = "A4"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(str(out_path))


def render_evaluation_plan_md(data: Dict[str, Any]) -> str:
    meta = data.get("meta") or {}
    profile = data.get("task_profile") or {}
    eplan = data.get("evaluation_plan") or {}
    cands = [c for c in (data.get("candidates") or []) if isinstance(c, dict)]
    score_res = run_score(data)

    lines = [
        f"# 任务级模型评测方案：{_clean_single_line(meta.get('title'))}",
        "",
        f"- **基准日期**：{_clean_single_line(meta.get('as_of_date'))}",
        f"- **实测状态**：{'已具备授权凭据（可执行实测）' if meta.get('has_live_credentials') else '当前未提供 API 凭据/运行环境（仅交付评测设计与可执行样例，未声称实测）'}",
        f"- **业务目标**：{_clean_single_line(profile.get('business_goal'))}",
        f"- **评测目标**：{_clean_single_line(eplan.get('objective')) or '在同条件下验证候选模型在真实业务样本上的准确率、稳定性与延迟'}",
        f"- **统一测试条件**：{_clean_single_line(eplan.get('test_conditions')) or '统一系统提示词、temperature=0、同批次脱敏样本、同区域网络'}",
        "",
        "## 1. 参测候选范围（仅含通过硬约束候选）",
        "",
        "| 候选ID | 模型/服务 | 具体版本 | 接入形态 | 当前证据级别 |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    eval_map = {r["id"]: r for r in score_res["rankings"]}
    eligible_rows = 0
    for c in cands:
        mid = _norm(c.get("id"))
        if eval_map.get(mid, {}).get("eligible"):
            eligible_rows += 1
            lines.append(
                f"| {_md_esc(mid)} | {_md_esc(c.get('name'))} | {_md_esc(c.get('version'))} | "
                f"{_md_esc(ACCESS_TYPE_LABELS.get(_norm(c.get('access_type')).lower(), c.get('access_type')))} | "
                f"{_md_esc(EVIDENCE_LEVELS.get(_norm(c.get('evidence_level')).lower(), c.get('evidence_level')))} |"
            )
    if eligible_rows == 0:
        lines.append("| — | 当前无候选通过硬约束，请先放宽约束或补充新候选后再启动评测 | — | — | — |")

    lines.extend(["", "## 2. 评测样本桶设计", "", "| 样例类别 | 建议样本数 | 测试重点 |", "| :--- | :---: | :--- |"])
    for b in (eplan.get("sample_buckets") or []):
        if isinstance(b, dict):
            lines.append(f"| {_md_esc(b.get('category'))} | {_md_esc(b.get('count'))} | {_md_esc(b.get('focus'))} |")

    examples = eplan.get("sample_examples") or []
    sec_num = 3
    if examples:
        lines.extend(["", f"## {sec_num}. 可直接运行的小样例与评分 Rubric", ""])
        for i, ex in enumerate(examples, start=1):
            if isinstance(ex, dict):
                lines.append(f"- **样例 {i}（{_clean_single_line(ex.get('category') or '代表性样例')}）**：输入：`{_clean_single_line(ex.get('input'))}`；预期/Rubric：{_clean_single_line(ex.get('expected_rubric'))}")
        sec_num += 1

    lines.extend(["", f"## {sec_num}. 上线通过门槛（Pass Thresholds）", ""])
    for idx, th in enumerate(eplan.get("pass_thresholds") or [], start=1):
        lines.append(f"{idx}. {_clean_single_line(th)}")
    sec_num += 1

    lines.extend([
        "",
        f"## {sec_num}. 安全执行提醒",
        "",
        "- 请通过本地环境变量（如 `OPENAI_API_KEY`、`ANTHROPIC_API_KEY`、`GEMINI_API_KEY` 等）或企业密钥管理服务注入凭据，切勿在对话或代码仓库中明文粘贴密钥。",
        "- 不同 `test_protocol_id`（提示词、样本集、温度或区域不同）测得的结果不可直接合并排名。",
        "",
    ])
    return "\n".join(lines)


def render_decision_record_md(data: Dict[str, Any]) -> str:
    meta = data.get("meta") or {}
    profile = data.get("task_profile") or {}
    routing = data.get("routing_strategy") or {}
    score_res = run_score(data)
    currency = score_res["currency"]

    lines = [
        f"# AI 模型选型决策记录（ADR）：{_clean_single_line(meta.get('title'))}",
        "",
        f"- **决策日期**：{_clean_single_line(meta.get('as_of_date'))}",
        f"- **选型模式**：{_clean_single_line(meta.get('mode'))} / {_clean_single_line(meta.get('task_category'))}",
        f"- **核心业务目标**：{_clean_single_line(profile.get('business_goal'))}",
        f"- **基准主选**：{score_res['baseline_top'] or '无合格候选'}（{score_res['baseline_top_name'] or '全部候选未通过硬约束'}）",
        "",
    ]

    sec = 1
    lines.extend([
        f"## {sec}. 候选综合对比与淘汰结果",
        "",
        f"| 排名 | 候选ID | 模型/服务 | 证据级别 | 硬约束 | 加权分 | 估算月成本({currency}) | 显存估算(GB) |",
        "| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: |",
    ])
    sorted_rankings = sorted(
        score_res["rankings"],
        key=lambda r: (0 if r["eligible"] else 1, r["rank"] if r["rank"] is not None else 9999),
    )
    for r in sorted_rankings:
        rk = str(r["rank"]) if r["rank"] is not None else "淘汰"
        mc = f"{r['monthly_cost']:.2f}" if r["monthly_cost"] is not None else "待核实"
        vr = f"{r['estimated_vram_gb']:.1f}" if r["estimated_vram_gb"] is not None else "—"
        hc_str = "通过" if r["eligible"] else "淘汰：" + "; ".join(r["failed_constraints"])
        lines.append(
            f"| {rk} | {_md_esc(r['id'])} | {_md_esc(r['name'])} | "
            f"{_md_esc(EVIDENCE_LEVELS.get(r['evidence_level'].lower(), r['evidence_level']))} | "
            f"{_md_esc(hc_str)} | {r['weighted_score']:.2f} | {mc} | {vr} |"
        )
    sec += 1

    if score_res.get("subtask_rankings"):
        lines.extend(["", f"## {sec}. 多任务分组推荐汇总（Multi-Model Combo）", "", "| 子任务 | 主选模型 | 备选模型 | 主选估算月成本 |", "| :--- | :--- | :--- | :---: |"])
        for st_name, info in score_res["subtask_rankings"].items():
            mc = f"{info['top_monthly_cost']:.2f} {currency}" if info["top_monthly_cost"] is not None else "待核实"
            lines.append(f"| {_md_esc(st_name)} | {_md_esc(info['top_id'] or '无')} {_md_esc(info['top_name'] or '')} | {_md_esc(info['backup_id'] or '—')} | {mc} |")
        sec += 1

    if score_res["subscription_vs_api_breakeven"]:
        lines.extend(["", f"## {sec}. 个人订阅 vs API 按量盈亏平衡分析", ""])
        for b in score_res["subscription_vs_api_breakeven"]:
            lines.append(f"- **{_clean_single_line(b['subscription_name'])} vs {_clean_single_line(b['api_name'])}**：{_clean_single_line(b['interpretation'])}。")
        sec += 1

    lines.extend(["", f"## {sec}. 约束变化敏感性分析", "", "| 场景 | 基准主选 | 变化后主选 | 是否翻转与原因 |", "| :--- | :--- | :--- | :--- |"])
    for s in score_res["sensitivity_analysis"]:
        lines.append(
            f"| {_md_esc(s['name'])} | {_md_esc(s['baseline_top'] or '无')} | "
            f"{_md_esc(s['scenario_top'] or '无')} | {'[翻转] ' if s['flipped'] else '[维持] '}{_md_esc(s['reason'])} |"
        )
    sec += 1

    if routing.get("rules"):
        lines.extend(["", f"## {sec}. 多模型路由与降级策略", ""])
        if score_res["eligible_count"] == 0:
            lines.append("- **暂停执行提醒**：当前无候选通过硬约束，原路由规则不可直接上线，请先调整约束或补充合规候选。")
        else:
            for rule in routing.get("rules"):
                lines.append(f"- {_clean_single_line(rule)}")
        sec += 1

    triggers = data.get("reevaluation_triggers") or []
    if triggers:
        lines.extend(["", f"## {sec}. 重新评估与复测触发条件", ""])
        for idx, t in enumerate(triggers, start=1):
            lines.append(f"{idx}. {_clean_single_line(t)}")

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="AI Model Comparison & Selection Engine (S011)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_aud = sub.add_parser("audit", help="Audit selection-data.json evidence, freshness, and hard-constraint hygiene")
    p_aud.add_argument("--input", required=True)
    p_aud.add_argument("--output")

    p_sc = sub.add_parser("score", help="Run hard-constraint filtering, weighted ranking, cost & sensitivity analysis")
    p_sc.add_argument("--input", required=True)
    p_sc.add_argument("--output")

    p_xl = sub.add_parser("export-xlsx", help="Export 5-sheet dynamic-formula Excel workbook")
    p_xl.add_argument("--input", required=True)
    p_xl.add_argument("--output", required=True)

    p_md = sub.add_parser("export-md", help="Export evaluation-plan.md and/or decision-record.md")
    p_md.add_argument("--input", required=True)
    p_md.add_argument("--eval-plan", help="Output evaluation-plan.md path")
    p_md.add_argument("--adr", help="Output decision-record.md path")

    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))

    if args.cmd == "audit":
        res = run_audit(data)
        txt = json.dumps(res, ensure_ascii=False, indent=2)
        if args.output:
            Path(args.output).write_text(txt, encoding="utf-8")
        else:
            print(txt)
        return 0 if res["status"] == "ok" else 1

    if args.cmd == "score":
        aud = run_audit(data)
        if aud["status"] != "ok":
            print(json.dumps(aud, ensure_ascii=False, indent=2), file=sys.stderr)
            return 1
        res = run_score(data)
        txt = json.dumps(res, ensure_ascii=False, indent=2)
        if args.output:
            Path(args.output).write_text(txt, encoding="utf-8")
        else:
            print(txt)
        return 0

    if args.cmd == "export-xlsx":
        aud = run_audit(data)
        if aud["status"] != "ok":
            print(json.dumps(aud, ensure_ascii=False, indent=2), file=sys.stderr)
            return 1
        export_xlsx(data, Path(args.output))
        print(json.dumps({"status": "exported_xlsx", "output": args.output, "audit": aud}, ensure_ascii=False, indent=2))
        return 0

    if args.cmd == "export-md":
        if not (args.eval_plan or args.adr):
            print("export-md 至少需要指定 --eval-plan 或 --adr 之一", file=sys.stderr)
            return 2
        aud = run_audit(data)
        if aud["status"] != "ok":
            print(json.dumps(aud, ensure_ascii=False, indent=2), file=sys.stderr)
            return 1
        if args.eval_plan:
            Path(args.eval_plan).parent.mkdir(parents=True, exist_ok=True)
            Path(args.eval_plan).write_text(render_evaluation_plan_md(data), encoding="utf-8")
        if args.adr:
            Path(args.adr).parent.mkdir(parents=True, exist_ok=True)
            Path(args.adr).write_text(render_decision_record_md(data), encoding="utf-8")
        print(json.dumps({"status": "exported_md", "eval_plan": args.eval_plan, "adr": args.adr, "audit": aud}, ensure_ascii=False, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
