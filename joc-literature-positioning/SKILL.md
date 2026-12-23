---
name: "joc-literature-positioning"
name_ar: "تحديد الموقع في الأدبيات — JoC"
description: >-
  Use when positioning a Journal of Communication (JoC) manuscript against the literature so it reads as a field-wide contribution. JoC readers span communication subfields and traditions, so the paper must engage the literatures they expect rather than only a single platform or topic niche. Stakes the contribution; it does not write the lit review.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - joc
  - literature
  - positioning
examples:
  - Use joc literature positioning for this task
  - Help me apply joc literature positioning to my current project
name_zh: "《Journal of Communication》文献定位"
description_ar: "استخدمها عند تحديد موقع مخطوطة Journal of Communication (JoC) مقابل الأدبيات بحيث تُقرأ كمساهمة على مستوى المجال. يمتد قراء JoC عبر التخصصات الفرعية والتقاليد في الاتصال، لذا يجب أن تخاطب الورقة الأدبيات التي يتوقعونها لا منصة واحدة أو خانة موضوع ضيقة فقط. تثبت المساهمة؛ ولا تكتب مراجعة الأدبيات."
description_zh: "把《Journal of Communication》（JoC）稿件放进整个传播学领域的文献图谱，超越单一平台或小话题的狭窄文献，让跨子领域的读者看到研究缺口和本文的推进。"
examples_zh:
  - "审稿人说我的论文只引了一个小圈子的文献，帮我补充跨子领域的传播学定位"
  - "帮我改写引言，把这篇社交媒体研究和传播学的大争论连接起来"
examples_ar:
  - "استخدم تحديد الموقع في الأدبيات — JoC لهذه المهمة"
  - "ساعدني في تطبيق تحديد الموقع في الأدبيات — JoC على مشروعي الحالي"
---

# Literature Positioning (joc-literature-positioning)

JoC is read across communication's subfields, and a frequent reason strong-looking submissions stall
is that they engage **only one narrow literature** and miss the broader conversation. Positioning is
not throat-clearing — it places the paper where a **field-wide** communication audience can see the
gap and the move.

## When to trigger

- Drafting or revising the introduction and the "contribution" paragraph
- A reviewer said you "missed obvious work" or "don't engage the debate"
- Your platform/topic literature is solid but the paper doesn't connect to communication broadly
- You need to distinguish your contribution from the closest prior papers

## How JoC wants the literature engaged

1. **Engage the debate, not a pile of citations.** Identify the live disagreement or open question your
   paper speaks to. Cite the works that *define* it, including across subfields where relevant.
2. **Two audiences at once.** Satisfy specialists (you know the frontier) *and* generalists (why it
   matters). The intro should make a media-effects reader care about a computational-comm paper and
   vice versa.
3. **Name the gap precisely.** Not "little is known" — say what is contested, mismeasured,
   under-theorized, or untested, and why resolving it advances communication research.
4. **Position the contribution as a move in the debate.** "Prior work argues X via mechanism M; we show
   M fails / is conditional on C / is better explained by M′."
5. **Theory over platform.** Frame around the communication *process or concept*, not the specific
   medium or dataset — platforms change; mechanisms travel.

## Cross-subfield engagement (a distinctive JoC demand)

| If your paper is… | also engage… |
|-------------------|--------------|
| an effects experiment on one platform | the general persuasion/attention/emotion theory it tests |
| a computational text-as-data study | the substantive communication literature it speaks to |
| a single-context qualitative study | the broader interpretive/critical conversation it advances |
| a measurement contribution | the substantive literatures that will use the measure |

## Anti-patterns

- A "literature dump" with no organizing debate
- Engaging only your platform or topic niche (a common JoC rejection reason)
- Strawmanning prior work, or hiding the closest competitor paper
- Self-citation that breaks anonymity — write self-citations in the **third person** (see `joc-submission`)
- Claiming "first to study" when the contribution is incremental


## Positioning pass for Journal of Communication

Treat this skill as an executable review pass, not a prose hint. First lock the communication process, platform/media setting, construct measurement, and study design; then judge whether the current manuscript answers the venue's real reader: communication reviewers who balance theory, media context, measurement, and social implications.

- **Do the pass:** Build a three-column map: incumbent conversation, unresolved tension, and this manuscript's delta; include one sibling-venue omission that would make a referee doubt the fit.
- **Return a ledger:** give `claim / evidence / risk / manuscript location` rows, so the next agent can edit rather than rediscover the issue.
- **Sibling guard:** compare against Communication Research for quantitative communication, New Media & Society for platform focus, Human Communication Research for theory testing; if a sibling owns the contribution, recommend re-routing before polishing format.
- **Stop condition:** do not give submission-ready advice until the pack's `resources/official-source-map.md` has been checked for volatile rules and the manuscript has one concrete fix for the largest venue-specific risk.

## Output format

```
【Debate】the live disagreement / open question
【Key works】the 3-6 that define it (incl. cross-subfield)
【Gap】what is contested / mismeasured / untested
【Move】how this paper changes the debate
【Strongest rival】and how the design will adjudicate it
【Next】joc-theory-building
```

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — JoC scope and double-anonymous / third-person self-citation rules
