---
name: "icml-reproducibility"
name_ar: "قابلية استنساخ ICML"
description: >-
  Use when strengthening ICML reproducibility evidence, including code/data availability, random seeds, compute disclosure, appendix evidence, impact-statement support, and reviewer-facing reproducibility claims.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - icml
  - reproducibility
examples:
  - Use icml reproducibility for this task
  - Help me apply icml reproducibility to my current project
name_zh: "ICML 可复现性"
description_ar: "استخدمه عند تقوية أدلة قابلية الاستنساخ في ICML، بما في ذلك توفر الكود/البيانات، والبذور العشوائية، والإفصاح عن الحوسبة، وأدلة الملحق، ودعم بيان التأثير، وادعاءات قابلية الاستنساخ الموجهة للمراجع."
description_zh: "强化 ICML 论文的可复现证据：代码与数据可用性、随机种子、算力披露、附录证据和影响声明支撑；ICML 作者说明明确指出评审会考虑可复现性与代码可得性，适合用来应对 soundness 相关的质疑。"
examples_zh:
  - "ICML 审稿人质疑我的结果不可复现，帮我列出数据、代码、种子和算力的补充清单"
  - "帮我把 ICML 的影响声明和可复现性证据对应到论文里的具体实验"
examples_ar:
  - "استخدم قابلية استنساخ ICML لهذه المهمة"
  - "ساعدني في تطبيق قابلية استنساخ ICML على مشروعي الحالي"
---

# ICML Reproducibility

Use this when the paper's acceptance risk is tied to whether experiments, code, or theory can be
trusted. ICML reviewers are asked to evaluate soundness, and ICML author instructions state that
reproducibility and code availability are considered in decisions.

## Evidence checklist

- Data: source, license, preprocessing, splits, leakage checks, and access restrictions.
- Code: anonymous review package, environment, dependencies, exact commands, and expected runtime.
- Randomness: seeds, variance, confidence intervals, or explanation for deterministic runs.
- Compute: hardware, training budget, evaluation budget, and fairness relative to baselines.
- Baselines: tuning protocol, implementation source, and why missing baselines are not applicable.
- Theory: assumptions, theorem statements, proof dependencies, and edge cases.
- Impact: support claims in the impact statement with real evidence or narrow the statement.

## ICML-specific public-record issue

Accepted papers may publish original supplementary material. Do not put unreleasable data, identity
leaks, or private credentials in the review package. If data cannot be public, document the access
path and ethics constraints in the paper.

## Reproducibility scoring lens

ICML reviewers fold reproducibility into the soundness judgment rather than scoring it on a separate
axis, so the question is whether a skeptical reviewer could regenerate the headline number.

| Signal a reviewer checks | Strong evidence | Weak signal that invites doubt |
| --- | --- | --- |
| Code in review package | Anonymized, runnable, exact commands | "Code on acceptance" promise only |
| Variance | Seeds with intervals | Single run, no spread |
| Compute | Hardware and budget table | Unstated cost, unfair comparison |
| Theory | Assumptions and proof dependencies listed | Theorem with hidden conditions |

## Worked vignette: theory-plus-benchmark paper

For an adaptive-optimizer paper, reproducibility means the convergence proof's assumptions are
written out, the benchmark scripts run from the anonymized supplement with a fixed seed, and the
compute table lets a reviewer judge whether the speedup is real or a tuning artifact. The recurring
failure is a clean theorem paired with benchmark code that silently relies on an unreleased internal
dataset; document the access path or move to a public dataset before the deadline.

## Reviewer-pushback patterns and the ICML fix

| Pushback | ICML-specific fix |
| --- | --- |
| "Cannot reproduce without the code" | Ship the anonymized runnable package now, not a post-acceptance promise |
| "Hyperparameters undocumented" | Add the search protocol and final values to the appendix |
| "Speedup may be a seed artifact" | Report multiple seeds with confidence intervals |
| "Theorem assumptions hidden" | List assumptions, proof dependencies, and edge cases explicitly |

Because accepted ICML papers can publish the original supplementary material on OpenReview, the
reproducibility package is also a public commitment. Confirm before the deadline that every file is
releasable, every license is stated, and no private credential or identity path remains.

## Output format

```text
[Reproducibility status] strong / adequate / weak
[Weakest claim] <claim not yet supported>
[Required fix] <code/data/seed/compute/baseline/proof>
[Supplement/public-record risk] <none or issue>
[Reviewer-facing sentence] <concise reproducibility statement>
```

