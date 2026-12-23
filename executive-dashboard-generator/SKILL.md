---
name: executive-dashboard-generator
name_ar: "منشئ اللوحات التنفيذية"
description: >-
  Transform raw data from CSVs, Google Sheets, or databases into executive-ready
  reports with visualizations, key metrics, trend analysis, and actionable
  recommendations. Creates data-driven narratives for leadership. Use when users
  need to turn spreadsheets into executive summaries or board reports.
author: OneWave-AI
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - executive
  - dashboard
  - generator
examples:
  - Use executive dashboard generator for this task
  - Help me apply executive dashboard generator to my current project
name_zh: "高管汇报看板生成"
description_ar: "يحوّل البيانات الخام من ملفات CSV أو Google Sheets أو قواعد البيانات إلى تقارير جاهزة للإدارة العليا مع تصورات ومقاييس رئيسية وتحليل اتجاهات وتوصيات قابلة للتنفيذ. ينشئ سرديات مدفوعة بالبيانات للقيادة. يُستخدم عندما يحتاج المستخدمون إلى تحويل جداول البيانات إلى ملخصات تنفيذية أو تقارير مجلس إدارة."
description_zh: >-
  将 CSV、Google Sheets 或数据库中的原始数据转化为面向高管的汇报看板，包含可视化、关键指标、趋势分析和可执行建议。
examples_zh:
  - "根据这份季度销售 CSV 生成一份给董事会看的高管汇报看板"
  - "把这些运营数据做成管理层月度汇报，突出关键指标和趋势"
examples_ar:
  - "استخدم منشئ اللوحات التنفيذية لهذه المهمة"
  - "ساعدني في تطبيق منشئ اللوحات التنفيذية على مشروعي الحالي"
---

# Executive Dashboard Generator

Turn raw data into executive-ready insights with visualizations and recommendations.

## Contents

- `references/analysis-coverage.md` — supported data inputs and analysis types per domain (financial, sales/marketing, operations, customer).
- `references/output-template.md` — the full Markdown dashboard template to populate.
- `references/best-practices.md` — reporting principles, visualization do/don't, trigger phrases, example request.

## Workflow

1. Clarify business context and collect the data sources (files, Sheets links, query output). See `references/analysis-coverage.md` for accepted inputs and the analysis types to run per domain.
2. Discover the data: identify structure, date ranges, granularity, key metrics and dimensions, and any data quality issues. Map relationships across datasets.
3. Analyze: calculate period-over-period changes, identify trends and patterns, flag outliers and anomalies, run cohort analysis, and set benchmarks and targets.
4. Generate insights: synthesize findings into key messages, prioritize by business impact, connect each metric to a business outcome, and develop concrete action recommendations and risk/opportunity flags.
5. Choose visualizations: select chart types built for executive readability and maintain a clear visual hierarchy. See `references/best-practices.md` for the visualization do/don't list.
6. Assemble the report using the structure in `references/output-template.md`. Replace every placeholder with real values; never ship a template with bracketed placeholders left in.
7. Prioritize recommendations and include scenario planning and a risk assessment, then deliver the dashboard.

Lead with insights over raw numbers, and answer "So what?" and "What should we do?" Apply the reporting principles in `references/best-practices.md`.
