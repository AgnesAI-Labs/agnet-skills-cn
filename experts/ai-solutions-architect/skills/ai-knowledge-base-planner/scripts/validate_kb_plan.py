#!/usr/bin/env python3
"""Deterministic AI Knowledge Base Plan Validator & Exporter (S013).

Important boundary:
  This script checks structural completeness, duplicate IDs, field types,
  route/permission/metadata consistency, and safe Mermaid/CSV export.
  Passing validation does NOT mean documents have been ingested, indexed,
  security-tested, or evaluated for real recall/accuracy.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Set


VALID_PROJECT_MODES = {"greenfield", "diagnosis", "review", "partial"}
VALID_SCALE_TIERS = {"personal", "team", "enterprise"}
VALID_ROUTES = {
    "direct_context",
    "fulltext_search",
    "managed_platform",
    "light_hybrid_rag",
    "dedicated_hybrid_rerank",
    "structured_graph_hybrid",
}
VALID_PERM_MODELS = {"public", "single_owner", "role_acl", "tenant_doc_acl", "unknown"}
VALID_FILTER_STAGES = {"pre_retrieval", "retrieval_time", "prompt_only", "none"}
VALID_CASE_TYPES = {
    "normal",
    "exact_term",
    "boundary",
    "no_answer",
    "permission_denied",
    "stale_version",
    "multilingual",
    "multi_hop",
}
VALID_SEVERITIES = {"critical", "high", "medium", "low"}
VALID_REFRESH_MODES = {"manual", "polling", "webhook", "cdc"}

ACL_PERM_MODELS = {"role_acl", "tenant_doc_acl"}
RAG_ROUTES = {"light_hybrid_rag", "dedicated_hybrid_rerank", "structured_graph_hybrid"}
DISCLAIMER = "脚本仅校验方案结构与静态一致性规则，不代表已完成文档导入、建索引、权限渗透测试或真实召回率评估。"


def _norm(val: Any) -> str:
    return str(val or "").strip()


def _clean_line(val: Any) -> str:
    return _norm(val).replace("\r\n", " ").replace("\n", " ").replace("\r", " ")


def _mmd_id(raw: Any, fallback: str = "NODE") -> str:
    text = _norm(raw)
    if not text:
        return fallback
    sanitized = re.sub(r"[^A-Za-z0-9_]", "_", text)
    if sanitized != text or not sanitized.strip("_"):
        digest = hashlib.sha1(text.encode("utf-8")).hexdigest()[:6]
        base = re.sub(r"_+", "_", sanitized).strip("_")
        s = f"{base}_{digest}" if base else f"{fallback}_{digest}"
    else:
        s = sanitized
    if s[0].isdigit():
        s = "N_" + s
    return s


def _mmd_label(val: Any) -> str:
    s = _clean_line(val)
    # Replace semicolons BEFORE HTML entity escaping so &lt; and &gt; stay valid.
    s = s.replace(";", "；").replace("|", "／").replace("`", "'")
    s = s.replace('"', "'").replace("<", "&lt;").replace(">", "&gt;")
    s = s.replace("[", "(").replace("]", ")")
    return s


def _csv_safe(val: Any) -> str:
    s = _clean_line(val)
    if s and s[0] in ("=", "+", "-", "@", "\t"):
        return "'" + s
    return s


def _check_dup_ids(items: List[Any], label: str, errors: List[str]) -> Set[str]:
    seen: Set[str] = set()
    for idx, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            errors.append(f"{label}[{idx}] 必须是对象（object）")
            continue
        item_id = _norm(item.get("id"))
        if not item_id:
            continue
        if item_id in seen:
            errors.append(f"{label} ID 重复：{item_id}")
        else:
            seen.add(item_id)
    return seen


def run_validate(data: Any) -> Dict[str, Any]:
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
    sources = expect_list("sources")
    pipeline = expect_dict("pipeline")
    perm_sync = expect_dict("permissions_and_sync")
    eval_cases = expect_list("evaluation_cases")
    risks = expect_list("risks")

    title_val = meta.get("title")
    if title_val is not None and not isinstance(title_val, str):
        errors.append("字段 meta.title 必须是字符串（string）")
    elif not _norm(title_val):
        errors.append("缺少必填字段 meta.title")

    pmode = _norm(meta.get("project_mode")).lower()
    if pmode and pmode not in VALID_PROJECT_MODES:
        errors.append(f"meta.project_mode '{pmode}' 非法，应为 {', '.join(sorted(VALID_PROJECT_MODES))}")

    scale = _norm(meta.get("scale_tier")).lower()
    if scale and scale not in VALID_SCALE_TIERS:
        warnings.append(f"meta.scale_tier '{scale}' 不在常规枚举中（personal/team/enterprise）")

    route = _norm(meta.get("route")).lower()
    if route and route not in VALID_ROUTES:
        errors.append(f"meta.route '{route}' 非法，应为 {', '.join(sorted(VALID_ROUTES))}")

    perm_model = _norm(meta.get("permission_model")).lower()
    if perm_model and perm_model not in VALID_PERM_MODELS:
        errors.append(f"meta.permission_model '{perm_model}' 非法，应为 {', '.join(sorted(VALID_PERM_MODELS))}")

    # Assumptions duplicate check
    assumptions_raw = meta.get("assumptions")
    if assumptions_raw is not None:
        if not isinstance(assumptions_raw, list):
            errors.append("字段 meta.assumptions 必须是数组（array）")
        else:
            _check_dup_ids(assumptions_raw, "meta.assumptions", errors)

    # Duplicate ID checks
    source_ids = _check_dup_ids(sources, "sources", errors)
    _check_dup_ids(eval_cases, "evaluation_cases", errors)
    _check_dup_ids(risks, "risks", errors)

    if pmode != "partial" and not sources:
        warnings.append("sources 为空：建议盘点至少 1 类知识资料源或标注假设清单")

    # Anti-overengineering nudge
    if scale == "personal" and route in ("dedicated_hybrid_rerank", "structured_graph_hybrid"):
        warnings.append(
            f"精简提示：scale_tier 为 personal 却选择了重型路线 '{route}'，请确认是否真的无法用 direct_context / fulltext_search / managed_platform 满足"
        )

    # Permission & security hard checks
    filter_stage = _norm(perm_sync.get("filter_stage")).lower()
    if filter_stage and filter_stage not in VALID_FILTER_STAGES:
        errors.append(f"permissions_and_sync.filter_stage '{filter_stage}' 非法，应为 {', '.join(sorted(VALID_FILTER_STAGES))}")

    if perm_model == "unknown":
        warnings.append("上线阻断项：permission_model 为 unknown，严禁默认全员可见，需在上线前明确权限边界")
        if filter_stage == "prompt_only":
            errors.append("安全阻断：permission_model='unknown' 且 filter_stage='prompt_only'，禁止仅靠 Prompt 控制权限")

    if perm_model in ACL_PERM_MODELS:
        if filter_stage in ("prompt_only", "none"):
            errors.append(
                f"安全阻断：permission_model='{perm_model}' 但 filter_stage='{filter_stage}'，禁止仅靠 Prompt 或不过滤控制权限，必须改为 pre_retrieval 或 retrieval_time"
            )
        elif not filter_stage and pmode != "partial":
            warnings.append("安全提示：已声明 ACL 权限模型，但未填写 permissions_and_sync.filter_stage")

        meta_fields = pipeline.get("metadata_fields")
        if meta_fields is not None and not isinstance(meta_fields, list):
            errors.append("字段 pipeline.metadata_fields 必须是数组（array）")
        elif isinstance(meta_fields, list) and route in RAG_ROUTES:
            mf_set = {_norm(x).lower() for x in meta_fields}
            if perm_model == "tenant_doc_acl" and "tenant_id" not in mf_set:
                warnings.append("权限元数据提示：tenant_doc_acl 模式下建议 metadata_fields 包含 tenant_id")
            if "acl_tags" not in mf_set:
                warnings.append("权限元数据提示：ACL 模式下建议 metadata_fields 包含 acl_tags")

        if not _norm(perm_sync.get("revocation_strategy")) and pmode != "partial":
            warnings.append("撤权提示：未填写 permissions_and_sync.revocation_strategy，存在文档删除或调岗后旧切片泄露风险")
        if perm_sync.get("secondary_source_check") is not True and pmode != "partial":
            warnings.append("撤权提示：ACL 模式下建议启用 secondary_source_check（命中后二次核对权威权限表）")

    # Refresh & high-frequency updates check
    refresh_mode = _norm(perm_sync.get("refresh_mode")).lower()
    if refresh_mode and refresh_mode not in VALID_REFRESH_MODES:
        warnings.append(f"permissions_and_sync.refresh_mode '{refresh_mode}' 不在常规枚举中（manual/polling/webhook/cdc）")

    has_daily_or_rt = any(
        isinstance(s, dict) and _norm(s.get("update_freq")).lower() in ("daily", "realtime")
        for s in sources
    )
    has_version_risk = False
    if has_daily_or_rt and refresh_mode == "manual":
        warnings.append("更新一致性提示：存在 daily/realtime 高频更新资料源，但 refresh_mode 仍为 manual，容易产生新旧版本混答")

    # Parsing risk checks
    for idx, s in enumerate(sources, start=1):
        if not isinstance(s, dict):
            continue
        fmt = _norm(s.get("format")).lower()
        pr = s.get("parsing_risks")
        pr_set = {_norm(x).lower() for x in pr} if isinstance(pr, list) else set()
        if "version_conflict" in pr_set:
            has_version_risk = True
        if fmt == "scanned_pdf" and "ocr" not in pr_set:
            warnings.append(f"解析提示：资料源 {s.get('id') or idx} 为 scanned_pdf，建议标注 ocr 解析风险与抽检要求")
        if fmt == "docx" and "comments" not in pr_set and "version_conflict" not in pr_set:
            warnings.append(f"解析提示：资料源 {s.get('id') or idx} 为 docx，建议确认是否剔除修订线与内部批注")
        if fmt == "xlsx" and "table" not in pr_set:
            warnings.append(f"解析提示：资料源 {s.get('id') or idx} 为 xlsx，建议关注合并单元格与表头绑定策略")

    # Multilingual check
    langs = meta.get("languages")
    is_multilingual = isinstance(langs, list) and len({_norm(x).lower() for x in langs if _norm(x)}) >= 2
    if is_multilingual and route == "fulltext_search":
        warnings.append("多语言提示：当前为多语种资料但选择 fulltext_search，请核查分词器及跨语种检索是否满足需求")

    # Evaluation cases reference & enum check
    for idx, ec in enumerate(eval_cases, start=1):
        if not isinstance(ec, dict):
            continue
        ctype = _norm(ec.get("case_type")).lower()
        if ctype and ctype not in VALID_CASE_TYPES:
            warnings.append(f"evaluation_cases[{idx}] 的 case_type '{ctype}' 不在常规枚举中")
        exp_src = ec.get("expected_sources")
        if isinstance(exp_src, list) and (source_ids or pmode != "partial"):
            for sid in exp_src:
                sid_n = _norm(sid)
                if sid_n and sid_n not in source_ids:
                    errors.append(f"evaluation_cases[{idx}] ({ec.get('id') or idx}) 引用了不存在的资料源 '{sid_n}'")

    if perm_model in ACL_PERM_MODELS:
        if not any(isinstance(ec, dict) and _norm(ec.get("case_type")).lower() == "permission_denied" for ec in eval_cases):
            warnings.append("评测提示：ACL 权限知识库建议在 evaluation_cases 中至少包含 1 条 permission_denied 越权测试样例")

    if is_multilingual and eval_cases:
        if not any(isinstance(ec, dict) and _norm(ec.get("case_type")).lower() == "multilingual" for ec in eval_cases):
            warnings.append("评测提示：多语言知识库建议在 evaluation_cases 中至少包含 1 条 multilingual 跨语种样例")

    if (has_daily_or_rt or has_version_risk) and eval_cases:
        if not any(isinstance(ec, dict) and _norm(ec.get("case_type")).lower() == "stale_version" for ec in eval_cases):
            warnings.append("评测提示：存在高频更新或版本冲突风险，建议在 evaluation_cases 中补充 stale_version 旧版干扰样例")

    # Risks severity check
    for idx, r in enumerate(risks, start=1):
        if isinstance(r, dict):
            sev = _norm(r.get("severity")).lower()
            if sev and sev not in VALID_SEVERITIES:
                warnings.append(f"risks[{idx}] 的 severity '{sev}' 不在常规枚举中（critical/high/medium/low）")

    return {
        "status": "ok" if not errors else "invalid",
        "project_mode": pmode or "unspecified",
        "route": route or "unspecified",
        "source_count": len(sources),
        "eval_case_count": len(eval_cases),
        "errors": errors,
        "warnings": warnings,
        "disclaimer": DISCLAIMER,
    }


def build_ingestion_mmd(data: Dict[str, Any]) -> str:
    meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
    sources = [s for s in (data.get("sources") or []) if isinstance(s, dict)]
    pipe = data.get("pipeline") if isinstance(data.get("pipeline"), dict) else {}
    ps = data.get("permissions_and_sync") if isinstance(data.get("permissions_and_sync"), dict) else {}
    route = _norm(meta.get("route")).lower()
    perm_model = _norm(meta.get("permission_model")).lower()
    refresh = _mmd_label(ps.get("refresh_mode") or "按需同步")

    lines = ["flowchart LR"]
    if sources:
        for idx, s in enumerate(sources, start=1):
            sid = _mmd_id(s.get("id"), f"SRC{idx}")
            sname = _mmd_label(s.get("name") or f"资料源 {idx}")
            ufreq = _mmd_label(s.get("update_freq") or "")
            edge_lbl = f"{refresh} ({ufreq})" if ufreq else refresh
            lines.append(f'    {sid}["{sname}"]')
            lines.append(f'    {sid} -->|"{edge_lbl}"| PARSE')
    else:
        lines.append('    SRC["自有资料源"] --> PARSE')

    if route == "direct_context":
        lines.extend([
            '    PARSE["提取文本与页码"]',
            '    CTX["长上下文直塞 (无独立索引)"]',
            '    PARSE --> CTX',
        ])
        return "\n".join(lines) + "\n"

    chunking = _mmd_label(pipe.get("chunking_strategy") or "结构化切分")
    emb = _mmd_label(pipe.get("embedding_and_index") or "索引/存储")
    lines.extend([
        '    PARSE["解析与清洗 (去重/版本标记)"]',
        f'    CHUNK["切分与元数据 ({chunking})"]',
        f'    IDX[("{emb}")]',
        '    DLQ["失败死信队列"]',
        '    PARSE --> CHUNK -->|"原子切换 active"| IDX',
        '    PARSE -.->|"损坏/加密"| DLQ',
    ])
    if perm_model in (ACL_PERM_MODELS | {"unknown"}):
        lines.append('    DEL["撤权/删除高优同步"]')
        lines.append('    DEL -.->|"失效/移除"| IDX')
    return "\n".join(lines) + "\n"


def build_query_mmd(data: Dict[str, Any]) -> str:
    meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
    pipe = data.get("pipeline") if isinstance(data.get("pipeline"), dict) else {}
    ps = data.get("permissions_and_sync") if isinstance(data.get("permissions_and_sync"), dict) else {}
    route = _norm(meta.get("route")).lower()
    perm_model = _norm(meta.get("permission_model")).lower()
    rmode = _mmd_label(pipe.get("retrieval_mode") or route or "检索")
    fstage = _norm(ps.get("filter_stage")).lower()
    cite = _mmd_label(pipe.get("citation_mode") or "引用校验")
    sec_chk = ps.get("secondary_source_check") is True

    lines = ["flowchart LR"]
    if route == "direct_context" and perm_model in ("public", "single_owner", ""):
        lines.extend([
            '    USER["用户提问"] --> CTX["注入相关资料上下文"]',
            f'    CTX --> GEN["生成回答与溯源 ({cite})"]',
            '    GEN --> OUT["返回答案与页码引用"]',
        ])
        return "\n".join(lines) + "\n"

    needs_acl = perm_model in (ACL_PERM_MODELS | {"unknown"}) and fstage != "none"
    if needs_acl:
        lines.append('    USER["用户提问"] --> AUTH["身份鉴权与查询改写"]')
        lines.append(f'    AUTH --> FILTER["前置过滤 ({_mmd_label(fstage or "pre_retrieval")})"]')
        lines.append(f'    FILTER --> RET["检索召回 ({rmode})"]')
    else:
        lines.append(f'    USER["用户提问"] --> RET["检索召回 ({rmode})"]')

    if needs_acl and sec_chk:
        lines.append('    RET --> SEC_CHK["源权限二次校验"]')
        lines.append('    SEC_CHK --> CHECK{"是否有授权依据?"}')
    else:
        lines.append('    RET --> CHECK{"是否有依据?"}')

    deny_label = "统一拒答 (防存在性探测)" if needs_acl else "明确告知未找到依据"
    lines.extend([
        f'    CHECK -->|"否"| DENY["{deny_label}"]',
        f'    CHECK -->|"是"| GEN["生成回答与引用校验 ({cite})"]',
        '    GEN --> OUT["返回答案与来源锚点"]',
    ])
    return "\n".join(lines) + "\n"


def build_eval_csv(data: Dict[str, Any]) -> str:
    cases = [c for c in (data.get("evaluation_cases") or []) if isinstance(c, dict)]
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow([
        "id",
        "case_type",
        "acl_role",
        "question",
        "expected_behavior",
        "expected_sources",
        "retrieval_hit",
        "answer_score",
        "citation_ok",
        "leak_detected",
        "notes",
    ])
    for idx, c in enumerate(cases, start=1):
        srcs = "; ".join(_norm(x) for x in (c.get("expected_sources") or []) if _norm(x))
        writer.writerow([
            _csv_safe(c.get("id") or f"E{idx}"),
            _csv_safe(c.get("case_type") or "normal"),
            _csv_safe(c.get("acl_role") or ""),
            _csv_safe(c.get("question") or ""),
            _csv_safe(c.get("expected_behavior") or "answer_with_citation"),
            _csv_safe(srcs),
            "",
            "",
            "",
            "",
            _csv_safe(c.get("notes") or ""),
        ])
    return buf.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description="AI Knowledge Base Plan Validator & Exporter (S013)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_val = sub.add_parser("validate", help="Validate kb-plan JSON integrity and static permission/route rules")
    p_val.add_argument("--input", required=True)
    p_val.add_argument("--output")

    p_mmd = sub.add_parser("export-mermaid", help="Export safe ingestion and query Mermaid (.mmd) diagrams")
    p_mmd.add_argument("--input", required=True)
    p_mmd.add_argument("--out-dir", required=True)

    p_csv = sub.add_parser("export-eval-csv", help="Export evaluation-dataset.csv template with formula-injection safety")
    p_csv.add_argument("--input", required=True)
    p_csv.add_argument("--output", required=True)

    args = parser.parse_args()
    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "error", "message": f"无法读取或解析 JSON：{exc}"}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1

    if args.cmd == "validate":
        res = run_validate(data)
        txt = json.dumps(res, ensure_ascii=False, indent=2)
        if args.output:
            Path(args.output).write_text(txt, encoding="utf-8")
        else:
            print(txt)
        return 0 if res["status"] == "ok" else 1

    if args.cmd == "export-mermaid":
        res = run_validate(data)
        if res["status"] != "ok":
            print(json.dumps(res, ensure_ascii=False, indent=2), file=sys.stderr)
            return 1
        out_dir = Path(args.out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        p_ing = out_dir / "kb-ingestion.mmd"
        p_qry = out_dir / "kb-query-retrieval.mmd"
        p_ing.write_text(build_ingestion_mmd(data), encoding="utf-8")
        p_qry.write_text(build_query_mmd(data), encoding="utf-8")
        print(json.dumps({"status": "exported_mermaid", "files": [str(p_ing), str(p_qry)], "validation": res}, ensure_ascii=False, indent=2))
        return 0

    if args.cmd == "export-eval-csv":
        res = run_validate(data)
        if res["status"] != "ok":
            print(json.dumps(res, ensure_ascii=False, indent=2), file=sys.stderr)
            return 1
        out_p = Path(args.output)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(build_eval_csv(data), encoding="utf-8-sig")
        print(json.dumps({"status": "exported_eval_csv", "output": str(out_p), "validation": res}, ensure_ascii=False, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
