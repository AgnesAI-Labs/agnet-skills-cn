---
name: "demog-rebuttal"
name_ar: "الرد على مراجعة الديموغرافيا"
description: >-
  Use when writing the response to a Demography (PAA / Duke University Press) revise-and-resubmit. Demography review is double-blind and synthesized by a topic-area Deputy Editor, so the response must convert every expert reviewer on demographic substance (rates, identification, methods) without alienating the editor. Structures the response letter; it does not fabricate new results.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - demog
  - rebuttal
examples:
  - Use demog rebuttal for this task
  - Help me apply demog rebuttal to my current project
name_zh: "《Demography》审稿回复"
description_ar: "استخدمها عند كتابة الرد على طلب مراجعة وإعادة تقديم في Demography (PAA / Duke University Press). مراجعة Demography مزدوجة التعمية ويصوغها نائب محرر عن مجال الموضوع، لذا يجب أن يحوّل الرد كل مراجع خبير في الجوهر الديموغرافي (المعدلات، والتحديد، والأساليب) دون تنفير المحرر. يهيكل خطاب الرد ولا يختلق نتائج جديدة."
description_zh: "撰写《Demography》修回（R&R）的回复信：该刊双盲评审并由分领域副主编汇总意见，回复信要在率构造、识别、方法等人口学实质问题上说服每位审稿人，同时让编辑确信修订方向一致、分歧已妥善调和，不编造新结果。"
examples_zh:
  - "Demography 给了 R&R，两位审稿人在 APC 约束上意见相反，帮我写回复信协调"
  - "帮我根据副主编的综合意见规划 Demography 修回并起草逐条答复"
examples_ar:
  - "استخدم الرد على مراجعة الديموغرافيا لهذه المهمة"
  - "ساعدني في تطبيق الرد على مراجعة الديموغرافيا على مشروعي الحالي"
---

# R&R Rebuttal (demog-rebuttal)

A Demography **R&R is a real opportunity** — expert demographers thought the contribution is worth
saving. But the Editor decides on the recommendation of a topic-area **Deputy Editor** who synthesized
the reviews, so the response letter must move *every* reviewer toward yes on **demographic substance**
while keeping the editor confident the revision is convergent.

## When to trigger

- An R&R decision arrived and you are planning the revision + response letter
- Reviewers disagree (e.g., on rate construction, the APC constraint, or identification) and you must reconcile them
- A reviewer requests analyses (a re-decomposition, a sensitivity, a competing-risks model) that could change the claims
- Writing the cover note to the editor summarizing the revision

## Strategy

1. **Read the editor's / Deputy Editor's letter as the rubric.** It signals which points are decisive
   — often a measurement, exposure, or identification concern. Solve those first; the editor
   adjudicates disagreements among reviewers.
2. **One point-by-point response, every comment addressed.** Quote each comment, then respond. Never
   skip one — silence reads as non-compliance.
3. **Concede or rebut explicitly, with demographic evidence.** For each: did what was asked (say where,
   with the new table/figure number), or push back **respectfully with a reason** grounded in
   demographic method (why the chosen rate, decomposition, or APC constraint is appropriate). Editors
   respect a well-argued disagreement more than a capitulation that weakens the analysis.
4. **Reconcile conflicting reviewers openly.** When R2 wants a different identifying assumption than
   R3, say so, choose a principled path, and explain the tradeoff. Don't silently satisfy one and
   ignore the other.
5. **Protect the contribution.** Add robustness (alternative exposures, sensitivity to APC constraints,
   competing-risks checks) and clarifications; resist changes that dilute the population-science claim
   that earned the R&R. Defend scope conditions rather than over-claiming.
6. **Keep anonymity intact** in the revised manuscript (still double-blind), and **update the
   reproducibility materials and data availability statement** so new exhibits remain reproducible (see
   `demog-data-and-reproducibility`).

## Response-letter format

For each reviewer comment:

```
> [Quoted reviewer comment]

Response: [What we did / why we respectfully disagree, on demographic grounds].
Change: [Section/page/table-figure number where the revision appears].
```

Open with a short **summary of the main changes** to the editor; group by reviewer; end each entry
with the location of every change so the editor and Deputy Editor can verify quickly.

## Anti-patterns

- Ignoring or merging away a comment without a visible response
- Capitulating to a request that breaks the demographic logic (e.g., a denominator change that is wrong) just to please a reviewer
- Defensive or dismissive tone toward expert reviewers
- "We thank the reviewer" with no actual change or argued reason
- Adding analyses that quietly contradict the original estimate without acknowledging it
- Letting the revised manuscript or new exhibits drift out of sync with the deposited materials

## Output format

```
【Editor/Deputy decisive points】addressed first? [list]
【Coverage】every reviewer comment answered? [Y/N]
【Concede vs rebut】each tagged with demographic evidence + change location
【Reviewer conflicts】reconciled and explained to editor? [Y/N]
【Contribution protected】no dilution of the population-science claim? [Y/N]
【Anonymity + materials updated】[Y/N]
【Next】resubmit via ScholarOne
```

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — review-process, double-blind, and Deputy-Editor synthesis policy
