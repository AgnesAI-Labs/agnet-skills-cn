---
name: customer-review-aggregator
name_ar: "مجمع مراجعات العملاء"
description: >-
  Aggregate and analyze customer reviews from G2, Capterra, Trustpilot, App
  Store, and other platforms. Performs sentiment analysis, identifies pain
  points, extracts feature feedback, generates marketing claims, and compares
  competitor reviews. Use when users need review analysis, competitive
  intelligence, or customer feedback insights.
author: OneWave-AI
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - customer
  - review
  - aggregator
examples:
  - Use customer review aggregator for this task
  - Help me apply customer review aggregator to my current project
name_zh: "客户评价聚合分析"
description_ar: "جمّع وحلّل مراجعات العملاء من G2 وCapterra وTrustpilot وApp Store والمنصات الأخرى. يجري تحليل المشاعر، ويحدد نقاط الألم، ويستخرج تغذية الميزات الراجعة، ويولّد ادعاءات تسويقية، ويقارن مراجعات المنافسين. استخدمه عندما يحتاج المستخدمون إلى تحليل المراجعات أو الاستخبارات التنافسية أو رؤى تغذية العملاء الراجعة."
description_zh: >-
  从 G2、Capterra、Trustpilot、App Store 等平台汇总客户评价，进行情感分析、痛点聚类、功能反馈提取和竞品评价对比，还可提炼可用于营销的卖点。
examples_zh:
  - "把我们产品在 G2 和 Trustpilot 上的评价汇总，分析用户最常抱怨的三个痛点"
  - "对比我们和竞品在 Capterra 上的评价，提炼可以写进官网的卖点"
examples_ar:
  - "استخدم مجمع مراجعات العملاء لهذه المهمة"
  - "ساعدني في تطبيق مجمع مراجعات العملاء على مشروعي الحالي"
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
