---
name: executive-dashboard-generator
description: >-
  Transform raw data from CSVs, Google Sheets, or databases into executive-ready
  reports with visualizations, key metrics, trend analysis, and actionable
  recommendations. Creates data-driven narratives for leadership. Use when users
  need to turn spreadsheets into executive summaries or board reports.
author: OneWave-AI
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/OneWave-AI/claude-skills/tree/57e9c62bc97c0e941c79811f2a460bcb109bfa72/executive-dashboard-generator
category: data
category_name: Data Analysis
category_name_zh: 数据分析
tags:
  - executive
  - dashboard
  - generator
examples:
  - Use executive dashboard generator for this task
  - Help me apply executive dashboard generator to my current project
name_zh: 高管汇报看板
description_zh: 将 CSV、Google Sheets 或数据库原始数据转化为含图表、核心指标与趋势解读的高管汇报。
examples_zh:
  - 使用高管汇报看板完成此任务
  - 帮我将高管汇报看板应用到当前项目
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
