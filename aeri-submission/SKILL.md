---
name: "aeri-submission"
name_ar: "تقديم AER: Insights"
description: >-
  Use when running the final pre-submission preflight for American Economic Review: Insights (AER: Insights) via the AEA/ScholarOne submission system — the word-count and exhibit-count gates, abstract limit, fees, author metadata, declarations, and the AEA Data and Code Availability Policy. Final checks; it does not draft content.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aeri
  - submission
examples:
  - Use aeri submission for this task
  - Help me apply aeri submission to my current project
name_zh: "《American Economic Review: Insights》投稿检查"
description_ar: "يُستخدم عند إجراء الفحص النهائي قبل تقديم American Economic Review: Insights (AER: Insights) عبر نظام AEA/ScholarOne — بوابات عدد الكلمات وعدد المعروضات، وحد الملخص، والرسوم، وبيانات المؤلف، والإقرارات، وسياسة توفر البيانات والشيفرة في AEA. فحوص نهائية؛ ولا يصوغ المحتوى."
description_zh: "通过 AEA/ScholarOne 投《American Economic Review: Insights》（AER: Insights）前的预检：正文 7000 词及每图扣 200 词、最多五个图表的硬门槛、100 词摘要、费用、作者元数据、声明与数据代码可用政策。"
examples_zh:
  - "明天投 AER Insights，帮我核对字数和图表数量会不会触发自动退回"
  - "AER Insights 投稿需要哪些声明和文件？帮我列个投稿前清单"
examples_ar:
  - "استخدم تقديم AER: Insights لهذه المهمة"
  - "ساعدني في تطبيق تقديم AER: Insights على مشروعي الحالي"
---

# Submission Preflight (aeri-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on the AEA portal
- Verifying the word count and exhibit count clear the **auto-return** gates
- Unsure which files, fees, and declarations the AEA system expects
- Confirming the anonymized manuscript, separate title page, declarations, and the data/code statement

## Process facts (official AEA baseline re-checked 2026-11-23)

- AER: Insights is an **AEA** journal for **short, single-idea** general-interest papers. Submission is through the AEA-linked **ScholarOne Manuscripts** system.
- **Hard length gate:** main text **≤7,000 words with no exhibits; each exhibit subtracts 200 words; maximum five exhibits** (figures + tables combined), **each ≤1 page**. The word count includes body, footnotes, endnotes, and in-paper appendices; it **excludes** title, authors, abstract, acknowledgement footnote, references, exhibits, and the Supplemental Appendix. **Papers over the word or exhibit limit are returned unreviewed.**
- **Abstract: ≤100 words.**
- **Fees:** AEA members — high-income US$200 / middle-income US$100 / low-income US$0; nonmembers — US$300 / US$200 / US$0; papers rejected without review receive a 50 percent submission-fee refund. **Publication fee:** US$15 per typeset page for applicable submissions.
- **Anonymized submission (AEA RCT, fall 2026):** the AEA is running a three-year randomized controlled trial of author-anonymized ("double-blind") review at AER, AER: Insights, and the AEJs, and the submission instructions now require an **anonymized manuscript**: title and abstract at the top of the first page; author names, affiliations, contact details, and the acknowledgement footnote go in a **separate PDF labeled "title page"**; cite your own prior work by name (no "our previous work"); remove identifying study sites, institutions, IRB descriptions, and personal-website links; do **not** list the RCT registration in the reference list; anonymize the Supplemental Appendix and any response letters. (The editorial-policy page still describes the pre-RCT single-blind model; follow the submission instructions.) The no-title-page / byline-on-first-page rule now applies to the **accepted** article only.
- **Metadata:** prepare keywords and JEL classifications if the portal prompts for them; use the AEA JEL guide for classification choices.
- **Data and code:** submission must comply with the **AEA Data and Code Availability Policy**; data, code, and documentation sufficient for replication are required before acceptance, verified by the **AEA Data Editor** (deposit to the AEA Data and Code Repository / openICPSR). See [`aeri-replication-package`](../aeri-replication-package/SKILL.md).

## Preflight checklist

### Length & format (the auto-return gates)
- [ ] Main text **≤ 7,000 − 200 × (#exhibits)** words, counted per the AEA scope rules above
- [ ] **≤5 exhibits** (figures + tables), **each ≤1 page**
- [ ] **Abstract ≤100 words**
- [ ] **No asterisks/boldface for significance**; SEs / confidence sets reported
- [ ] Supplemental Appendix carries everything pushed out of the main text

### Author metadata & declarations
- [ ] Manuscript anonymized: title + abstract on the first page; no names, affiliations, contact details, or acknowledgement footnote; self-citations by name; no identifying sites/IRB/links
- [ ] Separate "title page" PDF carries names, affiliations, contact details, and the acknowledgement footnote (email, author order, funding, personal acknowledgements, IRB details if applicable, RCT registration if applicable)
- [ ] RCT registration omitted from the reference list; AEA RCT ID entered in the portal for field experiments
- [ ] Supplemental Appendix and any response letters anonymized
- [ ] Keywords and JEL classifications prepared if requested by the portal

### Files, fees & declarations
- [ ] Anonymized manuscript PDF, separate title-page PDF, word-count PDF/record, and anonymized Supplemental Appendix uploaded as the system expects
- [ ] **Submission fee** ready for the correct member/income band; publication-fee implications understood
- [ ] **AEA Data and Code Availability Policy** acknowledged; data/code plan ready
- [ ] Separate disclosure statement for each author; AI **not** listed as an author; AI use disclosed if applicable; not under review elsewhere

## Counting words the way the AEA counts them

The auto-return gate is enforced on a specific scope, so count it correctly:

- **Include:** the main body, footnotes, endnotes, and **in-paper appendices**.
- **Exclude:** title, author names, abstract, the acknowledgement footnote, the reference list, the
  exhibits themselves, and the Supplemental Appendix.
- **Then subtract 200 words per exhibit** from the 7,000 ceiling: a paper with five exhibits has a 6,000-word
  main-text budget. A common mistake is counting only the body and forgetting footnotes/in-paper appendices,
  then discovering the true count is over at the portal.

Reconcile this with [`aeri-writing-style`](../aeri-writing-style/SKILL.md) (cutting to the cap) and
[`aeri-tables-figures`](../aeri-tables-figures/SKILL.md) (the exhibit budget) before you reach the portal.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue aer-insights-skills   # from a clone of the AJS repository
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

- Submitting over the **word or exhibit cap** (auto-return without review)
- Abstract over 100 words; exhibits over one page
- Leaving author names, affiliations, acknowledgements, or self-identifying phrasing in the manuscript or Supplemental Appendix now that AEA submissions must be anonymized
- Significance asterisks/boldface in exhibits
- Treating the data/code policy as a post-acceptance afterthought

## Output format

```
【Word count】main text = __ ; cap = 7000 − 200×__ = __ ; under? [Y/N]
【Exhibits】__ / 5, each ≤1 page? [Y/N]
【Abstract】__ words (≤100?) [Y/N]
【Anonymization】manuscript + appendix anonymized; separate title-page PDF complete? [Y/N]
【Classifications】keywords/JEL ready if portal prompts? [Y/N]
【Fee + declarations + data/code】fee ready; disclosures/AI/data policy acknowledged? [Y/N]
【Next step】submit via AEA portal → aeri-referee-strategy for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — full pre-submission self-check
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official AEA / AER: Insights URLs behind every fact
