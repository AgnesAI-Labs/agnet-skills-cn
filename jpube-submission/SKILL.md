---
name: "jpube-submission"
name_ar: "التقديم إلى JPubE"
description: >-
  Use when running the final pre-submission preflight for the Journal of Public Economics (JPubE) via Editorial Manager — the US$165 submission fee (US$82.50 student / waived on transfer), single-anonymized review, 250-word abstract, author-date references, editable source files, SSRN option, and AI disclosure. Final checks; it does not draft content.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jpube
  - submission
examples:
  - Use jpube submission for this task
  - Help me apply jpube submission to my current project
name_zh: "《Journal of Public Economics》投稿检查"
description_ar: "استخدم هذه المهارة عند إجراء فحص ما قبل التقديم النهائي إلى مجلة الاقتصاد العام (JPubE) عبر Editorial Manager — رسوم التقديم 165 دولاراً أمريكياً (82.50 دولاراً للطلاب / الإعفاء عند التحويل)، والمراجعة أحادية التعمية، وملخص من 250 كلمة، والمراجع بنظام المؤلف-التاريخ، وملفات المصدر القابلة للتحرير، وخيار SSRN، وإفصاح الذكاء الاصطناعي. فحوصات نهائية؛ ولا تكتب المحتوى."
description_zh: "JPubE 经 Editorial Manager 投稿前的最终核对：165 美元投稿费（学生 82.5 美元，转投可免）、单匿名评审、250 词摘要、作者-年份参考文献、可编辑源文件、SSRN 选项和 AI 使用披露。只查格式与手续，不负责内容。"
examples_zh:
  - "明天投 JPubE，帮我把摘要字数、参考文献格式和投稿费减免核对一遍"
  - "我是学生，投稿费能减半吗？投稿系统还需要哪些文件"
examples_ar:
  - "استخدم التقديم إلى JPubE لهذه المهمة"
  - "ساعدني في تطبيق التقديم إلى JPubE على مشروعي الحالي"
---

# Submission Preflight (jpube-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on Editorial Manager
- Unsure which files and fees Editorial Manager expects at submission
- Confirming abstract length, reference style, and source-file format are JPubE-compliant
- Checking declarations (AI, conflicts) and the SSRN preprint choice

## Process facts (live-check operational fields on the official Guide for Authors)

