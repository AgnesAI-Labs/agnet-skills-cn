#!/usr/bin/env python3
"""Verify an editable S014 workbook with a real spreadsheet engine.

The verifier never installs an engine. It copies the workbook into a temporary
directory, changes only requested input cells, asks an existing LibreOffice
(soffice) executable to open/save it, then compares data_only cached values
with the independent cost_calculator.py result for the same model mutation.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import openpyxl

from cost_calculator import calculate_cost_model


def _num(v: Any) -> Optional[float]:
    if isinstance(v, bool) or v is None:
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _close(actual: Any, expected: Any, tol: float = 1e-4) -> bool:
    a, e = _num(actual), _num(expected)
    return a is not None and e is not None and abs(a - e) <= tol * max(1.0, abs(e))


def _parse_price(raw: str) -> Tuple[str, float]:
    if "=" not in raw:
        raise ValueError("--unit-price 必须使用 ID=VALUE 格式")
    iid, value = raw.split("=", 1)
    if not iid.strip():
        raise ValueError("--unit-price 缺少条目 ID")
    return iid.strip(), float(value)


def _find_engine(explicit: Optional[str]) -> Optional[str]:
    if explicit:
        p = shutil.which(explicit) or explicit
        return p if Path(p).exists() else None
    return shutil.which("soffice") or shutil.which("libreoffice")


def _mutate_model(data: Dict[str, Any], mau: Optional[float], prices: List[Tuple[str, float]]) -> None:
    if mau is not None:
        data.setdefault("usage", {})["monthly_active_users"] = mau
    price_map = dict(prices)
    for item in data.get("line_items", []):
        if isinstance(item, dict) and item.get("id") in price_map:
            item["unit_price"] = price_map[item["id"]]


def verify_workbook(
    model_path: Path,
    workbook_path: Path,
    output_path: Path,
    mau: Optional[float] = None,
    prices: Optional[List[Tuple[str, float]]] = None,
    engine: Optional[str] = None,
) -> Dict[str, Any]:
    prices = prices or []
    data = json.loads(model_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return {"status": "invalid", "errors": ["模型 JSON 顶层必须是对象"]}
    _mutate_model(data, mau, prices)
    calc = calculate_cost_model(data)
    if calc.get("status") not in ("ok", "incomplete"):
        return {"status": "invalid", "errors": calc.get("errors", [])}

    exe = _find_engine(engine)
    if not exe:
        result = {
            "status": "unverified",
            "reason": "未找到已安装的 LibreOffice/Excel 兼容引擎；未自动安装依赖",
            "independent_calculation": calc,
        }
        output_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        return result

    with tempfile.TemporaryDirectory(prefix="s014-workbook-verify-") as td:
        root = Path(td)
        source = root / "input.xlsx"
        out_dir = root / "recalculated"
        out_dir.mkdir()
        shutil.copy2(workbook_path, source)
        wb = openpyxl.load_workbook(source)
        ws1 = wb["01_参数与假设"]
        if mau is not None:
            ws1["B4"] = mau
        if prices:
            ws2 = wb["02_模型与工具单价"]
            by_id = {str(ws2.cell(r, 1).value): r for r in range(2, ws2.max_row + 1)}
            for iid, value in prices:
                if iid not in by_id:
                    raise ValueError(f"工作簿中找不到条目 ID：{iid}")
                ws2.cell(by_id[iid], 6).value = value
        wb.save(source)

        proc = subprocess.run(
            [exe, "--headless", "--convert-to", "xlsx", "--outdir", str(out_dir), str(source)],
            capture_output=True,
            text=True,
            timeout=180,
        )
        recalculated = out_dir / "input.xlsx"
        if proc.returncode != 0 or not recalculated.exists():
            result = {
                "status": "engine_error",
                "engine": exe,
                "returncode": proc.returncode,
                "stdout": proc.stdout[-2000:],
                "stderr": proc.stderr[-2000:],
            }
            output_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
            return result

        data_wb = openpyxl.load_workbook(recalculated, data_only=True)
        ws = data_wb["04_情景与敏感性"]
        base = calc["scenarios"].get("base") or calc["scenarios"].get("基准")
        checks = [
            ("monthly_tasks", ws["C3"].value, base.get("monthly_tasks")),
            ("monthly_successful_tasks", ws["C4"].value, base.get("monthly_successful_tasks")),
            ("one_time", ws["C5"].value, base.get("one_time")),
            ("fixed_monthly", ws["C6"].value, base.get("fixed_monthly")),
            ("variable", ws["C7"].value, base.get("variable")),
            ("monthly_opex_excl_ops", ws["C8"].value, base.get("monthly_opex_excl_ops")),
            ("optional_ops", ws["C9"].value, base.get("optional_ops")),
            ("year1_tco_excl_ops", ws["C10"].value, base.get("year1_tco_excl_ops")),
            ("cost_per_successful_task", ws["C11"].value, base.get("cost_per_successful_task")),
            ("cost_per_mau", ws["C12"].value, base.get("cost_per_mau")),
        ]
        report_checks = [
            {"name": name, "workbook": actual, "independent": expected, "match": _close(actual, expected)}
            for name, actual, expected in checks
        ]
        result = {
            "status": "pass" if all(x["match"] for x in report_checks) else "mismatch",
            "engine": exe,
            "checks": report_checks,
            "independent_calculation": calc,
        }
    output_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify S014 workbook by real spreadsheet-engine recalculation")
    parser.add_argument("--input", required=True)
    parser.add_argument("--workbook", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--mau", type=float)
    parser.add_argument("--unit-price", action="append", default=[])
    parser.add_argument("--engine")
    args = parser.parse_args()
    try:
        prices = [_parse_price(x) for x in args.unit_price]
        result = verify_workbook(Path(args.input), Path(args.workbook), Path(args.output), args.mau, prices, args.engine)
    except (OSError, ValueError, json.JSONDecodeError, KeyError, subprocess.SubprocessError) as exc:
        print(json.dumps({"status": "error", "message": str(exc)}, ensure_ascii=False, indent=2))
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("status") == "pass" else (2 if result.get("status") == "unverified" else 1)


if __name__ == "__main__":
    raise SystemExit(main())
