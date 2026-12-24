#!/usr/bin/env python3
"""Deterministic AI Application Cost Calculator (S014, pure stdlib).

Important boundary:
  This engine performs deterministic arithmetic, FX conversion, free-quota
  deduction, retry amplification, bucket rollups, scenario scaling, and
  API vs local GPU breakeven. Missing prices or volumes are explicitly
  tracked in `incomplete_items` and NEVER silently treated as zero to fabricate
  a complete total. Outputs are budget estimates, not official vendor quotes.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple


VALID_WORK_MODES = {"estimate", "compare", "audit", "partial"}
VALID_BUCKETS = {"one_time", "fixed_monthly", "variable", "optional_ops"}
VALID_EVIDENCE = {"verified", "user_provided", "assumed", "missing"}
DISCLAIMER = "本结果为基于输入参数与假设的成本估算，不等于正式供应商报价或真实账单。"


def _norm(val: Any) -> str:
    return str(val or "").strip()


def _is_num(val: Any) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def _fx_rate(currency: str, target: str, fx_rates: Dict[str, Any]) -> Optional[float]:
    cur = currency.upper()
    tgt = target.upper()
    if cur == tgt:
        return 1.0
    if cur in fx_rates and _is_num(fx_rates[cur]) and float(fx_rates[cur]) > 0:
        return float(fx_rates[cur])
    return None


def _calc_bucket_totals(
    line_items: List[Dict[str, Any]],
    base_tasks: float,
    attempt_mult: float,
    target_currency: str,
    fx_rates: Dict[str, Any],
    vol_mult: float,
    errors: List[str],
    warnings: List[str],
    record_issues: bool = False,
) -> Tuple[Dict[str, float], List[Dict[str, Any]], List[str]]:
    buckets = {"one_time": 0.0, "fixed_monthly": 0.0, "variable": 0.0, "optional_ops": 0.0}
    details: List[Dict[str, Any]] = []
    incomplete: List[str] = []

    for idx, item in enumerate(line_items, start=1):
        iid = _norm(item.get("id")) or f"L{idx}"
        name = _norm(item.get("name")) or iid
        bucket = _norm(item.get("bucket")).lower()
        evidence = _norm(item.get("evidence")).lower() or "assumed"
        included = item.get("included_in_plan") is True
        cur = (_norm(item.get("currency")) or target_currency).upper()
        unit_price = item.get("unit_price")
        qty_per_task = item.get("qty_per_task")
        monthly_qty = item.get("monthly_qty")
        free_quota = item.get("free_quota_per_month")
        discount = item.get("discount_factor")

        if record_issues:
            if bucket not in VALID_BUCKETS:
                errors.append(f"line_items[{idx}] ({iid}) bucket='{bucket}' 非法，应为 {', '.join(sorted(VALID_BUCKETS))}")
                continue
            if evidence not in VALID_EVIDENCE:
                warnings.append(f"line_items[{idx}] ({iid}) evidence='{evidence}' 不在常规枚举中")
            if evidence == "verified" and (not _norm(item.get("source_url")) or not _norm(item.get("price_date"))):
                warnings.append(f"line_items[{idx}] ({iid}) 标记为 verified，建议补充 source_url 与 price_date")
            if free_quota is not None and (not _is_num(free_quota) or float(free_quota) < 0):
                errors.append(f"line_items[{idx}] ({iid}) free_quota_per_month 必须为非负数")
                continue
            if bucket != "variable" and free_quota is not None and _is_num(free_quota) and float(free_quota) > 0:
                warnings.append(f"line_items[{idx}] ({iid}) 为 {bucket} 桶，free_quota_per_month 仅对 variable 桶生效，已忽略")
            if discount is not None and (not _is_num(discount) or float(discount) <= 0):
                errors.append(f"line_items[{idx}] ({iid}) discount_factor 必须大于 0")
                continue
        elif bucket not in VALID_BUCKETS:
            continue

        free_q = float(free_quota) if (_is_num(free_quota) and float(free_quota) >= 0) else 0.0
        disc = float(discount) if (_is_num(discount) and float(discount) > 0) else 1.0

        if included:
            details.append({
                "id": iid,
                "name": name,
                "bucket": bucket,
                "status": "included_in_plan",
                "converted_cost": 0.0,
                "billable_qty": 0.0,
            })
            continue

        if evidence == "missing" or unit_price is None:
            incomplete.append(f"{iid}({name}): 缺少单价")
            details.append({
                "id": iid,
                "name": name,
                "bucket": bucket,
                "status": "missing_price",
                "converted_cost": None,
                "billable_qty": None,
            })
            continue

        if not _is_num(unit_price) or float(unit_price) < 0:
            if record_issues:
                errors.append(f"line_items[{idx}] ({iid}) unit_price 必须为非负数")
            continue

        rate = _fx_rate(cur, target_currency, fx_rates)
        if rate is None:
            if record_issues:
                errors.append(f"line_items[{idx}] ({iid}) 币种 {cur} 缺少换算至 {target_currency} 的汇率（fx_rates）")
            incomplete.append(f"{iid}({name}): 缺少 {cur}->{target_currency} 汇率")
            continue

        raw_qty: Optional[float] = None
        if bucket == "variable":
            if qty_per_task is not None:
                if not _is_num(qty_per_task) or float(qty_per_task) < 0:
                    if record_issues:
                        errors.append(f"line_items[{idx}] ({iid}) qty_per_task 必须为非负数")
                    continue
                raw_qty = float(qty_per_task) * base_tasks * vol_mult * attempt_mult
            elif monthly_qty is not None:
                if not _is_num(monthly_qty) or float(monthly_qty) < 0:
                    if record_issues:
                        errors.append(f"line_items[{idx}] ({iid}) monthly_qty 必须为非负数")
                    continue
                raw_qty = float(monthly_qty) * vol_mult
            else:
                incomplete.append(f"{iid}({name}): 缺少 qty_per_task 或 monthly_qty")
        else:
            if monthly_qty is not None:
                if not _is_num(monthly_qty) or float(monthly_qty) < 0:
                    if record_issues:
                        errors.append(f"line_items[{idx}] ({iid}) monthly_qty 必须为非负数")
                    continue
                raw_qty = float(monthly_qty)
            elif qty_per_task is not None and _is_num(qty_per_task) and float(qty_per_task) >= 0:
                raw_qty = float(qty_per_task)
            else:
                incomplete.append(f"{iid}({name}): 缺少用量 monthly_qty")

        if raw_qty is None:
            details.append({
                "id": iid,
                "name": name,
                "bucket": bucket,
                "status": "missing_qty",
                "converted_cost": None,
                "billable_qty": None,
            })
            continue

        billable_qty = max(0.0, raw_qty - free_q) if bucket == "variable" else raw_qty
        cost_orig = billable_qty * float(unit_price) * disc
        cost_tgt = cost_orig * rate
        buckets[bucket] += cost_tgt
        details.append({
            "id": iid,
            "name": name,
            "bucket": bucket,
            "currency": cur,
            "unit_price": float(unit_price),
            "raw_qty": round(raw_qty, 6),
            "free_quota_deducted": round(min(raw_qty, free_q), 6) if bucket == "variable" else 0.0,
            "billable_qty": round(billable_qty, 6),
            "discount_factor": disc,
            "fx_rate": rate,
            "converted_cost": round(cost_tgt, 6),
            "evidence": evidence,
            "status": "ok",
        })

    return buckets, details, incomplete


def calculate_cost_model(data: Any) -> Dict[str, Any]:
    if not isinstance(data, dict):
        return {
            "status": "invalid",
            "errors": ["顶层 JSON 必须是对象（object）"],
            "warnings": [],
            "disclaimer": DISCLAIMER,
        }

    errors: List[str] = []
    warnings: List[str] = []

    def expect_dict(key: str) -> Dict[str, Any]:
        val = data.get(key)
        if val is None:
            return {}
        if not isinstance(val, dict):
            errors.append(f"字段 {key} 必须是对象（object）")
            return {}
        return val

    def expect_list(key: str) -> List[Any]:
        val = data.get(key)
        if val is None:
            return []
        if not isinstance(val, list):
            errors.append(f"字段 {key} 必须是数组（array）")
            return []
        return val

    meta = expect_dict("meta")
    usage = expect_dict("usage")
    scenarios_cfg = expect_dict("scenarios")
    raw_items = expect_list("line_items")
    gpu_cmp = expect_dict("local_gpu_comparison")
    comm = expect_dict("commercial")

    if not _norm(meta.get("title")):
        errors.append("缺少必填字段 meta.title")

    wmode = _norm(meta.get("work_mode")).lower()
    if wmode and wmode not in VALID_WORK_MODES:
        errors.append(f"meta.work_mode '{wmode}' 非法，应为 {', '.join(sorted(VALID_WORK_MODES))}")

    target_cur = (_norm(meta.get("target_currency")) or "CNY").upper()
    fx_rates = meta.get("fx_rates") if isinstance(meta.get("fx_rates"), dict) else {}

    # Duplicate line_item IDs
    line_items: List[Dict[str, Any]] = []
    seen_ids: Set[str] = set()
    for idx, it in enumerate(raw_items, start=1):
        if not isinstance(it, dict):
            errors.append(f"line_items[{idx}] 必须是对象（object）")
            continue
        iid = _norm(it.get("id"))
        if iid:
            if iid in seen_ids:
                errors.append(f"line_items ID 重复：{iid}")
            else:
                seen_ids.add(iid)
        line_items.append(it)

    mau = usage.get("monthly_active_users", 0)
    tpu = usage.get("tasks_per_user_per_month", 0)
    sr = usage.get("success_rate", 1.0)
    retries = usage.get("avg_retries_per_task", 0.0)

    if not _is_num(mau) or float(mau) < 0:
        errors.append("usage.monthly_active_users 必须为非负数")
        mau = 0.0
    if not _is_num(tpu) or float(tpu) < 0:
        errors.append("usage.tasks_per_user_per_month 必须为非负数")
        tpu = 0.0
    if not _is_num(sr) or float(sr) <= 0 or float(sr) > 1.0:
        errors.append("usage.success_rate 必须满足 0 < success_rate <= 1")
        sr = 1.0
    if not _is_num(retries) or float(retries) < 0:
        errors.append("usage.avg_retries_per_task 必须为非负数")
        retries = 0.0

    mau_f = float(mau)
    tpu_f = float(tpu)
    sr_f = float(sr)
    retries_f = float(retries)
    base_tasks = mau_f * tpu_f
    attempt_mult = 1.0 + retries_f

    base_buckets, base_details, incomplete = _calc_bucket_totals(
        line_items, base_tasks, attempt_mult, target_cur, fx_rates, 1.0, errors, warnings, record_issues=True
    )

    if errors:
        return {
            "status": "invalid",
            "errors": errors,
            "warnings": warnings,
            "disclaimer": DISCLAIMER,
        }

    is_complete = len(incomplete) == 0
    if not is_complete:
        warnings.append(f"存在 {len(incomplete)} 个缺失单价/用量/汇率的条目，已列为 incomplete_items，总计仅为“已知部分小计”")

    # Scenarios
    default_scenarios = {
        "low": {"volume_multiplier": 0.5, "label": "低使用量"},
        "base": {"volume_multiplier": 1.0, "label": "基准情景"},
        "high": {"volume_multiplier": 2.0, "label": "高使用量"},
    }
    scen_map = scenarios_cfg if scenarios_cfg else default_scenarios
    scenario_results: Dict[str, Any] = {}
    for s_key, s_val in scen_map.items():
        if not isinstance(s_val, dict):
            continue
        vm = s_val.get("volume_multiplier", 1.0)
        if not _is_num(vm) or float(vm) < 0:
            warnings.append(f"情景 {s_key} 的 volume_multiplier 非法，已跳过")
            continue
        vm_f = float(vm)
        sb, _, _ = _calc_bucket_totals(
            line_items, base_tasks, attempt_mult, target_cur, fx_rates, vm_f, [], [], record_issues=False
        )
        sc_tasks = base_tasks * vm_f
        sc_succ = sc_tasks * sr_f
        sc_mau = mau_f * vm_f
        sc_opex = sb["fixed_monthly"] + sb["variable"]
        sc_tco = sb["one_time"] + 12.0 * sc_opex
        scenario_results[s_key] = {
            "label": _norm(s_val.get("label")) or s_key,
            "volume_multiplier": vm_f,
            "monthly_tasks": round(sc_tasks, 2),
            "monthly_successful_tasks": round(sc_succ, 2),
            "one_time": round(sb["one_time"], 4),
            "fixed_monthly": round(sb["fixed_monthly"], 4),
            "variable": round(sb["variable"], 4),
            "optional_ops": round(sb["optional_ops"], 4),
            "monthly_opex_excl_ops": round(sc_opex, 4),
            "monthly_total_incl_ops": round(sc_opex + sb["optional_ops"], 4),
            "year1_tco_excl_ops": round(sc_tco, 4),
            "cost_per_successful_task": round(sc_opex / sc_succ, 6) if sc_succ > 0 else None,
            "cost_per_mau": round(sc_opex / sc_mau, 6) if sc_mau > 0 else None,
        }

    # Base summary
    base_opex = base_buckets["fixed_monthly"] + base_buckets["variable"]
    base_succ = base_tasks * sr_f
    summary = {
        "target_currency": target_cur,
        "totals_complete": is_complete,
        "monthly_base_tasks": round(base_tasks, 2),
        "monthly_successful_tasks": round(base_succ, 2),
        "attempt_multiplier": round(attempt_mult, 4),
        "buckets": {k: round(v, 4) for k, v in base_buckets.items()},
        "monthly_opex_excl_ops": round(base_opex, 4),
        "monthly_total_incl_ops": round(base_opex + base_buckets["optional_ops"], 4),
        "year1_tco_excl_ops": round(base_buckets["one_time"] + 12.0 * base_opex, 4),
        "cost_per_attempt_variable": round(base_buckets["variable"] / (base_tasks * attempt_mult), 6) if base_tasks > 0 else None,
        "cost_per_successful_task": round(base_opex / base_succ, 6) if base_succ > 0 else None,
        "cost_per_mau": round(base_opex / mau_f, 6) if mau_f > 0 else None,
    }

    # Optional API vs Local GPU breakeven
    gpu_result: Optional[Dict[str, Any]] = None
    if gpu_cmp.get("enabled") is True:
        g_cur = (_norm(gpu_cmp.get("currency")) or target_cur).upper()
        g_rate = _fx_rate(g_cur, target_cur, fx_rates)
        g_fix_raw = gpu_cmp.get("monthly_fixed_gpu_cost", 0)
        g_var_raw = gpu_cmp.get("variable_cost_per_task", 0)
        if g_rate is not None and _is_num(g_fix_raw) and _is_num(g_var_raw):
            f_gpu = float(g_fix_raw) * g_rate
            v_gpu = float(g_var_raw) * g_rate
            f_api = base_buckets["fixed_monthly"]
            v_api = (base_buckets["variable"] / base_tasks) if base_tasks > 0 else 0.0
            breakeven_tasks: Optional[float] = None
            note = ""
            if base_tasks <= 0:
                note = "当前月任务量为 0，无法计算单位 API 变动成本"
            elif f_gpu <= f_api and v_gpu <= v_api:
                note = "本地 GPU 固定与变动成本均不高于 API，任意规模均更低（请复核前提）"
            elif v_api <= v_gpu:
                note = "当前单位 API 变动成本不高于本地 GPU，无盈亏平衡交叉点"
            else:
                breakeven_tasks = round((f_gpu - f_api) / (v_api - v_gpu), 2)
                note = "月基础任务量超过盈亏平衡点后本地 GPU 更经济（不含额外运维风险溢价）"
            gpu_result = {
                "api_fixed_monthly": round(f_api, 4),
                "api_variable_per_task": round(v_api, 6),
                "gpu_fixed_monthly": round(f_gpu, 4),
                "gpu_variable_per_task": round(v_gpu, 6),
                "breakeven_monthly_tasks": breakeven_tasks,
                "note": note,
            }
        else:
            warnings.append("local_gpu_comparison 缺少合法数字或汇率，已跳过盈亏平衡计算")

    # Optional commercial margin
    comm_result: Optional[Dict[str, Any]] = None
    if comm.get("enabled") is True:
        c_cur = (_norm(comm.get("currency")) or target_cur).upper()
        c_rate = _fx_rate(c_cur, target_cur, fx_rates)
        price_raw = comm.get("price_per_user_per_month")
        if c_rate is not None and _is_num(price_raw) and float(price_raw) >= 0:
            arpu = float(price_raw) * c_rate
            rev = arpu * mau_f
            gross = rev - base_opex
            comm_result = {
                "arpu_converted": round(arpu, 4),
                "monthly_revenue": round(rev, 4),
                "monthly_gross_profit": round(gross, 4),
                "gross_margin_pct": round(gross / rev * 100.0, 2) if rev > 0 else None,
            }

    return {
        "status": "ok" if is_complete else "incomplete",
        "title": _norm(meta.get("title")),
        "summary": summary,
        "incomplete_items": incomplete,
        "line_item_details": base_details,
        "scenarios": scenario_results,
        "local_gpu_comparison": gpu_result,
        "commercial": comm_result,
        "errors": [],
        "warnings": warnings,
        "disclaimer": DISCLAIMER,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic AI Application Cost Calculator (S014)")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output")
    args = parser.parse_args()

    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "error", "message": f"无法读取或解析 JSON：{exc}"}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1

    res = calculate_cost_model(data)
    txt = json.dumps(res, ensure_ascii=False, indent=2)
    if args.output:
        out_p = Path(args.output)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(txt, encoding="utf-8")
    else:
        print(txt)
    return 0 if res["status"] in ("ok", "incomplete") else 1


if __name__ == "__main__":
    sys.exit(main())
