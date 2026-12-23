---
name: "aistats-topic-selection"
name_ar: "اختيار الموضوع AISTATS"
description: >-
  Use when deciding whether a project is a strong AISTATS fit, comparing AISTATS with NeurIPS, ICML, ICLR, UAI, COLT, JMLR, statistics journals, or application venues, identifying the statistical primitive of the contribution, and sharpening the AI-statistics framing before writing begins.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aistats
  - topic
  - selection
examples:
  - Use aistats topic selection for this task
  - Help me apply aistats topic selection to my current project
name_zh: "AISTATS 选题定位"
description_ar: "يُستخدم عند تقرير ما إذا كان المشروع مناسبًا بقوة لـ AISTATS، ومقارنة AISTATS مع NeurIPS وICML وICLR وUAI وCOLT وJMLR والمجلات الإحصائية أو محافل التطبيقات، وتحديد البدائية الإحصائية للإسهام، وشحذ التأطير الإحصائي للذكاء الاصطناعي قبل بدء الكتابة."
description_zh: "评估项目是否适合投 AISTATS，并与 NeurIPS、ICML、ICLR、UAI、COLT、JMLR、统计期刊或应用会议比较：识别贡献中的统计核心，强化 AI 与统计交叉定位，看统计推理是否超出单纯评估细节。"
examples_zh:
  - "我的工作有统计理论也有深度学习实验，该投 AISTATS 还是 ICML？"
  - "这个选题的统计贡献够不够 AISTATS 的定位，帮我分析"
examples_ar:
  - "استخدم اختيار الموضوع AISTATS لهذه المهمة"
  - "ساعدني في تطبيق اختيار الموضوع AISTATS على مشروعي الحالي"
---

# AISTATS Topic Selection

Use this before writing. AISTATS is strongest for work at the intersection of artificial
intelligence, machine learning, and statistics, especially when statistical reasoning is not
merely an evaluation detail.

## Fit test

- Prefer AISTATS when the contribution advances statistical foundations, inference,
  uncertainty, causal or probabilistic modeling, learning theory, optimization, or empirical
  methodology with clear AI/ML relevance.
- Route to ICML, NeurIPS, or ICLR if the main contribution is broad ML systems, representation
  learning, scaling, or deep learning practice with limited statistical novelty.
- Route to UAI if the contribution is primarily uncertainty, probabilistic graphical models,
  causality, decision making under uncertainty, or Bayesian reasoning.
- Route to COLT if the contribution is mainly formal learning theory and the empirical story
  is secondary.
- Route to a statistics journal when the work needs journal-length exposition, extensive
  proofs, or a statistics audience more than an AI conference audience.
- Check early whether the result can be made convincing in an 8-page submission body.

## Fit signal table

| Signal in the project | AISTATS reading |
|---|---|
| Consistency, minimax rate, regret, or coverage result paired with experiments | Core fit — the house genre |
| Bayesian, causal, kernel, or high-dimensional methodology with guarantees | Core fit |
| Deep architecture with strong benchmarks but thin theory | Better served at NeurIPS, ICML, or ICLR |
| Pure theory with no plausible experiment | COLT or a statistics journal |
| Probabilistic reasoning without a learning angle | UAI or a statistics venue |

## Vignette: where a debiased estimator goes

A project delivers a debiased lasso variant with valid confidence intervals in high
dimensions and simulations confirming coverage. AISTATS reading: strong fit — an inference
guarantee plus validating experiments is exactly what this venue rewards. Strip the
inference theory and keep only prediction benchmarks, and the same project belongs at a
general ML venue; grow it into journal-length asymptotic refinements, and Annals of
Statistics or JMLR becomes the better home.

## Sharpening moves before committing

- Name the statistical primitive: estimator, test, bound, posterior, or identification
  result. If no primitive exists, the AISTATS framing does not exist either.
- Verify the proof load fits the format: the appendix may be long, but the 8-page body must
  carry the argument's spine on its own.
- Confirm the experiments can be designed to test the theory rather than merely accompany it;
  decoration-only benchmarks are a quiet fit failure here.
- Topic emphasis drifts between cycles; scan the current CFP subject-area list before final
  routing.

## Output format

```text
[Fit] strong AISTATS / possible AISTATS / better elsewhere
[Best venue] AISTATS / NeurIPS / ICML / ICLR / UAI / COLT / journal / other
[Contribution sentence] <one sentence>
[Top rejection risk] <novelty/statistics/evidence/clarity/scope>
[Next action] <theory, experiment, framing, or venue switch>
```
