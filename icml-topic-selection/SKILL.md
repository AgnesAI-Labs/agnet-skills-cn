---
name: "icml-topic-selection"
name_ar: "اختيار موضوع ICML"
description: >-
  Use when deciding whether a manuscript fits ICML, choosing the main research track versus the ICML Position Papers track or another venue (NeurIPS, ICLR, AISTATS, UAI, COLT, MLSys, TMLR, JMLR), or rerouting an ML paper based on its contribution type, strength of evidence, theory-versus-empirical balance, and interest to the broad ICML machine-learning community. Use before committing effort to an ICML submission.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - icml
  - topic
  - selection
examples:
  - Use icml topic selection for this task
  - Help me apply icml topic selection to my current project
name_zh: "ICML 选题定位"
description_ar: "استخدمه عند تحديد ما إذا كانت المخطوطة تناسب ICML، أو الاختيار بين مسار الأبحاث الرئيسي ومسار ICML Position Papers أو منصة أخرى (NeurIPS وICLR وAISTATS وUAI وCOLT وMLSys وTMLR وJMLR)، أو إعادة توجيه ورقة تعلم آلة بحسب نوع مساهمتها وقوة أدلتها وتوازن النظرية مقابل التجربة واهتمام مجتمع ICML الواسع بتعلم الآلة. استخدمه قبل الالتزام بجهد تقديم ICML."
description_zh: "在投入 ICML 投稿前判断稿件是否匹配：区分主研究赛道与 Position Papers 赛道，决定改投 NeurIPS、ICLR、AISTATS、UAI、COLT、MLSys、TMLR、JMLR，还是依据贡献类型、证据强度和理论实证比重留下。"
examples_zh:
  - "我这是一篇立场文章，ICML 的 Position Papers 赛道还是主赛道更合适？"
  - "我的 ML 论文理论和实验都一般，该投 ICML 还是改投 ICLR 或 AISTATS？"
examples_ar:
  - "استخدم اختيار موضوع ICML لهذه المهمة"
  - "ساعدني في تطبيق اختيار موضوع ICML على مشروعي الحالي"
---

# ICML Topic Selection

Use this before committing to ICML. ICML rewards original, rigorous machine-learning research of
significant interest to the ML community. It is not the best route for every AI application or
position argument.

## Strong fit

- A core ML method, theory, optimization, probabilistic model, RL algorithm, evaluation method,
  systems contribution, or trustworthy-ML result.
- A use-inspired paper where the ML technique, evaluation, or insight is itself important to the ML
  community.
- A theory paper with clear assumptions and meaningful implications.
- An empirical study that improves how ML is evaluated, reproduced, scaled, or understood.
- A paper that can show soundness, originality, significance, clarity, and reproducibility within
  ICML's format.

## Weak fit

- A domain deployment with little ML novelty.
- A benchmark win without mechanism or fair baselines.
- A position or argument paper better suited to the ICML Position Papers track.
- A replication, survey, dataset report, or engineering system better matched to another venue.
- A paper that needs more than appendices or supplement to make the main contribution intelligible.

## Routing decisions

- Main-track ICML: rigorous ML contribution with strong evidence.
- Position Papers: thesis-driven argument about the field rather than a standard research result.
- NeurIPS/ICLR/AISTATS/UAI/COLT/MLSys: choose based on theory, representation learning, statistics,
  uncertainty, learning theory, or systems emphasis.
- TMLR/JMLR: choose for journal-style depth, long revision cycles, or results needing more space.

## Fit-versus-reroute table

| Manuscript shape | ICML verdict | Better route if not ICML |
| --- | --- | --- |
| New method with theory plus tuned benchmarks | Strong main-track fit | - |
| Pure learning-theory result, no experiments | Fits if significant | COLT for theory depth |
| Field-level argument or call for rigor | Reroute | ICML Position Papers track |
| Application with little ML novelty | Weak | Domain venue or applied track |
| Long result needing more than 8 pages | Reconsider | TMLR or JMLR |

## Worked vignette: where does the optimizer paper go

A new adaptive-step method has a non-convex convergence theorem and deep-learning benchmarks. This is
a textbook ICML main-track fit because the ML mechanism, the rate, and the empirical gain are all of
broad interest. If the same authors instead wrote an essay arguing the community over-relies on
adaptive methods, that is a Position Papers submission. In ICML 2027 that is a contribution type
inside the main track (it replaced the separate 2026 position call and OpenReview site), reviewed
against position-paper criteria; check the current year's CFP and Contribution Types page before
deciding.

## Output format

```text
[Fit] High / Medium / Low
[Recommended route] ICML main / ICML position / workshop / another conference / journal
[Contribution type] method / theory / evaluation / systems / trustworthy ML / application-driven / position
[Why ICML] <one sentence>
[Upgrade needed] <evidence, framing, related work, artifacts, impact, or reroute>
```
