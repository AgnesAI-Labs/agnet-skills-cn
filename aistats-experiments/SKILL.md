---
name: "aistats-experiments"
name_ar: "تجارب AISTATS"
description: >-
  Use when designing or auditing AISTATS experiments, simulations, baselines, statistical tests, uncertainty estimates, ablations, random seeds, hyperparameters, compute, dataset handling, and claim-to-evidence fit, with emphasis on experiments that validate theorems rather than chase leaderboards.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aistats
  - experiments
examples:
  - Use aistats experiments for this task
  - Help me apply aistats experiments to my current project
name_zh: "AISTATS 实验设计"
description_ar: "يُستخدم عند تصميم أو تدقيق تجارب AISTATS والمحاكاة وخطوط الأساس والاختبارات الإحصائية وتقديرات عدم اليقين والاستئصال والبذور العشوائية والمعاملات الفائقة والحوسبة والتعامل مع مجموعات البيانات وملاءمة الادعاءات بالأدلة، مع التركيز على التجارب التي تتحقق من المبرهنات لا على ملاحقة لوحات الصدارة."
description_zh: "设计或审计 AISTATS 论文的实验、模拟、基线、统计检验、不确定性估计、消融、随机种子、超参数和算力报告，强调实验用来验证定理与统计假设，而不是追逐排行榜。"
examples_zh:
  - "帮我把 AISTATS 论文的仿真实验补上重复运行、标准误和配对检验"
  - "审稿人说实验只追 SOTA 没验证定理，我该怎么重构消融和基线？"
examples_ar:
  - "استخدم تجارب AISTATS لهذه المهمة"
  - "ساعدني في تطبيق تجارب AISTATS على مشروعي الحالي"
---

# AISTATS Experiments

Use this before submission when the empirical or simulation story is not yet locked.

## Experiment audit

- Map each empirical claim to a table, figure, simulation, ablation, or robustness check.
- Include baselines that represent both ML practice and relevant statistical methods.
- Separate synthetic simulations that validate assumptions from real-data experiments that
  show practical relevance.
- Report uncertainty for stochastic results: repeated runs, standard errors, confidence
  intervals, paired tests, or bootstrap intervals when appropriate.
- Report dataset splits, preprocessing, metrics, hyperparameter search ranges, final chosen
  settings, selection criteria, random seeds, hardware, software versions, and runtime.
- Add ablations for the mechanism, not just cosmetic variants.
- Audit for leakage, selection bias, multiple-comparison issues, and mismatch between
  theoretical assumptions and empirical setup.

## What experiments are for at this venue

- AISTATS experiments exist to validate theory, not to win leaderboards. One focused
  simulation confirming a predicted rate outweighs five extra benchmark datasets.
- The strongest design triad: a synthetic study where assumptions hold exactly, a study where
  they are deliberately violated, and a real-data study showing practical behavior.
- Reviewers, frequently statisticians, check whether the empirical regime — sample size,
  dimension, noise level — matches the asymptotic regime of the theorems. A bound proven as
  n grows but tested only at n = 500 invites the question of relevance.

## Theory-validation design table

| Theoretical claim | Matching experiment | Reject pattern avoided |
|---|---|---|
| Convergence rate in n | Log-log error versus n with fitted slope | "Rates asserted but never plotted" |
| Confidence-interval coverage | Empirical coverage across many replications | "Nominal 95 percent never verified" |
| Regret bound | Cumulative regret versus horizon, with the bound curve overlaid | "Bound and trajectory never compared" |
| Robustness to misspecification | Violation-severity sweep | "Guarantees hold under assumptions the experiments quietly break" |

## Vignette: a kernel conditional independence test

Suppose the paper proves finite-sample type-I error control under a boundedness assumption.
The matching plan: simulate under the null at several sample sizes to verify size, sweep
dependence strength for power curves, then inject heavy-tailed noise that breaks boundedness
to map degradation — every panel tied to a numbered theorem or remark.

## Statistical reporting floor

- Replication counts and seeds for every stochastic figure; captions must say whether bars
  are standard errors, confidence intervals, or quantiles.
- Report the compute actually consumed rather than vague feasibility language.

## Output format

```text
[Experiment readiness] strong / adequate / weak
[Claim -> evidence map] <claim: table/figure/simulation>
[Missing statistical evidence] <uncertainty/test/seed/baseline>
[Reproducibility gaps] <hyperparameters/compute/data/code>
[Decision-critical next run] <one experiment or simulation>
```
