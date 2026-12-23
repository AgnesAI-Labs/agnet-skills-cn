---
name: "aistats-reproducibility"
name_ar: "قابلية التكرار AISTATS"
description: >-
  Use when strengthening AISTATS reproducibility evidence, including the official reproducibility checklist, statistical assumptions, proofs, datasets, hyperparameters, random seeds, compute, uncertainty estimates, baselines, code/data release statements, and checklist-to-claim consistency audits.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aistats
  - reproducibility
examples:
  - Use aistats reproducibility for this task
  - Help me apply aistats reproducibility to my current project
name_zh: "AISTATS 可复现性"
description_ar: "يُستخدم عند تعزيز أدلة قابلية التكرار في AISTATS، بما في ذلك قائمة الفحص الرسمية لقابلية التكرار، والافتراضات الإحصائية، والبراهين، ومجموعات البيانات، والمعاملات الفائقة، والبذور العشوائية، والحوسبة، وتقديرات عدم اليقين، وخطوط الأساس، وبيانات إصدار الشيفرة/البيانات، وتدقيقات اتساق القائمة مع الادعاءات."
description_zh: "强化 AISTATS 可复现性证据：完成官方可复现性清单并核对统计假设、证明、数据集、超参数、随机种子、算力和不确定性报告，确保代码数据声明与实际主张一致。"
examples_zh:
  - "帮我逐项填写 AISTATS 的可复现性清单并核对它和论文主张是否一致"
  - "论文里的每个定理和实验该在附录哪里找到支持证据？帮我做一张证据映射表"
examples_ar:
  - "استخدم قابلية التكرار AISTATS لهذه المهمة"
  - "ساعدني في تطبيق قابلية التكرار AISTATS على مشروعي الحالي"
---

# AISTATS Reproducibility

Use this before submission and again before camera-ready. Reopen the current CFP and
OpenReview forms to confirm whether a reproducibility checklist is required.

## Evidence map

- Map each theorem, algorithmic claim, simulation claim, and empirical claim to a verifiable
  location in the paper, appendix, supplement, or artifact package.
- For theory, state assumptions, proof dependencies, convergence conditions, constants, and
  failure modes clearly enough for statistical readers.
- For experiments, report datasets, splits, preprocessing, evaluation metrics, baselines,
  hyperparameter ranges, final selected settings, seeds, repeated runs, compute, and runtime.
- For small performance differences, add uncertainty estimates: standard errors, confidence
  intervals, paired tests, bootstrap intervals, or repeated trials as appropriate.
- Explain missing code/data honestly and describe how a reader could reproduce the analysis
  in principle.
- Keep the checklist consistent with the manuscript; contradictions between checklist and
  paper are review-risk multipliers.

## Checklist-to-claim audit table

| Checklist item | Pure-theory answer | Theory-plus-experiments answer |
|---|---|---|
| Code availability | NA only if there is literally no computation | Anonymous archive, or an honest stated reason |
| Assumptions stated | Every theorem lists its conditions inline | Plus a note on which experiments satisfy them |
| Error bars | NA for deterministic results | Required for every stochastic figure and table |
| Compute resources | NA | Hardware, runtime, and total number of runs |

Marking NA on an item the paper actually triggers is a recognizable AISTATS red flag,
because reviewers cross-check checklist answers against the PDF and read contradictions as
carelessness about the rest of the paper.

## Vignette: a rates-plus-simulation paper

Consider a submission proving posterior contraction rates for a Bayesian nonparametric model,
validated by MCMC simulation. Its reproducibility spine: prior hyperparameters and their
selection rule, chain length, burn-in, convergence diagnostics, replication seeds, and a
statement of which contraction-theorem conditions the simulated model satisfies — plus one
honest sentence about the condition it does not.

## Degrees of reproducibility

- Turnkey: one command regenerates each figure from logged seeds.
- Scripted: scripts exist but require documented manual steps or external data access.
- Descriptive: prose detailed enough that a competent reader could rebuild the pipeline.

For AISTATS, simulations should be turnkey because statistician reviewers actually rerun
them; large real-data pipelines may stay scripted with deviations documented. Stating the
achieved level honestly beats overpromising turnkey behavior that fails on a clean machine.

## Output format

```text
[Claim inventory] <claim -> evidence location>
[Checklist status] complete / inconsistent / missing
[Statistical reproducibility gaps] <assumptions/seeds/uncertainty/hyperparameters/compute>
[Paper fixes] <must appear in main PDF>
[Supplement fixes] <appendix or artifact additions>
```
