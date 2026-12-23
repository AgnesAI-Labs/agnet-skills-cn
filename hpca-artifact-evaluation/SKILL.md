---
name: "hpca-artifact-evaluation"
name_ar: "تقييم مواد HPCA"
description: >-
  Use when packaging an HPCA artifact for the voluntary post-acceptance evaluation on the separate AE HotCRP: scoping reproducibility tiers, preparing simulator- and silicon-heavy workflows for cold-start evaluators, budgeting their wall-clock time, and earning IEEE reproducibility badges.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - hpca
  - artifact
  - evaluation
examples:
  - Use hpca artifact evaluation for this task
  - Help me apply hpca artifact evaluation to my current project
name_zh: "HPCA 产物评估"
description_ar: "استخدمه عند تعبئة مواد HPCA للتقييم الطوعي بعد القبول على HotCRP منفصل لـ AE: تحديد نطاقات قابلية الاستنساخ، وتجهيز سير عمل كثيف المحاكي والعتاد لمقيّمي البدء البارد، ووضع ميزانية لوقتهم الفعلي، ونيل شارات قابلية الاستنساخ من IEEE."
description_zh: "为 HPCA 录用论文打包自愿参与的录用后产物评估材料，在独立的 AE HotCRP 上申报可复现层级，准备模拟器与真实芯片实验流程供冷启动评估者复现，合理安排评估耗时并争取 IEEE 可复现徽章。"
examples_zh:
  - "HPCA 论文录用了，帮我规划 artifact evaluation 的复现层级和需要打包的模拟器材料"
  - "评估者没接触过我们的 gem5 环境，怎么打包镜像和说明才能拿到 IEEE 徽章？"
examples_ar:
  - "استخدم تقييم مواد HPCA لهذه المهمة"
  - "ساعدني في تطبيق تقييم مواد HPCA على مشروعي الحالي"
---

# HPCA Artifact Evaluation

Use this to prepare an HPCA artifact for the badge round. HPCA's artifact evaluation
is **voluntary, post-acceptance, and run on a separate HotCRP**
(`hpca<year>ae.hotcrp.com`) under **IEEE reproducibility badging** — not the ACM
Artifact Review and Badging policy the ACM-touched siblings use. Package for the IEEE
pipeline and for an evaluator who has never seen your infrastructure.

## Scope the reproducibility tiers

Not every claim can be reproduced cheaply. Decide, per headline result, what an
evaluator can realistically achieve and say so:

- **Full reproduction** — the evaluator regenerates the headline numbers from source.
  The strongest badge target; reserve it for results whose pipeline you can shrink to
  fit an evaluator's budget.
- **Regeneration from logs** — the evaluator rebuilds figures from provided raw
  output when a full run is too long or needs licensed workloads.
- **Inspection** — the evaluator confirms the code implements the mechanism when
  hardware or license constraints block execution.

State each result's tier in the artifact README so evaluators are not surprised.

## Package for a cold-start evaluator

The evaluator has no license to your workloads, no copy of your machine, and a fixed
time budget. Design for that:

| Obstacle | What to ship |
|---|---|
| No workload license | Recipe + checksums, plus one free workload that runs the full pipeline |
| No access to your machine | Container/script that builds on a clean host; pinned dependencies |
| Long simulations | Reduced-input variants of the headline runs, with measured runtimes |
| Silicon-only results | Captured machine-state logs + an inspection path when re-running is impossible |
| Unclear entry point | A top-level `run.sh` that reproduces one headline figure end to end |

## Budget the evaluator's wall-clock

An artifact that "reproduces everything" in three days of compute will not be fully
reproduced. Provide reduced-input variants of the headline experiments with **stated
per-step runtimes**, so an evaluator can plan and finish inside the AE window. Put the
expensive full runs behind a clearly labeled optional path.

## Mirror ↔ release

The anonymized artifact mirror used during review becomes the de-anonymized public
release at the badge round. De-anonymize deliberately: restore author names, add the
real repository, and check that nothing was left blinded that should now be open —
and nothing personal was left in that should not.

## Packaging pass

```text
1. Per-result tier declared (full / regeneration / inspection)
2. Cold-start build works on a clean host (container or script, pinned deps)
3. One free workload exercises the full pipeline end to end
4. Reduced-input variants with measured per-step runtimes provided
5. Licensed workloads reduced to recipe + checksums
6. run.sh reproduces one headline figure without hand-holding
7. De-anonymized for release; README states tiers and expected runtimes
```

## Output format

```text
[AE readiness] Ready / Needs work / Not ready
[Tiers] results with a declared tier / total
[Cold start] clean-host build passes? (Y/N)
[Budget] reduced variants + runtimes stated? (Y/N)
[Badge target] full-reproduction results / total
[Top gaps] <ordered>
```

Reopen the current AE page for the badge set, the calendar, and the submission
mechanics — the IEEE badge names and AE timeline are per-edition.
