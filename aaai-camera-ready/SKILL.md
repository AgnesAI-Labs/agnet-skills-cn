---
name: "aaai-camera-ready"
name_ar: "النسخة النهائية AAAI"
description: >-
  Use when preparing an accepted AAAI paper for camera-ready source submission to AAAI Press, including proceedings page limits, two-column template compliance, copyright transfer, purchased extra technical pages, deanonymization, registration, oral or poster presentation, and final public artifact release.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aaai
  - camera
  - ready
examples:
  - Use aaai camera ready for this task
  - Help me apply aaai camera ready to my current project
name_zh: "AAAI 最终版准备"
description_ar: "يُستخدم عند إعداد ورقة AAAI المقبولة لتقديم مصدر النسخة النهائية إلى AAAI Press، ويشمل حدود صفحات الوقائع، والالتزام بقالب العمودين، وتحويل حقوق النشر، والصفحات التقنية الإضافية المشتراة، وإزالة إخفاء الهوية، والتسجيل، والعرض الشفهي أو الملصقي، وإصدار المخرجات النهائية للعموم."
description_zh: "帮助已录用的 AAAI 论文准备最终版源文件：会议论文集页数与双栏模板合规、版权转让、购买额外技术页、去除匿名、作者注册与口头/海报报告，以及最终公开产物发布。"
examples_zh:
  - "我的 AAAI 论文录用了，帮我检查 camera-ready 的 LaTeX 源文件和页数是否符合要求"
  - "AAAI 最终版要不要把致谢和作者信息补回来，版权转让流程怎么走？"
examples_ar:
  - "استخدم النسخة النهائية AAAI لهذه المهمة"
  - "ساعدني في تطبيق النسخة النهائية AAAI على مشروعي الحالي"
---

# AAAI Camera Ready

Use this after AAAI acceptance. Reopen the current camera-ready email, publication/attendance page,
author kit, copyright instructions, and proceedings source-file requirements.

## Camera-ready checklist

- Apply the current AAAI proceedings template and page rules. AAAI-27 allocates accepted main-track
  papers 7 proceedings pages plus up to 2 acknowledgement/reference pages, with an option to purchase
  up to two additional technical-content pages at $300 each. Camera-ready source files are due
  2026-12-14.
- Prepare source files as required: LaTeX or Word source, figures, bibliography, style files, and a
  high-resolution PDF.
- Add author names, affiliations, acknowledgments, funding, and ethical disclosures where required.
- Keep all references from the submitted paper unless superseded, and explain major citation updates
  conservatively.
- Resolve reviewer-facing clarity issues without changing the scientific identity of the paper.
- Complete copyright transfer and any AAAI Digital Library metadata.
- Ensure at least one author registers and presents the paper, unless current exceptional-circumstance
  procedures apply.

## AAAI Press production gotchas

AAAI Press compiles the proceedings from your source, so a PDF that looks fine locally can still be
kicked back. The two-column AAAI style is strict about a few things that trip up authors arriving
from single-column or NeurIPS-style submissions:

- Do not alter margins, font sizes, or column gap; AAAI explicitly forbids style hacks to gain space.
  If you need room, purchase technical pages instead of shrinking the template.
- Disable `\pdfoutput` overrides and embed all fonts; non-embedded fonts are a common rejection.
- Move references and acknowledgments into the pages that do not count against the technical limit,
  per the current rule, rather than padding the main body.
- Restore author block, funding, and ethics statements that were stripped for double-blind review.

## Deanonymization sweep

Acceptance reverses the anonymity discipline: now identity must be present and correct, while stale
blind-mode placeholders must go. Walk the paper, supplement, and code for "Anonymous", redacted
citations to your own prior work, and `\\if-blind` toggles still set to blind.

## Worked vignette

A knowledge-representation paper lands at 7.5 technical pages after restoring the author block and an
ethics statement. Decision: it cannot shrink the template, so the author buys one extra technical
page (within the current cap), keeps references on the non-counting pages, and re-runs the
deanonymization sweep before uploading source to AAAI Press.

## Release plan

- Replace anonymous code/data links with durable public repositories or archives.
- Publish a project page only if it is stable, accurate, and does not overclaim beyond the paper.
- Preserve a copy of the submitted PDF, reviews, rebuttal, accepted PDF, source package, and artifact
  release for future journal extensions.

## Output format

```text
[Camera-ready state] Ready / Needs fixes / Blocked
[Proceedings files] <PDF/source/bib/figures/supplement>
[Page status] within limit / extra pages needed / over limit
[Publication obligations] copyright / registration / presentation / metadata
[Final fixes] <ordered list before upload>
```

