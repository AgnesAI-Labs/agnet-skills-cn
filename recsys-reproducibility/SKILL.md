---
name: "recsys-reproducibility"
name_ar: "قابلية تكرار RecSys"
description: >-
  Use when strengthening the reproducibility of an ACM RecSys paper or preparing a RecSys Reproducibility Track submission — pinning dataset versions and splits, tuning baselines under an equal budget, reporting seeds and variance, avoiding sampled-metric distortion, and structuring a reproduction study with honest divergence analysis.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - recsys
  - reproducibility
examples:
  - Use recsys reproducibility for this task
  - Help me apply recsys reproducibility to my current project
name_zh: "ACM RecSys 可复现性"
description_ar: "استخدمه عند تعزيز قابلية تكرار ورقة ACM RecSys أو تحضير تقديم لمسار RecSys Reproducibility — تثبيت إصدارات مجموعات البيانات والتقسيمات، وضبط خطوط الأساس بميزانية متساوية، والإبلاغ عن البدايات العشوائية والتباين، وتجنب تشويه المقاييس المُعيّنة، وبناء دراسة إعادة إنتاج مع تحليل صادق للتباينات."
description_zh: "提升 ACM RecSys 论文可复现性或准备其 Reproducibility Track 投稿：锁定数据集版本与划分、在等预算下调优基线、报告随机种子和方差、避免采样指标失真，并帮助按“复现、反驳或重新界定”的思路组织复现研究及诚实的分歧分析。"
examples_zh:
  - "我想投 RecSys Reproducibility Track，帮我规划复现研究的设计和分歧分析"
  - "审稿人怀疑我的 MovieLens 结果可复现，帮我检查数据版本、划分和随机种子"
examples_ar:
  - "استخدم قابلية تكرار RecSys لهذه المهمة"
  - "ساعدني في تطبيق قابلية تكرار RecSys على مشروعي الحالي"
---

# RecSys Reproducibility

Reproducibility is unusually load-bearing at RecSys for two reasons. First, the venue runs a
dedicated **Reproducibility Track** for papers that repeat, refute, or re-scope prior results and
for datasets and frameworks that enable future reproduction. Second, the field's own literature
documented how often reported recommender gains fail to survive a fair re-evaluation, so reviewers
of *regular* papers read reproducibility signals as a proxy for whether the gains are real.

## Why recommender results drift: the usual suspects

| Drift source | Typical symptom | Pin it by |
|---|---|---|
| Dataset version / filtering | "MovieLens" numbers differ across papers | Exact version id, k-core filter, and checksums |
| Split protocol | Session results inflated | Temporal or leave-one-last split, not random; document it |
| Baseline tuning asymmetry | Neural method "beats" everything | Equal search budget per system, grid and selected config logged |
| Sampled vs full-ranking metrics | Recall/nDCG off by a lot | Rank over the full item set, or state sampling and cutoff |
| Seeds and nondeterminism | ±0.005 nDCG run to run | Multiple seeds; report mean ± sd, not the best run |
| Metric implementation | nDCG differs at the 3rd decimal | One canonical scorer with cutoff and tie-handling recorded |
| Off-policy propensities | Counterfactual estimate irreproducible | Release logged propensities and the estimator variant (IPS/SNIPS/DR) |

A reproducibility-strong RecSys paper closes each row with an artifact, not a promise: the config
file *is* the documentation.

## Minimum reporting block for any empirical RecSys paper

Put this in the paper (it fits in ~0.3 page and pre-empts three review objections):

- Datasets with versions and filtering; train/validation/test usage; the **split protocol**.
- Tuning protocol: search space, budget, selection metric, validation split — **symmetric across
  systems, baselines included**.
- Metrics: which ones, the cutoff, and whether ranking is over the full item catalog or a sampled
  candidate set.
- Seeds: how many, and whether tables show mean, sd, and a significance test on close results.
- For any deployment or off-policy claim: the estimator, its assumption, and the logged
  propensities.

## The Reproducibility Track specifically

A reproduction paper is first-class work here, not a lesser contribution.

```text
[reproduction scope]  which prior papers, which claims, which datasets
[matched setup]       identical splits, metrics, and — critically — equal tuning budget
[divergence report]   where results reproduce, where they do not, and the diagnosed cause
[new context]         a new domain, dataset, or baseline that tests generality
[artifact]            a runnable pipeline others can extend
```

Honest divergence is the contribution: "we could not reproduce claim X under matched tuning, and
here is why" is publishable when the diagnosis is rigorous.

## Vignette: a session-model reproduction

Consider reproducing three published session recommenders. Its reproducibility spine: the exact
dataset versions and k-core filter, a temporal split shared across all systems, an equal tuning
budget so no method is advantaged by search, full-ranking metrics at a fixed cutoff, five seeds
with mean ± sd, and one honest paragraph on the one result that did not reproduce and the
preprocessing difference that explains it.

## Degrees of reproducibility

- Turnkey: one command regenerates each ranking table from logged seeds.
- Scripted: scripts exist but need documented manual steps or an external dataset download.
- Descriptive: prose detailed enough that a competent reader could rebuild the pipeline.

For RecSys, the offline pipeline should be turnkey because reviewers actually re-run it; a
production A/B result may stay descriptive with the deviation documented. State the achieved level
honestly rather than overpromising a turnkey build that fails on a clean machine.

## Output format

```text
[Claim inventory] <claim -> evidence location>
[Reproducibility status] strong / partial / weak
[Drift risks] <dataset version / split / baseline tuning / sampled metrics / seeds / propensities>
[Paper fixes] <must appear in main PDF>
[Repository fixes] <anonymous-repo additions>
```
