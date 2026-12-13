---
name: customer-review-aggregator
description: >-
  Aggregate and analyze customer reviews from G2, Capterra, Trustpilot, App
  Store, and other platforms. Performs sentiment analysis, identifies pain
  points, extracts feature feedback, generates marketing claims, and compares
  competitor reviews. Use when users need review analysis, competitive
  intelligence, or customer feedback insights.
author: OneWave-AI
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/OneWave-AI/claude-skills/tree/57e9c62bc97c0e941c79811f2a460bcb109bfa72/customer-review-aggregator
category: business
category_name: Business Operations
category_name_zh: 商业运营
tags:
  - customer
  - review
  - aggregator
examples:
  - Use customer review aggregator for this task
  - Help me apply customer review aggregator to my current project
name_zh: 客户评价聚合
description_zh: 聚合 G2、Trustpilot 与 App Store 等平台评价，开展情感分析、痛点提取与竞品口碑对比。
examples_zh:
  - 使用客户评价聚合完成此任务
  - 帮我将客户评价聚合应用到当前项目
---

# Customer Review Aggregator & Analyzer

Pull reviews from multiple platforms and extract actionable insights with sentiment analysis, pain-point detection, marketing-claim extraction, and competitor comparison.

## Contents

- `references/sources.md` - supported platforms and sentiment dimensions
- `references/intake-prompts.md` - scope and data-collection prompts, example use cases
- `references/output-templates.md` - report templates for every analysis type

## Workflow

1. Define scope. Present the scope prompt from `references/intake-prompts.md` to capture product, platforms, competitors, analysis focus, and time period.
2. Gather review data. Offer the three data-collection methods (paste, CSV upload, URLs via WebFetch) from `references/intake-prompts.md` and collect the reviews.
3. Analyze sentiment. Score overall sentiment and feature-level sentiment using the dimensions in `references/sources.md`.
4. Identify pain points. Cluster negative feedback by theme, rank by frequency, and assign impact plus a recommendation.
5. Extract marketing claims. Derive evidence-backed claims from positive reviews, each with supporting quotes, a confidence level, and a use case.
6. Compare competitors. When competitors are provided, build the side-by-side comparison and surface weaknesses to exploit.
7. Analyze feature requests. Rank requested features by mention count, urgency, and competitor coverage.
8. Assemble the report. Populate the full analysis report and offer deliverable formats.

For all output formats and tables, see `references/output-templates.md`.
