---
name: "rfs-internet-appendix"
name_ar: "الملحق الإلكتروني لـ RFS"
description: >-
  Use when deciding what belongs in the journal-hosted Internet Appendix vs. the main paper for a The Review of Financial Studies (RFS) manuscript, and how to structure it. Organizes supplementary material; does NOT generate the robustness content itself.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - rfs
  - internet
  - appendix
examples:
  - Use rfs internet appendix for this task
  - Help me apply rfs internet appendix to my current project
name_zh: "《The Review of Financial Studies》网络附录"
description_ar: "استخدمه عند تقرير ما ينتمي إلى الملحق الإلكتروني (Internet Appendix) المستضاف من الدورية مقابل الورقة الرئيسية في مخطوطة لمجلة The Review of Financial Studies (RFS)، وكيفية تنظيمه. ينظم المواد التكميلية؛ ولا يولّد محتوى المتانة نفسه."
description_zh: "规划《The Review of Financial Studies》（RFS）期刊托管的 Internet Appendix：判断哪些辅助表、证明、数据构建细节和额外稳健性该放附录而非正文，并搭好附录结构。"
examples_zh:
  - "帮我决定 RFS 稿子里哪些稳健性表该放进 Internet Appendix"
  - "RFS 的 Internet Appendix 该怎么组织章节和索引？"
examples_ar:
  - "استخدم الملحق الإلكتروني لـ RFS لهذه المهمة"
  - "ساعدني في تطبيق الملحق الإلكتروني لـ RFS على مشروعي الحالي"
---

# Internet Appendix (rfs-internet-appendix)

## When to trigger

- The main paper is bloated with secondary tables, proofs, or derivations
- Referees will want 15–25 additional checks that cannot fit in the main text
- You have proofs, data-construction detail, or extra robustness to house
- You are unsure what RFS expects in the supplementary file vs. the article

## What the Internet Appendix is at RFS

RFS hosts an **Internet Appendix (IA)** alongside the published article. It is the standard home for material that supports the paper but would crowd the main text. Treat it as part of the submission, refereed alongside the manuscript — not a dumping ground.

Two RFS facts shape what goes here:
- **Code-release is mandatory.** RFS requires authors to **publicly release all code** underlying a published paper as a condition of publication. The **Code and Data Sharing Policy** (applies to papers conditionally accepted on/after **1 October 2025**) requires a full replication **package — data (or documented non-public data plus pseudo data), code, README with a Data Availability Statement, and a license** — which the **RFS Data Editors** verify by reproducing the key tables and figures before final acceptance; the package is published in the RFS Dataverse. Any withholding/exemption must be requested at submission. Plan the replication package from the start — do not treat it as a post-acceptance chore. This is a harder rule than the softer "available on request" norms at some journals.
- **Registered Reports change the IA's role.** RFS was the first finance/economics journal to run **Registered Reports** (pre-results review). For a Registered Report, the Stage 1 protocol — design, sample, pre-specified tests — is the locked commitment; the IA then documents adherence and any deviations rather than housing a post-hoc specification search.

### What belongs in the main paper
- The identification strategy and its core diagnostics.
- The 1–3 main results with economic magnitudes.
- The single most convincing robustness check for each main result.
- Enough to let a reader judge the contribution without the IA.

### What belongs in the Internet Appendix
- **Full robustness battery** (alternative specs, measures, subsamples, clustering) referenced from the main text.
- **Proofs and full derivations** for any model; the main text carries intuition and the key proposition.
- **Data construction details**: variable definitions, merge logic, filters, source documentation.
- **Additional figures / event-study plots** for secondary outcomes.
- **Extended tables** that are too large for the page.
- **Replication notes**: the data-and-code availability statement plus the structure of the public code release that RFS requires as a condition of publication.

### Cross-referencing discipline
- Every IA table/figure is referenced by number from the main text ("see Internet Appendix Table IA.3").
- IA numbering uses an "IA" prefix to avoid confusion with main exhibits.
- The IA is self-contained: its own brief intro, consistent notation with the paper.

### What does NOT belong in the IA
- A result the paper's conclusion depends on — if a referee must read it to be convinced, it is a main result.
- Material that contradicts the main paper without reconciliation.
- A graveyard of failed specifications presented without interpretation.

### Practical workflow
1. After `rfs-robustness`, tag each table/figure as "main" or "IA".
2. Keep the single most convincing robustness check per result in the main text; send the rest to the IA.
3. Insert the IA cross-reference in the main text at the point the check supports.
4. Re-read the main paper alone and confirm the contribution still lands without the IA.

## Checklist

- [ ] Main paper stands alone: contribution judgeable without opening the IA
- [ ] Full robustness battery lives in the IA, each item referenced from the text
- [ ] Proofs/derivations in the IA; intuition + key result in the main text
- [ ] Data-construction and variable-definition detail documented in the IA
- [ ] IA tables/figures use an IA prefix and are cross-referenced by number
- [ ] Replication package (data, code, README, license) planned for the RFS Data Editors, or a withholding/exemption requested at submission
- [ ] IA notation and variable names match the main paper exactly

## Anti-patterns

- Burying a result the paper depends on in the IA where referees may miss it.
- An IA with no cross-references from the main text (orphan tables).
- Inconsistent variable names or notation between paper and IA.
- Planning to keep code private — RFS makes public code release a condition of publication.
- Using the IA to hide weak results instead of addressing them.

## Output format

```
【Main paper keeps】[identification, main results, top robustness each]
【IA holds】[full robustness, proofs, data construction, extra figures]
【Cross-refs】every IA item referenced from text? yes/no
【Code release】public package planned (RFS condition) or exception requested? yes/no
【Next step】rfs-writing-style
```
