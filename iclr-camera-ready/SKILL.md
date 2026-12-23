---
name: "iclr-camera-ready"
name_ar: "نسخة ICLR النهائية"
description: >-
  Use when preparing an accepted ICLR paper for camera-ready submission, OpenReview metadata, poster instructions, slide deck, project page, video, and publication logistics. Use when de-anonymizing the final PDF, folding in promised discussion-period fixes, confirming the camera-ready page allowance for the current cycle, or assembling poster and presentation assets for ICLR's poster-heavy program.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - iclr
  - camera
  - ready
examples:
  - Use iclr camera ready for this task
  - Help me apply iclr camera ready to my current project
name_zh: "ICLR 最终版准备"
description_ar: "استخدمه عند إعداد ورقة ICLR مقبولة للتقديم النهائي وبيانات OpenReview الوصفية وتعليمات الملصق وشرائح العرض وصفحة المشروع والفيديو ولوجستيات النشر. استخدمه عند إزالة تعمية PDF النهائي، أو دمج الإصلاحات الموعودة في فترة النقاش، أو تأكيد مساحة صفحات النسخة النهائية للدورة الحالية، أو تجميع أصول الملصق والعرض لبرنامج ICLR الكثيف بالملصقات."
description_zh: "为录用的 ICLR 论文准备最终版及配套材料：解除匿名、把讨论期承诺的修改并入最终 PDF、确认当届最终版页数（ICLR 2027 正文放宽到 10 页），并完善 OpenReview 元数据、海报、幻灯片、项目页和视频等以海报为主的项目素材。"
examples_zh:
  - "ICLR 录用了，帮我把讨论期答应的修改和匿名信息一起处理到最终版"
  - "ICLR camera-ready 阶段除了 PDF 还要准备哪些海报、视频和项目页材料？"
examples_ar:
  - "استخدم نسخة ICLR النهائية لهذه المهمة"
  - "ساعدني في تطبيق نسخة ICLR النهائية على مشروعي الحالي"
---

# ICLR Camera Ready

Use this after an ICLR acceptance. Reopen the accepted-paper emails, current Author Guide,
OpenReview camera-ready form, poster instructions, and registration instructions; accepted-paper
logistics are volatile and can differ from submission rules.

## Camera-ready checklist

- Apply the accepted-paper template and current camera-ready page limit. ICLR 2027 raises the
  main-text allowance from 9 to 10 pages for the discussion phase and camera-ready, so the extra page
  is there to answer reviewers, not to restore what was cut at submission.
- Remove anonymity where required, add acknowledgments, and verify author names/order against
  OpenReview and the conference website source of truth.
- Preserve scientific claims from the reviewed paper. Do not turn a borderline acceptance into a
  substantially different paper.
- Resolve promised clarifications from author discussion, especially limitations, failed settings,
  baseline descriptions, and reproducibility notes.
- Complete OpenReview metadata, abstract, TL;DR, subject areas, conflicts, PDF, and supplementary
  uploads exactly as requested by the current form.
- Prepare poster metadata, poster upload, slide deck, optional project page, and video recording
  according to current poster instructions.

## Publication polish

- Make code/data links stable and public only when they no longer compromise anonymity.
- Check accessibility: readable figures, alt text where requested, colorblind-safe plots, captions,
  and poster legibility.
- Archive the reviewed submission, author discussion, final PDF, supplement, code release, and
  poster assets for later citation or journal extension work.

## Promise-tracking from the public thread

Because the review thread stays online next to the published paper, any reader can check whether you
delivered what you committed to during discussion. Build the camera-ready from that thread.

| Discussion-period promise | Camera-ready action | Reader check |
| --- | --- | --- |
| "Add the compute-matched control" | Insert and reference the table | Compare thread to final PDF |
| "Clarify the failed setting" | Add a limitations paragraph naming it | Search the PDF for the setting |
| "Code will be released" | Swap anonymous link for a public repo | Click the link |
| "Fix baseline X description" | Correct it and cite the source | Read the paragraph |

## Worked vignette

A diffusion-model paper is accepted as a poster. During discussion the authors promised to release
sampling code and to soften an overclaim about out-of-distribution generalization. For camera-ready
they de-anonymize, swap the anonymous repo for a public one with a frozen release tag, scope the OOD
claim to the tested shift types, and add a TL;DR. They keep the scientific claims identical to the
reviewed version so the meta-review still matches, and reuse the strongest ablation figure on the
poster with colorblind-safe colors.

## Reviewer-pushback patterns to close out

- "Accepted claim is broader than the evidence." Narrow the wording to the reviewed scope; do not
  let acceptance license a stronger headline than the reviewers saw.
- "Figures are unreadable on the poster." Re-export at poster scale and enlarge labels before upload.

## Output format

```text
[Camera-ready state] Ready / Needs fixes / Blocked
[OpenReview items] <PDF, metadata, supplement, conflicts, author order>
[ICLR.cc items] <poster, slides, video, project page>
[Scientific-change risk] low / medium / high
[Final fixes] <ordered list before upload>
```

