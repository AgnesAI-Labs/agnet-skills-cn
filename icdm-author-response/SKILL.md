---
name: "icdm-author-response"
name_ar: "رد المؤلف على ICDM"
description: >-
  Use when preparing for the review phase of an ICDM (IEEE International Conference on Data Mining) submission - planning for a venue whose tradition is NO author rebuttal, pre-answering reviewer questions inside the submitted PDF and cited artifact, and, only if the current edition opens a response window, drafting a tight anonymity-safe reply.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - icdm
  - author
  - response
examples:
  - Use icdm author response for this task
  - Help me apply icdm author response to my current project
name_zh: "ICDM 审稿回复"
description_ar: "استخدمه عند التحضير لمرحلة المراجعة لتقديم ICDM (IEEE International Conference on Data Mining) - التخطيط لمنصة تقليدها عدم وجود رد من المؤلف، والإجابة مسبقًا عن أسئلة المراجعين داخل PDF المقدم والمادة المستشهد بها، وفقط إذا فتحت الطبعة الحالية نافذة استجابة، صياغة رد مكثف آمن للتعمية."
description_zh: "针对 ICDM 传统上不设 author审稿回复的评审机制做准备：把审稿人可能追问的问题预先回答在提交的 PDF 和引用仓库里，只有在当届开放答复窗口时才起草简短且不破坏匿名的回复。"
examples_zh:
  - "ICDM 没有 rebuttal，我该怎么在投稿前把审稿人可能问的基线问题写进论文？"
  - "万一 ICDM 这届开放了作者答复窗口，我该怎么写一份符合匿名要求的简短回复？"
examples_ar:
  - "استخدم رد المؤلف على ICDM لهذه المهمة"
  - "ساعدني في تطبيق رد المؤلف على ICDM على مشروعي الحالي"
---

# ICDM Author Response

Prepare for the ICDM review phase under its defining reality: ICDM's tradition is **no author
rebuttal**, and the ICDM 2026 Research and Applied Track calls describe no response window (the
"responses become part of each submission" wording in the 2025/2026 calls refers to the
reproducibility-checklist answers, not to a rebuttal; re-verified 2026-11-24). This skill
therefore has two modes — the default "there is no rebuttal" plan, and a contingency reply in
case a future edition adds a window. Confirm the current Research Track call before assuming
either.

## Default mode: pre-answer everything at submission

Because you may never get to reply, the submitted PDF and its cited anonymized artifact must
answer the questions a reviewer would otherwise raise. Do this *before* the deadline.

- **Baseline fairness:** state the tuning budget you gave baselines; pre-empt "you under-tuned
  the competitor."
- **Variance:** report standard deviations over seeded runs; pre-empt "is this just noise?"
- **Leakage:** state the time-respecting or edge-disjoint split; pre-empt "your split leaks."
- **Scale:** show the cost curve and hardware; pre-empt "scalable is asserted, not shown."
- **Discovery validity:** tie findings to known-truth injections; pre-empt "this is an artifact."

A weakness you notice yourself is a weakness to fix in the paper, not to defer to a rebuttal that
may not come.

## Contingency mode: if a response window opens

If the edition does provide a response, treat it as a scarce, high-value channel:

| Reviewer point | Response move |
|---|---|
| Factual misreading | Correct it with a pointer to the exact section/table already in the PDF |
| Missing-baseline ask | Report the result if you already have it; do not promise future work |
| Clarity complaint | Acknowledge and state the one-line clarification (fixable in camera-ready) |
| Fundamental gap | Concede briefly; do not oversell — honesty reads better than bluster |

```text
Response skeleton (only if a window exists; keep it tight):
  R1: [concern] -> [one-sentence answer + exact pointer to existing evidence]
  R2: [concern] -> [answer]  (report only results you already have)
  R3: [concern] -> [concede if it is a real gap]
Rule: reference evidence already in the submitted PDF/artifact; introduce nothing that
would break triple-blind anonymity or that you cannot substantiate.
```

## Keep any response anonymity-safe

- The Research Track is triple-blind; a response, if it exists, must not reveal author identity,
  institution, or a de-anonymizing link.
- Do not smuggle in new non-anonymized material or an external identifying URL.

## What not to do

- Do not plan the paper assuming a rebuttal will rescue a known weakness.
- Do not, if a window exists, argue combatively or restate the paper; answer the specific point.
- Do not promise experiments "in the final version" as a substitute for evidence reviewers can
  see now.

## Vignette: the weakness that never got a second chance

A team knew their leakage guard was easy to misread but assumed they could explain it in a
rebuttal. ICDM offered none; two reviewers flagged possible leakage and the paper was rejected on
a doubt the authors could have removed with one sentence in the submitted PDF. The lesson: at
ICDM, the rebuttal happens *before* submission — in the writing. The next cycle they stated the
split explicitly in the experimental setup and the concern never arose.

## Output format

```text
[Rebuttal exists?] no (default) / yes (verify on current call)
[Pre-answered in PDF] baselines / variance / leakage / scale / validity - list gaps
[If window exists] per-reviewer reply drafted: yes / N-A
[Anonymity] response reveals no identity: pass / N-A
[Pre-submission fixes] <questions to answer in the paper before the deadline>
```
