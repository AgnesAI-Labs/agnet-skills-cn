---
name: "ci-revision-and-response"
name_ar: "المراجعة والرد في CI"
description: >-
  Use when revising a Critical Inquiry (CI) essay after a decision and writing the response to readers and editors. CI acceptance typically follows author revisions, and the editors-in-chief read closely, so the revision must strengthen the intervention and the response must address every point without diluting the argument. Structures the revision and response; it does not fabricate new readings or evidence.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - ci
  - revision
  - response
examples:
  - Use ci revision and response for this task
  - Help me apply ci revision and response to my current project
name_zh: "《Critical Inquiry》修订与回复"
description_ar: "تُستخدم عند مراجعة مقال Critical Inquiry (CI) بعد قرار وكتابة الرد على القراء والمحررين. قبول CI يتبع عادة مراجعات المؤلف، والمحررون الرئيسيون يقرؤون عن قرب، لذا يجب أن تقوّي المراجعة التدخل وأن يعالج الرد كل نقطة دون تمييع الحجة. يهيكل المراجعة والرد؛ ولا يختلق قراءات أو أدلة جديدة."
description_zh: "收到 Critical Inquiry 决定后的修订阶段：该刊录用通常发生在作者修改之后且主编会细读，因此修订必须强化核心介入，回复需逐点回应编辑和读者质疑又不稀释原有论点。"
examples_zh:
  - "Critical Inquiry 让我修改后再提交，帮我规划怎么强化论点并写回复"
  - "编辑提了五条意见，回复时怎么逐条回应又不把论点改弱？"
examples_ar:
  - "استخدم المراجعة والرد في CI لهذه المهمة"
  - "ساعدني في تطبيق المراجعة والرد في CI على مشروعي الحالي"
---

# Revision & Response (ci-revision-and-response)

A request to revise from *Critical Inquiry* is an encouraging signal — acceptance typically **follows
author revisions**, and the **editors-in-chief read closely**. The revision must make the intervention
sharper and the readings more earned; the response letter must address every point while **protecting
the argument** that drew the invitation in the first place.

## When to trigger

- A decision arrived asking for revisions before (re)consideration
- Readers' reports disagree and you must reconcile them
- A reader asks for a change that would blunt the central claim
- Writing the cover note to the editors summarizing the revision

## Strategy

1. **Read the editors' letter as the rubric.** The editors-in-chief signal which points are decisive;
   solve those first. They adjudicate disagreements among readers.
2. **One point-by-point response, every comment addressed.** Quote each comment, then respond — never
   skip one; silence reads as non-compliance.
3. **Concede or argue, explicitly and with reasons.** For each point: say what you changed and where
   (section/page/figure), or **disagree respectfully** on grounds of argument, object, or theory.
   Editors of a theory journal respect a well-argued disagreement over a hollow capitulation.
4. **Strengthen the intervention.** Use the revision to make the claim bolder and clearer and the
   readings deeper — resist changes that dilute the interdisciplinary stakes (see
   `ci-argument-and-intervention`).
5. **Reconcile conflicting readers openly.** When one reader wants the opposite of another, say so,
   choose a principled path, and explain the tradeoff to the editors.
6. **Keep the apparatus in order.** Hold the line on the **9,500-word** cap (notes count), keep
   **Chicago footnotes** clean, and confirm **image permissions** for any new figures (see
   `ci-citation-and-style`, `ci-submission`).

## Response-letter format

For each comment:

```
> [Quoted reader/editor comment]

Response: [What we did / why we respectfully disagree].
Change: [Section / page / figure number where the revision appears].
```

Open with a short **summary of the main changes** for the editors; group by reader; end each entry
with the location of every change so the editors can verify quickly.

## Anti-patterns

- Ignoring or quietly merging away a comment without a visible response
- Capitulating to a request that breaks the argument just to please a reader
- A defensive or dismissive tone toward readers
- "We thank the reader" with no actual change or argued reason
- Letting the revision spill past the word cap because notes were not counted
- Adding new figures without clearing permissions


## Operating pass for Critical Inquiry

Use this as a second-pass capability check. First lock the object, theoretical stakes, interpretive turn, and permission/citation discipline; then test whether the manuscript addresses humanities reviewers who expect a strong interpretive intervention rather than an empirical-results narrative.

- **Primary move:** Return a claim-evidence-risk ledger; every recommendation must point to a manuscript location or missing artifact.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against PMLA for literary-field reach, New Literary History for theory/history, Representations for historically grounded cultural analysis; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name any live-check fact that could change the recommendation.

## Output format

```
【Editors' decisive points】addressed first? [list]
【Coverage】every comment answered? [Y/N]
【Concede vs argue】each tagged with reason + change location
【Reader conflicts】reconciled and explained to editors? [Y/N]
【Intervention protected】no dilution of the claim/stakes? [Y/N]
【Apparatus】within cap, Chicago notes clean, new images cleared? [Y/N]
【Next】resubmit via Editorial Manager
```

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — review model and revision expectations
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — word-count rule, Chicago tooling, image specs
