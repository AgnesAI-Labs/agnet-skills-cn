---
name: "jpube-topic-selection"
name_ar: "اختيار الموضوع في JPubE"
description: >-
  Use when assessing whether a research question fits the Journal of Public Economics (JPubE) — the economic role of government (taxation, public expenditure, social insurance, redistribution, externalities, public goods, fiscal policy) — and whether the policy stakes clear the bar for an international readership. Scopes the question; it does not run the analysis.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jpube
  - topic
  - selection
examples:
  - Use jpube topic selection for this task
  - Help me apply jpube topic selection to my current project
name_zh: "《Journal of Public Economics》选题定位"
description_ar: "استخدم هذه المهارة عند تقييم مدى ملاءمة سؤال بحثي لمجلة الاقتصاد العام (JPubE) — الدور الاقتصادي للحكومة (الضرائب، النفقات العامة، التأمين الاجتماعي، إعادة التوزيع، الآثار الخارجية، المنافع العامة، السياسة المالية) — وما إذا كانت المخاطر المتعلقة بالسياسة العامة ترقى إلى مستوى جمهور القراء الدولي. تحدد نطاق السؤال؛ ولا تجري التحليل."
description_zh: "评估研究问题是否落在 JPubE 关心的政府经济角色范围内：税收、公共支出、社会保险、再分配、外部性、公共品和财政政策，并判断政策意义是否足以吸引国际读者。负责选题范围判断，不负责分析。"
examples_zh:
  - "我的题目是税务机关数据，能算公共经济学论文投 JPubE 吗"
  - "这个政府补贴政策的选题对国际读者有吸引力吗？适不适合 JPubE"
examples_ar:
  - "استخدم اختيار الموضوع في JPubE لهذه المهمة"
  - "ساعدني في تطبيق اختيار الموضوع في JPubE على مشروعي الحالي"
---

# Topic Selection (jpube-topic-selection)

## When to trigger

- You have data or a result but are unsure it is a *public-economics* paper
- The question is interesting empirically but the government-role angle is unclear
- You are choosing between a general-interest framing and a public-finance framing
- You need to decide whether JPubE or a generalist / specialty field journal fits

## The JPubE fit bar

JPubE was founded in 1972 by **Tony Atkinson** to be the home for rigorous analysis of the **economic role of government**, and under current Editors **Nathaniel Hendren** and **Wojciech Kopczuk** it still rewards exactly that: a question about how government policy affects behavior, welfare, or the distribution of resources, answered with **modern theory and quantitative methods** and a lesson that travels to an **international readership**. A strong JPubE topic sits squarely in one of the field's pillars:

- **Taxation** — labor-supply and taxable-income elasticities, optimal tax, tax avoidance/evasion, corporate and capital taxation, bunching at kinks/notches
- **Social insurance & transfers** — UI, DI, health insurance, pensions, EITC, means-tested programs, moral hazard vs. insurance-value trade-offs
- **Public expenditure & public goods** — provision, valuation, crowd-out, place-based and in-kind transfers
- **Externalities & corrective policy** — environmental taxes, sin taxes, regulation, fiscal federalism
- **Redistribution & inequality** — incidence, mobility, the equity-efficiency frontier

## Fit diagnostics

- **Government-role test:** can you name the policy lever and the margin it moves in one sentence? If the paper is really a labor or IO paper with a tax control, it may be off-fit.
- **Welfare hook:** public economics prizes a normative or efficiency interpretation (deadweight loss, MVPF, sufficient statistics), not just a reduced-form coefficient.
- **International readership:** a single-country institutional curiosity needs a transportable lesson; otherwise a national field journal may fit better.
- **Frontier, not folklore:** the answer should update what economists believe about a first-order policy question.

## Checklist

- [ ] The question is about the economic role of government, stated in one sentence
- [ ] It maps to a JPubE pillar (tax / social insurance / expenditure / externality / redistribution)
- [ ] There is a welfare, efficiency, or distributional interpretation, not only a coefficient
- [ ] The lesson generalizes beyond one country's idiosyncratic rule
- [ ] A smart non-specialist policy economist would care about the *answer*

## Anti-patterns

- A labor/IO/macro paper with a public-finance veneer added only to target JPubE
- A descriptive policy evaluation with no efficiency or welfare lesson
- An institutional case study with no transportable implication for an international audience
- Over-claiming a global optimal-policy conclusion from a narrow local estimate


## Fit pass for Journal of Public Economics

Treat this skill as an executable review pass, not a prose hint. First lock the policy instrument, affected margin, identification design, and welfare or incidence interpretation; then judge whether the current manuscript answers the venue's real reader: public economists who ask whether policy design, fiscal incidence, or welfare interpretation is credible.

- **Do the pass:** Score the manuscript on venue fit, novelty, evidence readiness, and audience ownership; reject a prestige-only target when a sibling venue owns the contribution more directly.
- **Return a ledger:** give `claim / evidence / risk / manuscript location` rows, so the next agent can edit rather than rediscover the issue.
- **Sibling guard:** compare against JDE for development policy, JIE for cross-border policy, AEJ Economic Policy for broad policy readership; if a sibling owns the contribution, recommend re-routing before polishing format.
- **Stop condition:** do not give submission-ready advice until the pack's `resources/official-source-map.md` has been checked for volatile rules and the manuscript has one concrete fix for the largest venue-specific risk.

## Output format

```
【Question】one sentence (policy lever + margin)
【JPubE pillar】tax / social insurance / expenditure / externality / redistribution
【Welfare hook】DWL / MVPF / sufficient stat / incidence / none-yet
【International lesson】[...]
【Fit verdict】strong / borderline / off-fit
【Next step】jpube-contribution-framing
```
