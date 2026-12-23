---
name: "nejm-ethics"
name_ar: "أخلاقيات NEJM"
description: >-
  Use to confirm clinical ethics and research-integrity requirements for an NEJM submission — IRB/ethics-committee approval and informed consent per the Declaration of Helsinki, ICMJE conflict-of-interest disclosures and authorship criteria, the role-of-the-funding-source statement, and the ICMJE data-sharing statement.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - nejm
  - ethics
examples:
  - Use nejm ethics for this task
  - Help me apply nejm ethics to my current project
name_zh: "《The New England Journal of Medicine》伦理合规"
description_ar: "استخدمه لتأكيد متطلبات الأخلاقيات السريرية والنزاهة البحثية لتقديم NEJM — موافقة IRB/لجنة الأخلاقيات والموافقة المستنيرة وفق إعلان هلسنكي، وإفصاحات تضارب المصالح ومعايير التأليف في ICMJE، وبيان دور مصدر التمويل، وبيان مشاركة البيانات في ICMJE."
description_zh: "核对投《The New England Journal of Medicine》（NEJM）的临床研究伦理与科研诚信要求：IRB 批准与知情同意、赫尔辛基宣言与 GCP、ICMJE 利益冲突披露和作者资格、资助方角色声明以及数据共享声明。"
examples_zh:
  - "投稿前帮我核对 NEJM 要求的伦理审批、知情同意和数据共享声明齐不齐"
  - "所有作者都要交 ICMJE 利益冲突表吗？帮我检查 NEJM 的伦理材料"
examples_ar:
  - "استخدم أخلاقيات NEJM لهذه المهمة"
  - "ساعدني في تطبيق أخلاقيات NEJM على مشروعي الحالي"
---

# Clinical Ethics & Integrity (nejm-ethics)

## When to trigger

- The Methods do not state IRB/ethics approval or how informed consent was obtained.
- ICMJE disclosure forms are not collected for every author.
- There is no data-sharing statement (required by ICMJE for clinical trials).
- Authorship, contributions, or the role of the funder are unstated or unclear.

## Human-subjects ethics

- [ ] **IRB / ethics committee approval** — named committee(s) and that approval was obtained before enrollment.
- [ ] **Informed consent** — obtained from participants (or legal surrogates); describe any waiver and its basis.
- [ ] **Declaration of Helsinki** — state the trial was conducted in accordance with it (and GCP for trials).
- [ ] **Special populations** — additional protections for children, incapacitated adults, emergency-consent settings.

## ICMJE conflict-of-interest disclosures

- Every author completes the **ICMJE disclosure form**; financial and non-financial conflicts are reported.
- The manuscript carries a **disclosure / competing-interests statement**; "ICMJE disclosure forms are available with the full text" is the typical NEJM phrasing.
- Disclose relationships even if the author judges them irrelevant — the editor decides relevance.

## Authorship and contributions (ICMJE criteria)

ICMJE authorship requires **all four**: (1) substantial contribution to design or data; (2) drafting or critical revision; (3) final approval; (4) **accountability** for the work. Everyone meeting them is listed; everyone listed meets them.

- Contributors who do not meet all four go in **Acknowledgments** (with permission).
- Disclose **medical writers** and their funding source.
- State the **corresponding author's** attestation of data integrity and analysis.

## Role of the funding source

- A **role-of-the-funding-source statement** is required: did the funder design the study, collect/analyze/interpret data, write the manuscript, or decide to submit?
- For industry-sponsored trials, state who had access to the data and who vouches for completeness and fidelity to the protocol.

## Data-sharing statement (ICMJE)

ICMJE requires a **data-sharing statement for clinical trials**. Specify:

- **What** individual-participant data (and supporting documents: protocol, SAP, analytic code) will be shared.
- **When** (e.g., after publication, with an end date or "indefinitely").
- **To whom and for what** (e.g., researchers with a methodologically sound proposal).
- **By what mechanism** (repository, request to a committee) and under what conditions (data-use agreement).
- "No data will be shared" is a permissible statement but must be explicit and justified.

## Patient privacy and other integrity items

- **De-identify** all data and images; remove PHI; obtain consent for any potentially identifying material (e.g., clinical photographs).
- **Trial protocol publication** — NEJM publishes the protocol and SAP with trials; ensure they are submission-ready (see `nejm-study-design`).
- Report **plagiarism/originality** status: the work is original and not under consideration elsewhere.
- Note any **preprint** posting and prior presentation.

## Statement placement map (draft each as a named block)

Draft each statement as a block with a fixed home, then verify all blocks survived formatting:

- **Methods — study conduct:** named IRB/ethics committee(s), consent method (or waiver basis), Helsinki + GCP conformance.
- **Methods — oversight (trials):** who designed the trial, analyzed the data, wrote the first draft, and who **vouches for data completeness and fidelity to the protocol**; the protocol and SAP accompany the article.
- **End matter:** disclosure statement ("ICMJE disclosure forms are available with the full text"), funding acknowledgment, data-sharing statement.

## Worked micro-example — data-sharing statement (before → after)

- Before (fails ICMJE): "Data are available from the corresponding author on reasonable request."
- After: "De-identified individual-participant data, with the protocol and statistical analysis plan, will be shared beginning 12 months after publication with researchers whose methodologically sound proposal is approved by the trial's data-access committee, under a signed data-use agreement."

The before answers none of the four ICMJE questions — what, when, to whom, by what mechanism.

## Output format

```
【IRB/ethics approval + consent】 stated? Helsinki/GCP cited? yes/no
【Placement】 conduct/oversight/end-matter blocks all present after formatting? yes/no
【ICMJE disclosures】 all authors' forms collected + statement drafted? yes/no
【Authorship】 all 4 ICMJE criteria met by each author? contributors acknowledged? yes/no
【Role of funding source】 statement present + data-access/vouching for trials? yes/no
【Data-sharing statement】 what/when/to-whom/how specified (ICMJE)? yes/no
【Privacy】 de-identified, PHI removed, consent for identifying material? yes/no
【Next】 nejm-abstract
```

## Anti-patterns

- **Do not** submit a trial without IRB approval and a consent description in the Methods.
- **Do not** omit the data-sharing statement — ICMJE requires it for clinical trials.
- **Do not** list honorary authors or omit qualifying contributors.
- **Do not** hide the funder's role, or who had full data access in a sponsored trial.
- **Do not** include identifiable patient information without explicit consent.
