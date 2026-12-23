---
name: customer-journey-mapper
name_ar: "مخطط رحلة العميل"
description: >-
  Maps the full customer journey from first touch to advocacy. Generates a
  comprehensive customer-journey.md with all stages, touchpoints, emotions, pain
  points, opportunities, Mermaid diagrams, and metrics. Use when mapping
  customer experience, designing onboarding flows, identifying churn risks, or
  optimizing conversion funnels.
author: OneWave-AI
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - customer
  - journey
  - mapper
examples:
  - Use customer journey mapper for this task
  - Help me apply customer journey mapper to my current project
name_zh: "客户旅程地图绘制"
description_ar: "يرسم رحلة العميل الكاملة من أول لمسة إلى المناصرة. يولّد customer-journey.md شاملاً بكل المراحل ونقاط التلامس والمشاعر ونقاط الألم والفرص ومخططات Mermaid والمقاييس. استخدمه عند رسم خريطة تجربة العميل، أو تصميم تدفقات التعريف، أو تحديد مخاطر التسرّب، أو تحسين قمع التحويل."
description_zh: >-
  梳理从首次接触到成为忠实拥护者的完整客户旅程，生成包含各阶段、触点、情绪、痛点、机会、Mermaid 图和指标的 customer-journey.md，用于体验优化、入职流程设计和流失风险识别。
examples_zh:
  - "帮我给这款 SaaS 产品画一份从认知到续费的完整客户旅程地图"
  - "梳理新用户注册引导流程的触点，找出可能流失的环节"
examples_ar:
  - "استخدم مخطط رحلة العميل لهذه المهمة"
  - "ساعدني في تطبيق مخطط رحلة العميل على مشروعي الحالي"
---

# Customer Journey Mapper

Produce a comprehensive, actionable customer journey map spanning every stage from initial awareness through long-term advocacy.

## Contents
- `references/journey-stages.md` — the seven stages and the dimensions to analyze for each
- `references/output-template.md` — exact structure for the generated `customer-journey.md`
- `references/mermaid-diagrams.md` — both required Mermaid diagrams and the satisfaction scoring guide
- `references/examples.md` — invocation examples, research protocol, and ambiguity handling

## Workflow

1. **Collect inputs.** Gather Product/Service, Target Persona, Touchpoints (optional), and Channels. When any are missing, infer reasonable values and document the assumptions at the top of the output. Ask one clarifying question only when the product type is genuinely unclear.

2. **Research context.** Use WebSearch to ground the map in real reviews, complaints, competitor comparisons, and industry patterns. See `references/examples.md` for the research protocol.

3. **Map all seven stages.** Build a detailed stage-by-stage analysis covering Awareness, Consideration, Decision, Onboarding, Retention, Expansion, and Advocacy. See `references/journey-stages.md` for the dimensions to cover per stage.

4. **Identify opportunities.** Surface pain points, emotional states, and improvement opportunities at every stage. Include honest friction even in generally positive stages, and cross-reference how one stage's issues create downstream effects.

5. **Generate the deliverable.** Write `customer-journey.md` to the current working directory following `references/output-template.md`. Include both Mermaid diagrams per `references/mermaid-diagrams.md`.

## Required Inputs

| Input | Description | Example |
|---|---|---|
| **Product/Service** | What is being sold or offered | "B2B SaaS project management tool" |
| **Target Persona** | Who the primary customer is | "VP of Engineering at mid-market companies, 200-1000 employees" |
| **Touchpoints** | Known interaction points (optional) | "Google search, blog, demo request, sales call, onboarding email sequence" |
| **Channels** | Active marketing/sales/support channels | "Website, email, LinkedIn, phone, in-app, Slack community" |

## Quality Requirements

1. **Minimum 400 lines** of substantive content, not padded whitespace.
2. **Specificity**: Tie every touchpoint, pain point, and opportunity to the given product and persona — no generic filler.
3. **Actionability**: Make recommendations concrete enough to begin implementation immediately.
4. **Measurable metrics**: State how each metric is actually measured, not just what to measure.
5. **Emotional realism**: Reflect genuine customer psychology, not idealized happy paths.
6. **Honest pain points**: Include real friction even in positive stages.
7. **No emojis** anywhere in the output document.
8. **Mermaid validity**: Use valid syntax that renders correctly.
9. **Consistent voice**: Keep professional, strategic language throughout — a working document for product and marketing teams.
10. **Cross-references**: Connect each stage's issues to their downstream effects.
