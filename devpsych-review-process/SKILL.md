---
name: "devpsych-review-process"
name_ar: "عملية مراجعة علم النفس التنموي"
description: >-
  Use when you need to understand how Developmental Psychology (APA) evaluates a manuscript — masked peer review, editorial weighting of developmental significance, design rigor (age/cohort, invariance, attrition), JARS reporting, and TOP transparency. Use when stress-testing a paper before submission or interpreting a decision letter. Sets expectations and shapes the paper to survive review; it does not contact editors.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - devpsych
  - review
  - process
examples:
  - Use devpsych review process for this task
  - Help me apply devpsych review process to my current project
name_zh: "《Developmental Psychology》审稿流程"
description_ar: "استخدمها عندما تحتاج إلى فهم كيفية تقييم Developmental Psychology (APA) للمخطوطة — المراجعة التعمية، والوزن التحريري للأهمية التنموية، وصرامة التصميم (العمر/الفوج، والثبات، والتسرب)، وإفصاح JARS، وشفافية TOP. استخدمها عند اختبار ورقة قبل التقديم أو تفسير خطاب قرار. تضبط التوقعات وتصوغ الورقة لتجاوز المراجعة؛ ولا تتواصل مع المحررين."
description_zh: "解释《Developmental Psychology》如何评审：所有投稿采用匿名评审，编辑与审稿人不仅看发现是否有趣，还审视发展性主张是否可信（年龄与队列混淆、测量不变性、流失）、报告是否符合 JARS、透明度是否符合 TOP，帮助投稿前规避常见拒稿原因。"
examples_zh:
  - "投稿前帮我按 Developmental Psychology 的评审关注点压力测试发展性主张和透明度"
  - "帮我匿名化稿件和共享链接以符合 Developmental Psychology 的匿名评审要求"
examples_ar:
  - "استخدم عملية مراجعة علم النفس التنموي لهذه المهمة"
  - "ساعدني في تطبيق عملية مراجعة علم النفس التنموي على مشروعي الحالي"
---

# Review Process (devpsych-review-process)

Developmental Psychology combines theory-advancing selectivity with rigorous developmental-method
scrutiny. The journal uses **masked review for all submissions**, and editors and reviewers weigh not only whether the
finding is interesting, but whether the **developmental claim is credible** (age vs. cohort, measurement
invariance, attrition), whether reporting meets **JARS**, and whether transparency meets **TOP**. Knowing
this lets you pre-empt the common rejection reasons.

## When to trigger

- Before submitting, to stress-test the manuscript
- Anonymizing the manuscript and shared links for the journal's mandatory masked review
- Interpreting a decision letter and setting expectations

## How review works

1. **Masked (anonymized) review for all submissions.** The APA guidelines (re-verified 2026-11-24) state
   "This journal uses masked review for all submissions": keep author identity out of the manuscript
   **and** out of shared links (grant numbers, IRB institution names, self-citations, repository and
   preregistration links); names and affiliations go only in the submission letter (see
   `devpsych-submission`).
2. **Editorial triage.** The handling editor assesses developmental significance, theory advance, design
   rigor, and fit; weak-fit or "not-developmental" papers may be declined without full review.
3. **External review** assesses the theoretical contribution, the credibility of the **change claim**
   (age/cohort, invariance, attrition, power), analysis and JARS disclosure, and transparency.
4. **Transparency and reporting are weighed.** Under TOP and JARS, missing data-availability statements,
   unjustified opacity, or non-JARS reporting weaken a paper.
5. **Decisions.** Reject, revise and resubmit, or accept; expect substantive revision and frequent
   requests for invariance tests, attrition analyses, added robustness, or fuller disclosure.

## What developmental reviewers reliably probe

- **Is it change, or a snapshot?** A cross-sectional age difference framed as development draws fire.
- **Age vs. cohort.** Could the "age effect" be a cohort/era effect? Reviewers ask routinely.
- **Measurement invariance.** Is the construct the same across the ages you compare?
- **Attrition.** Is the trajectory biased by who dropped out, and is missingness modeled?
- **Power for the change parameter** and JARS-complete reporting.

## Desk-reject and decline-without-review patterns

Confirm current categories against the official guidelines, but recognize these shapes:

| Pattern an editor sees | Likely outcome | Pre-empt it by |
|------------------------|----------------|----------------|
| Single-age finding framed as developmental | desk reject (fit) | add an age contrast/wave or reframe |
| Cross-sectional age effect, no cohort discussion | review with heavy R&R | address age vs. cohort up front |
| Trajectory interpreted with no invariance test | R&R or reject | report configural→metric→scalar first |
| Listwise deletion with non-trivial attrition | R&R | refit with FIML/MI; add attrition analysis |
| "Data available on request," no statement | returned for compliance | add a data-availability statement + DOIs |

## Worked micro-example (illustrative triage)

```
Manuscript: preregistered three-wave growth study (N = 300; ages 4-8),
            invariance established, FIML for attrition, open de-identified
            data + scripts, identifiable video via Databrary.
Editor read: developmental significance (within-person growth + mechanism),
            rigor (invariance + attrition handled), transparency (TOP-strong).
Likely route: external review, probable R&R for added robustness/disclosure.
Counter-case: same finding, one age group, cross-sectional, no invariance,
            data on request → likely declined or not-developmental.
```

## How reviewers weigh the evidence (calibration anchors)

- A credible within-person change claim — invariant measure, modeled attrition, powered slope — is the
  strongest signal; it converts "interesting correlation" into "developmental finding."
- Transparency under TOP is judged in context: a candid, justified restriction on minors' data with an
  access path reads better than silent opacity or unethical open posting.
- Masked review is a tool against bias, not a guarantee — anonymize the manuscript *and* the repository
  links, or it is undone.

## Anti-patterns

- A single-age or purely cross-sectional finding sold as developmental
- Ignoring age-vs-cohort, measurement invariance, or attrition
- Exploratory trajectory shapes dressed as confirmatory (JARS violation)
- Weak or absent transparency / data-availability statement
- Expecting acceptance without an invariance/attrition/disclosure-heavy R&R

## Output format

```
【Developmental significance】clear + theory-advancing? [Y/N]
【Change claim credible】age/cohort + invariance + attrition + power? [Y/N]
【JARS reporting】complete (ES+CI, exclusions, missing data)? [Y/N]
【Transparency (TOP)】data-availability + preregistration handled? [Y/N]
【Masked review】manuscript + links anonymized? [Y/N]
【Realistic outcome】reject / R&R / accept
【Next】devpsych-submission (or devpsych-rebuttal if decided)
```

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — masked review, JARS, TOP, and editorial policy
- [`../../resources/exemplars/library.md`](../../resources/exemplars/library.md) — verified exemplars showing credible developmental claims
