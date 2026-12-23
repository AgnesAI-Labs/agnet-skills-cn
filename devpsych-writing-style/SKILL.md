---
name: "devpsych-writing-style"
name_ar: "أسلوب كتابة علم النفس التنموي"
description: >-
  Use when drafting or polishing a Developmental Psychology (APA) manuscript to fit its house style — APA 7th edition, JARS-compliant reporting, the manuscript length tier (brief report to multi-study/longitudinal report), the abstract, and the required Public Significance Statement. Tightens prose and format; it does not invent content.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - devpsych
  - style
examples:
  - Use devpsych writing style for this task
  - Help me apply devpsych writing style to my current project
name_zh: "《Developmental Psychology》写作风格"
description_ar: "استخدمها عند صياغة أو تحسين مخطوطة Developmental Psychology (APA) لتلائم أسلوبها الداخلي — APA الإصدار السابع، وإبلاغ متوافق مع JARS، وفئة طول المخطوطة (من التقرير الموجز إلى تقرير متعدد الدراسات/طولي)، والملخص، وبيان الأهمية العامة المطلوب. تشدّد النثر والتنسيق ولا تختلق المحتوى."
description_zh: "按 Developmental Psychology 的期刊规范打磨稿件：遵循 APA 第 7 版与 JARS 报告标准，匹配 brief report 到多研究纵向报告的篇幅档位，并写好摘要与必需的 Public Significance Statement。"
examples_zh:
  - "帮我把这篇发展心理学稿件的摘要和 Public Significance Statement 改成符合 Developmental Psychology 要求的样子"
  - "我的青少年追踪研究写成了 8000 词，按 Developmental Psychology 的篇幅档位该怎么压缩和调整行文？"
examples_ar:
  - "استخدم أسلوب كتابة علم النفس التنموي لهذه المهمة"
  - "ساعدني في تطبيق أسلوب كتابة علم النفس التنموي على مشروعي الحالي"
---

# Writing Style (devpsych-writing-style)

Writing well for Developmental Psychology means making a credible **developmental-change** argument in
**APA 7th-edition** style, sized to the right **length tier**, with the journal's two distinctive
front-matter elements done right: the **abstract** and the **Public Significance Statement**. The prose
should foreground change (age, trajectory, mechanism), not just a finding measured in an age group.

## When to trigger

- Drafting the Introduction/Discussion or doing final polish
- Sizing the manuscript to the correct length tier
- Writing the abstract and the Public Significance Statement
- Aligning statistics reporting to JARS and citations to APA 7th edition

## Know the format (verify volatile numbers on the official page)

- **Length tiers** *(检索于 2026-06；以官网为准)*: roughly **~4,500 words** for a brief report,
  **~10,500 words** for a larger research report, and **~15,000 words** for a multi-study or comprehensive
  longitudinal report; total length counts the cover page, abstract, text, references, tables, and figures.
- **Abstract**: **≤ 250 words** on its own page, reporting major sample demographics (age, gender,
  race/ethnicity, SES); then **up to six keywords** (APA guidelines, re-verified 2026-11-24).
- **Public Significance Statement**: **2–3 brief sentences (~30–70 words)** on the relevance/public-health
  significance of the study, in lay-accessible language, on the abstract/keywords page.
- **Style**: **APA 7th edition**; **JARS** reporting (JARS-Quant / JARS-Qual / MARS) for the method used.

## Writing to the format

1. **Front-load the developmental claim.** The Introduction states the developmental question, the gap
   (change/age/mechanism), and the contribution early (see `devpsych-literature-positioning`).
2. **Report under JARS.** Method and Results must give the detail JARS requires — sampling, exclusions,
   measures, effect sizes with CIs, missing-data handling — so the study is evaluable and replicable.
3. **Discussion interprets change.** Lead with what the trajectory/interaction means developmentally and
   for theory; state constraints on generality (ages, cohorts, populations) and limitations honestly.
4. **Public Significance Statement.** In 2–3 plain sentences, say what the developmental finding means for
   families, educators, clinicians, or policy — no jargon, no overclaim beyond the design.
5. **APA 7th edition.** Headings, bias-free and developmentally precise language (specify ages, not
   "kids"), author–date citations, and statistics with effect sizes and intervals.

## Worked micro-example — abstract + Public Significance Statement (illustrative)

For the three-wave effortful-control package; confirm current length rules on the official page.

```
Abstract (excerpt): In a preregistered three-wave study of 300 children
(ages 4-8), effortful control showed positive within-person growth
(latent slope b = 0.42/year, 95% CI [0.31, 0.53]); higher maternal
scaffolding at wave 1 predicted steeper growth (b = 0.18 [0.07, 0.29]).
Measurement invariance held across waves. ...

Public Significance Statement (2-3 sentences, ~30-70 words):
This study shows that young children's self-control grows steadily between
ages 4 and 8, and that supportive, contingent parenting early on is linked
to faster growth. The findings suggest that helping caregivers scaffold
self-control in the preschool years may pay developmental dividends.
```

## Length-tier allocation (illustrative)

| Section | Note |
|---------|------|
| Introduction | developmental question, gap, contribution by paragraph two |
| Method | JARS detail: sample, ages, measures, invariance plan, missing-data model |
| Results | effect sizes + CIs; invariance reported before change; figures embedded per APA |
| Discussion | meaning of the change + constraints on generality + limitations |
| Public Significance Statement | 2-3 lay sentences on the developmental relevance |
| Online supplemental material | robustness, full models, extra studies — keeps the tier in budget |

## Prose-stage reviewer pushback and the venue fix

- "Reads as a single-age study" → reframe the prose around change/age/mechanism; lead with the trajectory.
- "Public Significance Statement is jargon / missing" → rewrite in 2-3 plain sentences; do not overclaim.
- "Stats without effect sizes" → report effect sizes and CIs inline, per JARS.
- "Over the length tier" → move robustness and full models to online supplemental material.

## Anti-patterns

- A Discussion that restates results instead of interpreting the developmental meaning
- A Public Significance Statement written in jargon, omitted, or overclaiming beyond the design
- Imprecise developmental language ("kids," vague age labels) instead of specified ages
- Statistics reported without effect sizes / confidence intervals (JARS non-compliance)
- Padding to (or busting) the length tier instead of using online supplemental material

## Output format

```
【Length tier】brief / larger / multi-study-longitudinal — within limit? [Y/N]
【JARS】method + results give required detail (ES+CI, exclusions, missing data)? [Y/N]
【Abstract】APA-style, within ceiling, change foregrounded? [Y/N]
【Public Significance Statement】2-3 plain sentences (~30-70 words)? [Y/N]
【APA 7th】headings, bias-free + age-precise language, citations? [Y/N]
【Next】devpsych-open-science-and-transparency
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — `papaja`, reference managers, JARS checklists
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — length tiers, abstract, Public Significance Statement, APA 7th + JARS
