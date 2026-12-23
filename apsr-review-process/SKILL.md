---
name: "apsr-review-process"
name_ar: "عملية مراجعة APSR"
description: >-
  Use to understand how the American Political Science Review (APSR) evaluates a manuscript — double-anonymous review, desk-rejection screening (remit / ethics / substance), the reject / accept / revise-and-resubmit decision categories, editor discretion, and the Registered Reports route. Sets expectations and shapes the paper to survive review; it does not contact editors.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - apsr
  - review
  - process
examples:
  - Use apsr review process for this task
  - Help me apply apsr review process to my current project
name_zh: "《American Political Science Review》审稿流程"
description_ar: "يُستخدم لفهم كيفية تقييم American Political Science Review (APSR) للمخطوطة — المراجعة مزدوجة إخفاء الهوية، وفرز الرفض المكتبي (الاختصاص/الأخلاقيات/الجوهر)، وفئات قرار الرفض/القبول/المراجعة وإعادة التقديم، وتقدير المحرر، ومسار Registered Reports. يحدد التوقعات ويشكّل الورقة لتنجح في المراجعة؛ ولا يتواصل مع المحررين."
description_zh: "解释《American Political Science Review》如何评审稿件：双匿名评审、约三分之二稿件在初审阶段被拒的桌面筛查（范围、伦理、实质）、拒稿/录用/修回等决定类别、编辑裁量以及注册报告通道，帮助投稿前预判失败点。"
examples_zh:
  - "投 APSR 前想了解它的 desk rejection 有哪些硬性理由，我该重点检查什么？"
  - "APSR 的 Registered Reports 通道是怎么回事，适合我的研究吗？"
examples_ar:
  - "استخدم عملية مراجعة APSR لهذه المهمة"
  - "ساعدني في تطبيق عملية مراجعة APSR على مشروعي الحالي"
---

# Review Process (apsr-review-process)

Knowing how APSR screens and decides lets you pre-empt the failure modes before submitting. APSR is
**double-anonymous** and screens hard at the desk before external review.

## When to trigger

- Before submitting, to stress-test against desk-rejection grounds
- Deciding whether to use the **Registered Reports** (Stage 1) route
- Interpreting a decision letter and setting expectations
- Understanding what reviewers are instructed to weigh

## How APSR review works

1. **Double-anonymous.** Reviewers do not know the authors and authors do not know reviewers.
   Anonymize the manuscript accordingly (see `apsr-submission`).
2. **Desk screening first.** Roughly **two-thirds of all submissions are not sent out for review**
   (Cambridge Review process page, verified 2026-11-24), and desk rejects **cannot be appealed**. A
   cited reference that cannot be found is an automatic desk rejection. The three grounds below come
   from APSA's former peer-review policy text (2026-06 reading) and are **no longer restated on the
   live pages — 需复核**; they remain a useful self-test:
   - **Remit** — not research, not political science, out of scope, or not in adequate English.
   - **Ethics** — plagiarized/unattributed text, or research based on unethical procedures.
   - **Substance** — missing a key element of an article, insufficiently significant findings, or
     **failure to engage the relevant literature(s)**.
   - *Substantive* desk rejections require **at least two editors** to agree.
3. **External review.** Papers passing the desk are sent to expert reviewers — the journal aims for
   **at least two** per manuscript.
4. **Decision categories**: **reject**, **accept**, or **revise and resubmit** — where **R&R is
   reserved for papers very close to publishable quality**. Strong support from **all or nearly all**
   reviewers is generally necessary, but the decision is **at the editor's discretion**.
5. **Review transfer.** After a rejection with reviews, the author may ask (within 4 weeks) to transfer
   the anonymized manuscript and reviews to a participating journal; APSR also accepts transfers in from
   journals with anonymous review.
6. **Appeals.** Only after external review: wait fourteen days, file within 60 days by email
   ("Appeal: [Manuscript number]"), on grounds such as factual errors or procedural irregularities.

## Registered Reports route (prospective designs)

- Submit a **Stage 1** package — theory, design, and analysis plan — that is reviewed **before** data
  collection/analysis. In-principle acceptance commits the journal to publish regardless of results if
  you execute the plan. Choose this **before** you have results (see `apsr-topic-selection`).

## Audit yourself against the desk (three grounds, three tests)

Run each desk-rejection ground as a self-test **before** upload:

- **Remit test.** Recognizably political science, with a research contribution, in publishable
  English. Interdisciplinary work passes when the *question* is political, not merely the data.
- **Ethics test.** Every borrowed passage attributed; every human-subjects procedure covered by
  approvals you would show. This ground has no repair after submission.
- **Substance test.** Three sub-checks: (a) no missing element — theory, evidence, and stakes all
  present, not promised; (b) the finding clears "insufficiently significant" — someone outside your
  subfield would care; (c) every literature a plausible reviewer would name is engaged, since
  failure to engage relevant literatures is an explicit desk ground. The two-editor rule cuts both
  ways: no single skeptical editor can desk you, but the paper must survive two independent
  readings of its first five pages.

## Write for the reviewer coalition

Because strong support from **all or nearly all** reviewers is generally necessary, an APSR paper
faces a coalition problem, not a median-voter problem. Expect a mix like: a methods-focused reader,
a subfield expert, and a generalist from elsewhere in the discipline. One unconvinced member
usually sinks the round. Practically:

- Give the methods reader the identification defense in the main text, not the appendix.
- Give the subfield expert accurate engagement with the debate they know best — where "failure to
  engage" complaints originate.
- Give the generalist a reason to care by page two; never strand them behind jargon.
- The sixteen-editor team at thirteen universities means an editor near your subfield will likely
  handle the paper — frame it so the right editor recognizes it as theirs.

## Reading the decision letter

- A genuine **R&R is a strong signal**: the category is reserved for papers very close to
  publishable quality. Treat the letter as a contract — do everything feasible, explain the rest
  (route to `apsr-rebuttal`).
- A **reject with substantive reviews** is not an invitation to resubmit to APSR; it is free
  refereeing for the next venue. Do not resubmit a rejected paper as if new.
- Because the final call is at the **editor's discretion**, weigh the editor's own letter above any
  single reviewer's report when deciding what to prioritize.

## Anti-patterns

- Submitting a subfield-only paper to a discipline-wide journal (substance desk rejection)
- Ignoring an obvious related literature (explicit desk-rejection ground)
- Expecting an R&R for a paper that is far from publishable — R&R is for near-ready papers
- Choosing Registered Reports after results exist

## Output format

```
【Desk-rejection check】remit / ethics / substance — any red flags?
【Significance】general enough to clear "insufficiently significant"? [Y/N]
【Literature engaged】incl. cross-subfield? [Y/N]
【Track】standard vs Registered Reports (Stage 1)
【Realistic outcome】reject / R&R / (rare) accept
【Next】apsr-submission (or apsr-rebuttal if decided)
```

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — peer-review policy, desk-rejection grounds, decision categories, Registered Reports
