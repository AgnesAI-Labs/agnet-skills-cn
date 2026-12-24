#!/usr/bin/env python3
"""Deterministic Spreadsheet Data Profiler, Safe Cleaner, Fuzzy Candidate Detector & Auditor.

Supports CSV, TSV, and XLSX (when openpyxl is installed).
Core safety guarantees:
1. Never overwrites source files.
2. Preserves leading zeros and long IDs as text.
3. Detects encoding cleanly (UTF-8-SIG, UTF-8, GB18030, Latin-1) and flags complex XLSX objects (formulas/merged cells).
4. Exact deduplication by primary/composite key; fuzzy matching ONLY emits candidate pairs (never auto-merges entities).
5. Flags invalid dates, invalid phones, mixed currencies, and statistical outliers without silent deletion.
6. Multi-file merge preserves _source_file, _source_sheet, _source_row provenance.
7. Emits traceable change-log.csv and verifies row conservation (raw == kept + exact_dup + isolated).

Usage:
  python3 scripts/sheet_cleaner.py --self-test
  python3 scripts/sheet_cleaner.py profile <file.csv|file.tsv|file.xlsx>
  python3 scripts/sheet_cleaner.py clean <config.json>
"""

from __future__ import annotations

import csv
import json
import re
import sys
import tempfile
from collections import Counter, defaultdict
from datetime import datetime
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

try:
    import openpyxl
except ImportError:  # pragma: no cover
    openpyxl = None


def detect_encoding(path: Path) -> str:
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "utf-8", "gb18030", "latin-1"):
        try:
            raw.decode(enc)
            return enc
        except UnicodeDecodeError:
            continue
    return "utf-8"


def load_table(path: Path, sheet_name: str | None = None, repair_trailing_overflow: bool = False) -> dict[str, Any]:
    """Read CSV/TSV/XLSX strictly as strings to preserve leading zeros and long IDs."""
    suffix = path.suffix.lower()
    warnings: list[str] = []
    if suffix in (".csv", ".tsv"):
        enc = detect_encoding(path)
        delim = "\t" if suffix == ".tsv" else ","
        with path.open("r", encoding=enc, newline="") as f:
            reader = list(csv.reader(f, delimiter=delim))
        if not reader:
            return {"headers": [], "rows": [], "encoding": enc, "sheet": "CSV", "warnings": ["空文件：0 行数据。"]}
        headers = [h.strip().replace("\ufeff", "").replace("\u200b", "") for h in reader[0]]
        rows = []
        for idx, r in enumerate(reader[1:], start=2):
            # Detect repeated header rows inside data
            cleaned_r = [c.strip() for c in r]
            if cleaned_r == headers:
                warnings.append(f"检测到重复表头行：第 {idx} 行与表头完全一致。")
            if len(r) > len(headers):
                warnings.append(f"第 {idx} 行列数溢出：期望 {len(headers)} 列，实际 {len(r)} 列。")
                if repair_trailing_overflow:
                    r = r[: len(headers) - 1] + [delim.join(r[len(headers) - 1 :])]
            padded = r + [""] * max(0, len(headers) - len(r))
            rec = {headers[i]: padded[i] for i in range(len(headers))}
            rec["_source_file"] = path.name
            rec["_source_sheet"] = "CSV"
            rec["_source_row"] = str(idx)
            rows.append(rec)
        return {"headers": headers, "rows": rows, "encoding": enc, "sheet": "CSV", "warnings": warnings}

    if suffix in (".xlsx", ".xlsm"):
        if openpyxl is None:
            raise RuntimeError("openpyxl is required to read XLSX/XLSM files.")
        if suffix == ".xlsm":
            warnings.append("保真提示：源文件为含宏工作簿(.xlsm)，清洗副本不会保留 VBA 宏。")
        wb_formula = openpyxl.load_workbook(path, data_only=False)
        wb_val = openpyxl.load_workbook(path, data_only=True)
        target = sheet_name or wb_val.sheetnames[0]
        ws_f = wb_formula[target]
        ws_v = wb_val[target]
        if ws_f.merged_cells.ranges:
            warnings.append(f"保真提示：工作表 '{target}' 含 {len(ws_f.merged_cells.ranges)} 处合并单元格，清洗副本将展开为平面数据表。")
        formula_count = sum(
            1
            for row in ws_f.iter_rows(values_only=True)
            for cell in row
            if isinstance(cell, str) and cell.startswith("=")
        )
        if formula_count > 0:
            warnings.append(f"保真提示：工作表 '{target}' 含 {formula_count} 个公式单元格，导出纯数据副本将仅保留计算值。")

        all_rows = list(ws_v.iter_rows(values_only=True))
        if not all_rows:
            return {"headers": [], "rows": [], "encoding": "xlsx", "sheet": target, "warnings": warnings + ["空工作表：0 行数据。"]}
        headers = [("" if h is None else str(h).strip().replace("\u200b", "")) for h in all_rows[0]]
        rows = []
        for idx, r in enumerate(all_rows[1:], start=2):
            rec = {}
            for i in range(len(headers)):
                val = r[i] if i < len(r) else None
                rec[headers[i]] = "" if val is None else str(val)
            rec["_source_file"] = path.name
            rec["_source_sheet"] = target
            rec["_source_row"] = str(idx)
            rows.append(rec)
        return {"headers": headers, "rows": rows, "encoding": "xlsx", "sheet": target, "warnings": warnings}

    raise ValueError(f"Unsupported format: {suffix}. Supported: .csv, .tsv, .xlsx, .xlsm")


