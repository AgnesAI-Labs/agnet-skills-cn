---
name: "cc-study-design"
name_ar: "تصميم دراسة Cancer Cell"
description: >-
  Use when designing or auditing the experimental plan for a Cancer Cell (Cell Press) study — orthogonal validation across in vitro, in vivo, and human tumor systems, with controls, replicates, power, randomization, and blinding. It plans design; it does not run statistics or write figures.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - cc
  - study
  - design
examples:
  - Use cc study design for this task
  - Help me apply cc study design to my current project
name_zh: "《Cancer Cell》实验设计"
description_ar: "تُستخدم عند تصميم أو تدقيق الخطة التجريبية لدراسة Cancer Cell (Cell Press) — تحقق متعامد عبر أنظمة in vitro وin vivo وأورام بشرية، مع ضوابط وتكرارات وقوة وعشوائية وتعمية. يخطط التصميم؛ ولا ينفذ الإحصاءات أو يكتب الرسوم."
description_zh: "设计或审查 Cancer Cell 研究的实验方案，要求在体外、体内和人体肿瘤系统中进行正交验证，并处理对照、重复、样本量、随机化和盲法。"
examples_zh:
  - "我的机制只在细胞系验证，Cancer Cell 审稿人会要哪些体内和人体验证？"
  - "帮我审查 Cancer Cell 实验设计的对照、重复和盲法安排"
examples_ar:
  - "استخدم تصميم دراسة Cancer Cell لهذه المهمة"
  - "ساعدني في تطبيق تصميم دراسة Cancer Cell على مشروعي الحالي"
---

# Experimental Design (cc-study-design)

## When to trigger

- The mechanism rests on a single system (e.g., cell lines only)
- Reviewers will ask "is this true in vivo?" or "does it hold in patients?"
- Controls, replicates, or sample-size logic are unclear
- Planning mouse / PDX / organoid experiments and unsure about rigor elements

## Orthogonal validation ladder

Cancer Cell expects a mechanism corroborated across **independent, complementary systems**. Build the strongest ladder the biology allows:

| Layer | Systems | Role |
|-------|---------|------|
| In vitro | Cell lines (multiple, authenticated), primary cells, co-cultures, biochemistry | Establish mechanism, gain/loss-of-function, epistasis |
| Functional genetics | CRISPR KO/KI, shRNA/siRNA with rescue, point mutants, degrons | Causality and specificity |
| In vivo | GEMM, syngeneic, xenograft, **PDX**, orthotopic, metastasis models | Mechanism operates in a tumor in an organism |
| 3D / ex vivo | Tumor **organoids**, patient-derived organoids, slice cultures, spheroids | Bridge to human, drug response |
| Human | Patient tumor samples, TMAs, scRNA-seq, public cohorts (TCGA), outcome data | Translational anchor / clinical relevance |

A Cancer Cell paper typically spans in vitro + in vivo + a human anchor. Decide early which layers carry the **causal** claim and which provide corroboration.

## Controls (the parts reviewers attack)

- **Genetic perturbation:** include rescue / add-back; use ≥2 independent sgRNAs or shRNAs (or rule out off-target); non-targeting / scramble control matched to delivery.
- **Pharmacology:** vehicle control, dose-response, on-target genetic phenocopy, and where possible a resistant mutant or analog.
- **In vivo:** isotype/vehicle controls, littermate or co-housed controls for GEMMs, tumor-volume and endpoint pre-defined.
- **Antibody / staining:** isotype, KO/KD-validated, single-stain compensation for flow.

## Replicates: biological vs technical

- **Biological replicates** = independent biological units (separate mice, independent cell passages/cultures, distinct patients). These define `n`.
- **Technical replicates** (duplicate wells, repeat measurements) reduce measurement noise but **do not** increase `n`.
- Report both clearly; never inflate `n` with technical replicates (see `cc-statistics`).

## Sample size, randomization, blinding (especially animals)

- **Power / sample size:** justify mouse `n` (effect size + variance from pilot or literature); state the basis even if informal.
- **Randomization:** allocate animals to arms randomly (e.g., when tumors reach a set volume), not by cage convenience.
- **Blinding:** blind outcome assessment (tumor measurement, histology scoring, imaging quantification) wherever feasible.
- **Inclusion/exclusion:** pre-define humane endpoints and exclusion criteria; report all animals/samples and any exclusions.

## Human-sample design

- Define cohort, inclusion/exclusion, and how samples link to outcomes.
- Power survival / association analyses; pre-specify primary comparison.
- Note IRB/consent (route to `cc-ethics-registration`).

## Checklist

- [ ] Mechanism validated across ≥2 orthogonal systems; causal layer identified
- [ ] In vivo evidence present (GEMM / xenograft / PDX / orthotopic) where claims require it
- [ ] Genetic perturbations include rescue and ≥2 independent reagents
- [ ] Matched controls defined for every perturbation and treatment
- [ ] Biological vs technical replicates distinguished; `n` = biological units
- [ ] Animal sample size justified; randomization and blinding specified
- [ ] Inclusion/exclusion criteria and humane endpoints pre-defined
- [ ] Human-sample cohort and primary comparison pre-specified

## Anti-patterns

- Conclusions from a single cell line or a single system
- shRNA/CRISPR phenotype with no rescue (off-target not excluded)
- "n=3" that is three wells of one experiment (pseudo-replication)
- Mouse experiments with no randomization, no blinding, no power basis
- Therapeutic efficacy claimed without an in vivo tumor model
- Selecting samples post hoc to fit the hypothesis

## Output format

```
【Causal claim layer】in vitro / in vivo / human
【Orthogonal systems planned】...
【Controls per perturbation】rescue + 2 reagents? vehicle/isotype?
【Replicates】biological n = ... ; technical handled separately
【Animal rigor】power basis / randomization / blinding / endpoints
【Human anchor】cohort + primary comparison
【Gaps to close before submission】...
【Next step】cc-reporting-standards (rigor reporting) or cc-statistics
```
