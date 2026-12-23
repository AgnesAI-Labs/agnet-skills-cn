---
name: "prl-submission"
name_ar: "تقديم PRL"
description: >-
  Use when running the final pre-submission preflight for a Physical Review Letters manuscript — length check, format, files, Supplemental Material, classification, author info, and metadata. Verifies submission readiness; does not write content.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - prl
  - submission
examples:
  - Use prl submission for this task
  - Help me apply prl submission to my current project
name_zh: "《Physical Review Letters》投稿检查"
description_ar: "يُستخدم عند إجراء فحص ما قبل التقديم النهائي لمخطوطة Physical Review Letters — فحص الطول والصيغة والملفات وSupplemental Material والتصنيف ومعلومات المؤلف والبيانات الوصفية. يتحقق من جاهزية التقديم؛ ولا يكتب المحتوى."
description_zh: "在 Physical Review Letters（PRL）提交前做最终预检：核对核心正文不超过 3750 词且 End Matter 不超过两页的篇幅规则、REVTeX 与格式、所需文件、补充材料、分类、作者信息与元数据，并确认稿件类型选的是 Letter 而不是普通论文。只验证提交就绪，不撰写内容。"
examples_zh:
  - "今晚要提交 PRL 了，帮我做最后一遍投稿前检查，确认长度和文件都合格"
  - "帮我核对这篇物理评论快报稿件的 REVTeX 格式、补充材料和作者元数据"
examples_ar:
  - "استخدم تقديم PRL لهذه المهمة"
  - "ساعدني في تطبيق تقديم PRL على مشروعي الحالي"
---

# PRL Submission Preflight (prl-submission)

## When to trigger

- "Submitting tonight" — the last check before the upload button
- You are unsure which files the APS submission system expects
- You need to confirm the manuscript passes the automated length check
- You want a single gate before handing off to peer review

## Pre-submission checklist

### Length and format

- [ ] Letter core ≤ **3750 words** by the APS Length Guide (body text + captions + figure/table/display-math word equivalents; abstract, references and acknowledgments excluded); End Matter ≤ 2 pages
- [ ] Prepared in REVTeX (the APS LaTeX class) or an accepted format
- [ ] Submitted in the **Letter** article type, not a regular article
- [ ] Abstract within the current length limit and self-contained
- [ ] Figures embedded for review; production-quality source files ready
- [ ] SI units, consistent significant figures, defined notation throughout

### Files

- [ ] Main Letter source (LaTeX/REVTeX) + a compiled PDF
- [ ] All figure files at production resolution (vector for line art)
- [ ] **Supplemental Material** as a separate file, clearly labeled
- [ ] Cover letter (see `prl-cover-letter`)
- [ ] **100-word justification paragraph** for the submission form (why the paper meets PRL's criteria)
- [ ] Bibliography / .bib file as required

### Classification and metadata

- [ ] Subject area / editor track selected accurately
- [ ] Current APS subject classification applied (verify the scheme in use)
- [ ] Title, abstract, and author list entered consistently with the manuscript
- [ ] Funding / acknowledgments handled per APS instructions
- [ ] **Data Availability Statement** ready to enter during submission (required for every PRL article)
- [ ] **AI Use Disclosure** section (below the Conflicts of Interest statement) if AI was used substantively

### Authors and integrity

- [ ] All authors meet authorship criteria and have approved submission
- [ ] Corresponding author and contact details correct
- [ ] ORCID / affiliations complete
- [ ] Originality / not-under-consideration-elsewhere confirmed
- [ ] Prior arXiv / conference version disclosed
- [ ] Competing-interest statement if required

### Referees

- [ ] Suggested referees entered (see `prl-referee-strategy`)
- [ ] Opposed referees entered with brief, professional rationale

### Self-consistency

- [ ] Every "see Supplemental Material" pointer resolves
- [ ] Figure/equation/reference numbering continuous and matching in-text callouts
- [ ] SM figures/tables use the S-prefix and are cited from the body
- [ ] The Letter stands alone without the SM (cross-check `prl-supplementary`)

## Submission-system notes

- Submit through the APS editorial system; verify the current portal URL and account requirements on the PRL author page.
- The automated length check runs at submission — fix overages *before* uploading (use `prl-length-management`).
- Keep the SM as a distinct upload, not appended to the Letter PDF.
- Review is single-anonymized (all APS journals) with subject-area / divisional editor tracks; the classification you pick steers which desk triages the Letter.
- Fees are no blocker under the subscription route: the page charge is optional, CC-BY open access carries an APC (USD 4,140 in 2026 — confirm live), and SCOAP3 covers eligible high-energy-physics Letters.

## Night-before dry run

Run this sequence the evening before, not at the upload screen:

1. **Clean compile.** Build the REVTeX source from scratch in a fresh directory to catch machine-local dependencies.
2. **Length estimate.** Apply the APS Length Guide formula — body, captions, figures by aspect ratio, tables by lines, displayed equations by rows (references and abstract excluded) — and leave a margin below 3750 words.
3. **Pointer audit.** Confirm every "Supplemental Material" mention maps to real SM content, and no S-prefixed item goes uncited.
4. **Metadata dry-fill.** Draft the portal fields in a text file so the live session is transcription, not composition.
5. **Freeze.** No content edits after the dry run; any change reopens the length check and pointer audit.

## Desk-return triggers to eliminate

| Trigger                                    | Why editors bounce it                |
|--------------------------------------------|--------------------------------------|
| Fails the automated length check           | Hard gate; no editorial discretion   |
| Wrong article type (regular article)       | Routed off the Letter track entirely |
| Abstract in portal differs from manuscript | Ambiguous record of submission       |
| SM appended inside the Letter PDF          | Breaks separate-SM production        |

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue prl-skills   # from a clone of the AJS repository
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

- Discovering an over-length only when the automated check rejects it
- Uploading the SM glued onto the end of the Letter PDF
- Wrong article type (regular article instead of Letter)
- Broken "see SM" cross-references after last-minute trimming
- Outdated subject classification or missing required statements
- Forgetting to disclose a prior arXiv version

## Output format

```
【Length check】pass (per APS formula) / fix
【Format】REVTeX / accepted; article type = Letter?  yes / fix
【Files】Letter / figures / SM / cover letter / bib — all present?
【Classification】subject area + current scheme applied?  yes / fix
【Authors】criteria, ORCID, originality, prior-version disclosure
【Referees】suggested + opposed entered?  yes / fix
【Stands alone】yes / fix
【Next】await reports → prl-revision; plan referees → prl-referee-strategy
```

## Attached resources

- [`templates/checklist.md`](templates/checklist.md) — full pre-submission self-check across length / format / files / classification / authors / referees / self-consistency
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — Letter skeleton (title, abstract, body sections, figure/equation/reference budgeting, SM outline)
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — REVTeX/LaTeX, figure tools, data repositories, and physics computation packages

> Portal URL, length formula, classification scheme, and required statements are volatile — verify all on the official APS / PRL author page before submitting.
