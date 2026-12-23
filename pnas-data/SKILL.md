---
name: "pnas-data"
name_ar: "بيانات PNAS"
description: >-
  Use to build PNAS's Data Availability Statement and deposition plan — mandatory deposition of data in an approved repository at submission, accession numbers/DOIs, public + archived code, and materials sharing. "Available on request" is not sufficient for primary data.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - pnas
  - data
examples:
  - Use pnas data for this task
  - Help me apply pnas data to my current project
name_zh: "《Proceedings of the National Academy of Sciences》数据与代码可用性"
description_ar: "استخدمه لبناء بيان توفر البيانات وخطة الإيداع في PNAS — الإيداع الإلزامي للبيانات في مستودع معتمد عند الإرسال، وأرقام الانضمام/DOIs، والشيفرة العامة والمؤرشفة، ومشاركة المواد. «متاحة عند الطلب» لا تكفي للبيانات الأولية."
description_zh: "为 PNAS 论文撰写数据可用性声明和存储计划：投稿时必须把数据存入认可仓库并给出登录号或 DOI，代码需公开并归档，材料和试剂要有共享方案，不能只写“按要求提供”。"
examples_zh:
  - "帮我写 PNAS 的数据可用性声明，并把数据存储仓库和登录号规划好"
  - "审稿人说“数据可应要求提供”不够，帮我整理 PNAS 要求的数据和代码归档方案"
examples_ar:
  - "استخدم بيانات PNAS لهذه المهمة"
  - "ساعدني في تطبيق بيانات PNAS على مشروعي الحالي"
---

# Data & Code Availability (pnas-data)

## When to trigger

- There is no **Data Availability Statement**, or it says "available on request".
- Sequences/structures/datasets are not deposited or have no accession numbers.
- Custom analysis code is not in a public, archived repository.
- Unique reagents/strains/cell lines have no sharing plan.

## PNAS's standard (the bar)

PNAS requires a **Data Availability Statement** in every research article, and that the **data and materials needed to support the conclusions be deposited and available at the time of submission/publication**. For data types with an established public repository, **deposition is required**, and the **accession numbers/DOIs go in the Data Availability Statement**. **"Available upon request" is not sufficient for the primary data** underlying the figures and conclusions.

## Deposit in approved repositories (with accessions)

| Data type                          | Deposit in (examples)                      |
|------------------------------------|--------------------------------------------|
| Nucleotide / genome sequences      | GenBank / ENA / DDBJ                        |
| High-throughput sequencing         | GEO / SRA / ArrayExpress                    |
| Protein/macromolecular structures  | PDB; maps → EMDB                            |
| Proteomics                         | PRIDE / ProteomeXchange                     |
| Crystallographic data              | CCDC / CSD                                  |
| Generic datasets                   | Dryad / Zenodo / Figshare / OSF            |
| Code                               | GitHub/GitLab **+ archived** to Zenodo (DOI) |

- Obtain **accession numbers / DOIs before/at submission**; cite them in the Data Availability Statement and Materials and Methods.
- Code that produces the results must be **public and archived** (a versioned release with a citable DOI; a bare GitHub link is not durable).

## Data Availability Statement (template)

> *All study data are included in the article and/or SI Appendix. [Sequencing data have been deposited in GEO (accession GSEXXXXXX).] [Structures have been deposited in the PDB (XXXX).] [Analysis code has been deposited in Zenodo (DOI: 10.5281/zenodo.XXXXXXX).] [Previously published data used in this work are available at …] [Restricted data (e.g., human-subjects data) are available under … from … subject to …]*

Avoid bare "data available on request" for primary data; restricted human/clinical data must state the access procedure and the controlling body.

## Where the statement and the data live

- The **Data Availability Statement** is a required element of the article (near the end, before/with the references — confirm placement in current guidelines).
- Datasets too large for a figure but central to the conclusions can go in **SI Appendix** or, if very large, in an external repository cited by accession/DOI — not "available on request."
- Reference the deposited data in **both** the Data Availability Statement **and** the Materials and Methods, so a reader following the methods can reach the data.

## Materials & reagents

- Unique materials (plasmids, cell lines, strains, antibodies) should be available, e.g., via Addgene/repositories or under an MTA; state how.
- Identify key reagents with RRIDs where available.

## Ethics & compliance (as applicable)

- Human-subjects: IRB/ethics approval + informed consent statement.
- Animal work: IACUC/animal-ethics approval and guideline compliance.
- Field/biodiversity: permits and the Nagoya Protocol where relevant.
- Dual-use / biosafety: flag if applicable.

## Output format

```
【Data deposited】 type → repository → accession/DOI (list each) | gaps
【Code public + archived DOI】 yes/no (link + DOI)
【Data Availability Statement】 drafted? compliant (no "on request" for primary data)?
【Materials sharing】 plan for unique reagents (Addgene/MTA)
【Ethics approvals】 IRB / IACUC / permits present where needed?
【Next】 pnas-significance
```

## Anti-patterns

- **Do not** write "data available on request" for the primary data behind the figures.
- **Do not** link only to a personal/lab website (not durable) — use an archival repository with a DOI.
- **Do not** forget to make code public and versioned; reviewers may try to run it.
- **Do not** submit without accession numbers in hand for deposited data.
