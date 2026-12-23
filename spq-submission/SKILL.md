---
name: "spq-submission"
name_ar: "تقديم إلى SPQ"
description: >-
  Use when running the final pre-submission preflight for Social Psychology Quarterly (SPQ) via SageTrack / ScholarOne Manuscript Central — article type, blinded manuscript plus separate title page, word/abstract caps, keywords, ASA Style Guide formatting, the $25 processing fee and its waivers, and ethics. Final checks; it does not draft content.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - spq
  - submission
examples:
  - Use spq submission for this task
  - Help me apply spq submission to my current project
name_zh: "《Social Psychology Quarterly》投稿检查"
description_ar: "استخدمه عند إجراء الفحص النهائي قبل التقديم إلى Social Psychology Quarterly (SPQ) عبر SageTrack / ScholarOne Manuscript Central — نوع المقال، والمخطوطة المجهولة مع صفحة عنوان منفصلة، وحدود الكلمات/الملخص، والكلمات المفتاحية، وتنسيق دليل أسلوب ASA، ورسوم المعالجة 25$ وإعفاءاتها، والأخلاقيات. فحوصات نهائية؛ ولا يصوغ المحتوى."
description_zh: "在 SageTrack/ScholarOne 提交 SPQ 稿件前做预检：核对文章类型、匿名正文与单独标题页、篇幅与摘要上限、关键词、ASA 格式、25 美元处理费及减免和伦理声明。"
examples_zh:
  - "投 SPQ 前帮我检查匿名稿、标题页和摘要字数"
  - "SPQ 投稿系统要交哪些文件，帮我核对处理费和 ASA 格式"
examples_ar:
  - "استخدم تقديم إلى SPQ لهذه المهمة"
  - "ساعدني في تطبيق تقديم إلى SPQ على مشروعي الحالي"
---

# Submission Preflight (spq-submission)

The last check before pressing submit on **SageTrack / ScholarOne Manuscript Central**. SPQ is **masked**,
so the single most common avoidable failure is an under-blinded manuscript — which the editorial office
will **temporarily reject** and return for reformatting. Live-check SageTrack for the current upload
fields and payment prompt before relying on a saved checklist.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata SageTrack expects
- Confirming the chosen article type's caps are met and the manuscript is properly blinded

## Process facts

- **Owner / publisher:** American Sociological Association (ASA) / SAGE.
- **Portal:** **SageTrack / ScholarOne Manuscript Central** (create an account if you have not used it for
  another ASA journal).
- **Review model:** **masked / blinded** — a blinded manuscript file **plus a separate title page** file.
- **Article types:** **Article** (≤ 10,000 words, all parts, excl. supplementary materials) and **Note**
  (≤ 5,000 words). Do not assume a Registered Reports track for SPQ unless it appears in the live
  SageTrack options.
- **Abstract:** **~150 words**, **non-identifying**, on a separate page headed by the title; **author
  names omitted**; a few **keywords** after the abstract.
- **Title page (separate file):** full title, author(s) and affiliation(s), running head, and the
  **approximate word count** (including notes and references).
- **Style:** **ASA Style Guide** (author-date).
- **Fee:** **$25** ASA manuscript processing fee on **first** submission; **not** charged for
  revised/resubmitted manuscripts or for **ASA student members** (via the "ASA Student Member
  Submission" article type). *(Verified 2026-06-22; SAGE author page may 403 to automated checks —
  re-confirm the live fee workflow before upload.)*

## Preflight checklist

### Type & length
- [ ] Article (≤ 10,000) or Note (≤ 5,000) chosen and its word cap met (supplementary materials excluded)
- [ ] Approximate word count (incl. notes and references) on the **title page**
- [ ] Abstract ~150 words, non-identifying, with keywords; author names omitted from the abstract page

### Masking (blinded review)
- [ ] Blinded manuscript: no author names, affiliations, or acknowledgments in the manuscript file
- [ ] Self-citations phrased non-identifyingly (you *may* cite your own work, just not "as we showed…")
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Separate **title page** file prepared (title, authors, affiliations, running head, word count)

### Format & compliance
- [ ] ASA Style Guide formatting; consistent author-date citations
- [ ] Figures/tables self-contained and accessible (see `spq-tables-figures`)
- [ ] Ethics / IRB / consent / confidentiality per ASA Code of Ethics
- [ ] Data/materials posture decided and stated honestly (encouraged, not required — see `spq-data-and-transparency`)
- [ ] **$25 processing fee** ready (or student/resubmission waiver applies)

## Last-mile sweep (the checks people forget)

- Acknowledgments and funding lines belong **only** on the separate title page — a thank-you footnote
  left in the manuscript file breaks masking as surely as a byline does.
- The abstract page repeats the title but never the authors; keywords sit under the abstract on that
  page, not only in a portal field.
- PDF conversion can resurrect stripped metadata — re-open the converted file and re-check the
  document properties after the final export.
- Selecting the "ASA Student Member Submission" article type is what triggers the fee waiver in
  SageTrack; a note to the editorial office does not.
- If the office returns an under-blinded file for reformatting, the submission clock restarts —
  budget days, not hours, before any deadline that matters to you.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue spq-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.

## Anti-patterns

- Leaving author identifiers in the text, acknowledgments, or file metadata (temporary rejection)
- Abstract over ~150 words, identifying, or missing keywords
- No word count on the title page
- Sending a long paper to the Note type
- Treating the data policy as a mandate, or budgeting/skipping the $25 fee incorrectly (verify waiver)

## Output format

```
【Type】Article (≤10,000) / Note (≤5,000) — cap met? [Y/N]
【Blinded】manuscript clean + separate title page? [Y/N]
【Abstract】~150 words, non-identifying, keywords? [Y/N]
【Word count on title page】incl. notes + references? [Y/N]
【ASA style】[Y/N]
【$25 fee】paid or waiver (resubmission / ASA student) applies? [Y/N]
【Next】await decision → spq-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, blinding, and repro tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official SPQ URLs behind every fact in this pack
