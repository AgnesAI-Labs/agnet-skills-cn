---
name: "crim-literature-positioning"
name_ar: "تحديد موقع أدبيات علم الجريمة"
description: >-
  Use when positioning a Criminology (ASC / Wiley) manuscript against the literature so it reads as a contribution to the field's live debates, not a citation pile. Criminology readers expect engagement with the relevant theoretical tradition and the closest prior empirical work across the field's many disciplines. Stakes the contribution; it does not write the lit review.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - crim
  - literature
  - positioning
examples:
  - Use crim literature positioning for this task
  - Help me apply crim literature positioning to my current project
name_zh: "《Criminology》文献定位"
description_ar: "استخدمه عند تحديد موقع مخطوطة Criminology ‏(ASC / Wiley) مقابل الأدبيات بحيث تُقرأ كمساهمة في نقاشات المجال الحية، لا كومة استشهادات. يتوقع قراء Criminology تفاعلاً مع التقليد النظري ذي الصلة وأقرب عمل تجريبي سابق عبر تخصصات المجال العديدة. يضع المساهمة؛ ولا يكتب مراجعة الأدبيات."
description_zh: "把 Criminology 稿件放进犯罪学的活跃理论争论中定位，对接相关理论传统和跨学科最接近的实证工作，避免读成又一个数据集的堆引用，适合写引言和贡献段。"
examples_zh:
  - "审稿人说我的稿子没对接理论，帮我重写引言和贡献定位"
  - "帮我梳理犯罪学理论传统并把这篇实证研究放进某场争论"
examples_ar:
  - "استخدم تحديد موقع أدبيات علم الجريمة لهذه المهمة"
  - "ساعدني في تطبيق تحديد موقع أدبيات علم الجريمة على مشروعي الحالي"
---

# Literature Positioning (crim-literature-positioning)

A common reason criminology papers stall is that they read as "another dataset" rather than a move in a
**theoretical debate**. Positioning is therefore not throat-clearing — it places the paper where a
general criminology audience can see the open question and your move on it.

## When to trigger

- Drafting or revising the introduction and the "contribution" paragraph
- A reviewer said you "missed key work" or "don't engage the theory"
- Your empirics are solid but the paper doesn't connect to a criminological debate
- You need to distinguish your contribution from the closest prior papers

## How Criminology wants the literature engaged

1. **Engage the debate, not a pile of citations.** Identify the live disagreement or open question —
   e.g., is desistance driven by cognitive change or social bonds? do hot-spot effects displace or
   diffuse? does procedural justice cause compliance? Cite the works that *define* it.
2. **Name the theoretical tradition.** Locate the paper within (or against) a recognizable theory —
   social control, social learning, strain/GST, routine activity, life-course/age-graded informal
   control, labeling, deterrence, procedural justice, social disorganization/collective efficacy.
3. **Two audiences at once.** Satisfy the specialists (you know the frontier) *and* the
   interdisciplinary readership (a developmental psychologist and a criminal-justice scholar both see
   why it matters).
4. **Name the gap precisely.** Not "little is known" — say what is **contested, mismeasured,
   confounded, or untested**, and why resolving it advances theory.
5. **Pre-empt the obvious objection.** Reviewers are expert; name the strongest rival mechanism and say
   how your design adjudicates it (hand off to `crim-research-design`).

## Cross-field engagement (a Criminology demand)

| If your paper is… | also engage… |
|-------------------|--------------|
| a developmental/life-course study | the criminal-career and desistance debates, not just psychology |
| a neighborhoods-and-crime study | social disorganization / collective-efficacy theory and spatial work |
| an experiment on policing or courts | deterrence and procedural-justice/legitimacy theory |
| a measurement contribution | the substantive theories that will use the measure |

## Anti-patterns

- A "literature dump" with no organizing theoretical debate
- Engaging only one discipline's literature when the journal is interdisciplinary
- Strawmanning prior theory, or hiding the closest competitor paper
- Self-citation that breaks anonymity (the main document is anonymized — see `crim-submission`)
- Claiming "first to study" when the contribution is incremental


## Positioning pass for Criminology

Treat this skill as an executable review pass, not a prose hint. First lock the crime/justice process, measurement validity, research design, and policy consequence; then judge whether the current manuscript answers the venue's real reader: criminology reviewers who expect theory-linked crime, justice, or harm mechanisms plus transparent measurement.

- **Do the pass:** Build a three-column map: incumbent conversation, unresolved tension, and this manuscript's delta; include one sibling-venue omission that would make a referee doubt the fit.
- **Return a ledger:** give `claim / evidence / risk / manuscript location` rows, so the next agent can edit rather than rediscover the issue.
- **Sibling guard:** compare against Justice Quarterly for applied justice, Journal of Quantitative Criminology for methods focus, Social Problems for broader sociological framing; if a sibling owns the contribution, recommend re-routing before polishing format.
- **Stop condition:** do not give submission-ready advice until the pack's `resources/official-source-map.md` has been checked for volatile rules and the manuscript has one concrete fix for the largest venue-specific risk.

## Output format

```
【Debate】the live disagreement / open question
【Tradition】the theory the paper engages or challenges
【Key works】the 3-6 that define it (incl. cross-field)
【Gap】what is contested / mismeasured / confounded / untested
【Move】how this paper changes the debate
【Strongest rival】and how the design will adjudicate it
【Next】crim-theory-building
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — data sources mapped to criminological literatures
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — Criminology scope and contribution expectations
