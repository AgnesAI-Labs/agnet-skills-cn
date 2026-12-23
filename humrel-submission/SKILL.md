---
name: "humrel-submission"
name_ar: "تقديم Human Relations"
description: >-
  Use when running the final pre-submission preflight for Human Relations (HR) via ScholarOne — anonymization, the 13k word cap, SAGE Harvard style, abstract/keywords, AI and data-transparency declarations. Final checks; it does not draft content.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - humrel
  - submission
examples:
  - Use humrel submission for this task
  - Help me apply humrel submission to my current project
name_zh: "《Human Relations》投稿检查"
description_ar: "استخدمه عند إجراء الفحص النهائي قبل التقديم لـ Human Relations (HR) عبر ScholarOne — إخفاء الهوية، وحد 13k كلمة، وأسلوب SAGE Harvard، والملخص/الكلمات المفتاحية، وبيانات الذكاء الاصطناعي وشفافية البيانات. فحوصات نهائية؛ ولا يصوغ المحتوى."
description_zh: "通过 ScholarOne 提交 Human Relations 前的最终核对：匿名化、13000 词篇幅上限、SAGE Harvard 引注格式、摘要与关键词，以及 AI 使用和数据透明度声明；只做检查，不撰写内容。"
examples_zh:
  - "明天要在 ScholarOne 投 Human Relations，帮我检查 13000 词上限、匿名化和 SAGE Harvard 格式"
  - "Human Relations 投稿需要哪些声明？帮我核对数据透明度和 AI 使用说明"
examples_ar:
  - "استخدم تقديم Human Relations لهذه المهمة"
  - "ساعدني في تطبيق تقديم Human Relations على مشروعي الحالي"
---

# Submission Preflight (humrel-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on ScholarOne
- Unsure which files, declarations, and format the HR submission expects
- Confirming the manuscript is fully anonymized for double-anonymous review
- Checking length, abstract, keywords, and SAGE Harvard compliance

## Process facts (source map re-verified 2026-11-24; re-confirm on the official pages)

- HR is published by **SAGE for the Tavistock Institute of Human Relations** (founded 1947, monthly). Submission is through **ScholarOne / ManuscriptCentral** (mc.manuscriptcentral.com/hr).
- **Review model: double-anonymous.** The manuscript must contain no author names or identifying details and no links to external websites that could reveal authorship.
- **Length: 13,000 words total**, including the abstract, text, endnotes, references and appendices but **excluding tables and figures**; over-length or mis-formatted manuscripts are sent back (re-verified 2026-11-24 against the Jan 2026 "How to prepare your submission" PDF；以官网为准).
- **Abstract: 100–200 words**, jargon-free, stating the topic/question, approach, and theoretical contribution; **keywords**: your main 3 or 4 key phrases plus at least 3 or 4 additional key words.
- **Referencing: SAGE Harvard** (author-date) (检索于 2026-06；以官网为准).
- **Editorial scoping screen before full review:** "suitable data are a necessary but not sufficient feature to get to full peer review" — the theoretical contribution and HR fit must be legible up front. Article types: original empirical, theory-development, and intervention pieces; **critical/analytical reviews are accepted only through the annual special-issue call**.
- **AI policy:** any AI use must be **declared at submission and detailed in the cover letter** — the manuscript itself must **not** contain the AI declaration (an AI statement is requested only at acceptance); AI is permitted only for copy-editing/proofing — using it otherwise, or undisclosed, is grounds for rejection/retraction.
- **Data transparency matrix:** if multiple papers draw on the same dataset, declare them and supply a matrix of which variables/quotations each uses; violation is grounds for rejection.
- Manuscripts are checked with **iThenticate/CrossCheck** for prior publication; HR follows **COPE** standards.
- Co-Editors-in-Chief: **Smriti Anand and Penny Dick** (re-verified 2026-11-24 via the journal editorial-team page; re-verify before submission) — address the cover letter to the editors, not a named individual unless verified.

## Preflight checklist

### Anonymization (double-anonymous)
- [ ] No author names, affiliations, or acknowledgements anywhere in the manuscript (acknowledgements are added only after acceptance)
- [ ] Self-citations phrased neutrally (no "in our earlier work")
- [ ] No live URLs, no identifying field-site/organization names, no grant numbers that reveal authorship
- [ ] A separate (non-anonymized) title page uploaded as its own file, per portal fields

### Format & style
- [ ] Total length **≤13,000 words** including abstract, endnotes, references and appendices (tables and figures excluded)
- [ ] **Abstract 100–200 words**, jargon-free, naming the theoretical contribution; key-phrase keywords supplied
- [ ] References in **SAGE Harvard** (author-date), consistent in-text and in the list
- [ ] Exhibits legible and anonymized; Word-made tables/figures placed after the references, one per page

### Declarations & files (ScholarOne)
- [ ] Cover letter to the editors: the contribution, HR fit, and **AI-use declaration** (if any)
- [ ] Data transparency matrix attached if the dataset spans multiple papers
- [ ] Article type selected correctly (do not submit a stand-alone review outside the special-issue call)
- [ ] Ethics/COPE compliance confirmed; not under review elsewhere; AI not listed as an author

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue human-relations-skills   # from a clone of the AJS repository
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

- Leaving author-identifying traces in a double-anonymous submission (the most common desk return)
- Exceeding 13k words and assuming an appendix is "free"
- A cover letter that describes the topic but not the *theoretical contribution* — a scoping-screen risk
- Submitting a stand-alone critical review outside the annual special-issue call
- Undisclosed AI use, or AI use beyond copy-editing
- Inconsistent or non-SAGE-Harvard references

## Output format

```text
【Journal】Human Relations
【Skill】humrel-submission
【Anonymization】no author/site/grant tells; separate title page? [Y/N]
【Length】≤13,000 words incl. refs + appendices? [Y/N]
【Abstract】100–200 words + key-phrase keywords? [Y/N]
【Style】SAGE Harvard references consistent? [Y/N]
【Declarations】AI use declared; data matrix if needed; correct article type? [Y/N]
【Next step】submit via ScholarOne → humrel-review-process for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
