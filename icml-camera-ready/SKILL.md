---
name: "icml-camera-ready"
name_ar: "نسخة ICML النهائية"
description: >-
  Use when preparing accepted ICML papers for camera-ready upload, PMLR agreement, public OpenReview record, lay summary, conflict disclosure, registration/presentation choices, format checker, and post-conference revision.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - icml
  - camera
  - ready
examples:
  - Use icml camera ready for this task
  - Help me apply icml camera ready to my current project
name_zh: "ICML 最终版准备"
description_ar: "استخدمه عند إعداد أوراق ICML المقبولة لرفع النسخة النهائية، واتفاقية PMLR، وسجل OpenReview العام، والملخص العام، وإفصاح التعارض، وخيارات التسجيل/العرض، ومحقق التنسيق، والمراجعة بعد المؤتمر."
description_zh: "为录用的 ICML 论文准备最终版上传、PMLR 协议、公开 OpenReview 记录、通俗摘要、利益冲突披露、注册报告选择、格式检查与会后修订；ICML 会把原始投稿、补充材料、评审、元评审和讨论一并公开。"
examples_zh:
  - "ICML 录用了，帮我整理 camera-ready 需要的 PMLR 协议、lay summary 和格式检查"
  - "ICML 会把评审记录公开，我提交 camera-ready 前还有哪些声明要填"
examples_ar:
  - "استخدم نسخة ICML النهائية لهذه المهمة"
  - "ساعدني في تطبيق نسخة ICML النهائية على مشروعي الحالي"
---

# ICML Camera-Ready

Use this after acceptance. ICML camera-ready work is unusually tied to public accountability because
accepted papers publish the original submission, supplementary material, reviews, meta-reviews,
rebuttal, and reviewer-author discussion along with camera-ready.

## Official items to reopen

- Current Author Instructions and camera-ready checklist.
- OpenReview camera-ready form.
- Current ICML style file and format checker.
- PMLR publication agreement and ICML release forms.
- Registration, presentation, proceedings-only, poster/oral, and post-conference revision rules.

## 2027 baseline

ICML 2027 camera-ready instructions allow a 9-page paper body, limit the camera-ready PDF to 20MB,
require appendices in the PDF, provide no camera-ready supplementary material, ask for a lay summary,
require the format-checker code, and require a financial "Conflict of Interest Disclosure" paragraph
at the end of the introduction where relevant. The 2027 Author Instructions still print the 2026
deadline (May 28 AoE) without a year and the 2027 Dates page lists no camera-ready date, so confirm
the date before planning around it.

## Workflow

1. Decide whether the paper is in-person or proceedings-only and complete the required
   presentation/registration questionnaire.
2. Convert the anonymous submission into a public paper: authors, acknowledgments, funding, code,
   datasets, and repositories.
3. Incorporate reviewer/AC feedback without changing the essential accepted contribution.
4. Move all final appendices into the PDF; use public repositories for code/data instead of final
   supplementary material.
5. Enter lay summary, title, abstract, author metadata, code URL, PMLR agreement, and release forms.
6. Run the format checker and keep the successful code.
7. Plan post-conference small corrections if needed.

## Public-record exposure map

What becomes visible on OpenReview for accepted ICML papers is broader than for many venues, so plan
the deanonymization with that in mind.

| Item | Visibility after acceptance | Action |
| --- | --- | --- |
| Original anonymous submission | Public | Ensure it still reads honestly next to the final paper |
| Reviews, meta-review, rebuttal, discussion | Public | Keep rebuttal claims consistent with camera-ready edits |
| Lay summary | Public-facing | Write for a non-specialist, avoid jargon |
| Financial conflict disclosure | Required where relevant | Confirm and complete for the current cycle |

## Worked vignette: shipping the optimizer paper

The accepted optimizer paper moves all appendices into the single PDF, deanonymizes authors and
funding, links the public code repository in the OpenReview code URL field, and writes a lay summary
explaining "a faster training rule" without the convergence notation. The team runs the format
checker and keeps the passing code, then double-checks that the rebuttal's promised in-regime plot
actually appears, because both the rebuttal and the final paper are now public. Treat exact dates and
page limits as annual; the 2027 baseline above should be re-verified against the current checklist.

## Output format

```text
[Camera-ready status] Ready / Needs fixes
[Public-record risks] <original submission/supplement/reviews/rebuttal visibility issue>
[Required uploads/forms] <PMLR/release/forms/format checker/lay summary>
[Artifact release] <repo/archive/code URL/data>
[Post-conference revision plan] <none or small corrections>
```

