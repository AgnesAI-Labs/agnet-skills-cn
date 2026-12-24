#!/usr/bin/env python3
"""User Journey Map renderer & consistency auditor for S010 (stdlib only).

Subcommands:
  1. audit   Validate journey JSON completeness, evidence/assumption hygiene,
             referential integrity, no-fabricated-emotion compliance, and text density.
  2. render  Render self-contained offline HTML journey map, standalone SVG,
             and/or Markdown table from structured journey-data.json.
"""

from __future__ import annotations

import argparse
import html
import json
import math
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


LONG_JOURNEY_THRESHOLD = 6

EVIDENCE_META = {
    "evidence": ("实证", "#059669", "#ECFDF5", "#A7F3D0"),
    "inference": ("推断", "#D97706", "#FFFBEB", "#FDE68A"),
    "assumption": ("假设", "#4F46E5", "#EEF2FF", "#C7D2FE"),
}

BREAKPOINT_LABELS = {
    "wait": "等待瓶颈",
    "handoff": "交接断层",
    "info_gap": "信息不透明",
    "rework": "重复返工",
    "channel_gap": "跨渠道断层",
    "other": "体验阻力",
}

SEVERITY_COLORS = {
    "high": ("高", "#DC2626", "#FEF2F2"),
    "medium": ("中", "#D97706", "#FFFBEB"),
    "low": ("低", "#475569", "#F1F5F9"),
}

JOURNEY_TYPE_LABELS = {
    "task": "数字产品任务旅程",
    "service_lifecycle": "线下/跨渠道服务旅程",
    "b2b_lifecycle": "B2B 客户生命周期旅程",
    "employee": "员工内部流程旅程",
}


def _esc(val: Any) -> str:
    return html.escape(str(val or ""), quote=True)


def _norm(val: Any) -> str:
    return str(val or "").strip()


def _md_esc(val: Any) -> str:
    return _norm(val).replace("|", "\\|").replace("\r\n", " ").replace("\n", " ")


def _trunc(text: str, max_len: int) -> str:
    t = _norm(text)
    if len(t) <= max_len:
        return t
    return t[: max(1, max_len - 1)] + "…"


def _parse_score(val: Any) -> Optional[float]:
    if val is None or isinstance(val, bool):
        return None
    try:
        sc = float(val)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(sc):
        return None
    return sc


def _has_emotion_data(data: Dict[str, Any]) -> bool:
    meta = data.get("meta") or {}
    if meta.get("show_emotion_curve") is False:
        return False
    stages = data.get("stages") or []
    return any(
        isinstance(s, dict)
        and isinstance(s.get("emotion"), dict)
        and _parse_score(s["emotion"].get("score")) is not None
        for s in stages
    )


def _has_service_blueprint(data: Dict[str, Any]) -> bool:
    meta = data.get("meta") or {}
    stages = data.get("stages") or []
    has_fields = any(
        isinstance(s, dict) and (s.get("frontstage") or s.get("backstage") or s.get("support_processes"))
        for s in stages
    )
    return has_fields or bool(meta.get("show_service_blueprint") and has_fields)


def _has_to_be_content(data: Dict[str, Any]) -> bool:
    stages = data.get("stages") or []
    return any(
        isinstance(s, dict)
        and isinstance(s.get("to_be"), dict)
        and (_norm(s["to_be"].get("experience_change")) or _norm(s["to_be"].get("enabling_actions")))
        for s in stages
    )


def _has_to_be(data: Dict[str, Any]) -> bool:
    return _has_to_be_content(data)


def _has_actors(data: Dict[str, Any]) -> bool:
    stages = data.get("stages") or []
    return any(isinstance(s, dict) and bool(s.get("actors")) for s in stages)


def _count_evidence(level: Any, counts: Dict[str, int]) -> None:
    lvl = _norm(level).lower()
    if lvl in EVIDENCE_META:
        counts[lvl] += 1
    else:
        counts["unlabeled"] += 1


