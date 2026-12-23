---
name: "icde-reproducibility"
name_ar: "قابلية استنساخ ICDE"
description: >-
  Use when strengthening reproducibility evidence for an IEEE ICDE data-engineering paper: pinning hardware, storage devices, software versions, datasets and workload generators, seeds, and variance protocol; ensuring baseline-tuning fairness; tracing figures to raw logs; and packaging supplemental material whose availability ICDE scores.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - icde
  - reproducibility
examples:
  - Use icde reproducibility for this task
  - Help me apply icde reproducibility to my current project
name_zh: "ICDE 可复现性"
description_ar: "استخدمه عند تقوية أدلة قابلية الاستنساخ لورقة هندسة بيانات في IEEE ICDE: تثبيت العتاد وأجهزة التخزين وإصدارات البرمجيات ومجموعات البيانات ومولّدات أحمال العمل والبذور وبروتوكول التباين؛ وضمان نزاهة ضبط خطوط الأساس؛ وتتبع الأشكال إلى السجلات الخام؛ وتعبئة مواد تكميلية يُقيّم ICDE توفرها."
description_zh: "强化 IEEE ICDE 数据工程论文的可复现证据：固定硬件、存储设备、软件版本、数据集与工作负载生成器、随机种子和方差协议，保证基线调优公平，把图表追溯到原始日志，并打包成 ICDE 会评分的补充材料。"
examples_zh:
  - "ICDE 审稿人问到我的环境配置，帮我把 CPU、NVMe、内核和数据库版本整理清楚"
  - "帮我把论文里的性能图追溯到实验日志，做成可复现的补充材料"
examples_ar:
  - "استخدم قابلية استنساخ ICDE لهذه المهمة"
  - "ساعدني في تطبيق قابلية استنساخ ICDE على مشروعي الحالي"
---

# ICDE Reproducibility

Use this before submission and again before camera-ready. ICDE authors are expected to submit
supplemental material, and its availability is weighed in the evaluation — so reproducibility
is not optional polish, it is scored evidence.

## Evidence map

- Map each performance claim to a **verifiable location**: a figure regenerated from logged
  runs, a workload script, or a documented measurement in the supplement.
- **Pin the environment**: CPU, memory, storage device (the NVMe/SSD/HDD distinction changes
  results), OS and kernel, database/library versions, compiler flags, and any cluster topology.
- **Pin the data**: dataset provenance, construction steps, scale factors, and for synthetic
  data the **generator with its seeds** — a workload nobody can regenerate is not reproducible.
- **Pin the variance protocol**: how many runs, warm-up handling, how outliers are treated, and
  whether reported bars are standard deviations, confidence intervals, or percentiles.
- **Document baseline tuning**: the configuration and tuning budget given to each competitor.
  Reproducibility here means a reader can re-run the *fair* comparison, not just your system.
- **Trace figures to raw data**: emit tables and plots from logged results so the PDF numbers
  and the supplement cannot drift apart.

## Systems-reproducibility audit table

| Dimension | Weak answer | ICDE-ready answer |
|---|---|---|
| Hardware | "a modern server" | Exact CPU, RAM, storage device model, and topology |
| Data | "a large dataset" | Named dataset or a seeded generator with scale factors |
| Variance | one median number | N runs with declared spread and warm-up policy |
| Baselines | "we compared to X" | X's config and tuning budget, re-runnable |
| Figures | hand-entered numbers | Plots emitted from logged runs by a script |

## Degrees of reproducibility

- **Turnkey:** `run_all.sh` regenerates every figure from logged seeds on a documented machine;
  `run_small.sh` gives a fast subset for a reviewer with limited hardware.
- **Scripted:** scripts exist but need documented manual steps or restricted-data access.
- **Descriptive:** prose detailed enough that a competent engineer could rebuild the pipeline.

For ICDE, aim for **turnkey on the synthetic experiments** — a reviewer will re-run a generator
far sooner than they will provision a cluster — and **scripted** for large real-data or
proprietary-hardware runs, with deviations documented. State the level you actually achieved;
overpromising turnkey behavior that fails on a clean machine is worse than an honest "scripted."

## Vignette: a throughput-plus-latency paper

A submission claims higher ingestion at bounded read-latency cost. Its reproducibility spine:
the storage device and queue-depth settings, the workload generator with append-to-scan
parameters and seeds, the run count and percentile policy for the latency tails, the baseline
LSM's compaction configuration, and a `run_small.sh` that reproduces the headline crossover on
a single machine in minutes — plus one honest sentence on any result that needs the full
cluster.

## Single-blind note

- ICDE supplemental material need **not** be anonymized — names may stay on the repository and
  in commit history. Spend the saved effort on making the package actually run, not on scrubbing
  identity a double-blind venue would demand.

## Output format

```text
[Claim inventory] <claim -> evidence location>
[Environment pinned] complete / partial / missing <what>
[Variance protocol] <runs / spread type / warm-up>
[Baseline fairness] <tuning budgets documented? y/n>
[Reproduction level] turnkey / scripted / descriptive
[Fixes before submission] <ordered list>
```
