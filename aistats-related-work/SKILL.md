---
name: "aistats-related-work"
name_ar: "الأعمال ذات الصلة AISTATS"
description: >-
  Use when positioning an AISTATS submission against AI, machine-learning, statistics, and uncertainty literature, including arXiv preprints, workshop versions, concurrent submissions, prior conference versions, PMLR archival status, and the two-community citation coverage that AISTATS reviewers expect.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aistats
  - related
  - work
examples:
  - Use aistats related work for this task
  - Help me apply aistats related work to my current project
name_zh: "AISTATS 相关工作"
description_ar: "يُستخدم عند تحديد موقع تقديم AISTATS مقابل أدبيات الذكاء الاصطناعي والتعلم الآلي والإحصاء وعدم اليقين، بما في ذلك مسودات arXiv وإصدارات ورش العمل والتقديمات المتزامنة وإصدارات المؤتمرات السابقة ووضع أرشفة PMLR وتغطية الاستشهادات للمجتمعين التي يتوقعها محكّمو AISTATS."
description_zh: "帮 AISTATS 投稿在人工智能、机器学习、统计学与不确定性文献中定位，覆盖 arXiv 预印本、研讨会版本、并行投稿和会议前版，满足审稿人对 ML 与统计两个社区引用覆盖的期待。"
examples_zh:
  - "审稿人说我没覆盖统计学会的相关工作，帮我检查 AISTATS 的相关工作章节"
  - "这篇和已有的 arXiv 预印本很接近，怎么在 AISTATS 稿里说明区别和可发表性？"
examples_ar:
  - "استخدم الأعمال ذات الصلة AISTATS لهذه المهمة"
  - "ساعدني في تطبيق الأعمال ذات الصلة AISTATS على مشروعي الحالي"
---

# AISTATS Related Work

Use this to audit novelty and eligibility. Reopen the current CFP for dual-submission,
anonymity, and prior-publication rules before advising authors.

## Positioning checks

- Separate statistical novelty from engineering improvement: new estimator, bound,
  inference procedure, optimization analysis, uncertainty method, or empirical insight.
- Compare to both ML conference work and statistics literature; AISTATS reviewers often
  expect both communities to be represented.
- Treat PMLR, journal, and formal conference proceedings as archival unless current rules say
  otherwise.
- Cite arXiv and workshop versions in a way that preserves double-blind review. Do not point
  reviewers to identity-revealing pages.
- Explain overlap with any concurrent or prior version, and do not submit duplicate archival
  work.
- Use related work to sharpen what is new: assumption weakening, finite-sample behavior,
  computational efficiency, uncertainty calibration, robustness, or empirical regime.

## Two-community coverage table

| Literature lane | Typical sources | What AISTATS reviewers check |
|---|---|---|
| ML conferences | NeurIPS, ICML, ICLR, UAI, COLT, prior AISTATS volumes in PMLR | Whether the nearest ML method is compared or explicitly distinguished |
| Statistics journals | Annals of Statistics, JMLR, JASA, Biometrika, EJS | Whether classical estimators and known rates are acknowledged |
| Applied statistical fields | Econometrics, biostatistics, epidemiology | Whether identification and inference assumptions follow standard usage |

A bibliography citing only ML venues tells a statistician reviewer that known statistical
results may be getting rediscovered — a recognizable AISTATS reject pattern that no amount
of benchmark strength repairs.

## Positioning vignette

Imagine the paper proposes a variance-reduced off-policy evaluation estimator with an
asymptotic normality result. Its nearest neighbors: a NeurIPS estimator with no inference
guarantee, a JASA semiparametric efficiency bound, and a prior AISTATS paper with a slower
rate. The novelty sentence should name all three contrasts — inference where the ML line had
none, computational tractability where the statistics line stayed abstract, and a sharper
rate than the direct predecessor.

## Concurrent-work judgment calls

- Independently concurrent arXiv work: cite neutrally, state the technical difference, and
  avoid priority claims that reviewers cannot verify.
- Your own workshop version: typically non-archival and citable, but verify against the
  current CFP wording and keep the citation phrased so double-blind review survives.
- When in doubt about archival status of a venue, declare the overlap in the submission form
  rather than gambling on a chair's interpretation.

## Output format

```text
[Eligibility] clear / needs declaration / risky
[Closest literatures] <ML/statistics/application>
[Nearest 3 works] <work -> distinction>
[Archival-overlap risk] <none/issues>
[Novelty sentence] <AISTATS-ready contribution contrast>
```