def run_audit(data: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(data, dict):
        return {
            "status": "invalid",
            "stage_count": 0,
            "is_assumption_draft": False,
            "views_enabled": {},
            "evidence_counts": {"evidence": 0, "inference": 0, "assumption": 0, "unlabeled": 0},
            "errors": ["顶层 JSON 必须是对象（object）"],
            "warnings": [],
        }

    meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
    persona = meta.get("persona") if isinstance(meta.get("persona"), dict) else {}
    raw_stages = data.get("stages")
    stages = raw_stages if isinstance(raw_stages, list) else []

    errors: List[str] = []
    warnings: List[str] = []

    if not _norm(meta.get("title")):
        errors.append("缺少必填字段 meta.title")
    for key in ("name", "scenario", "goal", "scope_start", "scope_end"):
        if not _norm(persona.get(key)):
            errors.append(f"缺少必填字段 meta.persona.{key}")
    if len(stages) < 2:
        errors.append(f"stages 数量为 {len(stages)}，至少需要 2 个旅程阶段")

    is_assumption = bool(meta.get("is_assumption_draft"))
    show_emotion = _has_emotion_data(data)
    evidence_counts = {"evidence": 0, "inference": 0, "assumption": 0, "unlabeled": 0}
    seen_stage_ids: set = set()
    valid_stage_ids: set = set()

    for idx, st in enumerate(stages, start=1):
        if not isinstance(st, dict):
            errors.append(f"第 {idx} 个阶段不是合法对象（dict）")
            continue

        sid = _norm(st.get("id")) or f"S{idx}"
        if sid in seen_stage_ids:
            errors.append(f"阶段 ID 重复：{sid}")
        seen_stage_ids.add(sid)
        valid_stage_ids.add(sid)

        sname = _norm(st.get("name"))
        if not sname:
            errors.append(f"阶段 {sid} 缺少 name")
        elif len(sname) > 18:
            warnings.append(f"阶段 {sid} 标题偏长（{len(sname)}字），建议精简至 12 字以内以防卡片换行过多")

        for act in (st.get("actions") or []):
            if isinstance(act, dict):
                _count_evidence(act.get("evidence_level"), evidence_counts)
                if len(_norm(act.get("text"))) > 120:
                    warnings.append(f"阶段 {sid} 存在超长行为描述（>120字），建议拆分条目提升可读性")
            else:
                evidence_counts["unlabeled"] += 1

        for pp in (st.get("pain_points") or []):
            if isinstance(pp, dict):
                _count_evidence(pp.get("evidence_level"), evidence_counts)
                if len(_norm(pp.get("text"))) > 120:
                    warnings.append(f"阶段 {sid} 存在超长痛点描述（>120字），建议精简")

        emo = st.get("emotion")
        if isinstance(emo, dict) and emo.get("score") is not None:
            sc = _parse_score(emo.get("score"))
            if sc is None:
                errors.append(f"阶段 {sid} 情绪分值 {emo.get('score')!r} 非有效数字（应为 1-5 之间的数值或 null）")
            else:
                if not (1.0 <= sc <= 5.0):
                    errors.append(f"阶段 {sid} 情绪分值 {sc} 超出 1-5 范围")
                _count_evidence(emo.get("evidence_level"), evidence_counts)
                elvl = _norm(emo.get("evidence_level")).lower()
                if is_assumption and elvl == "evidence":
                    warnings.append(f"阶段 {sid} 处于假设版模式下，但情绪标为 evidence，请核实是否确有真实依据")
                if _norm(emo.get("quote")) and elvl != "evidence":
                    warnings.append(f"阶段 {sid} 情绪包含 quote 引语但级别为 {elvl or '未标注'}，仅实证级别可引用真实用户原话")
                if len(_norm(emo.get("label"))) > 16:
                    warnings.append(f"阶段 {sid} 情绪标签偏长（{len(_norm(emo.get('label')))}字），建议控制在 12 字以内")

    # Check prioritized_opportunities referential integrity & evidence_counts
    for opp in (data.get("prioritized_opportunities") or []):
        if not isinstance(opp, dict):
            continue
        _count_evidence(opp.get("evidence_level"), evidence_counts)
        ref = _norm(opp.get("stage_ref"))
        if ref and valid_stage_ids:
            tokens = [t.strip() for t in re.split(r"[,，/、\s]+", ref) if t.strip()]
            if not any(t in valid_stage_ids for t in tokens):
                warnings.append(
                    f"优先机会点 #{opp.get('rank', '?')} 的 stage_ref='{ref}' 未匹配当前任何阶段 ID（当前阶段：{', '.join(sorted(valid_stage_ids))}），请检查是否已删改阶段"
                )

    # Check mode vs actual content consistency
    if "to_be" in _norm(meta.get("mode")).lower() and not _has_to_be_content(data):
        warnings.append("meta.mode 包含 to_be，但所有阶段均未填写 to_be 内容，渲染器将自动隐藏空的 To-be 泳道")
    if meta.get("show_service_blueprint") and not _has_service_blueprint(data):
        warnings.append("meta.show_service_blueprint 为 true，但各阶段未填写前后台/支撑流程字段，已自动隐藏空服务蓝图泳道")

    if is_assumption and not (data.get("validation_questions") or []):
        warnings.append("当前为假设版（is_assumption_draft=true），建议补充 validation_questions 待验证问题清单")
    if evidence_counts["unlabeled"] > 0:
        warnings.append(f"存在 {evidence_counts['unlabeled']} 条未标注 evidence_level 的记录，建议补充实证/推断/假设标注")
    if len(stages) >= LONG_JOURNEY_THRESHOLD:
        warnings.append(f"当前为长旅程（{len(stages)} 个阶段），渲染器将自动启用顶部阶段快速定位条与横向滚动布局")

    return {
        "status": "ok" if not errors else "invalid",
        "stage_count": len(stages),
        "is_assumption_draft": is_assumption,
        "views_enabled": {
            "emotion_curve": show_emotion,
            "service_blueprint": _has_service_blueprint(data),
            "as_is_to_be": _has_to_be(data),
            "actors": _has_actors(data),
            "long_journey_nav": len(stages) >= LONG_JOURNEY_THRESHOLD,
        },
        "evidence_counts": evidence_counts,
        "errors": errors,
        "warnings": warnings,
    }


def _badge_html(level: str) -> str:
    lvl = _norm(level).lower()
    if lvl not in EVIDENCE_META:
        return ""
    label, fg, bg, bd = EVIDENCE_META[lvl]
    return f'<span class="ev-badge" style="color:{fg};background:{bg};border-color:{bd}">{label}</span>'


def _emo_color(level: str) -> str:
    lvl = _norm(level).lower()
    if lvl == "evidence":
        return "#059669"
    if lvl == "inference":
        return "#D97706"
    return "#4F46E5"


def _build_emotion_svg_html(stages: List[Dict[str, Any]], col_width: int = 260) -> str:
    n = len(stages)
    width = max(n * col_width, 520)
    height = 142
    pad_top = 24
    pad_bot = 40
    usable_h = height - pad_top - pad_bot

    points: List[Tuple[int, float, float, float, Dict[str, Any]]] = []
    missing_cols: List[Tuple[int, float, str]] = []
    for i, st in enumerate(stages):
        emo = st.get("emotion") if isinstance(st.get("emotion"), dict) else {}
        sc = _parse_score(emo.get("score"))
        x = (i + 0.5) * col_width
        if sc is not None:
            sc_clamped = max(1.0, min(5.0, sc))
            y = pad_top + (5.0 - sc_clamped) / 4.0 * usable_h
            points.append((i, x, y, sc_clamped, emo))
        else:
            lbl = _norm(emo.get("label")) or "未采集情绪"
            missing_cols.append((i, x, lbl))

    grid_lines = []
    for sc_val in (5, 3, 1):
        gy = pad_top + (5.0 - sc_val) / 4.0 * usable_h
        grid_lines.append(
            f'<line x1="0" y1="{gy:.1f}" x2="{width}" y2="{gy:.1f}" stroke="#E2E8F0" stroke-dasharray="4 4" stroke-width="1"/>'
        )
    col_dividers = [
        f'<line x1="{i * col_width}" y1="0" x2="{i * col_width}" y2="{height}" stroke="#F1F5F9" stroke-width="1"/>'
        for i in range(1, n)
    ]

    # Only connect adjacent stages (never bridge across missing emotion scores)
    segments = []
    for k in range(len(points) - 1):
        idx1, x1, y1, _, e1 = points[k]
        idx2, x2, y2, _, e2 = points[k + 1]
        if idx2 != idx1 + 1:
            continue
        is_ev = _norm(e1.get("evidence_level")).lower() == "evidence" and _norm(e2.get("evidence_level")).lower() == "evidence"
        dash = "" if is_ev else ' stroke-dasharray="6 4"'
        stroke = "#0F766E" if is_ev else "#4F46E5"
        segments.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="3" stroke-linecap="round"{dash}/>'
        )

    nodes = []
    for _, x, y, sc, emo in points:
        color = _emo_color(emo.get("evidence_level"))
        raw_lbl = _norm(emo.get("label"))
        lbl = _esc(_trunc(raw_lbl, 16))
        nodes.append(
            f'<g><title>{_esc(raw_lbl)}（{sc:g}/5）</title>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#FFFFFF" stroke="{color}" stroke-width="3"/>'
            f'<text x="{x:.1f}" y="{y + 4:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{color}">{sc:g}</text>'
            f'<text x="{x:.1f}" y="{min(height - 8, y + 29):.1f}" text-anchor="middle" font-size="11" fill="#334155">{lbl}</text></g>'
        )

    for _, x, mlbl in missing_cols:
        nodes.append(
            f'<text x="{x:.1f}" y="{height / 2 + 4:.1f}" text-anchor="middle" font-size="11" fill="#94A3B8">{_esc(_trunc(mlbl, 14))}</text>'
        )

    return (
        f'<svg viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'style="display:block;width:100%;height:{height}px;" xmlns="http://www.w3.org/2000/svg">'
        + "".join(grid_lines + col_dividers + segments + nodes)
        + "</svg>"
    )