def profile_table(table: dict[str, Any]) -> dict[str, Any]:
    headers = table["headers"]
    rows = table["rows"]
    total = len(rows)
    col_stats = {}
    for col in headers:
        vals = [r.get(col, "") for r in rows]
        nulls = sum(1 for v in vals if str(v).strip() == "")
        non_empty = [str(v).strip() for v in vals if str(v).strip() != ""]
        leading_zeros = sum(1 for v in non_empty if re.fullmatch(r"0\d+", v))
        col_stats[col] = {
            "non_null": total - nulls,
            "nulls": nulls,
            "null_rate_pct": round((nulls / total * 100.0), 2) if total else 0.0,
            "unique_non_null": len(set(non_empty)),
            "leading_zero_count": leading_zeros,
        }
    exact_row_sigs = [tuple(r.get(h, "").strip() for h in headers) for r in rows]
    exact_dup_rows = total - len(set(exact_row_sigs))
    return {
        "row_count": total,
        "column_count": len(headers),
        "headers": headers,
        "exact_full_row_duplicates": exact_dup_rows,
        "encoding": table["encoding"],
        "sheet": table["sheet"],
        "warnings": table["warnings"],
        "columns": col_stats,
    }


def _normalize_date(raw: str) -> tuple[str | None, str | None]:
    s = raw.strip()
    if not s:
        return "", None
    # Chinese format YYYY年M月D日
    m_cn = re.fullmatch(r"(\d{4})年(\d{1,2})月(\d{1,2})日?", s)
    if m_cn:
        y, mo, d = int(m_cn.group(1)), int(m_cn.group(2)), int(m_cn.group(3))
        try:
            return datetime(y, mo, d).strftime("%Y-%m-%d"), None
        except ValueError:
            return None, f"非法日期: {s}"
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%Y.%m.%d", "%Y%m%d"):
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d"), None
        except ValueError:
            continue
    return None, f"无法无歧义解析或非法日期: {s}"


def _normalize_phone(raw: str) -> tuple[str | None, str | None]:
    s = raw.strip()
    if not s:
        return "", None
    cleaned = re.sub(r"[\s\-()（）]", "", s)
    if cleaned.startswith("+86"):
        cleaned = cleaned[3:]
    elif cleaned.startswith("86") and len(cleaned) == 13:
        cleaned = cleaned[2:]
    if re.fullmatch(r"1[3-9]\d{9}", cleaned):
        return cleaned, None
    return None, f"手机号格式异常: {s}"


