---
name: "jms-submission"
name_ar: "التقديم — JMS"
description: >-
  Use when running the final pre-submission preflight for a Journal of Management Studies (JMS) manuscript via the Wiley ScholarOne portal — anonymisation for double-blind review, Harvard referencing, the inclusive word count, article type, and the anonymous title page. Final checks; it does not draft content.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jms
  - submission
examples:
  - Use jms submission for this task
  - Help me apply jms submission to my current project
name_zh: "《Journal of Management Studies》投稿检查"
description_ar: "استخدمها عند إجراء الفحص النهائي قبل التقديم لمخطوطة Journal of Management Studies (JMS) عبر بوابة Wiley ScholarOne — الإخفاء للمراجعة مزدوجة التعمية، ومراجع Harvard، وعدد الكلمات الشامل، ونوع المقال، وصفحة العنوان المجهولة. فحوصات نهائية؛ ولا تصوغ المحتوى."
description_zh: "在通过 Wiley ScholarOne 提交《Journal of Management Studies》（JMS）稿件前做预检：双盲匿名、Harvard 引用格式、计入上限的字数、文章类型选择以及独立的匿名标题页。"
examples_zh:
  - "明天投 JMS，帮我检查双盲匿名、Harvard 引用和匿名标题页"
  - "JMS 的字数限制包括哪些部分，摘要和参考文献算不算在内？"
examples_ar:
  - "استخدم التقديم — JMS لهذه المهمة"
  - "ساعدني في تطبيق التقديم — JMS على مشروعي الحالي"
---

# Submission Preflight (jms-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on ScholarOne
- Unsure which files JMS expects (anonymised manuscript + separate title page)
- Confirming the manuscript meets double-blind anonymisation and house format
- Choosing the right article type (Original, Review, Point–CounterPoint, JMS Says)

## Process facts (source map re-verified 2026-11-24; re-confirm on journalofmanagementstudies.ac.uk and the Wiley pages)

- JMS is the **Society for the Advancement of Management Studies (SAMS)** journal, published by **Wiley**; content is hosted on **Wiley Online Library** (the journal home is `onlinelibrary.wiley.com/journal/14676486`). The editorial office is at **Durham University**. `(检索于 2026-06；以官网为准)`
- **Submission portal:** Wiley **ScholarOne / Manuscript Central** at **mc.manuscriptcentral.com/jmstudies**. `(检索于 2026-06；以官网为准)`
- **Review model:** **double-blind**. The manuscript must be **fully anonymised** (no author names, no identifying self-citations in the first person, no acknowledgements that reveal identity); author details go on a **separate title page** uploaded as a distinct file.
- **Length:** typically **10,000–13,000 words inclusive of tables, figures, and references**; manuscripts substantially over (e.g., >15,000) may be returned for reduction before review. `(检索于 2026-06；以官网为准)`
- **Abstract:** **≤200 words**; **4–6 keywords** in alphabetical order. `(检索于 2026-06；以官网为准)`
- **Article types:** Original Articles, Review Articles, Special Issues, **Point–CounterPoints** (Point ~9,000–12,000 words; CounterPoint ~7,000 words, editorially curated), and **JMS Says** essays. Confirm the current set and length rules. `(检索于 2026-06；以官网为准)`
- **No submission fee** is charged at submission for standard articles; open-access APCs apply only if the author chooses OA at acceptance (Wiley hybrid). Do not treat any APC as a submission-time fee. `(verified 2026-06-22; re-verify the exact OA APC figure before submission)`
- **General Editors (team-based; no single EiC):** **Mirko Benischke, Johann Fortwengel, and Kristina Potočnik** (re-verified 2026-11-24 on journalofmanagementstudies.ac.uk; Corinne Post's General Editor term ran 2023–2026; re-verify before naming an editor in a cover letter).
- **Cover letter (required):** how the paper advances specific JMS debates (cite the JMS papers it builds on), confirmation of compliance with the JMS AI policy — **state it explicitly even if no AI was used** — any prior use of the same data, and the people already familiar with the paper (re-verified 2026-11-24).

## Preflight checklist

### Anonymisation (double-blind)
- [ ] Manuscript contains **no author names**, affiliations, or identifying acknowledgements
- [ ] Self-citations phrased in the **third person** ("Smith (2019) found…", not "in our prior work")
- [ ] File metadata/properties scrubbed of author identity
- [ ] **Separate title page** file with names, affiliations, ORCID, corresponding author, acknowledgements, and funding

### Format & house style
- [ ] **Double-spaced** throughout, including notes and references
- [ ] **Harvard author-date** referencing; alphabetical reference list; page numbers for quotations
- [ ] **Endnotes only** (no footnotes), kept minimal
- [ ] Tables numbered with **Roman numerals**, figures with **Arabic numerals**; each exhibit self-sufficient
- [ ] **UK or US English**, consistent throughout
- [ ] **Abstract ≤200 words**; **4–6 alphabetical keywords**
- [ ] Total length within the **inclusive** 10,000–13,000-word budget

### Article type & declarations
- [ ] Correct article type selected on ScholarOne (Original / Review / Point–CounterPoint / JMS Says)
- [ ] **AI use declared** (including copy-editing) per current policy
- [ ] Data/transparency statement included if required for the design
- [ ] Confirmed the paper is not under review elsewhere; no AI listed as an author

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jms-skills   # from a clone of the AJS repository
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

- Submitting a manuscript that reveals authorship (first-person self-citations, acknowledgements, metadata)
- Wrong referencing style (numbered/APA instead of Harvard author-date)
- Forgetting that the word count is **inclusive** of tables/figures/references — then exceeding it
- Footnotes instead of endnotes; figures/tables mis-numbered against house style
- Treating a Point–CounterPoint or JMS Says as a normal Original Article
- Confusing an OA APC with a submission fee

## Output format

```text
【Anonymisation】no author identity in manuscript + separate title page? [Y/N]
【Referencing】Harvard author-date, alphabetical, double-spaced, endnotes only? [Y/N]
【Abstract】≤200 words + 4–6 alphabetical keywords? [Y/N]
【Length】within inclusive 10,000–13,000 words? [Y/N]
【Article type】Original / Review / Point–CounterPoint / JMS Says selected correctly? [Y/N]
【Declarations】AI use + data/transparency statement? [Y/N]
【Next step】submit via ScholarOne → jms-review-process for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