def render_html(data: Dict[str, Any]) -> str:
    meta = data.get("meta") or {}
    persona = meta.get("persona") or {}
    stages = data.get("stages") or []
    n = len(stages)
    col_w = 260
    show_emotion = _has_emotion_data(data)
    show_bp = _has_service_blueprint(data)
    show_to_be = _has_to_be(data)
    show_actors = _has_actors(data)
    is_assumption = bool(meta.get("is_assumption_draft"))
    jtype = JOURNEY_TYPE_LABELS.get(_norm(meta.get("journey_type")).lower(), _norm(meta.get("journey_type")) or "用户旅程图")

    banner_html = ""
    if is_assumption:
        banner_html = (
            '<div class="assumption-banner">'
            '<strong>假设版初稿（Assumption Draft）</strong>：当前旅程基于有限背景信息推演生成，图中标注 [假设] / [推断] 的内容需通过真实用户访谈或行为数据验证。'
            '</div>'
        )

    nav_html = ""
    if n >= LONG_JOURNEY_THRESHOLD:
        pills = "".join(
            f'<a class="nav-pill" href="#stage-{i+1}">{_esc(s.get("id") or f"S{i+1}")} {_esc(s.get("name"))}</a>'
            for i, s in enumerate(stages)
        )
        nav_html = f'<div class="stage-nav"><span class="nav-label">阶段快速定位：</span>{pills}</div>'

    grid_cols_css = f"148px repeat({n}, {col_w}px)"

    # Row: Stage Headers
    stage_headers = ['<div class="lane-head sticky-col">旅程阶段</div>']
    for i, s in enumerate(stages):
        mot = '<span class="mot-badge">★ 关键时刻</span>' if s.get("moment_of_truth") else ""
        actors_html = ""
        if show_actors and s.get("actors"):
            chips = "".join(f'<span class="actor-chip">{_esc(a)}</span>' for a in (s.get("actors") or []))
            actors_html = f'<div class="actor-row">{chips}</div>'
        stage_headers.append(
            f'<div class="stage-head" id="stage-{i+1}">'
            f'<div class="stage-top"><span class="stage-id">{_esc(s.get("id") or f"S{i+1}")}</span>{mot}</div>'
            f'<div class="stage-name">{_esc(s.get("name"))}</div>'
            f'{actors_html}'
            f'</div>'
        )

    def make_lane(label: str, cells_html: List[str], extra_cls: str = "") -> str:
        return (
            f'<div class="lane-label sticky-col {extra_cls}">{_esc(label)}</div>'
            + "".join(f'<div class="cell {extra_cls}">{c}</div>' for c in cells_html)
        )

    rows_html: List[str] = ["".join(stage_headers)]

    # Lane 1: User Goal
    rows_html.append(make_lane("用户目标", [f'<p class="goal-txt">{_esc(s.get("user_goal") or "—")}</p>' for s in stages]))

    # Lane 2: Actions
    action_cells = []
    for s in stages:
        items = []
        for a in (s.get("actions") or []):
            if isinstance(a, dict):
                src = f' <span class="src-note">({_esc(a.get("source"))})</span>' if _norm(a.get("source")) else ""
                items.append(f'<li>{_badge_html(a.get("evidence_level"))} {_esc(a.get("text"))}{src}</li>')
            else:
                items.append(f'<li>{_esc(a)}</li>')
        action_cells.append(f'<ul class="bullet-list">{"".join(items)}</ul>' if items else '<span class="empty-txt">无记录</span>')
    rows_html.append(make_lane("核心行为与决策", action_cells))

    # Lane 3: Touchpoints
    tp_cells = []
    for s in stages:
        chips = "".join(f'<span class="tp-chip">{_esc(t)}</span>' for t in (s.get("touchpoints") or []))
        tp_cells.append(f'<div class="chip-wrap">{chips}</div>' if chips else '<span class="empty-txt">无触点</span>')
    rows_html.append(make_lane("触点与渠道", tp_cells))

    # Optional Lane: Emotion Curve
    if show_emotion:
        svg_curve = _build_emotion_svg_html(stages, col_w)
        quote_row = []
        for s in stages:
            emo = s.get("emotion") if isinstance(s.get("emotion"), dict) else {}
            q = _norm(emo.get("quote"))
            lvl = _norm(emo.get("evidence_level")).lower()
            if q:
                quote_row.append(f'<div class="quote-box">{_badge_html(lvl)} “{_esc(q)}”</div>')
            else:
                quote_row.append("")
        rows_html.append(
            '<div class="lane-label sticky-col emo-lane">情绪曲线 (1–5分)<br><span class="sub-hint">实线=实证 / 虚线=推断或假设 / 缺测断线</span></div>'
            f'<div class="emo-span" style="grid-column: 2 / span {n};">{svg_curve}</div>'
        )
        if any(quote_row):
            rows_html.append(make_lane("用户原话 / 情绪摘录", quote_row, "emo-quote-lane"))

    # Lane 4: Pain Points & Breakpoints
    pp_cells = []
    for s in stages:
        items = []
        for p in (s.get("pain_points") or []):
            if isinstance(p, dict):
                sev = _norm(p.get("severity") or "medium").lower()
                s_lbl, s_fg, s_bg = SEVERITY_COLORS.get(sev, SEVERITY_COLORS["medium"])
                bp = BREAKPOINT_LABELS.get(_norm(p.get("breakpoint_type")).lower(), "")
                bp_tag = f'<span class="bp-tag">{bp}</span>' if bp else ""
                items.append(
                    f'<div class="pain-card" style="border-left-color:{s_fg};background:{s_bg}">'
                    f'<div class="pain-meta">{_badge_html(p.get("evidence_level"))}{bp_tag}<span class="sev-tag" style="color:{s_fg}">严重度:{s_lbl}</span></div>'
                    f'<div class="pain-txt">{_esc(p.get("text"))}</div>'
                    f'</div>'
                )
            else:
                items.append(f'<div class="pain-card"><div class="pain-txt">{_esc(p)}</div></div>')
        pp_cells.append("".join(items) if items else '<span class="empty-txt">未发现明显断点</span>')
    rows_html.append(make_lane("痛点与体验断点", pp_cells))

    # Optional Service Blueprint Lanes
    if show_bp:
        for title, field in [("前台互动 (Frontstage)", "frontstage"), ("后台支持 (Backstage)", "backstage"), ("支持系统与规则", "support_processes")]:
            cells = []
            for s in stages:
                vals = s.get(field) or []
                cells.append(
                    f'<ul class="bullet-list">{"".join(f"<li>{_esc(v)}</li>" for v in vals)}</ul>'
                    if vals else '<span class="empty-txt">—</span>'
                )
            rows_html.append(make_lane(title, cells, "bp-lane"))

    # Lane 5: Opportunities
    opp_cells = []
    for s in stages:
        items = []
        for o in (s.get("opportunities") or []):
            if isinstance(o, dict):
                pr = _esc(_norm(o.get("priority")) or "P1")
                met = f'<div class="opp-metric">验证指标：{_esc(o.get("metric"))}</div>' if _norm(o.get("metric")) else ""
                items.append(
                    f'<div class="opp-card"><span class="prio-tag">{pr}</span> {_esc(o.get("text"))}{met}</div>'
                )
            else:
                items.append(f'<div class="opp-card">{_esc(o)}</div>')
        opp_cells.append("".join(items) if items else '<span class="empty-txt">—</span>')
    rows_html.append(make_lane("改进机会点", opp_cells))

    # Optional Lane: As-is -> To-be
    if show_to_be:
        tb_cells = []
        for s in stages:
            tb = s.get("to_be") if isinstance(s.get("to_be"), dict) else {}
            chg = _norm(tb.get("experience_change"))
            act = _norm(tb.get("enabling_actions"))
            if chg or act:
                tb_cells.append(
                    f'<div class="tobe-card">'
                    + (f'<div><strong>目标体验：</strong>{_esc(chg)}</div>' if chg else "")
                    + (f'<div class="tobe-act"><strong>前后台动作：</strong>{_esc(act)}</div>' if act else "")
                    + '</div>'
                )
            else:
                tb_cells.append('<span class="empty-txt">维持现状</span>')
        rows_html.append(make_lane("To-be 目标体验与改造", tb_cells, "tobe-lane"))

    # Bottom Summary: Prioritized Opportunities
    prio_html = ""
    prios = data.get("prioritized_opportunities") or []
    if prios:
        trs = []
        for item in prios:
            mets = "、".join(item.get("metrics") or [])
            trs.append(
                f'<tr><td>#{_esc(item.get("rank"))}</td><td>{_esc(item.get("stage_ref"))}</td>'
                f'<td>{_badge_html(item.get("evidence_level"))} {_esc(item.get("opportunity"))}</td>'
                f'<td>{_esc(item.get("impact"))} / {_esc(item.get("effort"))}</td>'
                f'<td>{_esc(mets)}</td></tr>'
            )
        prio_html = (
            '<section class="bottom-panel"><h2>优先改进机会排序</h2>'
            '<table class="summary-table"><thead><tr><th>排序</th><th>对应阶段</th><th>改进机会</th><th>影响 / 实施成本</th><th>验证指标</th></tr></thead>'
            f'<tbody>{"".join(trs)}</tbody></table></section>'
        )

    # Bottom Summary: Validation Questions
    val_html = ""
    vqs = data.get("validation_questions") or []
    if vqs:
        lis = "".join(f'<li>{_esc(q)}</li>' for q in vqs)
        val_html = f'<section class="bottom-panel val-panel"><h2>待验证假设与下一步研究问题</h2><ol>{lis}</ol></section>'

    sources_str = "；".join(meta.get("evidence_sources") or ["未提供原始研究资料（假设版）"])

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{_esc(meta.get("title") or "用户旅程图")}</title>
<style>
  :root {{
    --bg: #F8FAFC;
    --surface: #FFFFFF;
    --ink: #0F172A;
    --muted: #475569;
    --border: #E2E8F0;
    --accent: #0F766E;
    --accent-soft: #F0FDFA;
    --indigo: #4F46E5;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    padding: 24px 28px 48px;
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Segoe UI", sans-serif;
    background: var(--bg);
    color: var(--ink);
    line-height: 1.55;
  }}
  .page {{ max-width: 1680px; margin: 0 auto; }}
  .hero {{
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
    color: #FFFFFF;
    border-radius: 16px;
    padding: 24px 28px;
    margin-bottom: 18px;
  }}
  .hero-top {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-start; gap: 12px; }}
  .hero h1 {{ margin: 0 0 6px; font-size: 24px; letter-spacing: -0.01em; }}
  .hero-tags {{ display: flex; flex-wrap: wrap; gap: 8px; }}
  .meta-pill {{
    display: inline-block;
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 600;
    background: rgba(255,255,255,0.14);
    color: #F8FAFC;
  }}
  .persona-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 12px;
    margin-top: 16px;
    padding-top: 14px;
    border-top: 1px solid rgba(255,255,255,0.14);
    font-size: 13px;
  }}
  .persona-grid .lbl {{ color: #94A3B8; font-size: 11px; text-transform: uppercase; letter-spacing: 0.04em; margin-bottom: 2px; }}
  .assumption-banner {{
    background: #EEF2FF;
    border: 1px solid #C7D2FE;
    border-left: 5px solid #4F46E5;
    color: #312E81;
    padding: 12px 16px;
    border-radius: 10px;
    margin-bottom: 16px;
    font-size: 13.5px;
  }}
  .legend-bar {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 14px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 16px;
    margin-bottom: 14px;
    font-size: 12.5px;
    color: var(--muted);
  }}
  .ev-badge {{
    display: inline-block;
    padding: 1px 6px;
    border-radius: 4px;
    border: 1px solid;
    font-size: 11px;
    font-weight: 600;
    vertical-align: middle;
    margin-right: 4px;
  }}
  .stage-nav {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
    margin-bottom: 12px;
    font-size: 12.5px;
  }}
  .nav-label {{ font-weight: 600; color: var(--muted); }}
  .nav-pill {{
    text-decoration: none;
    color: #0F172A;
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    padding: 4px 10px;
    border-radius: 999px;
    transition: all 0.15s;
  }}
  .nav-pill:hover {{ background: #0F766E; color: #FFFFFF; border-color: #0F766E; }}
  .board-wrap {{
    overflow-x: auto;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    box-shadow: 0 4px 16px rgba(15,23,42,0.04);
  }}
  .journey-grid {{
    display: grid;
    grid-template-columns: {grid_cols_css};
    width: max-content;
    min-width: 100%;
  }}
  .sticky-col {{
    position: sticky;
    left: 0;
    z-index: 3;
    border-right: 2px solid #CBD5E1;
  }}
  .lane-head {{
    background: #0F172A;
    color: #FFFFFF;
    font-weight: 700;
    font-size: 13px;
    padding: 14px 14px;
    display: flex;
    align-items: center;
  }}
  .stage-head {{
    background: #F1F5F9;
    border-bottom: 2px solid #CBD5E1;
    border-right: 1px solid var(--border);
    padding: 12px 14px;
  }}
  .stage-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px; }}
  .stage-id {{ font-size: 11px; font-weight: 700; color: #0F766E; background: #CCFBF1; padding: 2px 7px; border-radius: 4px; }}
  .mot-badge {{ font-size: 11px; font-weight: 700; color: #B45309; background: #FEF3C7; padding: 2px 7px; border-radius: 4px; }}
  .stage-name {{ font-size: 15px; font-weight: 700; color: var(--ink); }}
  .actor-row {{ display: flex; flex-wrap: wrap; gap: 4px; margin-top: 6px; }}
  .actor-chip {{ font-size: 11px; color: #334155; background: #E2E8F0; padding: 1px 7px; border-radius: 999px; }}
  .lane-label {{
    background: #F8FAFC;
    border-bottom: 1px solid var(--border);
    padding: 14px 12px;
    font-size: 13px;
    font-weight: 700;
    color: #334155;
  }}
  .sub-hint {{ font-size: 10.5px; font-weight: 400; color: #64748B; }}
  .cell {{
    border-bottom: 1px solid var(--border);
    border-right: 1px solid var(--border);
    padding: 12px 14px;
    font-size: 13px;
    background: #FFFFFF;
  }}
  .emo-span {{
    border-bottom: 1px solid var(--border);
    background: #FFFFFF;
    padding: 4px 0;
  }}
  .emo-quote-lane {{ background: #FAFAFF; }}
  .bp-lane {{ background: #F8FAFC; }}
  .tobe-lane {{ background: #F0FDF4; }}
  .goal-txt {{ margin: 0; font-weight: 500; color: #1E293B; }}
  .bullet-list {{ margin: 0; padding-left: 16px; }}
  .bullet-list li {{ margin-bottom: 6px; }}
  .src-note {{ font-size: 11px; color: #64748B; }}
  .chip-wrap {{ display: flex; flex-wrap: wrap; gap: 6px; }}
  .tp-chip {{ background: #E2E8F0; color: #1E293B; font-size: 12px; padding: 3px 9px; border-radius: 6px; }}
  .quote-box {{ font-size: 12.5px; color: #334155; font-style: italic; background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 8px; padding: 8px 10px; }}
  .pain-card {{
    border-left: 4px solid #DC2626;
    border-radius: 6px;
    padding: 8px 10px;
    margin-bottom: 8px;
  }}
  .pain-meta {{ display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin-bottom: 4px; font-size: 11px; }}
  .bp-tag {{ background: #E2E8F0; color: #334155; padding: 1px 6px; border-radius: 4px; font-weight: 600; }}
  .sev-tag {{ font-weight: 700; }}
  .pain-txt {{ font-size: 12.5px; color: #1E293B; }}
  .opp-card {{
    background: #F0FDF4;
    border: 1px solid #BBF7D0;
    border-radius: 8px;
    padding: 8px 10px;
    margin-bottom: 8px;
    font-size: 12.5px;
  }}
  .prio-tag {{ display: inline-block; background: #0F766E; color: #FFFFFF; font-size: 11px; font-weight: 700; padding: 1px 6px; border-radius: 4px; margin-right: 4px; }}
  .opp-metric {{ margin-top: 4px; font-size: 11.5px; color: #0F766E; }}
  .tobe-card {{
    background: #FFFFFF;
    border: 1px solid #86EFAC;
    border-radius: 8px;
    padding: 8px 10px;
    font-size: 12.5px;
  }}
  .tobe-act {{ margin-top: 6px; color: #334155; }}
  .empty-txt {{ color: #94A3B8; font-size: 12px; }}
  .bottom-panel {{
    margin-top: 20px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 18px 22px;
  }}
  .bottom-panel h2 {{ margin: 0 0 12px; font-size: 17px; }}
  .summary-table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
  .summary-table th, .summary-table td {{ border-bottom: 1px solid var(--border); text-align: left; padding: 9px 10px; vertical-align: top; }}
  .summary-table th {{ background: #F8FAFC; font-weight: 700; color: #334155; }}
  .val-panel ol {{ margin: 0; padding-left: 20px; font-size: 13.5px; }}
  .val-panel li {{ margin-bottom: 6px; }}
  .footer-note {{ margin-top: 18px; font-size: 12px; color: #64748B; }}
  @media print {{
    body {{ background: #FFFFFF; padding: 0; }}
    .board-wrap {{ overflow: visible; box-shadow: none; }}
    .stage-nav {{ display: none; }}
  }}
</style>
</head>
<body>
<div class="page">
  <header class="hero">
    <div class="hero-top">
      <div>
        <h1>{_esc(meta.get("title") or "用户旅程图")}</h1>
      </div>
      <div class="hero-tags">
        <span class="meta-pill">{_esc(jtype)}</span>
        <span class="meta-pill">{n} 个阶段</span>
        {"<span class='meta-pill'>服务蓝图视角</span>" if show_bp else ""}
        {"<span class='meta-pill'>As-is / To-be 对照</span>" if show_to_be else ""}
      </div>
    </div>
    <div class="persona-grid">
      <div><div class="lbl">核心主体 / 角色</div><div>{_esc(persona.get("name"))}</div></div>
      <div><div class="lbl">业务场景</div><div>{_esc(persona.get("scenario"))}</div></div>
      <div><div class="lbl">核心目标</div><div>{_esc(persona.get("goal"))}</div></div>
      <div><div class="lbl">起止范围</div><div>{_esc(persona.get("scope_start"))} → {_esc(persona.get("scope_end"))}</div></div>
    </div>
  </header>

  {banner_html}

  <div class="legend-bar">
    <strong>证据分级图例：</strong>
    <span>{_badge_html("evidence")}来自真实访谈/日志/数据</span>
    <span>{_badge_html("inference")}基于已有资料合理推导</span>
    <span>{_badge_html("assumption")}待验证假设</span>
    <span>| <strong>★ 关键时刻</strong>：决定留存或转化的高影响节点</span>
    {"<span>| <strong>情绪曲线</strong>：未提供情绪依据，已隐藏（不编造）</span>" if not show_emotion else "<span>| <strong>情绪曲线</strong>：1–5分制，实线=实证，虚线=推断/假设，缺测断线</span>"}
  </div>

  {nav_html}

  <main class="board-wrap">
    <div class="journey-grid">
      {"".join(rows_html)}
    </div>
  </main>

  {prio_html}
  {val_html}

  <div class="footer-note">
    数据与研究依据：{_esc(sources_str)}
  </div>
</div>
</body>
</html>
"""


def _wrap_cjk(text: str, max_units: int = 28) -> List[str]:
    """Wrap mixed CJK/ASCII text by approximate visual width units."""
    lines: List[str] = []
    cur = ""
    units = 0
    for ch in _norm(text):
        w = 2 if ord(ch) > 127 else 1
        if units + w > max_units and cur:
            lines.append(cur)
            cur = ch
            units = w
        else:
            cur += ch
            units += w
    if cur:
        lines.append(cur)
    return lines or [""]


def render_svg(data: Dict[str, Any]) -> str:
    """Render a clean standalone vector SVG journey map (CJK-wrapped, synced lanes, zero overlap)."""
    meta = data.get("meta") or {}
    persona = meta.get("persona") or {}
    stages = data.get("stages") or []
    n = max(1, len(stages))
    show_emotion = _has_emotion_data(data)
    show_bp = _has_service_blueprint(data)
    show_to_be = _has_to_be(data)
    show_actors = _has_actors(data)

    left_w = 136
    col_w = 240
    total_w = left_w + n * col_w + 32
    y = 20

    parts: List[str] = []
    # Header box
    parts.append(f'<rect x="16" y="{y}" width="{total_w - 32}" height="78" rx="10" fill="#0F172A"/>')
    parts.append(f'<text x="34" y="{y + 30}" fill="#FFFFFF" font-size="18" font-weight="700">{_esc(meta.get("title"))}</text>')
    sub = f'角色：{_norm(persona.get("name"))} | 范围：{_norm(persona.get("scope_start"))} → {_norm(persona.get("scope_end"))}'
    if meta.get("is_assumption_draft"):
        sub = "[假设版初稿] " + sub
    parts.append(f'<text x="34" y="{y + 54}" fill="#CBD5E1" font-size="12">{_esc(sub)}</text>')
    legend_sub = "图例：[实证]=绿  [推断]=橙  [假设]=紫  |  ★=关键时刻  |  实线=实证情绪，虚线=推断/假设，缺测断线"
    parts.append(f'<text x="34" y="{y + 70}" fill="#94A3B8" font-size="10.5">{_esc(legend_sub)}</text>')
    y += 92

    # Stage headers (support multi-line title wrapping + optional actors)
    head_lines_list: List[List[str]] = []
    max_head_lines = 1
    for i, s in enumerate(stages):
        raw_title = f'{_norm(s.get("id") or f"S{i+1}")} {_norm(s.get("name"))}'
        if s.get("moment_of_truth"):
            raw_title += " ★"
        w_title = _wrap_cjk(raw_title, max_units=24)[:2]
        if show_actors and s.get("actors"):
            w_title.append("参与：" + _trunc(" / ".join(s.get("actors") or []), 18))
        head_lines_list.append(w_title)
        max_head_lines = max(max_head_lines, len(w_title))
    head_h = max(46, 18 + max_head_lines * 18)

    parts.append(f'<rect x="16" y="{y}" width="{left_w}" height="{head_h}" fill="#E2E8F0" stroke="#CBD5E1"/>')
    parts.append(f'<text x="28" y="{y + 28}" fill="#0F172A" font-size="13" font-weight="700">旅程阶段</text>')
    for i, s in enumerate(stages):
        x = 16 + left_w + i * col_w
        parts.append(f'<rect x="{x}" y="{y}" width="{col_w}" height="{head_h}" fill="#F8FAFC" stroke="#CBD5E1"/>')
        raw_full = f'{_norm(s.get("id") or f"S{i+1}")} {_norm(s.get("name"))}'
        lines_h = head_lines_list[i]
        parts.append(f'<g><title>{_esc(raw_full)}</title>')
        for li, ln in enumerate(lines_h):
            is_actor_line = ln.startswith("参与：")
            fsize = "10.5" if is_actor_line else "12.5"
            fweight = "400" if is_actor_line else "700"
            ffill = "#475569" if is_actor_line else "#0F172A"
            parts.append(f'<text x="{x + 10}" y="{y + 22 + li * 17}" fill="{ffill}" font-size="{fsize}" font-weight="{fweight}">{_esc(ln)}</text>')
        parts.append('</g>')
    y += head_h

    # Optional emotion band (breaks line across missing stages, matches HTML evidence colors)
    if show_emotion:
        eh = 98
        parts.append(f'<rect x="16" y="{y}" width="{left_w}" height="{eh}" fill="#F1F5F9" stroke="#CBD5E1"/>')
        parts.append(f'<text x="28" y="{y + 42}" fill="#334155" font-size="12" font-weight="700">情绪曲线</text>')
        parts.append(f'<text x="28" y="{y + 58}" fill="#64748B" font-size="10">1–5分制</text>')
        parts.append(f'<rect x="{16 + left_w}" y="{y}" width="{n * col_w}" height="{eh}" fill="#FFFFFF" stroke="#CBD5E1"/>')
        for i in range(1, n):
            dx = 16 + left_w + i * col_w
            parts.append(f'<line x1="{dx}" y1="{y}" x2="{dx}" y2="{y + eh}" stroke="#F1F5F9" stroke-width="1"/>')

        pts: List[Tuple[int, float, float, float, str, str]] = []
        missing_pts: List[Tuple[float, str]] = []
        for i, s in enumerate(stages):
            emo = s.get("emotion") if isinstance(s.get("emotion"), dict) else {}
            sc = _parse_score(emo.get("score"))
            px = 16 + left_w + (i + 0.5) * col_w
            if sc is not None:
                sc_c = max(1.0, min(5.0, sc))
                py = y + 20 + (5.0 - sc_c) / 4.0 * 48
                pts.append((i, px, py, sc_c, _norm(emo.get("evidence_level")).lower(), _norm(emo.get("label"))))
            else:
                missing_pts.append((px, _norm(emo.get("label")) or "未采集"))

        for k in range(len(pts) - 1):
            idx1, x1, y1, _, l1, _ = pts[k]
            idx2, x2, y2, _, l2, _ = pts[k + 1]
            if idx2 != idx1 + 1:
                continue
            is_ev = l1 == "evidence" and l2 == "evidence"
            dash = "" if is_ev else ' stroke-dasharray="5 4"'
            stroke = "#0F766E" if is_ev else "#4F46E5"
            parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="2.5"{dash}/>')

        for _, px, py, sc, lvl, lbl in pts:
            col = _emo_color(lvl)
            parts.append(
                f'<g><title>{_esc(lbl)}（{sc:g}/5）</title>'
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="10.5" fill="#FFFFFF" stroke="{col}" stroke-width="2.5"/>'
                f'<text x="{px:.1f}" y="{py + 4:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="{col}">{sc:g}</text>'
                f'<text x="{px:.1f}" y="{y + eh - 9}" text-anchor="middle" font-size="10" fill="#475569">{_esc(_trunc(lbl, 14))}</text></g>'
            )
        for px, mlbl in missing_pts:
            parts.append(f'<text x="{px:.1f}" y="{y + eh / 2 + 4:.1f}" text-anchor="middle" font-size="10.5" fill="#94A3B8">{_esc(_trunc(mlbl, 14))}</text>')
        y += eh

    def add_text_lane(lane_title: str, cell_texts: List[List[str]], bg_fill: str = "#FFFFFF", max_items: int = 6):
        nonlocal y
        wrapped_cols: List[List[str]] = []
        max_lines = 1
        for lines in cell_texts:
            clean_lines = [ln for ln in lines if _norm(ln)]
            w_all: List[str] = []
            shown = clean_lines[:max_items]
            for ln in shown:
                w_all.extend(_wrap_cjk(ln, max_units=28))
            if len(clean_lines) > max_items:
                w_all.append(f"…（另 {len(clean_lines) - max_items} 项详见 HTML）")
            wrapped_cols.append(w_all)
            max_lines = max(max_lines, len(w_all))
        row_h = max(54, 20 + max_lines * 17)
        parts.append(f'<rect x="16" y="{y}" width="{left_w}" height="{row_h}" fill="#F1F5F9" stroke="#CBD5E1"/>')
        title_lines = _wrap_cjk(lane_title, max_units=16)
        for ti, tln in enumerate(title_lines):
            parts.append(f'<text x="26" y="{y + 24 + ti * 16}" fill="#334155" font-size="12" font-weight="700">{_esc(tln)}</text>')
        for i, w_lines in enumerate(wrapped_cols):
            x = 16 + left_w + i * col_w
            parts.append(f'<rect x="{x}" y="{y}" width="{col_w}" height="{row_h}" fill="{bg_fill}" stroke="#CBD5E1"/>')
            for li, line in enumerate(w_lines):
                parts.append(f'<text x="{x + 10}" y="{y + 22 + li * 17}" fill="#1E293B" font-size="11.5">{_esc(line)}</text>')
        y += row_h

    add_text_lane("用户目标", [[_norm(s.get("user_goal")) or "—"] for s in stages])
    add_text_lane(
        "核心行为",
        [[f"• [{EVIDENCE_META.get(_norm(a.get('evidence_level')).lower(), ('',))[0] or '注'}] {_norm(a.get('text'))}" if isinstance(a, dict) else f"• {_norm(a)}" for a in (s.get("actions") or [])] for s in stages],
    )
    add_text_lane("触点渠道", [[" / ".join(s.get("touchpoints") or []) or "—"] for s in stages], "#F8FAFC")
    add_text_lane(
        "痛点与断点",
        [[f"• {_norm(p.get('text'))}" if isinstance(p, dict) else f"• {_norm(p)}" for p in (s.get("pain_points") or [])] for s in stages],
        "#FEF2F2",
    )
    if show_bp:
        add_text_lane("前台互动", [[f"• {_norm(v)}" for v in (s.get("frontstage") or [])] or ["—"] for s in stages], "#F8FAFC")
        add_text_lane("后台支持", [[f"• {_norm(v)}" for v in (s.get("backstage") or [])] or ["—"] for s in stages], "#F8FAFC")
        add_text_lane("支持系统", [[f"• {_norm(v)}" for v in (s.get("support_processes") or [])] or ["—"] for s in stages], "#F8FAFC")
    add_text_lane(
        "改进机会",
        [[f"• [{_norm(o.get('priority')) or 'P1'}] {_norm(o.get('text'))}" if isinstance(o, dict) else f"• {_norm(o)}" for o in (s.get("opportunities") or [])] for s in stages],
        "#F0FDF4",
    )
    if show_to_be:
        tb_rows: List[List[str]] = []
        for s in stages:
            tb = s.get("to_be") if isinstance(s.get("to_be"), dict) else {}
            col_items = []
            if _norm(tb.get("experience_change")):
                col_items.append(f"目标：{_norm(tb.get('experience_change'))}")
            if _norm(tb.get("enabling_actions")):
                col_items.append(f"动作：{_norm(tb.get('enabling_actions'))}")
            tb_rows.append(col_items or ["维持现状"])
        add_text_lane("To-be 目标体验", tb_rows, "#ECFDF5")

    total_h = y + 24
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {total_h}" width="{total_w}" height="{total_h}" '
        f'style="font-family: PingFang SC, Microsoft YaHei, sans-serif; background:#FFFFFF;">'
        + "".join(parts)
        + "</svg>"
    )


def render_markdown(data: Dict[str, Any]) -> str:
    meta = data.get("meta") or {}
    persona = meta.get("persona") or {}
    stages = data.get("stages") or []
    show_emotion = _has_emotion_data(data)
    show_bp = _has_service_blueprint(data)
    show_to_be = _has_to_be(data)
    show_actors = _has_actors(data)

    lines = [
        f"# {_norm(meta.get('title'))}",
        "",
        f"- **主体/角色**：{_norm(persona.get('name'))}",
        f"- **场景与目标**：{_norm(persona.get('scenario'))} / {_norm(persona.get('goal'))}",
        f"- **起止范围**：{_norm(persona.get('scope_start'))} -> {_norm(persona.get('scope_end'))}",
        f"- **资料状态**：{'假设版初稿' if meta.get('is_assumption_draft') else '基于实证/已有资料'}",
        "",
    ]

    headers = ["阶段"]
    if show_actors:
        headers.append("协同角色")
    headers.extend(["用户目标", "核心行为", "触点"])
    if show_emotion:
        headers.append("情绪 (1-5)")
    headers.append("痛点与断点")
    if show_bp:
        headers.extend(["前台互动", "后台支持", "支持系统"])
    headers.append("改进机会")
    if show_to_be:
        headers.append("To-be 目标体验")

    lines.append("| " + " | ".join(headers) + " |")
    lines.append("| " + " | ".join(":---" for _ in headers) + " |")

    for i, s in enumerate(stages):
        st_label = f"{_norm(s.get('id') or f'S{i+1}')} {_norm(s.get('name'))}"
        if s.get("moment_of_truth"):
            st_label += " ★"
        row = [_md_esc(st_label)]
        if show_actors:
            row.append(_md_esc(" / ".join(s.get("actors") or []) or "—"))
        row.append(_md_esc(s.get("user_goal") or "—"))
        acts = "; ".join(
            f"[{EVIDENCE_META.get(_norm(a.get('evidence_level')).lower(), ('',))[0] or '注'}] {_norm(a.get('text'))}"
            if isinstance(a, dict) else _norm(a)
            for a in (s.get("actions") or [])
        )
        row.append(_md_esc(acts or "—"))
        row.append(_md_esc(" / ".join(s.get("touchpoints") or []) or "—"))
        if show_emotion:
            emo = s.get("emotion") if isinstance(s.get("emotion"), dict) else {}
            sc = _parse_score(emo.get("score"))
            if sc is not None:
                elbl = EVIDENCE_META.get(_norm(emo.get("evidence_level")).lower(), ("",))[0]
                prefix = f"[{elbl}] " if elbl else ""
                row.append(_md_esc(f"{prefix}{sc:g}/5 {_norm(emo.get('label'))}".strip()))
            else:
                row.append(_md_esc(_norm(emo.get("label")) or "未采集"))
        pps = "; ".join(
            f"[{EVIDENCE_META.get(_norm(p.get('evidence_level')).lower(), ('',))[0] or '注'}] {_norm(p.get('text'))}"
            if isinstance(p, dict) else _norm(p)
            for p in (s.get("pain_points") or [])
        )
        row.append(_md_esc(pps or "—"))
        if show_bp:
            row.append(_md_esc("; ".join(s.get("frontstage") or []) or "—"))
            row.append(_md_esc("; ".join(s.get("backstage") or []) or "—"))
            row.append(_md_esc("; ".join(s.get("support_processes") or []) or "—"))
        opps = "; ".join(
            f"[{_norm(o.get('priority')) or 'P1'}] {_norm(o.get('text'))}"
            if isinstance(o, dict) else _norm(o)
            for o in (s.get("opportunities") or [])
        )
        row.append(_md_esc(opps or "—"))
        if show_to_be:
            tb = s.get("to_be") if isinstance(s.get("to_be"), dict) else {}
            tb_txt = "；".join(x for x in [_norm(tb.get("experience_change")), _norm(tb.get("enabling_actions"))] if x)
            row.append(_md_esc(tb_txt or "维持现状"))
        lines.append("| " + " | ".join(row) + " |")

    prios = data.get("prioritized_opportunities") or []
    if prios:
        lines.extend(["", "## 优先改进机会排序", "", "| 排序 | 对应阶段 | 改进机会 | 影响/成本 | 验证指标 |", "| :--- | :--- | :--- | :--- | :--- |"])
        for item in prios:
            mets = "、".join(item.get("metrics") or [])
            lines.append(
                f"| #{_md_esc(item.get('rank'))} | {_md_esc(item.get('stage_ref'))} | "
                f"{_md_esc(item.get('opportunity'))} | {_md_esc(item.get('impact'))}/{_md_esc(item.get('effort'))} | {_md_esc(mets)} |"
            )

    vqs = data.get("validation_questions") or []
    if vqs:
        lines.extend(["", "## 待验证假设与下一步研究问题", ""])
        for idx, q in enumerate(vqs, start=1):
            lines.append(f"{idx}. {_norm(q)}")

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="User Journey Map Renderer & Auditor")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_aud = sub.add_parser("audit", help="Audit journey-data.json structure and hygiene")
    p_aud.add_argument("--input", required=True)
    p_aud.add_argument("--output")

    p_ren = sub.add_parser("render", help="Render HTML, SVG, and/or Markdown (at least one output required)")
    p_ren.add_argument("--input", required=True)
    p_ren.add_argument("--html", help="Optional output HTML path")
    p_ren.add_argument("--svg", help="Optional output standalone SVG path")
    p_ren.add_argument("--md", help="Optional output Markdown source path")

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

    if args.cmd == "render":
        if not (args.html or args.svg or args.md):
            print("render 至少需要指定 --html、--svg 或 --md 之一", file=sys.stderr)
            return 2
        audit_res = run_audit(data)
        if audit_res["status"] != "ok":
            print(json.dumps(audit_res, ensure_ascii=False, indent=2), file=sys.stderr)
            return 1
        if args.html:
            Path(args.html).parent.mkdir(parents=True, exist_ok=True)
            Path(args.html).write_text(render_html(data), encoding="utf-8")
        if args.svg:
            Path(args.svg).parent.mkdir(parents=True, exist_ok=True)
            Path(args.svg).write_text(render_svg(data), encoding="utf-8")
        if args.md:
            Path(args.md).parent.mkdir(parents=True, exist_ok=True)
            Path(args.md).write_text(render_markdown(data), encoding="utf-8")
        print(json.dumps({"status": "rendered", "html": args.html, "svg": args.svg, "md": args.md, "audit": audit_res}, ensure_ascii=False, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
