---
name: wrap-up
name_ar: "إنهاء العمل"
description: >-
  Use when closing out a launched managed agent ('wrap up', 'what do I own
  now'). Inventories primitives with primitives_inventory.py, regenerates the
  overview with overview_page.py and suggests next upgrades with
  upgrade_suggester.py.
author: Alireza Rezvani
version: 2.11.2
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - cma
  - wrap-up
  - closeout
  - inventory
  - overview
  - upgrades
examples:
  - Use wrap up for this task
  - Help me apply wrap up to my current project
name_zh: "托管智能体上线收尾"
description_ar: "يُستخدم عند إغلاق وكيل مُدار تم تشغيله ('wrap up'، 'what do I own now'). يحصر المكوّنات الأساسية (primitives) عبر primitives_inventory.py، ويعيد توليد النظرة العامة عبر overview_page.py، ويقترح الترقيات التالية عبر upgrade_suggester.py."
description_zh: >-
  在托管智能体上线后进行收尾盘点，清点已配置的基础能力、重新生成总览页面并给出下一步升级建议。
examples_zh:
  - "这个托管智能体刚上线，帮我做一次收尾盘点我目前拥有什么"
  - "重新生成智能体总览页面，并建议接下来该升级哪些能力"
examples_ar:
  - "استخدم إنهاء العمل لهذه المهمة"
  - "ساعدني في تطبيق إنهاء العمل على مشروعي الحالي"
---

# Wrap-up — close it out

The explicit close-out. Confirm what's live, regenerate the shareable overview,
and name the next 1–2 upgrades so the founder leaves with a clear roadmap. The
`./my-agent/` folder keeps working after the session ends.

## Workflow

1. **Inventory what they own.**
   ```bash
   python3 scripts/primitives_inventory.py \
     --sheet ./my-agent/build-sheet.json --goal ./my-agent/goal.json
   ```
   Tables agent / environment / session / memory / outcome / deployment and the
   phases completed.
2. **Regenerate the overview page.**
   ```bash
   python3 scripts/overview_page.py \
     --sheet ./my-agent/build-sheet.json --out-dir ./my-agent \
     --status live --loop-shape cron-loop --last-verdict satisfied
   ```
   Self-contained `agent-overview.html` (inline CSS, theme-aware, no external
   assets) — shareable as-is.
3. **Suggest the next moves.**
   ```bash
   python3 scripts/upgrade_suggester.py --sheet ./my-agent/build-sheet.json --top 2
   ```
   Ranks recorded deferrals (v1 before v2, real-integration first) plus standing
   hardening (tighten networking, pin the agent version, nest an outcome).
4. **Finalize.** Ensure `NEXT-DIRECTIONS.md` is current (Phase-4 tool), then
   `goal_state.py advance` → `phase=done`.

## Hard rules

- **Recap what's actually live** — read it from the sheet + goal state, never
  assert primitives that weren't created.
- **The overview is single-file** — no external assets, so it shares cleanly.
- **Every next move names the exact mechanism.**

## Forcing-question library (recommend + cite)

1. "Confirm what's live vs still a plan?" *Recommend:* inventory from the sheet.
   *Cite:* this SKILL. 
2. "Which single upgrade has the highest payoff?" *Recommend:* the top-ranked v1
   deferral. *Cite:* upgrade_suggester ranking.
3. "Is the overview page current?" *Recommend:* regenerate after any change.
   *Cite:* this SKILL.

## Tools

- `scripts/primitives_inventory.py` — recap every owned primitive.
- `scripts/overview_page.py` — regenerate single-file agent-overview.html.
- `scripts/upgrade_suggester.py` — next 1–2 upgrades with mechanisms.
