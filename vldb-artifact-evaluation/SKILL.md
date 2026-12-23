---
name: "vldb-artifact-evaluation"
name_ar: "تقييم المنتجات المرافقة في PVLDB"
description: >-
  Use when preparing a PVLDB artifact for the pVLDB Reproducibility Evaluation or the ACM availability badge, covering the mandatory participation rule for EA&B papers, the four artifact surfaces evaluators rebuild, packaging for a rerun by strangers, and positioning for the Best Reproducible Paper Award at VLDB.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - vldb
  - artifact
  - evaluation
examples:
  - Use vldb artifact evaluation for this task
  - Help me apply vldb artifact evaluation to my current project
name_zh: "VLDB 产物评估"
description_ar: "يُستخدم عند إعداد منتج مرافق لـ PVLDB من أجل تقييم قابلية الاستنساخ pVLDB أو شارة التوفر من ACM، ويغطي قاعدة المشاركة الإلزامية لأوراق EA&B، والأسطح الأربعة للمنتج التي يعيد المُقيّمون بناءها، والتغليف لإعادة التشغيل من قِبل أشخاص غير معروفين، والتموضع للفوز بجائزة Best Reproducible Paper Award في VLDB."
description_zh: "为录用后的 PVLDB 论文准备 pVLDB 可复现性评估或 ACM 可用性徽章：EA&B 论文必须参与，技能会梳理评估者要重建的四类产物面、如何打包让陌生人也能重跑实验，以及如何争取 VLDB 最佳可复现论文奖。"
examples_zh:
  - "PVLDB 论文录用了，帮我准备 pVLDB 可复现性评估的打包清单"
  - "EA&B 论文必须参加可复现性评估吗，需要打包哪些内容和 README？"
examples_ar:
  - "استخدم تقييم المنتجات المرافقة في PVLDB لهذه المهمة"
  - "ساعدني في تطبيق تقييم المنتجات المرافقة في PVLDB على مشروعي الحالي"
---

# VLDB Artifact Evaluation

Use this once a PVLDB paper is accepted (or when an EA&B submission is being
planned, since participation is not optional there). The pVLDB Reproducibility
Evaluation — run jointly with SIGMOD's effort since the 2018 push — has
committee members rebuild your experiment from your package. Two distinct
prizes exist: the ACM **availability** badge for sharing, and the
**Reproducible** outcome (with a Best Reproducible Paper Award) for surviving
an independent rerun.

## Who must play, who should

| Situation | Obligation |
|---|---|
| EA&B paper | Required: release all data and software, submit to evaluation |
| Regular research paper | Optional but strongly encouraged; badge on offer |
| Industrial paper with proprietary core | Availability of what can be shared; document the rest |
| Vision paper | Rarely applicable |

## The four surfaces evaluators rebuild

The committee's published expectations decompose an artifact into four layers.
Package each one explicitly:

1. **Prototype** — source code, build environment, configuration. A container
   image plus the Dockerfile that produced it is the community's default.
2. **Input data** — the datasets themselves, or deterministic generators with
   pinned seeds and a size knob, plus download scripts for public corpora.
3. **Workload** — the exact queries, client configuration, thread counts, and
   run durations behind every experiment, not a representative sample.
4. **Analysis** — scripts that transform raw measurements into each numbered
   figure and table in the PDF. This layer is the one authors most often skip
   and evaluators most often need.

## Design for a stranger's machine

- Assume the evaluator has no access to your cluster. Provide a scaled-down
  mode that demonstrates every claim's *shape* on one commodity machine, and
  document how the full-scale numbers were obtained.
- Pin everything: base images, package versions, competitor-system commits.
  "Latest" is where reruns go to die.
- Emit expected outputs and tolerances. A rerun that produces a plot is only
  useful if the evaluator can tell whether the plot is right — state which
  qualitative relationships must hold even when absolute numbers shift with
  hardware.
- Time-box honestly: state wall-clock cost per experiment so the committee can
  schedule, and mark the one experiment that best represents the paper if
  resources run short.

## Minimal package skeleton

```text
artifact/
  README.md          # claims map: figure/table -> command -> expected shape
  Dockerfile         # or image reference + build recipe
  data/get_data.sh   # fetch or generate, seeded
  workloads/         # exact configs per experiment
  run_one.sh <exp>   # single experiment, scaled-down default
  run_full.sh        # full-scale protocol, hardware stated
  plots/make_all.sh  # raw results -> paper figures
```

## Award positioning

Winning packages read like engineering products: one command to a first
result, claims mapped to figures, failures anticipated. If the evaluation
report will say "worked on the first try," you are in contention; if it says
"worked after correspondence with the authors," you got the badge and lost the
award. Current-cycle evaluation logistics and criteria wording: 待核实 on
`vldb.org/pvldb/reproducibility` before packaging.

## Output format

```text
[Track] EA&B-mandatory / voluntary / availability-only
[Surface coverage] prototype / data / workload / analysis — gaps listed
[Stranger test] scaled-down mode exists / cluster-only (risk)
[Pinning] images, versions, competitor commits — unpinned items
[First-command experience] <what happens>
[Fixes before submission to the committee] <ordered>
```
