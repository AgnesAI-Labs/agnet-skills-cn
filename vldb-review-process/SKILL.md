---
name: "vldb-review-process"
name_ar: "عملية مراجعة PVLDB"
description: >-
  Use when reasoning about how PVLDB reviewing actually works, covering the rolling monthly pipeline, the roughly six-week review turnaround, the accept/revise/reject outcome space, the one-shot revision's odds, single-blind dynamics, the volume review board, and how a VLDB decision differs from batch-deadline venues.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - vldb
  - review
  - process
examples:
  - Use vldb review process for this task
  - Help me apply vldb review process to my current project
name_zh: "VLDB 审稿流程"
description_ar: "يُستخدم عند تحليل كيفية عمل مراجعة PVLDB فعليًا، ويغطي خط السير الشهري المتجدد، ومدة المراجعة التي تبلغ نحو ستة أسابيع، وفضاء النتائج المتمثل في القبول/المراجعة/الرفض، وفرص المراجعة لمرة واحدة، وديناميكيات التحكيم أحادي التعمية، ومجلس مراجعة المجلد، وكيف يختلف قرار VLDB عن المؤتمرات ذات المواعيد الدفعية."
description_zh: "理解 PVLDB 审稿运作：滚动月结的投稿流程、约六周审稿周期、accept/revise/reject 三种结果、一次性修订的通过概率、单盲机制、卷审稿委员会，以及 VLDB 决策与批量截稿会议的区别。"
examples_zh:
  - "PVLDB 滚动投稿后大概多久出结果，accept/revise/reject 各意味着什么？"
  - "VLDB 的单盲审稿和一次性修订是怎么回事，对作者有什么影响？"
examples_ar:
  - "استخدم عملية مراجعة PVLDB لهذه المهمة"
  - "ساعدني في تطبيق عملية مراجعة PVLDB على مشروعي الحالي"
---

# VLDB Review Process

Use this to set expectations after (or before) a PVLDB submission. The process
is a journal pipeline wearing a conference badge: a standing review board for
the volume, decisions on a monthly cadence, and a revision outcome with teeth.
Details below were verified 2026-07-08 for Vols 19/20 (re-verified 2026-11-24); the live guidelines page
governs.

## The pipeline at a glance

```text
25th: abstract  ->  1st: paper (5PM PT)  ->  ~15th next month: reviews + verdict
                                                    |
                            accept ---------------- 3 outcomes ---------------- reject
                                                    |
                                            revise (one-shot)
                                                    |
                              up to 2.5 months -> revised paper -> same reviewers
                                                    |
                                             accept or reject
```

Roughly six weeks from deadline to decision is the structural promise of the
rolling model — competitive with any CS venue — and the price is that there is
no rebuttal stage: your first chance to talk back is the revision, if offered.

## What each outcome means here

| Outcome | Practical meaning | Your move |
|---|---|---|
| Accept | Publication in an upcoming monthly issue; conference slot at the matching VLDB | Camera-ready discipline (`vldb-camera-ready`) |
| Revise | Reviewers believe a specific, listed set of fixes could flip them | Requirement ledger + 2.5-month plan (`vldb-author-response`) |
| Reject | The paper as framed did not convince this panel | Rework before any re-entry; Vol 20 bars resubmitting rejected work to the research track for 12 months |

A revise verdict is genuinely positive signal — the board spends its future
reviewing time only on papers it considers rescuable.

## Who is reading

- The volume operates with Editors-in-Chief (who double as the conference PC
  chairs — Vol 20: Katja Hose and Matthias Boehm, per the VLDB 2027 officers page) atop a standing
  review board assembled for the volume.
- Expect builder-reviewers: people who wrote storage engines, optimizers, and
  the baselines you measured. Implementation hand-waving and untuned
  competitors are caught by lived experience, not by checklists.
- Review is single-blind: reviewers see your names. Track records cut both
  ways — a known group gets less benefit of the doubt for overclaiming, not
  more.

## Reading reviews on the monthly clock

- The verdict letter's required-changes list is the only text that matters for
  a revise; reviewer musings outside it are advisory.
- For a reject, extract the *decision reason* (novelty vs. evidence vs. fit)
  before touching the draft — rolling venues tempt authors into resubmitting
  cosmetically-edited papers at machine-gun pace, and review boards notice.
- Timing tactics around "easier months" are folklore; the board is standing
  and the bar does not oscillate. Pick the month your evidence is ready.

## Contrast with batch venues

At a batch-deadline conference a rejection costs a year and a rebuttal is a
480-word ritual; at PVLDB a rejection costs a rework cycle, and the revision
is a real second review with new evidence allowed. Optimize accordingly: at
this venue, holding a submission until the weakest experiment is fixed is
cheap, and burning the revision on a preventable flaw is expensive.

## Output format

```text
[Stage] pre-submission / under review / revise / rejected / accepted
[Clock position] <deadline used, expected decision date>
[Outcome analysis] <required-changes list or decision reason>
[Panel model] <likely reviewer profile for this topic>
[Next move] <hold, revise per ledger, rework, or camera-ready>
[Rules to reverify] <re-submission terms, current escalation channel>
```