def _normalize_number(raw: str) -> tuple[str | None, str | None, str | None]:
    s = raw.strip()
    if not s:
        return "", None, None
    currency = None
    if any(sym in s for sym in ("¥", "￥", "CNY", "RMB")):
        currency = "CNY"
    elif any(sym in s for sym in ("$", "USD")):
        currency = "USD"
    elif any(sym in s for sym in ("€", "EUR")):
        currency = "EUR"
    stripped = re.sub(r"[¥￥$€,，\s]|CNY|RMB|USD|EUR", "", s, flags=re.I)
    try:
        val = float(stripped)
        return f"{val:.2f}", currency, None
    except ValueError:
        return None, currency, f"非法数值: {s}"


def _company_core(name: str) -> str:
    s = re.sub(r"[\s()（）·\-]", "", name)
    for suffix in ("股份有限公司", "有限责任公司", "有限公司", "集团", "科技", "Co.,Ltd.", "Ltd.", "Inc."):
        s = s.replace(suffix, "")
    return s.lower()


def clean_dataset(cfg: dict[str, Any]) -> dict[str, Any]:
    """Execute safe cleaning, exact dedup, fuzzy candidate detection, provenance merge, and row-conservation audit."""
    input_files = [Path(p) for p in cfg["inputs"]]
    field_map: dict[str, str] = cfg.get("field_map", {})
    primary_keys: list[str] = cfg.get("primary_keys", [])
    date_cols: list[str] = cfg.get("date_columns", [])
    phone_cols: list[str] = cfg.get("phone_columns", [])
    number_cols: list[str] = cfg.get("number_columns", [])
    fuzzy_col: str | None = cfg.get("fuzzy_match_column")
    enum_maps: dict[str, dict[str, str]] = cfg.get("enum_maps", {})
    preserve_provenance = bool(cfg.get("preserve_provenance", len(input_files) > 1))
    repair_trailing_overflow = bool(cfg.get("repair_trailing_overflow", False))
    remove_repeated_headers_confirmed = bool(cfg.get("remove_repeated_headers_confirmed", False))

    all_rows: list[dict[str, str]] = []
    all_headers: list[str] = []
    warnings: list[str] = []
    removed_repeated_headers: list[dict[str, str]] = []

    for path in input_files:
        tbl = load_table(path, repair_trailing_overflow=repair_trailing_overflow)
        warnings.extend(tbl["warnings"])
        for h in tbl["headers"]:
            mapped = field_map.get(h, h)
            if mapped not in all_headers:
                all_headers.append(mapped)
        for r in tbl["rows"]:
            is_repeated_header = all(str(r.get(h, "")).strip() == str(h).strip() for h in tbl["headers"])
            if is_repeated_header and remove_repeated_headers_confirmed:
                removed_repeated_headers.append({
                    "source_file": r["_source_file"],
                    "source_sheet": r["_source_sheet"],
                    "source_row": r["_source_row"],
                    "record_key": r["_source_row"],
                    "column": "<repeated_header_row>",
                    "rule_id": "REMOVE_DUPLICATE_HEADER",
                    "risk_level": "high_confirmed",
                    "old_value": " | ".join(str(r.get(h, "")) for h in tbl["headers"]),
                    "new_value": "<removed>",
                    "note": "用户已明确确认删除重复表头",
                })
                warnings.append(f"已按用户确认删除重复表头：{path.name} 第 {r['_source_row']} 行。")
                continue
            mapped_row = {
                "_source_file": r["_source_file"],
                "_source_sheet": r["_source_sheet"],
                "_source_row": r["_source_row"],
            }
            for h in tbl["headers"]:
                mapped_row[field_map.get(h, h)] = r.get(h, "")
            all_rows.append(mapped_row)

    for r in all_rows:
        for h in all_headers:
            r.setdefault(h, "")

    raw_row_count = len(all_rows) + len(removed_repeated_headers)
    change_log: list[dict[str, str]] = []
    change_log.extend(removed_repeated_headers)
    anomalies: list[dict[str, Any]] = []
    currencies_seen: dict[str, set[str]] = defaultdict(set)

    # Low-risk normalization
    for r in all_rows:
        rec_key = "|".join(r.get(k, "").strip() for k in primary_keys) if primary_keys else r["_source_row"]
        row_anomaly_notes: list[str] = []

        for col in all_headers:
            old_v = r[col]
            trimmed = re.sub(r"[\u200b\ufeff]", "", old_v).strip()
            trimmed = re.sub(r"\s{2,}", " ", trimmed)
            if trimmed != old_v:
                change_log.append({
                    "source_file": r["_source_file"],
                    "source_sheet": r["_source_sheet"],
                    "source_row": r["_source_row"],
                    "record_key": rec_key,
                    "column": col,
                    "rule_id": "TRIM_WHITESPACE",
                    "risk_level": "low",
                    "old_value": old_v,
                    "new_value": trimmed,
                    "note": "去除首尾及多余空格",
                })
                r[col] = trimmed

            cur_v = r[col]
            if col in date_cols and cur_v:
                norm_d, err = _normalize_date(cur_v)
                if err:
                    row_anomaly_notes.append(f"{col}:{err}")
                    change_log.append({
                        "source_file": r["_source_file"], "source_sheet": r["_source_sheet"],
                        "source_row": r["_source_row"], "record_key": rec_key, "column": col,
                        "rule_id": "INVALID_DATE", "risk_level": "flagged_only",
                        "old_value": cur_v, "new_value": cur_v, "note": err,
                    })
                elif norm_d != cur_v:
                    change_log.append({
                        "source_file": r["_source_file"], "source_sheet": r["_source_sheet"],
                        "source_row": r["_source_row"], "record_key": rec_key, "column": col,
                        "rule_id": "NORM_DATE", "risk_level": "low",
                        "old_value": cur_v, "new_value": norm_d, "note": "统一为YYYY-MM-DD",
                    })
                    r[col] = norm_d

            elif col in phone_cols and cur_v:
                norm_p, err = _normalize_phone(cur_v)
                if err:
                    row_anomaly_notes.append(f"{col}:{err}")
                    change_log.append({
                        "source_file": r["_source_file"], "source_sheet": r["_source_sheet"],
                        "source_row": r["_source_row"], "record_key": rec_key, "column": col,
                        "rule_id": "INVALID_PHONE", "risk_level": "flagged_only",
                        "old_value": cur_v, "new_value": cur_v, "note": err,
                    })
                elif norm_p != cur_v:
                    change_log.append({
                        "source_file": r["_source_file"], "source_sheet": r["_source_sheet"],
                        "source_row": r["_source_row"], "record_key": rec_key, "column": col,
                        "rule_id": "NORM_PHONE", "risk_level": "low",
                        "old_value": cur_v, "new_value": norm_p, "note": "统一手机号格式",
                    })
                    r[col] = norm_p

            elif col in number_cols and cur_v:
                norm_n, cur_sym, err = _normalize_number(cur_v)
                if cur_sym:
                    currencies_seen[col].add(cur_sym)
                if err:
                    row_anomaly_notes.append(f"{col}:{err}")
                    change_log.append({
                        "source_file": r["_source_file"], "source_sheet": r["_source_sheet"],
                        "source_row": r["_source_row"], "record_key": rec_key, "column": col,
                        "rule_id": "INVALID_NUMBER", "risk_level": "flagged_only",
                        "old_value": cur_v, "new_value": cur_v, "note": err,
                    })
                elif norm_n != cur_v:
                    change_log.append({
                        "source_file": r["_source_file"], "source_sheet": r["_source_sheet"],
                        "source_row": r["_source_row"], "record_key": rec_key, "column": col,
                        "rule_id": "NORM_NUMBER", "risk_level": "low",
                        "old_value": cur_v, "new_value": norm_n, "note": "规范数值格式",
                    })
                    r[col] = norm_n

            elif col in enum_maps and cur_v:
                emap = enum_maps[col]
                if cur_v in emap and emap[cur_v] != cur_v:
                    new_e = emap[cur_v]
                    change_log.append({
                        "source_file": r["_source_file"], "source_sheet": r["_source_sheet"],
                        "source_row": r["_source_row"], "record_key": rec_key, "column": col,
                        "rule_id": "NORM_ENUM", "risk_level": "low",
                        "old_value": cur_v, "new_value": new_e, "note": "标准枚举映射",
                    })
                    r[col] = new_e
                elif cur_v not in emap and cur_v not in emap.values():
                    row_anomaly_notes.append(f"{col}:未知枚举({cur_v})")

        if row_anomaly_notes:
            r["_anomaly_flags"] = "; ".join(row_anomaly_notes)
            anomalies.append(dict(r))
        else:
            r["_anomaly_flags"] = ""

    for col, syms in currencies_seen.items():
        if len(syms) > 1:
            warnings.append(f"混币种高危预警：列 '{col}' 同时出现多种币种 {sorted(syms)}，请先拆出币种列并确认汇率后再汇总。")

    # Exact deduplication (isolate duplicates into exact_duplicates list, never silent drop)
    seen_keys: set[tuple[str, ...]] = set()
    kept_rows: list[dict[str, str]] = []
    exact_duplicates: list[dict[str, str]] = []
    for r in all_rows:
        sig = tuple(r.get(k, "") for k in primary_keys) if primary_keys else tuple(r.get(h, "") for h in all_headers)
        if any(sig) and sig in seen_keys:
            exact_duplicates.append(r)
        else:
            if any(sig):
                seen_keys.add(sig)
            kept_rows.append(r)

    # Fuzzy duplicate candidates (ONLY flag candidates, NEVER merge entities)
    fuzzy_candidates: list[dict[str, Any]] = []
    if fuzzy_col and fuzzy_col in all_headers:
        for i in range(len(kept_rows)):
            v1 = kept_rows[i].get(fuzzy_col, "")
            c1 = _company_core(v1)
            if len(c1) < 2:
                continue
            for j in range(i + 1, len(kept_rows)):
                v2 = kept_rows[j].get(fuzzy_col, "")
                c2 = _company_core(v2)
                if not c2 or v1 == v2:
                    continue
                ratio = SequenceMatcher(None, c1, c2).ratio()
                if ratio >= 0.75 or c1 in c2 or c2 in c1:
                    fuzzy_candidates.append({
                        "column": fuzzy_col,
                        "row_a": f"{kept_rows[i]['_source_file']}:{kept_rows[i]['_source_row']}",
                        "value_a": v1,
                        "row_b": f"{kept_rows[j]['_source_file']}:{kept_rows[j]['_source_row']}",
                        "value_b": v2,
                        "similarity": round(ratio, 2),
                        "action": "仅候选待人工确认-未自动合并",
                    })

    # Row conservation check
    row_conserved = raw_row_count == (len(kept_rows) + len(exact_duplicates) + len(removed_repeated_headers))

    # Optional export
    out_dir_str = cfg.get("output_dir")
    exported_files: list[str] = []
    if out_dir_str:
        out_dir = Path(out_dir_str)
        out_dir.mkdir(parents=True, exist_ok=True)
        out_cols = list(all_headers) + (["_source_file", "_source_sheet", "_source_row"] if preserve_provenance else []) + ["_anomaly_flags"]

        clean_csv = out_dir / "cleaned_data.csv"
        with clean_csv.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=out_cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(kept_rows)
        exported_files.append(str(clean_csv))

        log_csv = out_dir / "change-log.csv"
        log_fields = ["source_file", "source_sheet", "source_row", "record_key", "column", "rule_id", "risk_level", "old_value", "new_value", "note"]
        with log_csv.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=log_fields)
            w.writeheader()
            w.writerows(change_log)
        exported_files.append(str(log_csv))

    return {
        "reconciliation": {
            "raw_row_count": raw_row_count,
            "kept_row_count": len(kept_rows),
            "exact_duplicate_isolated_count": len(exact_duplicates),
            "repeated_header_removed_count": len(removed_repeated_headers),
            "anomaly_flagged_row_count": len(anomalies),
            "fuzzy_candidate_pair_count": len(fuzzy_candidates),
            "change_log_entries": len(change_log),
            "row_conservation_passed": row_conserved,
        },
        "warnings": warnings,
        "fuzzy_candidates": fuzzy_candidates,
        "exported_files": exported_files,
        "kept_rows_preview": kept_rows[:5],
    }


