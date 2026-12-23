---
name: "psci-submission"
name_ar: "إرسال Psychological Science"
description: >-
  Use when running the final pre-submission preflight for Psychological Science via Manuscript Central — word-format compliance, the 150-word structured abstract, APA 7th-edition style, anonymization, the Research Transparency Statement, and open data/materials with DOIs. Final checks; it does not draft content.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - psci
  - submission
examples:
  - Use psci submission for this task
  - Help me apply psci submission to my current project
name_zh: "《Psychological Science》投稿检查"
description_ar: "يُستخدم عند إجراء فحص ما قبل الإرسال النهائي لـ Psychological Science عبر Manuscript Central — توافق صيغة الكلمات، والملخص المنظم من 150 كلمة، وأسلوب APA الإصدار السابع، وإخفاء الهوية، وبيان الشفافية البحثية، والبيانات/المواد المفتوحة مع DOIs. فحوص نهائية؛ لا يصوغ المحتوى."
description_zh: "通过 Manuscript Central 投递《Psychological Science》前的最后预检：字数格式合规（引言、讨论、脚注、致谢和附录合计不超过 2000 词）、150 词结构式摘要、APA 第 7 版格式、匿名化、研究透明声明以及带 DOI 的开放数据和材料。只做核查，不起草内容。"
examples_zh:
  - "明天要在 Manuscript Central 提交 Psychological Science 稿件，帮我检查字数格式和摘要"
  - "帮我核对这篇《心理科学》投稿的匿名化、研究透明声明和数据 DOI 是否齐全"
examples_ar:
  - "استخدم إرسال Psychological Science لهذه المهمة"
  - "ساعدني في تطبيق إرسال Psychological Science على مشروعي الحالي"
---

# Submission Preflight (psci-submission)

The last check before submitting through **Manuscript Central** (`mc.manuscriptcentral.com/psci`).
Two things sink Psychological Science submissions most often: **busting the word format** and **missing
open-science compliance**. Verify volatile specifics (format numbers, policy wording, editor) on the
official page first.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure what the format and open-science requirements demand
- Confirming the abstract, anonymization, Transparency Statement, and deposits are in order

## Process facts (re-verified 2026-11-24 on the APS pages; still re-check before submitting)

- **Owner / publisher:** Association for Psychological Science (APS) / SAGE.
- **Portal:** **Manuscript Central**, `mc.manuscriptcentral.com/psci`.
- **Review:** anonymized — keep author identity out of the manuscript and repository links.
- **Word format (Research Article):** **Introduction + Discussion + Footnotes + Acknowledgments +
  Appendices ≤ 2,000 words combined**; **Method + Results excluded** (typically ≤ ~2,500); ~**40
  references**.
- **Abstract:** **150 words**, stating **sample sizes, participant populations, and design limitations**;
  **five to seven keywords** directly under it (APS Manuscript Structure page).
- **Style:** **APA 7th edition**; **tables/figures embedded** in the text.
- **Open science (since 1 Jan 2024):** **open data + materials required** (justified case-by-case
  exemptions); **Research Transparency Statement** between Intro and Methods, now also carrying
  **conflicts of interest, funding, AI use and ethics**; **DOIs** for shared content; preregistration
  reported and weighed; online samples need a bot/AI-response screening statement in the Method.
- **Types:** Research Article; Registered Reports (Stage 1/2; intro and discussion ≤ 1,000 words
  each); RR with Existing Data; Commentary / Reply (≤ 1,000 words, ~20 references, one figure or table).

## Preflight checklist

### Format & abstract
- [ ] Intro + Discussion (+ footnotes/acks/appendices) **≤ 2,000 words combined**
- [ ] Method + Results readable (≤ ~2,500 words)
- [ ] Abstract **150 words**: sample sizes + populations + design limitations; 5–7 keywords below it
- [ ] ~40 references; APA 7th edition; tables/figures **embedded** near discussion

### Anonymization (for review)
- [ ] No author names/affiliations in the manuscript
- [ ] Repository / preregistration links **anonymized** (e.g., OSF anonymized view)
- [ ] Identifying file metadata stripped

### Open science
- [ ] **Open data** deposited + DOI + data dictionary (or justified exemption)
- [ ] **Open materials** deposited + DOI
- [ ] **Analysis scripts** deposited; reproduce in a fresh session
- [ ] **Research Transparency Statement** placed between Intro and Methods (incl. COI, funding, AI, ethics)
- [ ] Online samples: bot / AI-response screening statement in the Method
- [ ] Preregistration linked; confirmatory/exploratory split consistent

### Stats & disclosure
- [ ] Effect sizes + confidence intervals for major results
- [ ] Sample-size justification (power analysis if appropriate)
- [ ] Full disclosure of exclusions, conditions, and measures

## Worked micro-example — preflight verdict (illustrative)

Running the two-study attention package through the gate the night before upload:

```
Format:     Intro 1,180 + Discussion 760 + acks 40 = 1,980 / 2,000 → PASS (margin: 20)
Method+Results: 2,310 words → PASS (readable, < ~2,500)
Abstract:   148 words; states N = 240 and N = 300, undergraduate + online
            adult samples, and the single-culture limitation → PASS
Exhibits:   2 figures (dot + 95% CI), embedded near first mention, APA 7th → PASS
Anonymize:  no names; OSF anonymized-view links; PDF metadata stripped → PASS
Open sci:   data + materials + scripts each have a DOI; Transparency
            Statement sits between Intro and Methods → PASS
Stats:      every primary result carries d and a 95% CI; SESOI-based power → PASS
Verdict:    ready to upload to Manuscript Central.
```

## Last-mile failure modes that trigger a return

| Failure | Caught by | Quick fix |
|---------|-----------|-----------|
| Combined Intro+Discussion 2,150 words | word-format check | move a Discussion paragraph to supplement; tighten |
| Abstract 165 words, no limitation stated | abstract check | cut to 150; add one design-limitation clause |
| Exhibits collected at end | placement check | embed each near its first discussion |
| OSF link shows author name | anonymization check | switch to anonymized view before upload |
| "Data on request" instead of a DOI | open-science check | deposit and mint a persistent identifier |

> Volatile specifics (exact word counts, abstract length, accepted categories, current editor) change.
> Re-confirm every number above against the journal's current submission guidelines before relying on it.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue psci-skills   # from a clone of the AJS repository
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

- Submitting over the 2,000-word combined budget
- Abstract missing sample sizes/populations/limitations or over 150 words
- Tables/figures at the end instead of embedded
- Missing or non-anonymized open-science links during masked review
- No Research Transparency Statement

## Output format

```
【Format】Intro+Discussion ≤ 2,000? Method+Results ≤ ~2,500? [Y/N]
【Abstract】150 words + sample sizes + populations + limitations? [Y/N]
【APA 7th + embedded exhibits】[Y/N]
【Anonymized】manuscript + repo/prereg links + metadata? [Y/N]
【Open science】data + materials + scripts + DOIs + Transparency Statement? [Y/N]
【Stats】effect sizes + CIs + sample-size justification + disclosure? [Y/N]
【Next】await decision → psci-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — repositories, DOIs, `papaja`, power and effect-size tools
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Psychological Science URLs behind every fact in this pack
