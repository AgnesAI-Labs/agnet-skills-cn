#!/usr/bin/env python3
"""Editable 5-Sheet Dynamic Excel Budget Workbook Exporter (S014).

Uses openpyxl to produce a formula-driven, editable AI cost model workbook
with:
  - Formula-injection protection on user text cells
  - Dynamic FX conversion (including local GPU comparison!)
  - Exact Low / Base / High free-quota recomputation (100% parity with Python)
  - Explicit missing-price / missing-qty / missing-FX visibility (never silent 0)
  - Safe GPU breakeven handling (both-lower, no-crossover, 0-tasks)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


def _xl_safe(val: Any) -> Any:
    if isinstance(val, str):
        s = val.strip()
        if s and s[0] in ("=", "+", "-", "@", "\t"):
            return "'" + s
        return s
    return val


def build_cost_workbook(data: Dict[str, Any], out_path: Path) -> None:
    meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
    usage = data.get("usage") if isinstance(data.get("usage"), dict) else {}
    fx_rates = meta.get("fx_rates") if isinstance(meta.get("fx_rates"), dict) else {}
    scenarios = data.get("scenarios") if isinstance(data.get("scenarios"), dict) else {
        "low": {"volume_multiplier": 0.5, "label": "低使用量"},
        "base": {"volume_multiplier": 1.0, "label": "基准情景"},
        "high": {"volume_multiplier": 2.0, "label": "高使用量"},
    }
    items: List[Dict[str, Any]] = [x for x in (data.get("line_items") or []) if isinstance(x, dict)]
    gpu = data.get("local_gpu_comparison") if isinstance(data.get("local_gpu_comparison"), dict) else {}
    opts = [x for x in (data.get("optimizations") or []) if isinstance(x, dict)]
    target_cur = str(meta.get("target_currency") or "CNY").upper()

    low_m = float((scenarios.get("low") or {}).get("volume_multiplier", 0.5))
    base_m = float((scenarios.get("base") or {}).get("volume_multiplier", 1.0))
    high_m = float((scenarios.get("high") or {}).get("volume_multiplier", 2.0))

    wb = openpyxl.Workbook()
    header_fill = PatternFill("solid", fgColor="1F4E78")
    sub_fill = PatternFill("solid", fgColor="EDF2F8")
    warn_fill = PatternFill("solid", fgColor="FEF3C7")
    input_fill = PatternFill("solid", fgColor="FFFBEB")
    header_font = Font(color="FFFFFF", bold=True, size=10)
    title_font = Font(color="1F4E78", bold=True, size=13)
    input_font = Font(color="0033CC", size=10)
    bold_font = Font(bold=True, size=10)
    thin = Side(style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    def style_header(ws, row: int, cols: int):
        for c in range(1, cols + 1):
            cell = ws.cell(row, c)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = border

    # --- Sheet 1: 01_参数与假设 ---
    ws1 = wb.active
    ws1.title = "01_参数与假设"
    ws1.merge_cells("A1:D1")
    ws1["A1"] = _xl_safe(f"{meta.get('title') or 'AI 应用成本测算'} - 核心参数（蓝字可编辑）")
    ws1["A1"].font = title_font
    ws1.row_dimensions[1].height = 26

    ws1.append(["参数名称", "数值", "单位/说明", "备注"])
    style_header(ws1, 2, 4)

    params = [
        ("目标币种", target_cur, "统一折算币种", f"汇率日期: {meta.get('fx_date') or '—'}"),
        ("月活跃用户数 (MAU)", float(usage.get("monthly_active_users", 0)), "人/月", "可按实际预测修改"),
        ("每用户月均任务数", float(usage.get("tasks_per_user_per_month", 0)), "次/人/月", "基础任务频次"),
        ("任务成功率", float(usage.get("success_rate", 1.0)), "0 < r <= 1", "用于核算单成功交付任务成本"),
        ("单任务平均额外重试次数", float(usage.get("avg_retries_per_task", 0.0)), "次/任务", "尝试倍率 = 1 + 额外重试次数"),
        ("月基础任务总数", "=B4*B5", "次/月", "自动计算"),
        ("月成功交付任务总数", "=B8*B6", "次/月", "自动计算"),
        ("尝试倍率", "=1+B7", "倍", "自动计算"),
    ]
    for i, (k, v, u, n) in enumerate(params, start=3):
        ws1.cell(i, 1, _xl_safe(k)).border = border
        is_formula = isinstance(v, str) and v.startswith("=")
        vc = ws1.cell(i, 2, v if is_formula else _xl_safe(v))
        vc.border = border
        if not is_formula:
            vc.font = input_font
            vc.fill = input_fill
        ws1.cell(i, 3, _xl_safe(u)).border = border
        ws1.cell(i, 4, _xl_safe(n)).border = border

    # FX table on Sheet 1 (row 12+)
    ws1.cell(12, 1, "汇率表（折算至目标币种）").font = bold_font
    ws1.cell(13, 1, "原币种")
    ws1.cell(13, 2, f"1原币种 -> {target_cur}")
    style_header(ws1, 13, 2)
    fx_entries = [(target_cur, 1.0)]
    for k, v in fx_rates.items():
        ku = str(k).upper()
        if ku != target_cur and isinstance(v, (int, float)):
            fx_entries.append((ku, float(v)))
    fx_end_row = 13 + len(fx_entries)
    for r_idx, (cur_code, rate_val) in enumerate(fx_entries, start=14):
        ws1.cell(r_idx, 1, cur_code).border = border
        rc = ws1.cell(r_idx, 2, rate_val)
        rc.font = input_font
        rc.fill = input_fill
        rc.border = border

    for col, w in [("A", 28), ("B", 18), ("C", 20), ("D", 32)]:
        ws1.column_dimensions[col].width = w

    # --- Sheet 2: 02_模型与工具单价 ---
    ws2 = wb.create_sheet("02_模型与工具单价")
    ws2.append(["条目ID", "名称", "成本桶", "分类", "计费单位", "原币种单价", "原币种", f"汇率->{target_cur}", "折扣系数", "折后目标币种单价", "证据等级", "来源日期"])
    style_header(ws2, 1, 12)
    for i, it in enumerate(items, start=2):
        cur = str(it.get("currency") or target_cur).upper()
        up = it.get("unit_price")
        disc_raw = it.get("discount_factor")
        if disc_raw is None:
            disc = 1.0
        elif isinstance(disc_raw, (int, float)) and not isinstance(disc_raw, bool) and float(disc_raw) > 0:
            disc = float(disc_raw)
        else:
            raise ValueError(f"line_items[{i-1}] discount_factor 必须大于 0")
        ws2.cell(i, 1, _xl_safe(it.get("id") or f"L{i-1}")).border = border
        ws2.cell(i, 2, _xl_safe(it.get("name") or "")).border = border
        ws2.cell(i, 3, _xl_safe(it.get("bucket") or "")).border = border
        ws2.cell(i, 4, _xl_safe(it.get("category") or "")).border = border
        ws2.cell(i, 5, _xl_safe(it.get("unit") or "")).border = border
        upc = ws2.cell(i, 6, float(up) if isinstance(up, (int, float)) and not isinstance(up, bool) else None)
        upc.font = input_font
        upc.fill = input_fill
        upc.border = border
        ws2.cell(i, 7, cur).border = border
        ws2.cell(i, 8, f'=IFERROR(INDEX(\'01_参数与假设\'!$B$14:$B${fx_end_row},MATCH(G{i},\'01_参数与假设\'!$A$14:$A${fx_end_row},0)),"缺汇率")').border = border
        dc = ws2.cell(i, 9, disc)
        dc.font = input_font
        dc.fill = input_fill
        dc.border = border
        ws2.cell(i, 10, f'=IF(OR(K{i}="missing",ISBLANK(F{i}),NOT(ISNUMBER(H{i}))),"",F{i}*H{i}*I{i})').border = border
        ws2.cell(i, 11, _xl_safe(it.get("evidence") or "assumed")).border = border
        ws2.cell(i, 12, _xl_safe(it.get("price_date") or "")).border = border
    for col_idx, w in enumerate([10, 24, 15, 13, 12, 13, 9, 13, 10, 16, 14, 13], start=1):
        ws2.column_dimensions[get_column_letter(col_idx)].width = w
    ws2.freeze_panes = "A2"

    # --- Sheet 3: 03_成本明细 ---
    ws3 = wb.create_sheet("03_成本明细")
    ws3.append([
        "条目ID", "名称", "成本桶", "套餐已含", "单任务用量", "月固定/指定量",
        "月免费额度", "基准原始用量", "基准计费量", f"基准成本({target_cur})",
        f"低情景成本({target_cur})", f"高情景成本({target_cur})", "完整性状态"
    ])
    style_header(ws3, 1, 13)
    last_item_row = 1 + len(items)
    for i, it in enumerate(items, start=2):
        bucket = str(it.get("bucket") or "").lower()
        qpt = it.get("qty_per_task")
        mq = it.get("monthly_qty")
        fq = float(it.get("free_quota_per_month") or 0.0)
        ws3.cell(i, 1, f"='02_模型与工具单价'!A{i}").border = border
        ws3.cell(i, 2, f"='02_模型与工具单价'!B{i}").border = border
        ws3.cell(i, 3, f"='02_模型与工具单价'!C{i}").border = border
        ws3.cell(i, 4, "是" if it.get("included_in_plan") is True else "否").border = border
        qc = ws3.cell(i, 5, float(qpt) if isinstance(qpt, (int, float)) and not isinstance(qpt, bool) else None)
        qc.font = input_font
        qc.fill = input_fill
        qc.border = border
        mc = ws3.cell(i, 6, float(mq) if isinstance(mq, (int, float)) and not isinstance(mq, bool) else None)
        mc.font = input_font
        mc.fill = input_fill
        mc.border = border
        fc = ws3.cell(i, 7, fq)
        fc.font = input_font
        fc.fill = input_fill
        fc.border = border
        if bucket == "variable":
            raw_base = f"IF(NOT(ISBLANK(E{i})),E{i}*'01_参数与假设'!$B$8*'01_参数与假设'!$B$10,IF(NOT(ISBLANK(F{i})),F{i},\"\"))"
            ws3.cell(i, 8, f"={raw_base}").border = border
            ws3.cell(i, 9, f'=IF(ISNUMBER(H{i}),MAX(0,H{i}-G{i}),"")').border = border
            ws3.cell(i, 10, f'=IF(D{i}="是",0,IF(OR(NOT(ISNUMBER(I{i})),NOT(ISNUMBER(\'02_模型与工具单价\'!J{i}))),"",I{i}*\'02_模型与工具单价\'!J{i}))').border = border
            ws3.cell(i, 11, f'=IF(D{i}="是",0,IF(OR(NOT(ISNUMBER(H{i})),NOT(ISNUMBER(\'02_模型与工具单价\'!J{i}))),"",MAX(0,H{i}*\'04_情景与敏感性\'!$B$2-G{i})*\'02_模型与工具单价\'!J{i}))').border = border
            ws3.cell(i, 12, f'=IF(D{i}="是",0,IF(OR(NOT(ISNUMBER(H{i})),NOT(ISNUMBER(\'02_模型与工具单价\'!J{i}))),"",MAX(0,H{i}*\'04_情景与敏感性\'!$D$2-G{i})*\'02_模型与工具单价\'!J{i}))').border = border
        else:
            raw_nonvar = f"IF(NOT(ISBLANK(F{i})),F{i},IF(NOT(ISBLANK(E{i})),E{i},\"\"))"
            ws3.cell(i, 8, f"={raw_nonvar}").border = border
            ws3.cell(i, 9, f'=IF(ISNUMBER(H{i}),H{i},"")').border = border
            ws3.cell(i, 10, f'=IF(D{i}="是",0,IF(OR(NOT(ISNUMBER(I{i})),NOT(ISNUMBER(\'02_模型与工具单价\'!J{i}))),"",I{i}*\'02_模型与工具单价\'!J{i}))').border = border
            ws3.cell(i, 11, f"=J{i}").border = border
            ws3.cell(i, 12, f"=J{i}").border = border
        ws3.cell(i, 13, f'=IF(D{i}="是","套餐已含",IF(\'02_模型与工具单价\'!H{i}="缺汇率","缺汇率",IF(NOT(ISNUMBER(\'02_模型与工具单价\'!J{i})),"缺单价",IF(NOT(ISNUMBER(H{i})),"缺用量","完整"))))').border = border

    sum_start = max(last_item_row, 1) + 2
    bucket_labels = [
        ("一次性建设小计 (one_time)", "one_time"),
        ("固定月度小计 (fixed_monthly)", "fixed_monthly"),
        ("按量变动小计 (variable)", "variable"),
        ("可选人工运营小计 (optional_ops)", "optional_ops"),
    ]
    for offset, (lbl, bkey) in enumerate(bucket_labels):
        r = sum_start + offset
        ws3.cell(r, 2, lbl).font = bold_font
        ws3.cell(r, 2).fill = sub_fill
        for c_idx, col_ltr in [(10, "J"), (11, "K"), (12, "L")]:
            if items:
                sc = ws3.cell(r, c_idx, f'=SUMIF(C2:C{last_item_row},"{bkey}",{col_ltr}2:{col_ltr}{last_item_row})')
            else:
                sc = ws3.cell(r, c_idx, 0)
            sc.font = bold_font
            sc.fill = sub_fill
            sc.number_format = "#,##0.00"

    r_incomplete = sum_start + 4
    ws3.cell(r_incomplete, 2, "缺失/待补条目数（缺单价/用量/汇率）").font = bold_font
    ws3.cell(r_incomplete, 2).fill = warn_fill
    if items:
        inc_formula = f'=COUNTIF(M2:M{last_item_row},"缺单价")+COUNTIF(M2:M{last_item_row},"缺用量")+COUNTIF(M2:M{last_item_row},"缺汇率")'
    else:
        inc_formula = 0
    inc_cell = ws3.cell(r_incomplete, 10, inc_formula)
    inc_cell.font = bold_font
    inc_cell.fill = warn_fill
    ws3.cell(r_incomplete, 11, f'=IF(J{r_incomplete}>0,"仅含已知部分小计","全部完整")').fill = warn_fill

    for col_idx, w in enumerate([10, 26, 15, 10, 12, 13, 12, 13, 13, 16, 16, 16, 12], start=1):
        ws3.column_dimensions[get_column_letter(col_idx)].width = w
    ws3.freeze_panes = "A2"

    # --- Sheet 4: 04_情景与敏感性 ---
    ws4 = wb.create_sheet("04_情景与敏感性")
    ws4.append(["指标", "低情景 (low)", "基准情景 (base)", "高情景 (high)"])
    style_header(ws4, 1, 4)

    r_ot = sum_start
    r_fix = sum_start + 1
    r_var = sum_start + 2
    r_ops = sum_start + 3

    rows_s4 = [
        ("使用量倍率", low_m, base_m, high_m),
        ("月基础任务量", "='01_参数与假设'!$B$8*B2", "='01_参数与假设'!$B$8*C2", "='01_参数与假设'!$B$8*D2"),
        ("月成功交付任务量", "=B3*'01_参数与假设'!$B$6", "=C3*'01_参数与假设'!$B$6", "=D3*'01_参数与假设'!$B$6"),
        ("一次性建设", f"='03_成本明细'!$K${r_ot}", f"='03_成本明细'!$J${r_ot}", f"='03_成本明细'!$L${r_ot}"),
        ("固定月度成本", f"='03_成本明细'!$K${r_fix}", f"='03_成本明细'!$J${r_fix}", f"='03_成本明细'!$L${r_fix}"),
        ("按量变动成本（精确重扣免费额度）", f"='03_成本明细'!$K${r_var}", f"='03_成本明细'!$J${r_var}", f"='03_成本明细'!$L${r_var}"),
        ("月度 OpEx（不含可选人工）", "=B6+B7", "=C6+C7", "=D6+D7"),
        ("可选人工运营成本", f"='03_成本明细'!$K${r_ops}", f"='03_成本明细'!$J${r_ops}", f"='03_成本明细'!$L${r_ops}"),
        ("首年 TCO（含一次性+12×OpEx）", "=B5+12*B8", "=C5+12*C8", "=D5+12*D8"),
        ("单成功交付任务成本", "=IF(B4>0,B8/B4,0)", "=IF(C4>0,C8/C4,0)", "=IF(D4>0,D8/D4,0)"),
        ("单活跃用户月成本 (Cost/MAU)", "=IF('01_参数与假设'!$B$4*B2>0,B8/('01_参数与假设'!$B$4*B2),0)", "=IF('01_参数与假设'!$B$4*C2>0,C8/('01_参数与假设'!$B$4*C2),0)", "=IF('01_参数与假设'!$B$4*D2>0,D8/('01_参数与假设'!$B$4*D2),0)"),
    ]
    for r_idx, row_vals in enumerate(rows_s4, start=2):
        ws4.cell(r_idx, 1, row_vals[0]).border = border
        for c_idx in range(2, 5):
            cell = ws4.cell(r_idx, c_idx, row_vals[c_idx - 1])
            cell.border = border
            if r_idx == 2:
                cell.font = input_font
                cell.fill = input_fill
            elif r_idx in (11, 12):
                cell.number_format = "#,##0.0000"
            else:
                cell.number_format = "#,##0.00"

    ws4.cell(13, 1, "总额完整性提示").font = bold_font
    ws4.cell(13, 1).fill = warn_fill
    ws4.cell(13, 2, f"=IF('03_成本明细'!$J${r_incomplete}>0,\"不完整（缺 \"&'03_成本明细'!$J${r_incomplete}&\" 项）\",\"全部完整\")").fill = warn_fill

    if gpu.get("enabled") is True:
        g_cur = str(gpu.get("currency") or target_cur).upper()
        ws4.cell(15, 1, "API vs 本地 GPU 盈亏平衡（月基础任务量）").font = bold_font
        ws4.cell(16, 1, "本地 GPU 月固定成本（原币种）")
        ws4.cell(16, 2, float(gpu.get("monthly_fixed_gpu_cost") or 0)).font = input_font
        ws4.cell(17, 1, "本地 GPU 单任务变动成本（原币种）")
        ws4.cell(17, 2, float(gpu.get("variable_cost_per_task") or 0)).font = input_font
        ws4.cell(18, 1, "本地 GPU 币种")
        ws4.cell(18, 2, g_cur).font = input_font
        ws4.cell(19, 1, f"汇率 -> {target_cur}")
        ws4.cell(19, 2, f'=IFERROR(INDEX(\'01_参数与假设\'!$B$14:$B${fx_end_row},MATCH(B18,\'01_参数与假设\'!$A$14:$A${fx_end_row},0)),"缺汇率")')
        ws4.cell(20, 1, f"本地 GPU 月固定成本 ({target_cur})")
        ws4.cell(20, 2, '=IF(ISNUMBER(B19),B16*B19,"")')
        ws4.cell(21, 1, f"本地 GPU 单任务变动成本 ({target_cur})")
        ws4.cell(21, 2, '=IF(ISNUMBER(B19),B17*B19,"")')
        ws4.cell(22, 1, "盈亏平衡月任务量")
        ws4.cell(22, 2, '=IF(C3<=0,"N/A",IF(NOT(ISNUMBER(B19)),"缺汇率",IF(AND(B20<=C6,B21<=C7/C3),"GPU全规模更低",IF(C7/C3<=B21,"无交叉点",(B20-C6)/(C7/C3-B21)))))').font = bold_font

    for col, w in [("A", 32), ("B", 20), ("C", 20), ("D", 20)]:
        ws4.column_dimensions[col].width = w

    # --- Sheet 5: 05_价格来源与优化 ---
    ws5 = wb.create_sheet("05_价格来源与优化")
    ws5.append(["条目ID", "名称", "证据等级", "来源 URL", "查询日期", "备注"])
    style_header(ws5, 1, 6)
    for i, it in enumerate(items, start=2):
        ws5.cell(i, 1, _xl_safe(it.get("id") or f"L{i-1}")).border = border
        ws5.cell(i, 2, _xl_safe(it.get("name") or "")).border = border
        ws5.cell(i, 3, _xl_safe(it.get("evidence") or "assumed")).border = border
        ws5.cell(i, 4, _xl_safe(it.get("source_url") or "")).border = border
        ws5.cell(i, 5, _xl_safe(it.get("price_date") or "")).border = border
        ws5.cell(i, 6, _xl_safe(it.get("notes") or "")).border = border

    opt_start = max(len(items) + 3, 5)
    ws5.cell(opt_start, 1, "优化杠杆与代价权衡").font = bold_font
    ws5.cell(opt_start + 1, 1, "优化措施")
    ws5.cell(opt_start + 1, 2, "省钱机制")
    ws5.cell(opt_start + 1, 3, "实施成本")
    ws5.cell(opt_start + 1, 4, "质量/延迟/稳定性代价")
    style_header(ws5, opt_start + 1, 4)
    for idx, op in enumerate(opts, start=opt_start + 2):
        ws5.cell(idx, 1, _xl_safe(op.get("name") or "")).border = border
        ws5.cell(idx, 2, _xl_safe(op.get("mechanism") or "")).border = border
        ws5.cell(idx, 3, _xl_safe(op.get("impl_cost") or "")).border = border
        ws5.cell(idx, 4, _xl_safe(op.get("trade_off") or "")).border = border

    for col, w in [("A", 16), ("B", 24), ("C", 16), ("D", 36), ("E", 14), ("F", 28)]:
        ws5.column_dimensions[col].width = w

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)


def main() -> int:
    parser = argparse.ArgumentParser(description="Export editable 5-Sheet AI cost workbook (S014)")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
        out_p = Path(args.output)
        build_cost_workbook(data, out_p)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(json.dumps({"status": "error", "message": str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1
    print(json.dumps({"status": "exported_xlsx", "output": str(out_p)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
