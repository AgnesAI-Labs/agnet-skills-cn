---
name: "oopsla-author-response"
name_ar: "رد مؤلف OOPSLA"
description: >-
  Use when writing an OOPSLA author response inside the short per-round window — reading reviews through the four-outcome lens (Accept, Minor Revision, Major Revision, Reject), steering borderline papers toward a revision outcome instead of rejection, and committing only to changes deliverable within the round's revision mechanics.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - oopsla
  - author
  - response
examples:
  - Use oopsla author response for this task
  - Help me apply oopsla author response to my current project
name_zh: "OOPSLA 审稿回复"
description_ar: "استخدمه عند كتابة رد مؤلف OOPSLA ضمن النافذة القصيرة لكل جولة — قراءة المراجعات من منظور النتائج الأربع (قبول، مراجعة طفيفة، مراجعة جوهرية، رفض)، وتوجيه الأوراق الحدية نحو نتيجة مراجعة بدلاً من الرفض، والالتزام فقط بتغييرات قابلة للتنفيذ ضمن آليات المراجعة للجولة."
description_zh: "在 OOPSLA 每轮短暂的作者回应窗口内，从接收、小修、大修、拒稿四种结果的角度阅读审稿意见，把边缘论文引向修改而非拒稿，并只承诺本轮修改机制内能交付的改动。技能帮助把每条质疑转成“属于哪个结果桶”的论证，把握两轮制特有的回应节奏。"
examples_zh:
  - "帮我按 OOPSLA 的四种结果来写作者回应，争取小修而不是被拒"
  - "OOPSLA 审稿人质疑缺实验，我该在回应里承诺哪些改动能落在这一轮？"
examples_ar:
  - "استخدم رد مؤلف OOPSLA لهذه المهمة"
  - "ساعدني في تطبيق رد مؤلف OOPSLA على مشروعي الحالي"
---

# OOPSLA Author Response

Each OOPSLA round gives authors one written response before decisions are
finalized; the 2027 dates are Round 1 December 1–5, 2026 and Round 2
June 15–19, 2027 (2026 used a four-day Tuesday-to-Friday window). Papers
rejected after two clearly negative reviews get no response window.
What makes the OOPSLA response unlike a classic rebuttal is the decision
space: reviewers are not only choosing accept-or-reject, they are choosing
among **Accept, Minor Revision, Major Revision, and Reject** (2026 merged the
old Conditional Accept into Minor Revision, kept in 2027). Your response is an argument
about *which bucket the paper's problems belong in*.

## Reframe every objection as a bucket question

| Reviewer concern type | Bucket you argue for | Argument shape |
| --- | --- | --- |
| Factual misreading | Accept | Quote the submitted PDF: section, page, exact sentence |
| Missing experiment, bounded scope | Minor Revision | Show the experiment is runnable in weeks; sketch the protocol |
| Evaluation redesign, new formalism | Major Revision (next round) | Concede scale honestly; state what the revision would contain |
| "Wrong venue" / fit doubts | Accept or MR | Anchor to precedent shapes (see `resources/exemplars/library.md`) |
| Soundness hole in a theorem | Depends — triage first | If repairable, give the repaired statement now, not a promise |

Arguing "Accept" against every concern is the classic failure: it tells the
committee you would not execute a Minor Revision faithfully, which removes
the middle buckets and polarizes the decision toward Reject.

## Composition rules

- **Lead with the decision-relevant paragraph.** State, in five lines, what
  you believe the correct outcome is and the one or two facts that support
  it. Committees skim; the first screen does the work.
- **Answer questions before defending honor.** Direct reviewer questions get
  numbered answers with pointers into the PDF. Tone disputes get silence.
- **Quantify feasibility.** "We will add a user study" is not credible inside
  a Minor Revision; "we will rerun Table 3 with the two requested baselines;
  scripts already exist in the artifact" is.
- **Never introduce results the PDF cannot support.** New numbers in a
  response are unverifiable and reviewers know it; describe *what would be
  measured*, not what you privately measured last night.
- **Reference the revision caps.** Promised additions must fit the 25-page
  revision limit; promising a new 6-page section is self-defeating.

## Triage worksheet

```text
For each review R1..Rn:
  extract: questions (Q), factual errors (E), evidence gaps (G), fit doubts (F)
  map each to bucket argument (table above)
  order: E first (cheap credibility), then Q, then G with feasibility, F last
  budget: total response length per current call rules (待核实 per cycle);
          spend >50% on the two items most likely to move the outcome
```

## If the outcome will be a revision anyway

When reviews clearly point at Major Revision, use the response to *shape the
expectation list*: propose the concrete revision contents yourself. Reviewers
who accept your framing write requirements you have already planned for, and
under the round system the same reviewers meet the resubmission — so what you
promise here is what you will be graded on next round (`oopsla-review-process`).

## Output format

```text
[Predicted bucket] Accept / Minor Revision / Major Revision / Reject
[Target bucket] <the outcome the response argues for>
[Top two levers] <concern + one-line counter, ×2>
[Commitments made] <list, each with feasibility note and page cost>
[Response draft] <numbered, PDF-cited, within length budget>
```
