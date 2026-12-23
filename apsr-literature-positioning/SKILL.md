---
name: "apsr-literature-positioning"
name_ar: "تموضع أدبيات APSR"
description: >-
  Use when positioning an American Political Science Review (APSR) manuscript against the literature so it reads as a discipline-wide contribution. APSR readers span subfields, so the paper must engage the literatures they expect and avoid the desk-rejection trigger of "failure to engage the relevant literatures." Stakes the contribution; it does not write the lit review.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - apsr
  - literature
  - positioning
examples:
  - Use apsr literature positioning for this task
  - Help me apply apsr literature positioning to my current project
name_zh: "《American Political Science Review》文献定位"
description_ar: "يُستخدم عند وضع مخطوطة American Political Science Review (APSR) مقابل الأدبيات بحيث تُقرأ كمساهمة على مستوى التخصص. قراء APSR يمتدون عبر التخصصات الفرعية، لذا يجب أن تتفاعل الورقة مع الأدبيات التي يتوقعونها وتتجنب محفز الرفض المكتبي «الفشل في التفاعل مع الأدبيات ذات الصلة». يحدد الرهان؛ ولا يكتب مراجعة الأدبيات."
description_zh: "把《American Political Science Review》稿件放进整个政治学而非单一子领域的文献对话中；未与人相关文献对话是该刊明确的桌面拒稿理由，本技能帮助讲清已有争论、研究缺口和贡献，并同时照顾专业读者与跨领域读者。"
examples_zh:
  - "APSR 审稿人说我没卷入相关文献的讨论，帮我重写引言里的文献定位和贡献段"
  - "我的比较政治稿子子领域文献很熟，怎么让 APSR 的普通读者也看出它重要？"
examples_ar:
  - "استخدم تموضع أدبيات APSR لهذه المهمة"
  - "ساعدني في تطبيق تموضع أدبيات APSR على مشروعي الحالي"
---

# Literature Positioning (apsr-literature-positioning)

APSR's peer-review policy lists **"failure to engage the relevant literature(s)"** as an explicit
**desk-rejection** ground. Positioning is therefore not throat-clearing — it is survival. The goal is
to place the paper where a **general** political-science audience can see the gap and the move.

## When to trigger

- Drafting or revising the introduction and the "contribution" paragraph
- A reviewer said you "missed obvious work" or "don't engage the debate"
- Your subfield literature is solid but the paper doesn't connect to the broader discipline
- You need to distinguish your contribution from the closest prior papers

## How APSR wants the literature engaged

1. **Engage the debate, not a pile of citations.** Identify the live disagreement or open question
   your paper speaks to. Cite the works that *define* it, including across subfields where relevant.
2. **Two audiences at once.** Satisfy specialists (you know the frontier) *and* generalists (why it
   matters). The intro should make a comparativist care about an Americanist paper and vice versa.
3. **Name the gap precisely.** Not "little is known" — say what is contested, mismeasured,
   under-theorized, or untested, and why resolving it advances the field.
4. **Position the contribution as a move in the debate.** "Prior work argues X via mechanism M; we
   show M fails / is conditional on C / is better explained by M′."
5. **Pre-empt the obvious objection.** APSR reviewers are expert; acknowledge the strongest rival
   account and say how your design adjudicates it (hand off to `apsr-research-design`).

## Cross-subfield engagement (a distinctive APSR demand)

| If your paper is… | also engage… |
|-------------------|--------------|
| an empirical test of an institutional claim | the formal/theoretical literature generating the claim |
| a country/region case | the general comparative theory it speaks to |
| a measurement contribution | the substantive literatures that will use the measure |
| normative/theoretical | the empirical work the argument bears on, where applicable |

## Anti-patterns

- A "literature dump" with no organizing debate
- Engaging only your own subfield (a top APSR rejection reason)
- Strawmanning prior work, or hiding the closest competitor paper
- Self-citation that breaks anonymity (APSR is double-anonymous — see `apsr-submission`)
- Claiming "first to study" when the contribution is incremental

## Output format

```
【Debate】the live disagreement / open question
【Key works】the 3-6 that define it (incl. cross-subfield)
【Gap】what is contested / mismeasured / untested
【Move】how this paper changes the debate
【Strongest rival】and how the design will adjudicate it
【Next】apsr-theory-building
```

## Engagement depth APSR editors expect, by paper type

Because APSR is the discipline's generalist flagship — the APSA/Cambridge venue read across American,
comparative, IR, theory, and methods — "the relevant literature" is rarely just your home subfield's.
The desk screen asks whether a non-specialist editor can see the debate; this table sets the depth
that usually clears it.

| Paper type | Literature it must engage | The desk-reject trap to avoid |
|------------|---------------------------|-------------------------------|
| American-politics empirical | the general theory of representation/institutions it tests | citing only Americanists; "first to study district X" |
| Comparative case study | the cross-national theory the case speaks to | a country literature with no general claim |
| IR / formal | the substantive empirical work the model bears on | a model debate detached from political outcomes |
| Normative / political theory | the empirical or public-life stakes, where applicable | a purely internal exegesis with no discipline-wide payoff |
| Measurement / methods | the substantive literatures that will use the measure | method-for-its-own-sake with no consumer |

## Worked micro-example (illustrative)

A hypothetical comparative paper argues that proportional electoral rules raise legislative
responsiveness to minority preferences. Drafted for a comparative-politics audience, it cites **22**
works, **19** of them on European party systems. An APSR-calibrated reframe keeps the core comparative
cites but adds the **representation** debate Americanists own and the **formal** spatial-voting result
the mechanism rests on — roughly **6** cross-subfield anchors — and re-states the gap as a contested
*general* claim ("responsiveness is treated as institution-invariant; we show it is conditional on
electoral rule"). The bibliography barely grows, but the contribution now reads as discipline-wide.
(Counts illustrative.)

## Referee-pushback patterns and the APSR fix

- *"The contribution is subfield-bound, not general political science."* → Recast the gap as a live
  disagreement the whole discipline recognizes, and add the 3–6 cross-subfield works that define it.
- *"You missed obvious work / don't engage the debate."* → This was listed as a desk-reject ground in
  APSR's former peer-review policy (not restated on the live pages as of 2026-11-24); map the live disagreement, then cite the works that *constitute* it, not a citation pile.
- *"Closest competitor is hidden."* → Name the nearest prior paper and state precisely what your move
  changes (mechanism fails / is conditional / is better explained).
- *"Self-citation breaks anonymity."* → Neutralize first-person self-references; APSR is
  double-anonymous (see `apsr-submission`).

## Calibration anchors (hedged)

- APSR's premium is **interest to the whole discipline**, so positioning that satisfies only one
  subfield's frontier is structurally weak even when the within-subfield contribution is real.
- Methodological pluralism extends to literatures: a normative argument may legitimately engage
  empirical work, and vice versa — the bridge across traditions is itself a positioning asset.
- "Failure to engage the relevant literature(s)" was a desk-reject category in APSR's former policy
  text; the current Cambridge guidelines instead stress that the contribution relative to existing
  work "must be accurately represented" and clear. Confirm current wording before relying on it.

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — desk-rejection grounds incl. literature engagement
