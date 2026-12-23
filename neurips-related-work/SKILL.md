---
name: "neurips-related-work"
name_ar: "العمل ذو الصلة في NeurIPS"
description: >-
  Use when positioning a NeurIPS submission against current-cycle ML literature, contemporaneous work, preprints, neighboring conferences, and the exact technical delta from prior methods.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - neurips
  - related
  - work
examples:
  - Use neurips related work for this task
  - Help me apply neurips related work to my current project
name_zh: "NeurIPS 相关工作"
description_ar: "استخدمه عند تحديد موقع تقديم NeurIPS مقابل أدبيات ML للدورة الحالية، والأعمال المتزامنة، وما قبل الطباعة، والمؤتمرات المجاورة، والفارق التقني الدقيق عن الطرق السابقة."
description_zh: "把 NeurIPS 投稿放进当前机器学习的文献脉络中，对比同期工作、预印本、邻近会议（ICML、ICLR、AAAI、CVPR、ACL 等）与已有方法的技术差异。提供逐篇写清技术增量的模板，帮助判断新颖性风险、处理同期工作和自引用，避免用过时比较被审稿人扣分。"
examples_zh:
  - "帮我重写 NeurIPS 论文的相关工作，说明和最近 ICML/ICLR 论文的区别"
  - "审稿人说我的方法只是已有工作的增量，相关工作部分该怎么回应？"
examples_ar:
  - "استخدم العمل ذو الصلة في NeurIPS لهذه المهمة"
  - "ساعدني في تطبيق العمل ذو الصلة في NeurIPS على مشروعي الحالي"
---

# NeurIPS Related Work

Use this skill when novelty or positioning is the main risk. NeurIPS reviewers will often know
recent papers from neighboring AI venues and preprint streams; stale comparisons are a serious
weakness.

## What to cover

- Direct technical ancestors: methods with the same objective, architecture, proof technique,
  benchmark, dataset, or deployment problem.
- Neighboring venues: ICML, ICLR, AAAI, IJCAI, AISTATS, UAI, COLT, MLSys, KDD, CVPR, ACL, EMNLP,
  SIGIR, ICRA, CHI, and other subfield venues as relevant.
- Contemporaneous work: papers that appeared during the current review window. The 2026 handbook
  treats work appearing online after March 1, 2026 as contemporaneous for review purposes, but
  authors still need to cite and discuss it when feasible.
- Preprints: public preprints are not automatically disqualifying, but they must not be used to
  advertise a submission aggressively under review.

## Delta-writing template

For each close paper, write:

```text
<Prior work> solves <problem> by <mechanism>. It does not address <gap>.
Our paper differs by <technical delta>, which matters because <evidence or theory>.
```

## Failure modes

- Listing citations without explaining technical differences.
- Omitting a close arXiv or prior conference paper because it is inconvenient.
- Claiming novelty over broad topic labels rather than mechanisms.
- Hiding dependence on prior code, data, prompts, or evaluation protocols.

## Output format

```text
[Closest prior work] <3-5 papers or categories>
[Missing citation risk] High / Medium / Low
[Technical delta] <one-sentence difference>
[Contemporaneous work handling] <cite/compare/acknowledge>
[Rewrite] <related-work paragraph>
```

