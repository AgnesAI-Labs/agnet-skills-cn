#!/usr/bin/env python3
"""Deterministic Architecture Spec Validator & Mermaid/Markdown Exporter (S012).

Important boundary:
  This script checks structural referential integrity, duplicate IDs,
  field types, brownfield change_type coverage, static trust-boundary hints,
  and safe Mermaid/Markdown export. Passing validation does NOT guarantee that
  an architecture is correct, secure, or production-ready.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Set


VALID_CHANGE_TYPES = {"keep", "modify", "add", "deprecate"}
VALID_PROJECT_MODES = {"greenfield", "brownfield", "review", "partial"}
VALID_EXECUTION_PATTERNS = {"direct_llm", "workflow", "single_agent", "multi_agent", "hybrid"}
VALID_ZONE_LEVELS = {"untrusted", "trusted_internal", "restricted", "sensitive_internal", "external"}
VALID_SYNC_MODES = {"sync", "async", "stream"}
VALID_DATA_CLASSIFICATIONS = {"public", "internal", "confidential", "regulated"}
VALID_AI_QUALITY_LAYERS = {
    "system_runtime",
    "model_output",
    "task_completion",
    "user_experience",
    "cost_efficiency",
}
VALID_RISK_SEVERITIES = {"critical", "high", "medium", "low"}
UNTRUSTED_OR_EXTERNAL_LEVELS = {"untrusted", "external"}
SENSITIVE_LEVELS = {"sensitive_internal"}
SENSITIVE_DATA_CLASSES = {"confidential", "regulated"}


def _norm(val: Any) -> str:
    return str(val or "").strip()


def _clean_line(val: Any) -> str:
    return _norm(val).replace("\r\n", " ").replace("\n", " ").replace("\r", " ")


def _md_esc(val: Any) -> str:
    return _clean_line(val).replace("|", "\\|")


def _mmd_id(raw: Any, fallback: str = "NODE") -> str:
    text = _norm(raw)
    if not text:
        return fallback
    sanitized = re.sub(r"[^A-Za-z0-9_]", "_", text)
    # Prevent collisions when non-ASCII or punctuation characters are sanitized away.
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
    s = s.replace('"', "'").replace("<", "&lt;").replace(">", "&gt;")
    s = s.replace("[", "(").replace("]", ")")
    s = s.replace("|", "／").replace("`", "'").replace(";", "；")
    return s


def _check_dup_ids(items: List[Any], label: str, id_prefix: str, errors: List[str]) -> None:
    seen: Set[str] = set()
    for idx, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            errors.append(f"{label}[{idx}] 必须是对象")
            continue
        item_id = _norm(item.get("id"))
        if not item_id:
            continue
        if item_id in seen:
            errors.append(f"{label} ID 重复：{item_id}")
        else:
            seen.add(item_id)


def run_validate(data: Any) -> Dict[str, Any]:
    disclaimer = "脚本仅校验结构引用与静态规则，不代表架构本身正确、安全或可落地。"
    if not isinstance(data, dict):
        return {
            "status": "invalid",
            "component_count": 0,
            "flow_count": 0,
            "errors": ["顶层 JSON 必须是对象（object）"],
            "warnings": [],
            "disclaimer": disclaimer,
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
    zones = expect_list("trust_zones")
    comps = expect_list("components")
    flows = expect_list("flows")
    seqs = expect_list("sequence_diagrams")
    apis = expect_list("api_contracts")
    sec_controls = expect_list("security_controls")
    rel_controls = expect_list("reliability_controls")
    ai_q = expect_list("ai_quality_controls")
    risks = expect_list("risks")
    adrs = expect_list("adrs")
    _ = expect_dict("feasibility_and_cost")

    if not _norm(meta.get("title")):
        errors.append("缺少必填字段 meta.title")
    pmode = _norm(meta.get("project_mode")).lower()
    if pmode and pmode not in VALID_PROJECT_MODES:
        errors.append(f"meta.project_mode '{pmode}' 非法，应为 {', '.join(sorted(VALID_PROJECT_MODES))}")
    pat = _norm(meta.get("execution_pattern")).lower()
    if pat and pat not in VALID_EXECUTION_PATTERNS:
        warnings.append(f"meta.execution_pattern '{pat}' 不在常规枚举中：{', '.join(sorted(VALID_EXECUTION_PATTERNS))}")

    if not comps:
        errors.append("components 不能为空，至少需要 1 个组件")

    # Trust zones index
    zone_levels: Dict[str, str] = {}
    for idx, z in enumerate(zones, start=1):
        if not isinstance(z, dict):
            errors.append(f"trust_zones[{idx}] 必须是对象")
            continue
        zid = _norm(z.get("id"))
        zlevel = _norm(z.get("level")).lower()
        if not zid:
            errors.append(f"trust_zones[{idx}] 缺少 id")
        elif zid in zone_levels:
            errors.append(f"信任边界 ID 重复：{zid}")
        else:
            zone_levels[zid] = zlevel
        if zlevel and zlevel not in VALID_ZONE_LEVELS:
            warnings.append(f"trust_zones[{idx}] ({zid or idx}) 的 level '{zlevel}' 不在常规枚举中")

    # Components index
    comp_map: Dict[str, Dict[str, Any]] = {}
    for idx, c in enumerate(comps, start=1):
        if not isinstance(c, dict):
            errors.append(f"components[{idx}] 必须是对象")
            continue
        cid = _norm(c.get("id"))
        if not cid:
            errors.append(f"components[{idx}] 缺少 id")
            continue
        if cid in comp_map:
            errors.append(f"组件 ID 重复：{cid}")
            continue
        comp_map[cid] = c
        if not _norm(c.get("name")):
            errors.append(f"组件 {cid} 缺少 name")
        zid = _norm(c.get("zone_id"))
        if zid:
            if not zone_levels:
                warnings.append(f"组件 {cid} 指定了 zone_id '{zid}'，但未定义 trust_zones")
            elif zid not in zone_levels:
                errors.append(f"组件 {cid} 引用了不存在的 zone_id '{zid}'")
        ctype = _norm(c.get("change_type")).lower()
        if ctype and ctype not in VALID_CHANGE_TYPES:
            errors.append(
                f"组件 {cid} 的 change_type '{ctype}' 非法，应为 keep/modify/add/deprecate（如指代 existing/new 请映射为 keep/add）"
            )
        elif pmode == "brownfield" and not ctype:
            warnings.append(f"存量改造模式下组件 {cid} 缺少 change_type（keep/modify/add/deprecate）")

    valid_cids: Set[str] = set(comp_map.keys())

    # Component dependencies referential integrity
    for cid, c in comp_map.items():
        deps = c.get("dependencies")
        if deps is not None and not isinstance(deps, list):
            errors.append(f"组件 {cid} 的 dependencies 必须是数组")
            continue
        for dep in (deps or []):
            dep_id = _norm(dep)
            if dep_id and dep_id not in valid_cids:
                errors.append(f"组件 {cid} 的 dependencies 引用了不存在的组件 '{dep_id}'")

    # Flows referential integrity & static trust-boundary checks
    seen_fids: Set[str] = set()
    has_cross_boundary = False
    for idx, fl in enumerate(flows, start=1):
        if not isinstance(fl, dict):
            errors.append(f"flows[{idx}] 必须是对象")
            continue
        fid = _norm(fl.get("id")) or f"F{idx}"
        if fid in seen_fids:
            errors.append(f"数据流 ID 重复：{fid}")
        seen_fids.add(fid)

        sync_mode = _norm(fl.get("sync_mode")).lower()
        if sync_mode and sync_mode not in VALID_SYNC_MODES:
            warnings.append(f"数据流 {fid} 的 sync_mode '{sync_mode}' 不在常规枚举中（sync/async/stream）")
        data_cls = _norm(fl.get("data_classification")).lower()
        if data_cls and data_cls not in VALID_DATA_CLASSIFICATIONS:
            warnings.append(f"数据流 {fid} 的 data_classification '{data_cls}' 不在常规枚举中（public/internal/confidential/regulated）")

        src = _norm(fl.get("from"))
        dst = _norm(fl.get("to"))
        if src not in valid_cids:
            errors.append(f"数据流 {fid} 的 from='{src}' 未匹配任何组件 ID")
        if dst not in valid_cids:
            errors.append(f"数据流 {fid} 的 to='{dst}' 未匹配任何组件 ID")
        if src in valid_cids and dst in valid_cids:
            sz = zone_levels.get(_norm(comp_map[src].get("zone_id")), "")
            dz = zone_levels.get(_norm(comp_map[dst].get("zone_id")), "")
            if sz and dz and sz != dz:
                has_cross_boundary = True
            if sz in UNTRUSTED_OR_EXTERNAL_LEVELS and dz in SENSITIVE_LEVELS:
                warnings.append(
                    f"安全提示：数据流 {fid} ({src} -> {dst}) 从不可信/外部区域直连敏感数据区，请核实是否经过鉴权与隔离层"
                )
            if data_cls in SENSITIVE_DATA_CLASSES and dz == "external":
                warnings.append(
                    f"高风险安全提示：数据流 {fid} ({src} -> {dst}) 将 {data_cls} 数据发往外部区域，请核查脱敏、零训练条款或私有化部署"
                )
            if sz != dz and dz == "external" and not fl.get("timeout_ms"):
                warnings.append(f"可靠性提示：外部调用流 {fid} ({src} -> {dst}) 未填写 timeout_ms 超时配置")
            if sz != dz and fl.get("auth_required") is False and (dz in SENSITIVE_LEVELS or dz == "external"):
                warnings.append(f"安全提示：跨边界流 {fid} ({src} -> {dst}) 标注 auth_required=false，请复核是否确属公开免鉴权调用")

    if has_cross_boundary and not sec_controls:
        warnings.append("安全提示：存在跨信任边界数据流，但 security_controls 为空，建议补充鉴权、隔离或脱敏控制措施")

    # Sequence diagrams duplicate ID & referential integrity
    _check_dup_ids(seqs, "sequence_diagrams", "SEQ", errors)
    for idx, seq in enumerate(seqs, start=1):
        if not isinstance(seq, dict):
            continue
        sid = _norm(seq.get("id")) or f"SEQ{idx}"
        steps = seq.get("steps")
        if steps is not None and not isinstance(steps, list):
            errors.append(f"时序图 {sid} 的 steps 必须是数组")
            continue
        for s_idx, st in enumerate(steps or [], start=1):
            if not isinstance(st, dict):
                errors.append(f"时序图 {sid} step[{s_idx}] 必须是对象")
                continue
            s_from = _norm(st.get("from"))
            s_to = _norm(st.get("to"))
            if s_from and s_from not in valid_cids:
                errors.append(f"时序图 {sid} step[{s_idx}] from='{s_from}' 未匹配任何组件 ID")
            if s_to and s_to not in valid_cids:
                errors.append(f"时序图 {sid} step[{s_idx}] to='{s_to}' 未匹配任何组件 ID")

    # API contracts, ADRs, risks duplicate IDs & component referential integrity
    _check_dup_ids(apis, "api_contracts", "API", errors)
    _check_dup_ids(adrs, "adrs", "ADR", errors)
    _check_dup_ids(risks, "risks", "R", errors)

    for idx, api in enumerate(apis, start=1):
        if isinstance(api, dict):
            ref = _norm(api.get("component_id"))
            if ref and ref not in valid_cids:
                errors.append(f"api_contracts[{idx}] component_id='{ref}' 未匹配任何组件 ID")
    for idx, sc in enumerate(sec_controls, start=1):
        if not isinstance(sc, dict):
            errors.append(f"security_controls[{idx}] 必须是对象")
            continue
        ref = _norm(sc.get("owner_component"))
        if ref and ref not in valid_cids:
            errors.append(f"security_controls[{idx}] owner_component='{ref}' 未匹配任何组件 ID")
    for idx, rc in enumerate(rel_controls, start=1):
        if not isinstance(rc, dict):
            errors.append(f"reliability_controls[{idx}] 必须是对象")
            continue
        ref = _norm(rc.get("component_id"))
        if ref and ref not in valid_cids:
            errors.append(f"reliability_controls[{idx}] component_id='{ref}' 未匹配任何组件 ID")

    # Enum checks on ai_quality_controls & risks
    for idx, q in enumerate(ai_q, start=1):
        if not isinstance(q, dict):
            errors.append(f"ai_quality_controls[{idx}] 必须是对象")
            continue
        qlayer = _norm(q.get("layer")).lower()
        if qlayer and qlayer not in VALID_AI_QUALITY_LAYERS:
            warnings.append(f"ai_quality_controls[{idx}] 的 layer '{qlayer}' 不在 5 层质量评估枚举中")
    for idx, r in enumerate(risks, start=1):
        if isinstance(r, dict):
            sev = _norm(r.get("severity")).lower()
            if sev and sev not in VALID_RISK_SEVERITIES:
                warnings.append(f"risks[{idx}] 的 severity '{sev}' 不在常规枚举中（critical/high/medium/low）")

    # Light, non-blocking hygiene nudges
    scale = _norm(meta.get("scale_tier")).lower()
    if scale == "mvp" and pat == "multi_agent":
        warnings.append("精简提示：scale_tier 为 mvp 却采用 multi_agent，请在 pattern_rationale 中确认是否确有必要而非过度设计")
    if pmode == "review" and not risks:
        warnings.append("评审模式提示：建议补充 risks 风险清单与优化优先级")
    if pmode in ("greenfield", "brownfield") and not ai_q:
        warnings.append("质量评估提示：未填写 ai_quality_controls，建议至少补充输出校验、任务完成度或回归评估机制")

    return {
        "status": "ok" if not errors else "invalid",
        "project_mode": pmode or "unspecified",
        "component_count": len(comp_map),
        "flow_count": len(flows),
        "sequence_count": len(seqs),
        "errors": errors,
        "warnings": warnings,
        "disclaimer": disclaimer,
    }


def build_system_context_mmd(data: Dict[str, Any]) -> str:
    meta = data.get("meta") or {}
    zones = {z.get("id"): _norm(z.get("level")).lower() for z in (data.get("trust_zones") or []) if isinstance(z, dict)}
    comps = [c for c in (data.get("components") or []) if isinstance(c, dict)]
    title = _mmd_label(meta.get("title") or "AI 应用系统")
    lines = ["flowchart LR", f'    SYS["{title}"]']
    seen_users: Set[str] = set()
    seen_ext: Set[str] = set()
    for c in comps:
        zl = zones.get(c.get("zone_id"), "")
        if zl == "untrusted":
            nid = _mmd_id(c.get("id"))
            if nid in seen_users:
                continue
            seen_users.add(nid)
            lines.append(f'    {nid}["{_mmd_label(c.get("name"))}"]')
            lines.append(f'    {nid} -->|"访问/请求"| SYS')
        elif zl == "external":
            nid = _mmd_id(c.get("id"))
            if nid in seen_ext:
                continue
            seen_ext.add(nid)
            lines.append(f'    {nid}["{_mmd_label(c.get("name"))}"]')
            lines.append(f'    SYS -->|"受控调用"| {nid}')
    if not seen_users:
        lines.insert(2, '    USER["用户 / 终端"] -->|"请求"| SYS')
    return "\n".join(lines) + "\n"


def build_component_diagram_mmd(data: Dict[str, Any]) -> str:
    zones = [z for z in (data.get("trust_zones") or []) if isinstance(z, dict)]
    comps = [c for c in (data.get("components") or []) if isinstance(c, dict)]
    flows = [f for f in (data.get("flows") or []) if isinstance(f, dict)]
    pmode = _norm((data.get("meta") or {}).get("project_mode")).lower()

    lines = ["flowchart TB"]
    grouped: Dict[str, List[Dict[str, Any]]] = {}
    unzoned: List[Dict[str, Any]] = []
    zone_names = {_norm(z.get("id")): _norm(z.get("name")) or _norm(z.get("id")) for z in zones}

    for c in comps:
        zid = _norm(c.get("zone_id"))
        if zid and zid in zone_names:
            grouped.setdefault(zid, []).append(c)
        else:
            unzoned.append(c)

    def node_line(c: Dict[str, Any]) -> str:
        nid = _mmd_id(c.get("id"))
        label = _mmd_label(c.get("name"))
        if pmode == "brownfield" and _norm(c.get("change_type")):
            label = f"[{_norm(c.get('change_type')).upper()}] {label}"
        layer = _norm(c.get("layer")).lower()
        if "data" in layer or "store" in layer:
            return f'{nid}[("{label}")]'
        return f'{nid}["{label}"]'

    for z in zones:
        zid = _norm(z.get("id"))
        z_comps = grouped.get(zid) or []
        if not z_comps:
            continue
        lines.append(f'    subgraph {_mmd_id(zid)}["{_mmd_label(zone_names[zid])}"]')
        for c in z_comps:
            lines.append(f"        {node_line(c)}")
        lines.append("    end")

    for c in unzoned:
        lines.append(f"    {node_line(c)}")

    if flows:
        lines.append("")
        for fl in flows:
            src = _mmd_id(fl.get("from"))
            dst = _mmd_id(fl.get("to"))
            lbl = _mmd_label(fl.get("label") or fl.get("sync_mode") or "")
            arrow = "-.->" if _norm(fl.get("sync_mode")).lower() == "async" else "-->"
            if lbl:
                lines.append(f'    {src} {arrow}|"{lbl}"| {dst}')
            else:
                lines.append(f"    {src} {arrow} {dst}")
    else:
        for c in comps:
            src = _mmd_id(c.get("id"))
            for dep in (c.get("dependencies") or []):
                lines.append(f"    {src} --> {_mmd_id(dep)}")

    return "\n".join(lines) + "\n"


def build_sequence_mmd(seq: Dict[str, Any], comp_names: Dict[str, str]) -> str:
    lines = ["sequenceDiagram"]
    steps = [s for s in (seq.get("steps") or []) if isinstance(s, dict)]
    steps.sort(key=lambda x: x.get("order") if isinstance(x.get("order"), (int, float)) else 0)

    participants: List[str] = []
    for st in steps:
        for k in ("from", "to"):
            cid = _norm(st.get(k))
            if cid and cid not in participants:
                participants.append(cid)
    for pid in participants:
        pname = _mmd_label(comp_names.get(pid, pid))
        lines.append(f"    participant {_mmd_id(pid)} as {pname}")
    if participants:
        lines.append("")

    for st in steps:
        src = _mmd_id(st.get("from"))
        dst = _mmd_id(st.get("to"))
        act = _mmd_label(st.get("action") or "调用").replace(":", "：")
        stype = _norm(st.get("type")).lower()
        arrow = "-->>" if stype in ("response", "async") else "->>"
        lines.append(f"    {src}{arrow}{dst}: {act}")
    return "\n".join(lines) + "\n"


def render_markdown_summary(data: Dict[str, Any]) -> str:
    meta = data.get("meta") or {}
    pmode = _norm(meta.get("project_mode")).lower()
    zones = [z for z in (data.get("trust_zones") or []) if isinstance(z, dict)]
    comps = [c for c in (data.get("components") or []) if isinstance(c, dict)]
    flows = [f for f in (data.get("flows") or []) if isinstance(f, dict)]
    seqs = [s for s in (data.get("sequence_diagrams") or []) if isinstance(s, dict)]
    apis = [a for a in (data.get("api_contracts") or []) if isinstance(a, dict)]
    ai_q = [q for q in (data.get("ai_quality_controls") or []) if isinstance(q, dict)]
    secs = [s for s in (data.get("security_controls") or []) if isinstance(s, dict)]
    rels = [r for r in (data.get("reliability_controls") or []) if isinstance(r, dict)]
    feas = data.get("feasibility_and_cost") if isinstance(data.get("feasibility_and_cost"), dict) else {}
    roadmap = [p for p in (data.get("roadmap") or []) if isinstance(p, dict)]
    adrs = [a for a in (data.get("adrs") or []) if isinstance(a, dict)]
    risks = [r for r in (data.get("risks") or []) if isinstance(r, dict)]

    lines = [
        f"# {_clean_line(meta.get('title') or 'AI 应用技术架构设计')}",
        "",
        f"- **工作模式**：{_clean_line(meta.get('project_mode') or '—')}",
        f"- **规模档位**：{_clean_line(meta.get('scale_tier') or '—')}",
        f"- **AI 应用类型**：{_clean_line(', '.join(meta.get('application_types') or []) or '—')}",
        f"- **执行模式**：{_clean_line(meta.get('execution_pattern') or '—')}",
        f"- **验证状态**：{_clean_line(meta.get('verification_status') or 'design_only')}",
        "",
    ]
    if _norm(meta.get("pattern_rationale")):
        lines.extend([f"> 模式与选型理由：{_clean_line(meta.get('pattern_rationale'))}", ""])

    sec_no = 1
    assumptions = [a for a in (meta.get("assumptions") or []) if isinstance(a, dict)]
    if assumptions:
        lines.extend([f"## {sec_no}. 明示假设与影响", "", "| ID | 假设内容 | 若不成立的影响 |", "| :--- | :--- | :--- |"])
        for a in assumptions:
            lines.append(f"| {_md_esc(a.get('id'))} | {_md_esc(a.get('assumption'))} | {_md_esc(a.get('impact_if_wrong'))} |")
        lines.append("")
        sec_no += 1

    if feas:
        lines.extend([f"## {sec_no}. 可行性与成本风险评估", ""])
        for label, key in [
            ("团队能力匹配", "team_capability"),
            ("可复用能力", "reusable_components"),
            ("主要成本驱动", "cost_drivers"),
            ("建议前置 PoC", "poc_items"),
        ]:
            val = feas.get(key)
            if val:
                txt = ", ".join(str(x) for x in val) if isinstance(val, list) else str(val)
                lines.append(f"- **{label}**：{_clean_line(txt)}")
        lines.append("")
        sec_no += 1

    if zones:
        lines.extend([f"## {sec_no}. 信任边界划分", "", "| 边界ID | 名称 | 安全级别 |", "| :--- | :--- | :--- |"])
        for z in zones:
            lines.append(f"| {_md_esc(z.get('id'))} | {_md_esc(z.get('name'))} | {_md_esc(z.get('level'))} |")
        lines.append("")
        sec_no += 1

    lines.extend([f"## {sec_no}. 系统组件与职责边界", "", "| 组件ID | 名称 | 层级 | 信任区 | 改造类型 | 核心职责 | 推荐技术栈 |", "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |"])
    for c in comps:
        ctype_disp = _md_esc(c.get("change_type") or ("add" if pmode == "greenfield" else "—"))
        lines.append(
            f"| {_md_esc(c.get('id'))} | {_md_esc(c.get('name'))} | {_md_esc(c.get('layer'))} | "
            f"{_md_esc(c.get('zone_id'))} | {ctype_disp} | "
            f"{_md_esc(c.get('responsibility'))} | {_md_esc(c.get('tech_stack'))} |"
        )
    lines.append("")
    sec_no += 1

    if flows:
        lines.extend([f"## {sec_no}. 关键数据流", "", "| 流ID | 起点 -> 终点 | 描述 | 同步模式 | 鉴权 | 数据级别 | 超时(ms) |", "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |"])
        for fl in flows:
            auth = "是" if fl.get("auth_required") is True else ("否" if fl.get("auth_required") is False else "—")
            lines.append(
                f"| {_md_esc(fl.get('id'))} | {_md_esc(fl.get('from'))} -> {_md_esc(fl.get('to'))} | "
                f"{_md_esc(fl.get('label'))} | {_md_esc(fl.get('sync_mode') or '—')} | {auth} | "
                f"{_md_esc(fl.get('data_classification') or '—')} | {_md_esc(fl.get('timeout_ms') or '—')} |"
            )
        lines.append("")
        sec_no += 1

    if seqs:
        lines.extend([f"## {sec_no}. 关键时序图索引", ""])
        for idx, s in enumerate(seqs, start=1):
            fname = f"sequence-{_mmd_id(s.get('id'), f'SEQ{idx}').lower()}.mmd"
            lines.append(f"- **{_clean_line(s.get('id') or f'SEQ{idx}')} {_clean_line(s.get('title'))}**：`{fname}`")
        lines.append("")
        sec_no += 1

    if apis:
        lines.extend([f"## {sec_no}. 关键接口契约", "", "| 接口ID | 所属组件 | 方法与路径 | 鉴权要求 | 幂等策略 | 超时(ms) | 错误码 |", "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |"])
        for a in apis:
            lines.append(
                f"| {_md_esc(a.get('id'))} | {_md_esc(a.get('component_id'))} | "
                f"{_md_esc(a.get('method'))} {_md_esc(a.get('path'))} | {_md_esc(a.get('auth'))} | "
                f"{_md_esc(a.get('idempotency'))} | {_md_esc(a.get('timeout_ms') or '—')} | "
                f"{_md_esc(', '.join(a.get('error_codes') or []))} |"
            )
        lines.append("")
        sec_no += 1

    if ai_q:
        lines.extend([f"## {sec_no}. AI 质量与效果评估", "", "| 评估层面 | 评估/校验项 | 不达标处置动作 |", "| :--- | :--- | :--- |"])
        for q in ai_q:
            lines.append(f"| {_md_esc(q.get('layer'))} | {_md_esc(q.get('metric_or_check'))} | {_md_esc(q.get('fallback_action'))} |")
        lines.append("")
        sec_no += 1

    if secs:
        lines.extend([f"## {sec_no}. 安全与权限控制", "", "| 安全域 | 控制措施 | 负责组件 |", "| :--- | :--- | :--- |"])
        for s in secs:
            lines.append(f"| {_md_esc(s.get('domain'))} | {_md_esc(s.get('control'))} | {_md_esc(s.get('owner_component'))} |")
        lines.append("")
        sec_no += 1

    if rels:
        lines.extend([f"## {sec_no}. 可靠性与可观测性", "", "| 组件ID | 超时 | 重试策略 | 降级/人工介入 | 可观测字段 |", "| :--- | :--- | :--- | :--- | :--- |"])
        for r in rels:
            lines.append(
                f"| {_md_esc(r.get('component_id'))} | {_md_esc(r.get('timeout'))} | "
                f"{_md_esc(r.get('retry'))} | {_md_esc(r.get('fallback'))} | {_md_esc(r.get('observability'))} |"
            )
        lines.append("")
        sec_no += 1

    if roadmap:
        lines.extend([f"## {sec_no}. 分阶段实施路线", "", "| 阶段 | 建设范围 | 前置依赖 | 验收出口 |", "| :--- | :--- | :--- | :--- |"])
        for p in roadmap:
            deps = ", ".join(p.get("dependencies") or []) or "—"
            lines.append(f"| {_md_esc(p.get('phase'))} | {_md_esc(p.get('scope'))} | {_md_esc(deps)} | {_md_esc(p.get('exit_criteria'))} |")
        lines.append("")
        sec_no += 1

    if adrs:
        lines.extend([f"## {sec_no}. 关键架构决策（ADR）", ""])
        for a in adrs:
            lines.append(f"- **{_clean_line(a.get('id'))} {_clean_line(a.get('title'))}**：{_clean_line(a.get('decision'))}（备选：{_clean_line(a.get('alternatives'))}；影响：{_clean_line(a.get('consequences'))}）")
        lines.append("")
        sec_no += 1

    if risks:
        lines.extend([f"## {sec_no}. 风险与待验证项", "", "| ID | 严重度 | 风险描述 | 缓解措施 |", "| :--- | :---: | :--- | :--- |"])
        for r in risks:
            lines.append(f"| {_md_esc(r.get('id'))} | {_md_esc(r.get('severity'))} | {_md_esc(r.get('description'))} | {_md_esc(r.get('mitigation'))} |")
        lines.append("")

    lines.append("> 注：本文档由确定性校验脚本辅助导出，结构校验通过不代表架构本身正确、安全或已通过压测验证。")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="AI Application Architecture Validator & Exporter (S012)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_val = sub.add_parser("validate", help="Validate architecture-spec JSON integrity and static boundary hints")
    p_val.add_argument("--input", required=True)
    p_val.add_argument("--output")

    p_mmd = sub.add_parser("export-mermaid", help="Export safe Mermaid (.mmd) diagrams from architecture-spec JSON")
    p_mmd.add_argument("--input", required=True)
    p_mmd.add_argument("--out-dir", required=True)

    p_md = sub.add_parser("export-md", help="Export structured Markdown draft from architecture-spec JSON")
    p_md.add_argument("--input", required=True)
    p_md.add_argument("--output", required=True)

    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))

    if args.cmd == "validate":
        res = run_validate(data)
        txt = json.dumps(res, ensure_ascii=False, indent=2)
        if args.output:
            out_p = Path(args.output)
            out_p.parent.mkdir(parents=True, exist_ok=True)
            out_p.write_text(txt, encoding="utf-8")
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
        generated = []
        (out_dir / "system-context.mmd").write_text(build_system_context_mmd(data), encoding="utf-8")
        generated.append(str(out_dir / "system-context.mmd"))
        (out_dir / "component-diagram.mmd").write_text(build_component_diagram_mmd(data), encoding="utf-8")
        generated.append(str(out_dir / "component-diagram.mmd"))
        comp_names = {_norm(c.get("id")): _norm(c.get("name")) or _norm(c.get("id")) for c in (data.get("components") or []) if isinstance(c, dict)}
        for idx, seq in enumerate(data.get("sequence_diagrams") or [], start=1):
            if isinstance(seq, dict):
                fname = f"sequence-{_mmd_id(seq.get('id'), f'SEQ{idx}').lower()}.mmd"
                p = out_dir / fname
                p.write_text(build_sequence_mmd(seq, comp_names), encoding="utf-8")
                generated.append(str(p))
        print(json.dumps({"status": "exported_mermaid", "files": generated, "validation": res}, ensure_ascii=False, indent=2))
        return 0

    if args.cmd == "export-md":
        res = run_validate(data)
        if res["status"] != "ok":
            print(json.dumps(res, ensure_ascii=False, indent=2), file=sys.stderr)
            return 1
        out_p = Path(args.output)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(render_markdown_summary(data), encoding="utf-8")
        print(json.dumps({"status": "exported_md", "output": str(out_p), "validation": res}, ensure_ascii=False, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
