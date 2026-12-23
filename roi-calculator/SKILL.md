---
name: roi-calculator
name_ar: "حاسبة العائد على الاستثمار"
description: >-
  Calculate comprehensive ROI for AI implementation projects. Takes current
  costs, manual process time, team size, and hourly rates. Generates detailed
  roi-analysis.md with executive summary, cost-benefit tables, sensitivity
  analysis, break-even timeline, and comparison scenarios. Use when evaluating
  AI investments, building business cases, or justifying automation spend.
author: OneWave-AI
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - roi
  - calculator
examples:
  - Use roi calculator for this task
  - Help me apply roi calculator to my current project
name_zh: "AI 投资回报计算"
description_ar: "احسب العائد الشامل على الاستثمار (ROI) لمشاريع تنفيذ الذكاء الاصطناعي. يأخذ التكاليف الحالية، وزمن العملية اليدوية، وحجم الفريق، والأجور بالساعة. يولّد ملف roi-analysis.md مفصلًا يتضمن ملخصًا تنفيذيًا، وجداول التكلفة-المنفعة، وتحليل الحساسية، والجدول الزمني لنقطة التعادل، وسيناريوهات المقارنة. استخدمه عند تقييم استثمارات الذكاء الاصطناعي، أو بناء حالات عمل، أو تبرير الإنفاق على الأتمتة."
description_zh: >-
  根据当前成本、人工流程耗时、团队规模和时薪计算 AI 实施项目的 ROI，生成包含执行摘要、成本收益表、敏感性分析、回本周期和对比方案的 roi-analysis.md。
examples_zh:
  - "帮我算一下客服自动化项目投入 50 万能不能回本"
  - "根据这些成本和工时数据生成一份 AI 投资回报分析报告"
examples_ar:
  - "استخدم حاسبة العائد على الاستثمار لهذه المهمة"
  - "ساعدني في تطبيق حاسبة العائد على الاستثمار على مشروعي الحالي"
---

# AI Implementation ROI Calculator

Gather inputs about current operations and produce a comprehensive `roi-analysis.md` with data-backed financial insights and a clear recommendation.

## Contents

- `references/inputs.md` — required and optional inputs, with defaults
- `references/methodology.md` — all calculation formulas and sensitivity/comparison logic
- `references/output-template.md` — full `roi-analysis.md` structure to fill in
- `references/rules-and-protocol.md` — calculation rules, interaction protocol, quality checklist

## Workflow

1. Collect inputs. Gather every required cost, time, and labor input. If any required input is missing, ask for it in one organized message grouped by category. Do not guess. See `references/inputs.md` for the full input list and defaults.
2. Apply defaults. For optional parameters the user omits, use the conservative defaults in `references/inputs.md` and note that defaults were applied.
3. Calculate metrics. Compute time savings, cost savings, net monthly savings, ramp-up adjustment, payback period, 12-month ROI, NPV, and productivity gain using the formulas in `references/methodology.md`.
4. Run sensitivity and comparison scenarios. Produce conservative/base/optimistic cases and at least three comparison scenarios per `references/methodology.md`.
5. Generate the report. Write `roi-analysis.md` to the current working directory following `references/output-template.md`. Apply the formatting and calculation rules in `references/rules-and-protocol.md`.
6. Verify and summarize. Run the quality checklist in `references/rules-and-protocol.md`, then report the top 3 findings and the saved file path.