- **Publisher Elsevier;** submission through Elsevier's **Editorial Manager** online system. Founded 1972 by Tony Atkinson; current Editors **Nathaniel Hendren (MIT)** and **Wojciech Kopczuk (Columbia)** (re-verified 2026-11-24 from an Internet Archive capture of the ScienceDirect page; re-confirm the masthead on the ScienceDirect editorial-board page before naming an editor).
- **Submission fee: US$165** per unsolicited manuscript (could not be re-confirmed on 2026-11-24 — some renderings of the official Guide show USD 250; check the live fee screen before paying, see the source map's UNVERIFIED list). A reduced **US$82.50** fee applies to **full-time students** via a student discount code (obtained by contacting the journal, entered during submission). The fee is **waived** when the manuscript is **transferred into the journal via Elsevier's article transfer service**. Unlike many top economics journals that are free or charge only a handling fee, JPubE charges this fee — budget for it unless you are transferring.
- **Single anonymized review;** suitable submissions go to a minimum of two reviewers (author identity is known to reviewers — see `jpube-review-process`).
- **Short Paper track:** no more than 6,000 words, up to five exhibits, main text and exhibits standing on their own; the journal aims for 4-6 week decisions on refereed short papers.
- **Abstract: 250 words maximum**, concise and factual (purpose, principal results, major conclusion).
- **Highlights:** required at submission; 3-5 bullet points, each at most 85 characters including spaces.
- **References: author-date (name-and-year)** in-text per Elsevier formatting.
- **Source files:** editable Word (**single-column**) or LaTeX (**.tex**; double-column permitted only for LaTeX).
- **Generative-AI use must be declared** at submission; **one appeal per submission** is considered under Elsevier's Appeal Policy.
- **Optional SSRN preprint** at submission, with no effect on the editorial outcome.
- **Research data:** Elsevier Option C requires deposit/citation/linking of research data, or a statement explaining why data cannot be shared.

## Preflight checklist

### Format & style
- [ ] Editable source files ready (Word single-column **or** LaTeX `.tex`)
- [ ] Abstract ≤ **250 words**, factual (purpose / results / conclusion)
- [ ] Highlights file ready (3-5 bullets, ≤85 characters each)
- [ ] References in **author-date** style, alphabetical by surname
- [ ] Tables/figures numbered, called in order, with self-contained notes
- [ ] Figures legible at print resolution (vector preferred)

### Fee & system
- [ ] **US$165** fee budgeted (or **US$82.50** student code obtained, or **waived via article transfer**)
- [ ] Editorial Manager account and manuscript metadata complete
- [ ] Suggested / excluded reviewers prepared (expert, fair, conflict-free)
- [ ] SSRN preprint opt-in decision made

### Declarations
- [ ] **Generative-AI** use declared if applicable
- [ ] Conflict-of-interest / disclosure statement prepared
- [ ] Funding and data-source disclosures prepared
- [ ] Data-availability statement ready; repository link or restricted-data explanation prepared (see jpube-replication-and-data-policy)
- [ ] Confirmed the paper is not under review elsewhere

### Content sanity
- [ ] Abstract states the policy finding with a number (see jpube-writing-style)
- [ ] Identification + welfare mapping complete (see jpube-identification-strategy, jpube-data-analysis)
- [ ] No over-claiming beyond what the design supports

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jpube-skills   # from a clone of the AJS repository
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

- Forgetting the **US$165** fee (or the student code / transfer waiver) and stalling at payment
- A PDF-only submission with no editable Word/LaTeX source
- An abstract over 250 words or with no headline number
- Numbered/footnote references instead of author-date
- Undeclared AI assistance; planning to "appeal twice" (only one appeal is considered)

## Desk-reject screen: what trips the first read

Before referees, a handling editor scans for fit and form. These are the avoidable stumbles that send a public-finance manuscript back without review.

| Trip wire | Why it bites at JPubE | Fix before submit |
|-----------|------------------------|-------------------|
| No welfare/policy payoff | Reads as a labor/IO paper with a tax control | Land the MVPF / sufficient-statistic / DWL claim in the abstract |
| Abstract > 250 words | Violates the stated cap | Cut to a number-bearing 250 |
| Missing highlights | Required at submission | Prepare 3-5 short bullets that name result and policy relevance |
| Flattened PDF only | No editable source for production | Ship Word single-column or LaTeX `.tex` |
| Fee unbudgeted | Stalls at the Editorial Manager payment step | Confirm US$165 / student code / transfer waiver |

## Worked vignette: a bunching paper at the payment screen (illustrative)

An author finishes a taxable-income-elasticity paper (headline **e = 0.3**, illustrative) and opens Editorial Manager the night before a deadline. The preflight catches three things: the abstract is 268 words and never states the DWL implication (trimmed to 248 with the welfare line added); the manuscript is a compiled PDF (editable `.tex` and figures gathered); and the US$165 fee is a fresh submission, not a transfer (payment arranged, not discovered at the final step). None is about the economics — all three are stall risks the screen removes.

## Calibration anchors

- The fee, abstract cap, single-anonymized model, and author-date style are operational tells of JPubE specifically — treat them as binding form checks.
- Live-check fee amounts, the student-discount route, and transfer handling on the official Guide for Authors immediately before quoting them to coauthors.

## Output format

```
【Source files】editable Word single-column / LaTeX .tex? [Y/N]
【Abstract】≤250 words, states finding? [Y/N]
【Highlights】3-5 bullets, ≤85 characters each? [Y/N]
【References】author-date, alphabetical? [Y/N]
【Fee】US$165 / US$82.50 student / transfer-waived — handled? [which]
【Declarations】AI / COI / funding / data-availability ready? [Y/N each]
【SSRN】opt-in decision: [yes/no]
【Next step】submit via Editorial Manager → jpube-rebuttal on a decision
```