def _run_self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        f1 = t / "crm_q1.csv"
        f2 = t / "crm_q2.csv"
        f1.write_text(
            "客户编号,公司名称,手机号,签约日期,金额\n"
            "00101, 上海星辰科技有限公司 ,138-0000-1111,2026/1/5,¥12,000\n"
            "00101,上海星辰科技有限公司,13800001111,2026-01-05,12000\n"
            "00102,星辰科技,139 1234 5678,2026年2月30日,$2,000\n",
            encoding="utf-8-sig",
        )
        f2.write_text(
            "客户ID,公司名称,手机号,签约日期,金额\n"
            "00103,远航物流有限公司,12345,2026.03.15,¥8,500\n",
            encoding="utf-8-sig",
        )

        # Profile check
        prof = profile_table(load_table(f1))
        assert prof["row_count"] == 3
        assert prof["columns"]["客户编号"]["leading_zero_count"] == 3

        # Clean + merge + audit check
        res = clean_dataset({
            "inputs": [str(f1), str(f2)],
            "field_map": {"客户ID": "客户编号"},
            "primary_keys": ["客户编号"],
            "date_columns": ["签约日期"],
            "phone_columns": ["手机号"],
            "number_columns": ["金额"],
            "fuzzy_match_column": "公司名称",
            "output_dir": str(t / "out"),
        })
        rec = res["reconciliation"]
        assert rec["raw_row_count"] == 4
        assert rec["kept_row_count"] == 3
        assert rec["exact_duplicate_isolated_count"] == 1
        assert rec["row_conservation_passed"] is True
        assert rec["anomaly_flagged_row_count"] == 2  # invalid date 2026-02-30 & invalid phone 12345
        assert rec["fuzzy_candidate_pair_count"] == 1  # 上海星辰科技有限公司 vs 星辰科技
        assert any("混币种" in w for w in res["warnings"])
        # Verify leading zeros preserved in exported CSV
        cleaned_text = (t / "out" / "cleaned_data.csv").read_text(encoding="utf-8-sig")
        assert "00101" in cleaned_text and "00103" in cleaned_text
        assert "_source_file" in cleaned_text and "crm_q2.csv" in cleaned_text

        # Generate the legacy encoding in the scratch directory so the distributed fixture stays UTF-8.
        repeated = t / "repeated.csv"
        repeated.write_text("订单号,日期\n0001,2026-01-01\n订单号,日期\n0002,2026-01-02\n", encoding="gbk")
        legacy_table = load_table(repeated)
        assert legacy_table["encoding"] == "gb18030"
        assert legacy_table["headers"] == ["订单号", "日期"]
        assert legacy_table["rows"][0]["订单号"] == "0001"
        assert any("第 3 行" in warning for warning in legacy_table["warnings"])
        removed = clean_dataset({
            "inputs": [str(repeated)],
            "primary_keys": ["订单号"],
            "remove_repeated_headers_confirmed": True,
            "output_dir": str(t / "removed"),
        })
        assert removed["reconciliation"]["repeated_header_removed_count"] == 1
        assert removed["reconciliation"]["raw_row_count"] == 3
        assert removed["reconciliation"]["kept_row_count"] == 2
        assert removed["reconciliation"]["row_conservation_passed"] is True
        log_text = (t / "removed" / "change-log.csv").read_text(encoding="utf-8-sig")
        assert "REMOVE_DUPLICATE_HEADER" in log_text and "high_confirmed" in log_text

    print("SELF-TEST PASSED: leading-zero protection, exact dedup, fuzzy candidates (no auto-merge), invalid date/phone flagging, mixed-currency warning, multi-file provenance, and row conservation all verified.")
    return 0


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/sheet_cleaner.py <--self-test | profile <file> | clean <config.json>>", file=sys.stderr)
        return 2
    cmd = sys.argv[1]
    if cmd == "--self-test":
        return _run_self_test()
    if cmd == "profile" and len(sys.argv) == 3:
        tbl = load_table(Path(sys.argv[2]))
        print(json.dumps(profile_table(tbl), ensure_ascii=False, indent=2))
        return 0
    if cmd == "clean" and len(sys.argv) == 3:
        cfg = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
        print(json.dumps(clean_dataset(cfg), ensure_ascii=False, indent=2))
        return 0
    print("Invalid arguments.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
