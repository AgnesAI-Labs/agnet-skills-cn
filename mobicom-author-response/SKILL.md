---
name: "mobicom-author-response"
name_ar: "رد المؤلف في MobiCom"
description: >-
  Use when writing a MobiCom rebuttal after round-two reviews or executing a one-shot revision — triaging reviewer points by severity, fitting a factual, concession-honest rebuttal into its length limit, and turning a required-changes list into a change-highlighted revision with a change summary that the same reviewers can verify.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - mobicom
  - author
  - response
examples:
  - Use mobicom author response for this task
  - Help me apply mobicom author response to my current project
name_zh: "MobiCom 审稿回复"
description_ar: "استخدمه عند كتابة رد MobiCom بعد مراجعات الجولة الثانية أو تنفيذ مراجعة لمرة واحدة — فرز نقاط المراجعين حسب الشدة، ووضع رد واقعي وصريح التنازلات ضمن حد طوله، وتحويل قائمة التغييرات المطلوبة إلى مراجعة مبرزة للتغييرات مع ملخص تغييرات يستطيع المراجعون أنفسهم التحقق منه."
description_zh: "MobiCom 第二轮评审结束后写审稿回复或执行 one-shot revision：按严重程度分诊审稿意见，在篇幅限制内写出基于事实、该承认就承认的回复，并把 required-changes 清单转成高亮改动和变更摘要供同一批审稿人核验。"
examples_zh:
  - "MobiCom 第二轮意见出来了，帮我把审稿点按严重程度分诊并起草 rebuttal"
  - "要交 one-shot revision 了，帮我把 required changes 逐条落实并写变更摘要"
examples_ar:
  - "استخدم رد المؤلف في MobiCom لهذه المهمة"
  - "ساعدني في تطبيق رد المؤلف في MobiCom على مشروعي الحالي"
---

# MobiCom Author Response

MobiCom gives authors two distinct response instruments, and they are not the same job. The
**rebuttal** is a short, bounded reply after round-2 reviews. The **one-shot revision** is a
months-long contract against a required-changes list. Using rebuttal tactics on a revision,
or revision ambition in a rebuttal, wastes both.

## Triage first, for either instrument

Read all reviews once for facts, then sort every point:

| Class | Definition | Response posture |
|---|---|---|
| Factual error | reviewer misread the paper | correct crisply, cite the section/figure |
| Answerable question | a real gap you can address in the space/time | answer with the specific evidence |
| Valid weakness | a fair criticism you cannot fully fix now | concede honestly; state what you will/can do |
| Scope disagreement | reviewer wanted a different paper | acknowledge; defend the chosen scope briefly |

The same reviewers usually carry the paper forward (`mobicom-review-process`), so credibility
compounds — a fair concession is worth more than winning every argument.

## Writing the rebuttal

The rebuttal is short and lands on a fixed clock. For MobiCom 2027 (CFP re-verified
2026-11-24) it is **optional**, at most **500 words**, typed into the submission form, and
limited to **(a) correcting factual errors or (b) directly answering reviewer questions**. It
**must not include new experiments, new data, or new figures**, describe work done since
submission, or promise future work. The 2027 summer round's window was November 3-6, 2026; more
reviews may be added after it.

```text
Rebuttal structure (fit to 500 words):
  1. Open with the 1-2 issues that most affect the decision — not point R1.1.
  2. Correct factual misreadings with a section/figure pointer.
  3. Answer the highest-severity questions with concrete evidence (a number, a
     condition), not a promise to "consider it."
  4. Concede real weaknesses plainly; say what is fixable and what is out of scope.
  5. Do not introduce a new contribution or new claims the reviewers cannot check.
```

Rules that keep a rebuttal from backfiring:

- **No new results at all.** The CFP forbids new experiments, data, or figures in the
  rebuttal; point to evidence already in the submission.
- **Answer, do not deflect.** "We will address this in the final version" is a non-answer to
  a substantive question.
- **No promises.** The 2027 CFP bars promising additional work in the rebuttal; clarify the
  submitted work instead. Anything you do concede still becomes part of the record the
  shepherd and continuing reviewers read.

## Executing the one-shot revision

A one-shot revision is a **contract**: reviewers list **at most three** major
changes/clarifications; you resubmit at the **next deadline** and are judged on whether they
were properly addressed. The items may demand new experiments with specific results and can
take longer than 4-6 weeks; meanwhile the paper is still under review at MobiCom and cannot go
elsewhere unless withdrawn.

```text
Revision packet:
  - change-highlighted PDF (edits visibly marked)
  - change summary mapping EACH required item -> the visible change that addresses it
    (the 2027 CFP requires reporting the prior reviewers' major concerns and how each was
    addressed, kept anonymous)
  - the revised paper within the same 12-page double-column cap
```

- **Map every required item to a visible change.** A revision that silently skips an item, or
  argues it away without addressing it, is the fastest path to a terminal reject.
- **Re-run in the requested condition.** If a reviewer asked for a mobility or interference
  experiment, adding a different experiment does not discharge the item.
- **Cost it before committing.** Size the demanded experiments in testbed-weeks against the
  revision deadline (`mobicom-workflow`); a revision that arrives incomplete is worse than
  one that was planned realistically.

## Consistency across the arc

Your rebuttal, revision, and camera-ready are read as one record by continuing reviewers.
Contradicting an earlier response — walking back a conceded weakness, or dropping a promised
experiment — is a memorable red flag. Keep a running log of every commitment made.

## Output format

```text
[Instrument] rebuttal / one-shot revision
[Triage] points classified: factual / question / weakness / scope
[Rebuttal] lead issues chosen; concessions listed; new-claim check passed
[Revision] required-items -> change map; conditions re-run as asked
[Commitments] running list that becomes the next-stage checklist
```
