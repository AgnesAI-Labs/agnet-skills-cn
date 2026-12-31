#!/usr/bin/env python3
"""Deterministic helper for S009 product-feature-planner (stdlib only).

Designed strictly as an optional mechanical checker for:
  1. validate-and-plan  Dependency cycle & cross-release inversion detection,
                        resource capacity math (OK / TIGHT / OVERLOADED / conditional),
                        field completeness, evidence mix, and multi-archetype NFR hints.
  2. check-mvp-closure  End-to-end MVP value-path closure (hard + advisory nodes)
                        and hypothesis validation criteria checks.
  3. compare-versions   Diff two release plans or As-Is vs To-Be lists (with --scope-only).

Does NOT replace product judgment, feature ideation, or creative solution design.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple


RELEASE_RANK = {
    "v1": 1, "mvp": 1, "r1": 1, "must": 1,
    "v1.1": 2, "v1.5": 2, "should": 2,
    "v2": 3, "r2": 3, "later": 3,
    "v3": 4, "r3": 4, "future": 4,
    "out_of_scope": 99, "out-of-scope": 99, "dropped": 99, "deprecated": 99,
}

NFR_SUGGESTIONS_BY_ARCHETYPE: Dict[str, List[Tuple[str, str]]] = {
    "ai_app": [
        ("ai_fallback", "AI 调用超时/失败降级与人工可编辑兜底"),
        ("ai_cost_guard", "单用户/全局 Token 成本与调用频次上限"),
        ("privacy_auth", "基础权限隔离与敏感数据脱敏/使用声明"),
    ],
    "saas": [
        ("tenant_isolation", "多租户数据隔离与角色权限边界（RBAC）"),
        ("audit_logging", "关键业务操作日志与核心错误监控"),
        ("privacy_auth", "数据传输加密与基础隐私合规"),
    ],
    "billing_membership": [
        ("payment_idempotency", "支付与权益发放幂等性（防重复扣费/发权益）"),
        ("state_consistency", "开通/续费/升降级/到期/退款状态一致性与对账留痕"),
    ],
    "internal_tool": [
        ("internal_auth", "内部账号认证与敏感操作权限控制"),
        ("audit_logging", "关键数据修改留痕与误操作恢复"),
    ],
    "web_app": [
        ("privacy_auth", "基础账号权限与隐私保护"),
        ("reliability_ux", "核心流程错误提示、限流与首屏可用性"),
    ],
    "platform": [
        ("dual_side_auth", "供需双侧角色权限与运营审核后台"),
        ("risk_control", "基础风控、防刷与争议处理机制"),
    ],
}


def _norm(val: Any) -> str:
    return str(val or "").strip()


def _release_order(rel: str) -> int:
    key = _norm(rel).lower().replace(" ", "_")
    return RELEASE_RANK.get(key, 50)


def _detect_cycles(graph: Dict[str, List[str]]) -> List[List[str]]:
    visited: Set[str] = set()
    stack: List[str] = []
    on_stack: Set[str] = set()
    cycles: List[List[str]] = []

    def dfs(node: str):
        visited.add(node)
        stack.append(node)
        on_stack.add(node)
        for nxt in graph.get(node, []):
            if nxt not in graph:
                continue
            if nxt not in visited:
                dfs(nxt)
            elif nxt in on_stack:
                idx = stack.index(nxt)
                cycles.append(stack[idx:] + [nxt])
        stack.pop()
        on_stack.remove(node)

    for n in graph:
        if n not in visited:
            dfs(n)
    return cycles


def _resolve_archetypes(payload: Dict[str, Any]) -> List[str]:
    raw_list = payload.get("product_types")
    if isinstance(raw_list, list) and raw_list:
        return [_norm(x).lower() for x in raw_list if _norm(x)]
    single = _norm(payload.get("product_type") or "saas").lower()
    return [single] if single else ["saas"]


def run_validate_and_plan(payload: Dict[str, Any]) -> Dict[str, Any]:
    features: List[Dict[str, Any]] = payload.get("features") or []
    if not features:
        return {"status": "no_features", "message": "未提供 features 列表，无法执行依赖与容量检查。"}

    archetypes = _resolve_archetypes(payload)
    risk_level = _norm(payload.get("risk_level") or "medium").lower()
    capacity_cfg = payload.get("capacity") or {}

    feat_map: Dict[str, Dict[str, Any]] = {}
    graph: Dict[str, List[str]] = {}
    missing_fields: List[Dict[str, Any]] = []
    evidence_counts: Dict[str, int] = defaultdict(int)
    high_cost_assumption_risks: List[Dict[str, Any]] = []
    by_release: Dict[str, Dict[str, Any]] = defaultdict(
        lambda: {"count": 0, "effort_days": None, "estimated_count": 0, "feature_ids": []}
    )

    required_keys = ("id", "name", "purpose", "priority", "target_release", "acceptance_criteria")

    for idx, f in enumerate(features, start=1):
        fid = _norm(f.get("id")) or f"F{idx:02d}"
        feat_map[fid] = f
        deps = [d.strip() for d in (f.get("dependencies") or []) if _norm(d)]
        graph[fid] = deps

        miss = [k for k in required_keys if not _norm(f.get(k))]
        if miss:
            missing_fields.append({"id": fid, "name": _norm(f.get("name")), "missing_fields": miss})

        rel = _norm(f.get("target_release")) or "unassigned"
        eff = f.get("effort_days")
        has_eff = eff is not None and str(eff).strip() != ""
        eff_val = float(eff) if has_eff else None
        by_release[rel]["count"] += 1
        by_release[rel]["feature_ids"].append(fid)
        if eff_val is not None:
            by_release[rel]["estimated_count"] += 1
            prev = by_release[rel]["effort_days"] or 0.0
            by_release[rel]["effort_days"] = round(prev + eff_val, 1)

        ev = _norm(f.get("evidence_type") or "unspecified").lower()
        evidence_counts[ev] += 1

        eff_size = _norm(f.get("effort_size")).upper()
        prio = _norm(f.get("priority")).lower()
        is_high_risk_assumption = (
            ev == "unverified_assumption"
            and _release_order(rel) == 1
            and (
                (eff_val is not None and eff_val >= 5)
                or eff_size in ("L", "XL")
                or (eff_val is None and prio in ("must", "p0"))
            )
        )
        if is_high_risk_assumption:
            high_cost_assumption_risks.append({
                "id": fid,
                "name": _norm(f.get("name")),
                "effort_days": eff_val,
                "effort_size": eff_size or None,
                "suggestion": "该 V1 核心/高成本功能目前仅基于待验证假设，建议先通过访谈、可点击原型、Concierge 人工服务或 PoC 验证后再投入完整研发。",
            })

    # 1. Dependency audits: missing ref, cycles, cross-release inversion
    missing_dep_refs: List[Dict[str, str]] = []
    inversions: List[Dict[str, Any]] = []
    for fid, deps in graph.items():
        f_rel = _norm(feat_map[fid].get("target_release"))
        f_rank = _release_order(f_rel)
        for d in deps:
            if d not in feat_map:
                missing_dep_refs.append({"feature_id": fid, "missing_dependency": d})
                continue
            d_rel = _norm(feat_map[d].get("target_release"))
            d_rank = _release_order(d_rel)
            if f_rank < 99 and d_rank > f_rank:
                inversions.append({
                    "feature_id": fid,
                    "feature_release": f_rel,
                    "depends_on": d,
                    "dependency_release": d_rel,
                    "fix_options": [
                        f"将前置依赖 {d} 提前至 {f_rel}",
                        f"或将 {fid} 顺延至 {d_rel} 及之后",
                    ],
                })
    cycles = _detect_cycles(graph)

    # 2. Capacity check (only when capacity inputs are provided; never invent timelines)
    devs = capacity_cfg.get("developers")
    work_days = capacity_cfg.get("work_days")
    eff_factor = float(capacity_cfg.get("effective_factor", 0.70))
    capacity_report: Dict[str, Any]
    if devs and work_days:
        total_raw = float(devs) * float(work_days)
        effective_days = round(total_raw * eff_factor, 1)
        v1_buckets = [v for k, v in by_release.items() if _release_order(k) == 1]
        v1_effort = round(sum((v["effort_days"] or 0.0) for v in v1_buckets), 1)
        util_pct = round((v1_effort / effective_days) * 100, 1) if effective_days > 0 else 0.0
        status = "OK" if util_pct <= 90 else ("TIGHT" if util_pct <= 105 else "OVERLOADED")
        suggestions: List[str] = []
        if status == "OVERLOADED":
            suggestions = [
                "优先保留端到端核心闭环功能，将 Should/增强项顺延至 V1.1/V2",
                "对高工时非核心环节采用降级形态（人工配置/固定模板/标准导出替代全自动引擎）",
                "同步检查顺延项的下游依赖，避免产生新的版本倒挂",
            ]
        elif status == "TIGHT":
            suggestions = [
                f"当前产能负荷率 {util_pct}%（缓冲余量极小），若含第三方平台审核/授权或前后端技能错配风险，请于 Day 1 并行启动外部审批并预留降级预案",
            ]
        capacity_report = {
            "mode": "capacity_checked",
            "developers": devs,
            "work_days": work_days,
            "effective_factor": eff_factor,
            "effective_capacity_days": effective_days,
            "v1_estimated_effort_days": v1_effort,
            "utilization_pct": util_pct,
            "status": status,
            "overload_gap_days": max(0.0, round(v1_effort - effective_days, 1)),
            "rebalance_suggestions": suggestions,
        }
    else:
        capacity_report = {
            "mode": "conditional_scope",
            "note": "未提供明确团队人数或周期约束，不虚构研发工期；当前范围为条件化规划，待确认研发产能后再做工期对齐。",
        }

    # 3. Risk-calibrated multi-archetype NFR suggestions (merged & deduplicated)
    covered_nfrs = {_norm(x).lower() for x in (payload.get("covered_nfrs") or [])}
    suggested_nfrs = []
    seen_nfr: Set[str] = set()
    if risk_level != "low":
        for arch in archetypes:
            for code, desc in NFR_SUGGESTIONS_BY_ARCHETYPE.get(arch, NFR_SUGGESTIONS_BY_ARCHETYPE["saas"]):
                if code not in covered_nfrs and code not in seen_nfr:
                    seen_nfr.add(code)
                    suggested_nfrs.append({"nfr_key": code, "archetype": arch, "recommendation": desc})

    return {
        "status": "ok",
        "product_types": archetypes,
        "risk_level": risk_level,
        "summary": {
            "total_features": len(features),
            "by_release": dict(by_release),
            "evidence_mix": dict(evidence_counts),
        },
        "dependency_audit": {
            "circular_dependencies": cycles,
            "dependency_inversions": inversions,
            "missing_dependency_refs": missing_dep_refs,
            "is_consistent": not cycles and not inversions and not missing_dep_refs,
        },
        "capacity_audit": capacity_report,
        "completeness_issues": missing_fields,
        "high_cost_assumption_risks": high_cost_assumption_risks,
        "suggested_nfr_considerations": suggested_nfrs,
    }


def run_check_mvp_closure(payload: Dict[str, Any]) -> Dict[str, Any]:
    features: List[Dict[str, Any]] = payload.get("features") or []
    hypotheses: List[Dict[str, Any]] = payload.get("hypotheses") or []
    mvp_artifact_type = _norm(payload.get("mvp_artifact_type") or "runnable_mvp").lower()

    v1_feats = [f for f in features if _release_order(_norm(f.get("target_release"))) == 1]
    covered_nodes: Set[str] = set()
    for f in v1_feats:
        nodes = f.get("value_path_nodes")
        if isinstance(nodes, list):
            for n in nodes:
                if _norm(n):
                    covered_nodes.add(_norm(n).lower())
        single = _norm(f.get("value_path_node")).lower()
        if single:
            covered_nodes.add(single)

    required_nodes = {"trigger", "core_action", "value_output"}
    missing_nodes = sorted(required_nodes - covered_nodes)
    advisory_nodes = {"setup_input", "feedback"}
    missing_advisory = sorted(advisory_nodes - covered_nodes)

    warnings: List[str] = []
    if mvp_artifact_type in ("prototype", "figma", "poc", "deck"):
        warnings.append(
            f"当前形态标注为 {mvp_artifact_type}：原型或单点技术 PoC 属于前置验证手段，不等同于可运行 MVP，请在决策文档中明确区分。"
        )
    if missing_nodes:
        warnings.append(
            f"MVP 端到端闭环不完整，缺少必选节点：{', '.join(missing_nodes)}。请勿为了缩减功能数量而删断核心价值闭环。"
        )
    if missing_advisory:
        warnings.append(
            f"软性提醒：V1 尚未显式覆盖 {', '.join(missing_advisory)}（冷启动准备或反馈/留存回流节点），建议确认是否需要最轻量化兜底。"
        )

    hyp_issues: List[Dict[str, Any]] = []
    for idx, h in enumerate(hypotheses, start=1):
        hid = _norm(h.get("id")) or f"H{idx:02d}"
        miss = [
            k for k in ("statement", "validation_method", "metric", "observation_window", "continue_threshold", "pivot_or_kill_threshold")
            if not _norm(h.get(k))
        ]
        if miss:
            hyp_issues.append({"id": hid, "missing_fields": miss})

    return {
        "status": "ok",
        "v1_feature_count": len(v1_feats),
        "covered_value_path_nodes": sorted(covered_nodes),
        "missing_value_path_nodes": missing_nodes,
        "missing_advisory_nodes": missing_advisory,
        "end_to_end_closure_ok": len(missing_nodes) == 0,
        "hypothesis_issues": hyp_issues,
        "warnings": warnings,
    }


def run_compare_versions(baseline: Dict[str, Any], candidate: Dict[str, Any], scope_only: bool = False) -> Dict[str, Any]:
    b_map = {_norm(f.get("id")): f for f in (baseline.get("features") or []) if _norm(f.get("id"))}
    c_map = {_norm(f.get("id")): f for f in (candidate.get("features") or []) if _norm(f.get("id"))}

    compare_keys = (
        ("priority", "target_release", "effort_days", "dependencies")
        if scope_only
        else ("name", "purpose", "priority", "target_release", "effort_days", "dependencies", "acceptance_criteria")
    )

    added, removed_or_deprecated, modified, unchanged = [], [], [], []

    for fid, cf in c_map.items():
        if fid not in b_map:
            added.append({
                "id": fid,
                "name": _norm(cf.get("name")),
                "target_release": _norm(cf.get("target_release")),
                "effort_days": cf.get("effort_days"),
            })
        else:
            bf = b_map[fid]
            diffs = {}
            for k in compare_keys:
                if bf.get(k) != cf.get(k):
                    diffs[k] = {"from": bf.get(k), "to": cf.get(k)}
            if diffs:
                modified.append({"id": fid, "name": _norm(cf.get("name")), "changes": diffs})
            else:
                unchanged.append(fid)

    for fid, bf in b_map.items():
        if fid not in c_map:
            entry = {
                "id": fid,
                "name": _norm(bf.get("name")),
                "previous_release": _norm(bf.get("target_release")),
            }
            if _norm(bf.get("replaced_by")):
                entry["replaced_by"] = _norm(bf.get("replaced_by"))
            removed_or_deprecated.append(entry)

    b_has_eff = any(f.get("effort_days") is not None for f in b_map.values())
    c_has_eff = any(f.get("effort_days") is not None for f in c_map.values())
    b_effort = round(sum(float(f.get("effort_days") or 0) for f in b_map.values()), 1) if b_has_eff else None
    c_effort = round(sum(float(f.get("effort_days") or 0) for f in c_map.values()), 1) if c_has_eff else None

    return {
        "status": "ok",
        "scope_only": scope_only,
        "baseline_label": _norm(baseline.get("label") or "Baseline"),
        "candidate_label": _norm(candidate.get("label") or "Candidate"),
        "counts": {
            "added": len(added),
            "modified": len(modified),
            "removed_or_deprecated": len(removed_or_deprecated),
            "unchanged": len(unchanged),
        },
        "effort_comparison_days": {
            "baseline_total": b_effort,
            "candidate_total": c_effort,
            "delta": round(c_effort - b_effort, 1) if (b_effort is not None and c_effort is not None) else None,
        },
        "added": added,
        "modified": modified,
        "removed_or_deprecated": removed_or_deprecated,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Product Feature Planner deterministic helper")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_val = sub.add_parser("validate-and-plan", help="Audit dependencies, capacity, completeness, and NFRs")
    p_val.add_argument("--input", required=True)
    p_val.add_argument("--output")

    p_mvp = sub.add_parser("check-mvp-closure", help="Verify MVP end-to-end value path and validation criteria")
    p_mvp.add_argument("--input", required=True)
    p_mvp.add_argument("--output")

    p_cmp = sub.add_parser("compare-versions", help="Compare baseline vs candidate release scope")
    p_cmp.add_argument("--baseline", required=True)
    p_cmp.add_argument("--candidate", required=True)
    p_cmp.add_argument("--scope-only", action="store_true", help="Ignore wording-only changes")
    p_cmp.add_argument("--output")

    args = parser.parse_args()

    if args.cmd == "validate-and-plan":
        res = run_validate_and_plan(json.loads(Path(args.input).read_text(encoding="utf-8")))
    elif args.cmd == "check-mvp-closure":
        res = run_check_mvp_closure(json.loads(Path(args.input).read_text(encoding="utf-8")))
    elif args.cmd == "compare-versions":
        b = json.loads(Path(args.baseline).read_text(encoding="utf-8"))
        c = json.loads(Path(args.candidate).read_text(encoding="utf-8"))
        res = run_compare_versions(b, c, scope_only=args.scope_only)
    else:
        return 1

    text = json.dumps(res, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
