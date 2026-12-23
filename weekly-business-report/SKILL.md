---
name: weekly-business-report
name_ar: "تقرير الأعمال الأسبوعي"
description: >-
  Auto-generates weekly KPI reports from multiple data sources including
  Supabase analytics, CRM data, financial spreadsheets, and email metrics.
  Produces executive-ready reports with dashboards, trends, highlights,
  concerns, and action items.
author: OneWave-AI
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - weekly
  - business
  - report
examples:
  - Use weekly business report for this task
  - Help me apply weekly business report to my current project
name_zh: "业务周报自动生成"
description_ar: "يولّد تقارير مؤشرات الأداء الأسبوعية تلقائيًا من مصادر بيانات متعددة تشمل تحليلات Supabase وبيانات CRM والجداول المالية ومقاييس البريد الإلكتروني. ينتج تقارير جاهزة للإدارة مع لوحات معلومات واتجاهات وأبرز النقاط والمخاوف وبنود الإجراء."
description_zh: >-
  自动从 Supabase 分析数据、CRM、财务表格和邮件指标等多个数据源汇总生成周度 KPI 报告，包含仪表盘、趋势、亮点、风险与行动项。
examples_zh:
  - "根据 Supabase 和 CRM 数据生成本周业务 KPI 周报"
  - "配置一份每周一自动生成并包含趋势对比的高管周报"
examples_ar:
  - "استخدم تقرير الأعمال الأسبوعي لهذه المهمة"
  - "ساعدني في تطبيق تقرير الأعمال الأسبوعي على مشروعي الحالي"
---

# Weekly Business Report Generator

Pull data from multiple business systems, synthesize it into a coherent narrative, and produce an executive-ready weekly report that turns raw numbers into strategic insight.

## Contents

- `references/configuration.md` — first-run setup questions, directory layout, full `config.yaml`, and `kpi-history.json` schema.
- `references/data-and-calculations.md` — per-source data collection, trend indicators, target comparison, rolling averages, anomaly detection, comparison modes, custom KPI groups, quality rules, and error handling.
- `references/output-template.md` — the full report markdown template and detail levels.

## Workflow

### First run (no configuration exists)

1. Run the setup questions and create the directory layout. See `references/configuration.md`.
2. Generate `config.yaml` and `templates/kpi-definitions.yaml` from the schema in `references/configuration.md`.
3. Initialize `history/kpi-history.json` using the schema in `references/configuration.md`.

### Each subsequent run

1. Read `config.yaml` and `templates/kpi-definitions.yaml`.
2. Determine the reporting period (the previous full business week).
3. Pull data from each enabled source and snapshot it to `data/{date}/`. See `references/data-and-calculations.md`.
4. Calculate every KPI: trend indicators, target comparison, rolling averages, and anomalies. See `references/data-and-calculations.md`.
5. Compare against targets and prior weeks; flag anomalies.
6. Generate the report from the template in `references/output-template.md`, tailored to each recipient's detail level.
7. Save the report to `reports/{date}-weekly-report.md` and append this week's values to `history/kpi-history.json`.

## Quick Commands

- "Generate this week's report" — full report for the most recent complete week.
- "Show me revenue trends" — revenue-specific trend analysis with 4-8 week history.
- "What are the concerns this week?" — concerns-only output.
- "Add KPI [name]" — add a new KPI to tracking (see custom KPI groups in `references/data-and-calculations.md`).
- "Update targets" — modify target values for existing KPIs.
- "Compare last 4 weeks" — side-by-side comparison of the last 4 weekly reports.
- "YTD summary" — year-to-date summary across all tracked KPIs.

Apply the report quality rules and error handling in `references/data-and-calculations.md` to every run.
