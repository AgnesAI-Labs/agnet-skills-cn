---
name: board-deck-generator
name_ar: "مولّد عرض مجلس الإدارة"
description: >-
  Generates professional board meeting presentation content (board-deck.md) with
  executive summary, financials, product updates, GTM metrics, team/hiring,
  strategic decisions, and appendix. Supports early-stage, growth-stage, and
  pre-IPO formats. Use when preparing board meeting materials, quarterly board
  updates, or investor presentations.
author: OneWave-AI
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - board
  - deck
  - generator
examples:
  - Use board deck generator for this task
  - Help me apply board deck generator to my current project
name_zh: "董事会汇报文档生成"
description_ar: "يولّد محتوى عروض اجتماعات مجلس الإدارة الاحترافية (board-deck.md) مع ملخص تنفيذي وبيانات مالية وتحديثات المنتج ومقاييس GTM والفريق/التوظيف والقرارات الاستراتيجية والملحق. يدعم صيغ المرحلة المبكرة ومرحلة النمو وما قبل الطرح العام. تُستخدم عند إعداد مواد اجتماعات مجلس الإدارة أو التحديثات الربع سنوية للمجلس أو عروض المستثمرين."
description_zh: >-
  生成专业董事会会议汇报文档 board-deck.md，包含执行摘要、财务、产品更新、GTM 指标、团队招聘和战略决策，支持早期、成长期和 IPO 前模板。
examples_zh:
  - "根据我提供的这些数据生成一份完整的季度董事会汇报文档"
  - "按成长期公司的格式，写一份包含财务和招聘情况的董事会材料"
examples_ar:
  - "استخدم مولّد عرض مجلس الإدارة لهذه المهمة"
  - "ساعدني في تطبيق مولّد عرض مجلس الإدارة على مشروعي الحالي"
---

# Board Deck Generator

Generate institutional-quality `board-deck.md` content: concise, data-driven, honest about challenges, and focused on the decisions that need board input. Output must be ready for a CEO to present directly or hand to a design team for slide conversion.

## Contents

- `references/document-structure.md` -- The required 12-section deck structure with all tables and templates.
- `references/stage-templates.md` -- Early-stage, growth-stage, and pre-IPO emphasis and per-section additions.
- `references/style-guide.md` -- Formatting rules, tone and voice, quality checklist, common mistakes.
- `references/examples.md` -- A fully worked board ask.

## Inputs

Collect from the user. If critical inputs are missing, ask before generating. For non-critical gaps, insert bracketed placeholders like `[INSERT Q3 REVENUE]`.

Required:
- Company name and stage (early-stage / growth-stage / pre-IPO)
- Reporting period (e.g., Q1 2026)
- Key financial metrics (ARR/MRR, revenue, burn rate, cash position, runway)
- Strategic updates (major milestones, wins, setbacks)

Optional: detailed P&L, product roadmap, GTM metrics, hiring plan, customer logos/NPS, competitive changes, specific board asks, prior board deck, cap table, prior-quarter OKRs.

## Workflow

1. Identify the stage (early-stage, growth-stage, or pre-IPO) from user input. See `references/stage-templates.md`.
2. Collect and review all provided metrics, updates, and context.
3. Flag gaps. Ask the user for missing critical data; mark missing non-critical data with `[PLACEHOLDER]` notation.
4. If the user provides a prior board deck, read it first to maintain continuity in metric tracking, formatting, and narrative threads.
5. Build the full document following the section order in `references/document-structure.md`, applying the stage-appropriate emphasis from `references/stage-templates.md`.
6. Populate every table, narrative, and analysis using provided inputs.
7. Add analysis: explain what numbers mean, why they changed, and what to do about them. Do not just report.
8. Draft board asks with options, management recommendation, specific request, and timeline. See `references/examples.md`.
9. Apply formatting and tone from `references/style-guide.md`; run the quality checklist there before finalizing.
10. Write the completed deck to `board-deck.md` in the current working directory (or a user-specified path). Confirm the file path after writing.
