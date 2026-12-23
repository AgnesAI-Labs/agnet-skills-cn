---
name: "pmla-submission"
name_ar: "الإرسال إلى PMLA"
description: >-
  Use when running the final pre-submission preflight for PMLA (Publications of the Modern Language Association) via the ScholarOne site — venue selection, MLA-membership eligibility, anonymous preparation, word range, MLA style, cover sheet, and AI-content disclosure. Final checks; it does not draft content.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - pmla
  - submission
examples:
  - Use pmla submission for this task
  - Help me apply pmla submission to my current project
name_zh: "《PMLA》投稿检查"
description_ar: "استخدمه عند إجراء الفحص المسبق النهائي قبل الإرسال إلى PMLA (Publications of the Modern Language Association) عبر موقع ScholarOne — اختيار الجهة، وأهلية عضوية MLA، وإعداد المجهولية، ونطاق الكلمات، وأسلوب MLA، وورقة الغلاف، والإفصاح عن محتوى AI. فحوص نهائية؛ ولا يصوغ المحتوى."
description_zh: "在 PMLA 的 ScholarOne 站点投稿前做最终预检：栏目选择、MLA 会员资格、匿名准备、字数区间、MLA 格式、封面页与 AI 内容披露，避免自曝身份和资格不符。"
examples_zh:
  - "明天要在 ScholarOne 提交 PMLA，帮我做投稿前的最后检查"
  - "帮我核对 PMLA 稿件是否完全匿名、字数合规并准备好封面页和 AI 使用声明"
examples_ar:
  - "استخدم الإرسال إلى PMLA لهذه المهمة"
  - "ساعدني في تطبيق الإرسال إلى PMLA على مشروعي الحالي"
---

# Submission Preflight (pmla-submission)

The last check before submitting on **PMLA's ScholarOne site** (`mc.manuscriptcentral.com/pmla`). PMLA
is **anonymous (blind)**, so the most common avoidable failure is a self-identifying manuscript — and
the most common eligibility failure is a non-member author. Verify volatile specifics on the official
page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata ScholarOne expects
- Confirming the word range is met and the manuscript is properly anonymized

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** Modern Language Association (MLA) / Cambridge University Press.
- **Portal:** **PMLA's ScholarOne** (`mc.manuscriptcentral.com/pmla`); submit a **Word file**.
- **Eligibility:** the author and **all coauthors must be MLA members**; the essay must be
  **unpublished** (in any language) and **not under consideration elsewhere**; a revised version of a
  previously submitted PMLA manuscript is **not** considered.
- **Review model:** **anonymous (blind)** — anonymize the manuscript; supply a separate cover sheet.
  Each eligible article is **sent to at least two reviewers**; recommended articles go to the **PMLA
  Editorial Board, which meets periodically with the editor to make final decisions** (the **Advisory
  Committee reports on articles** submitted). Until a final decision, the **author's name is not made
  known to readers, board members, or the editor**, and any reader/board member/editor with a possible
  conflict **recuses** themselves.
- **Venues:** regular article (6,000–9,000 words); special features — **Theories and Methodologies**
  and **The Changing Profession** (each limited to about **3,500 words**, incl. discursive endnotes,
  excl. translations and works cited), plus **Criticism in Translation** and **Little-known Documents**
  (ongoing categories). Special-feature **proposals** carry a **15 October deadline** and an **abstract
  not exceeding 100 words** (待核实 — confirm on the live page).
- **Word count:** **6,000–9,000 words** for articles; **includes discursive notes**; **excludes** the
  list of works cited and translations.
- **Fee / open access:** **no submission fee** (verified 2026-06-22); any post-acceptance open-access
  (APC) charges are handled by Cambridge — confirm the current figure on the live page.
- **Decision rate / timeline:** acceptance/desk-rejection rates and time-to-decision are **not stated
  as fixed numbers** — treat as live-check (需复核).
- **Style:** **MLA style** per the most recent **MLA Handbook** (in-text + Works Cited).
- **AI disclosure:** fully **cite, at submission, any content created by an AI tool**.
- **Abstract:** not requested for regular articles; a **100-word abstract** applies to special-feature
  proposals (待核实 — confirm on the live page).

## Preflight checklist

### Venue & length
- [ ] Venue chosen; word range met (article 6,000–9,000; special feature ~3,500 — verify)
- [ ] Count includes discursive notes; excludes Works Cited and translations
- [ ] If a special-feature **proposal**: abstract ≤ 100 words and **15 October deadline** observed (待核实)

### Anonymity (blind review)
- [ ] No author name in the manuscript text or notes; acknowledgments removed
- [ ] References to your own prior work are in the **third person**, not first
- [ ] Identifying **file metadata stripped**; separate **cover sheet** (name, address, title) prepared

### Eligibility & format
- [ ] Author and all coauthors are **current MLA members**
- [ ] Essay is unpublished and not under review elsewhere; not a resubmitted prior PMLA manuscript
- [ ] AI-generated content (if any) fully cited at submission
- [ ] MLA style per the current MLA Handbook; in-text ↔ Works Cited consistent (see `pmla-citation-and-style`)
- [ ] Quotations exact; translation policy applied; submitted as a Word file per ScholarOne

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue pmla-skills   # from a clone of the AJS repository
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

- Leaving author name, acknowledgments, or first-person self-references in the manuscript (breaks anonymity)
- Submitting without MLA membership for every author
- Sending a regular-article-length piece to a special feature (or vice versa)
- Resubmitting a previously declined PMLA manuscript as a "revision"
- Using a non-MLA citation style

## Output format

```
【Venue】article / Theories & Methodologies / Changing Profession / Translation / Little-known Documents (range met? Y/N)
【Eligibility】all authors MLA members? unpublished? not under review elsewhere? [Y/N]
【Anonymized】no name/first-person self-ref; metadata clean; cover sheet ready? [Y/N]
【Word count】6,000–9,000 (notes counted; Works Cited/translations not)?
【MLA style + AI disclosure】[Y/N]
【Next】await decision → pmla-revision-and-response if asked to revise
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — ScholarOne portal, MLA-style and anonymization tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official PMLA URLs behind every fact in this pack
