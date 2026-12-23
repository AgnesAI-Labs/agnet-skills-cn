---
name: client-health-dashboard
name_ar: "لوحة صحة العملاء"
description: >-
  Generates a comprehensive client health overview across all accounts. Reads
  CRM data, support tickets, usage metrics, billing, and engagement logs.
  Calculates health scores, trend direction, and RAG status per client. Outputs
  a sorted risk report with recommended actions.
author: OneWave-AI
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - client
  - health
  - dashboard
examples:
  - Use client health dashboard for this task
  - Help me apply client health dashboard to my current project
name_zh: "客户健康度看板"
description_ar: "يولّد نظرة شاملة على صحة العملاء عبر جميع الحسابات. يقرأ بيانات CRM وتذاكر الدعم ومقاييس الاستخدام والفوترة وسجلات التفاعل. يحسب درجات الصحة واتجاه النمو وحالة RAG لكل عميل. يخرج تقرير مخاطر مرتبًا بإجراءات موصى بها."
description_zh: >-
  汇总 CRM、工单、使用指标、账单和互动日志，为每个客户计算加权健康分、趋势和 RAG 状态，输出按风险排序并附行动建议的报告。
examples_zh:
  - "汇总所有客户的健康度，按风险排序生成一份带 RAG 状态的报告"
  - "结合支持工单和产品使用数据，找出流失风险最高的客户并给出挽回建议"
examples_ar:
  - "استخدم لوحة صحة العملاء لهذه المهمة"
  - "ساعدني في تطبيق لوحة صحة العملاء على مشروعي الحالي"
---

# Client Health Dashboard

Generate a data-driven client health report: pull data from every available source, compute a weighted health score per client, and produce a prioritized risk report (`client-health-report.md`) sorted by risk with RAG status and actionable recommendations.

## Contents

- `references/data-sources.md` -- what to pull from CRM, support, usage, billing, and communication channels
- `references/scoring-model.md` -- dimensions, weights, scoring rules, composite formula, RAG thresholds, trend logic
- `references/risk-and-recommendations.md` -- risk factor triggers, per-dimension recommendation menus, expansion assessment
- `references/output-format.md` -- exact report structure, formatting rules, and missing-data handling

## Workflow

1. Collect data from every available source. Handle failures gracefully: log what was unavailable and proceed with partial data. Never fabricate data. See `references/data-sources.md` for the full source list and the fields to extract per client.
2. Score each client. Rate the five dimensions 0-100, apply weights, and compute the composite score. Assign RAG status and trend direction. See `references/scoring-model.md`.
3. Analyze risk and generate recommendations. Flag critical and warning risk factors, produce 2-4 specific recommendations targeting each client's weakest dimensions, and assess expansion potential for healthy accounts. See `references/risk-and-recommendations.md`.
4. Generate the report. Write `client-health-report.md` following the exact structure and formatting rules. Handle missing data by scoring neutral (50) and noting gaps. See `references/output-format.md`.
5. Validate before finalizing:
   - Verify RAG assignments match score ranges.
   - Confirm section ordering and within-section sorting.
   - Confirm every client appears exactly once.
   - Confirm each client has 2-4 specific, actionable recommendations.
   - Attribute each data point to its source.
   - Mark data gaps explicitly; never invent data that was not retrieved.

## Interaction

- If the user specifies particular clients, filter the report to those only.
- If the user specifies a data source, prioritize it.
- If the user provides CSV/Excel files, parse them as a primary source.
- If the user requests a format variation, adapt accordingly.
- Confirm the output path before writing.
- If no data sources are accessible, explain what is needed and what to provide.

## Constraints

- Never fabricate or hallucinate data; report only what was retrieved, attributed to its source.
- Never include credentials, API keys, or PII beyond business contact info.
- Keep health scores mathematically correct per the weighting formula.
- Keep recommendations specific and actionable, not generic.
- Keep the report self-contained, professional, and direct.
- Do not use emojis anywhere in the report or any output.
