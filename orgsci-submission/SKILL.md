---
name: "orgsci-submission"
name_ar: "الإرسال إلى OrgSci"
description: >-
  Use when preparing the final Organization Science submission package — the ScholarOne preflight covering the cover-letter contribution case, double-blind manuscript preparation, the all-inclusive ~50-page length norm, the separate standalone anonymized appendix, abstract/keyword and ORCID requirements, INFORMS formatting, transparency checklist, and the optional post-acceptance open-access option.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - orgsci
  - submission
examples:
  - Use orgsci submission for this task
  - Help me apply orgsci submission to my current project
name_zh: "《Organization Science》投稿检查"
description_ar: "استخدمه عند تجهيز حزمة الإرسال النهائية إلى Organization Science — الفحص المسبق في ScholarOne الذي يغطي بيان مساهمة خطاب التغطية، وإعداد المخطوطة مزدوجة التعمية، وقاعدة الطول الشاملة ~50 صفحة، والملحق المنفصل المجهول، ومتطلبات الملخص والكلمات المفتاحية وORCID، وتنسيق INFORMS، وقائمة الشفافية، وخيار الوصول المفتوح الاختياري بعد القبول."
description_zh: "在 ScholarOne 提交 Organization Science 前的完整预检：投稿信贡献陈述、双盲稿件、约 50 页的全含篇幅规范、独立匿名附录、摘要关键词与 ORCID、INFORMS 格式、透明度清单，以及录用后可选的开放获取费用。帮助确认上传文件和匿名状态无误。"
examples_zh:
  - "明天要在 ScholarOne 投 Organization Science，帮我做提交前的完整清单检查"
  - "Organization Science 的 50 页篇幅和独立匿名附录要求，我有没有遗漏？"
examples_ar:
  - "استخدم الإرسال إلى OrgSci لهذه المهمة"
  - "ساعدني في تطبيق الإرسال إلى OrgSci على مشروعي الحالي"
---

# Submission Preflight (orgsci-submission)

## When to trigger

- You are ready to submit and need a final checklist
- You are unsure what files Organization Science / ScholarOne expects
- You need to confirm anonymization and length before upload

## Where and how

- **Portal:** ScholarOne Manuscripts at **mc.manuscriptcentral.com/orsc**.
- **ORCID:** required for the **submitting author**.
- **Fees:** there is **no mandatory submission or publication fee**. Open access is **optional** via the INFORMS Open Option (IOO), a **post-acceptance APC of US$3,000** that has **no bearing on the peer-review decision** — never select it expecting to influence review.

## Submission-critical documents

1. **Cover-letter contribution case.** The cover letter is viewed by the **EIC and Senior Editor** but
   not by reviewers. Use it to articulate the contribution to organization research in a concise block
   that complements the abstract. Draft it with `orgsci-contribution-framing`.
2. **Fully anonymized main manuscript.** The submission guidelines require double-blind preparation:
   remove names, affiliations, and acknowledgements, and write self-citations in the third person or in
   another neutral form.

## Length and files

- **Length norm:** strive for **under 50 pages of double-spaced 12-pt text (or 40 pages 11-pt)**, **1-inch margins, all-inclusive**. No rigid universal hard cap, but editors may **desk-reject excessively long submissions** (with an option to resubmit shorter).
- **Separate appendix:** submitted as a **separate anonymized standalone document** "for review," meant for **online supplementary posting**, not main-text publication. Move heavy robustness material there.
- **Abstract:** **≤ 250 words**.
- **Format:** INFORMS author-date citations; double-spaced; 1-inch margins; Garamond/Times-New-Roman-like fonts (**no Helvetica Narrow**); PDF or MS Word.

## Transparency and integrity

- For submissions on or after **2025-08-01**, certify compliance with Organization Science's Data and
  Methods Transparency Policy and upload the transparency checklist where required.
- Provide enough setting, data, methods, and analytic detail to **permit replication**.
- Quantitative and theoretical-code papers should be ready to share code upon editor request during
  review; accepted quantitative papers must publicly share data/code unless a documented exception and
  alternative transparency plan applies.
- Disclose AI/AI-assisted technology use, overlapping data or papers, COI, ethics/IRB issues, and any
  conference co-review status.

## Preflight checklist

- [ ] Cover-letter contribution case prepared and aligned with the abstract
- [ ] Main manuscript fully anonymized (names, affiliations, acknowledgements, self-cites)
- [ ] Separate anonymized standalone appendix prepared
- [ ] Within the all-inclusive ~50-page norm (12-pt, double-spaced, 1-inch margins)
- [ ] Abstract ≤ 250 words; 3-10 keywords supplied
- [ ] INFORMS author-date style; no Helvetica Narrow; PDF/Word
- [ ] ORCID linked for the submitting author
- [ ] Transparency checklist complete; data/code sharing or exception plan ready
- [ ] Open-access (IOO) understood as optional and post-acceptance only


## Submission readiness pass for Organization Science

Use this as a second-pass capability check. First lock a level map, a mechanism paragraph, and the cover-letter contribution statement; then test whether the manuscript addresses interdisciplinary organization reviewers who ask whether the mechanism travels across levels of analysis.

- **Primary move:** Verify portal, article type, anonymity, declarations, files, data/code, and current source-map facts; return blockers before formatting advice.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against AMJ for empirical management framing, ASQ for organization-theory depth, Management Science for formal/quantitative operations; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Submission-ready gate:** before final advice, re-open `resources/official-source-map.md` for
  upload-week rules and name the one live-check item that could change the recommendation.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue orgsci-skills   # from a clone of the AJS repository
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

## Output format

```
【Portal】ScholarOne mc.manuscriptcentral.com/orsc; ORCID set
【Gating docs】cover-letter contribution case ✓ ; main ms anonymized ✓
【Length】≤ ~50 pp all-inclusive; heavy material in standalone anonymized appendix
【Abstract/format】≤250 words; 3-10 keywords; author-date; no Helvetica Narrow
【Transparency】checklist complete; code/data sharing or exception plan ready
【Next step】orgsci-review-process
```
