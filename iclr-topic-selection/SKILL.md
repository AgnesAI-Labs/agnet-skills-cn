---
name: "iclr-topic-selection"
name_ar: "اختيار موضوع ICLR"
description: >-
  Use when deciding whether a project is a strong ICLR submission, should be reframed for ICLR, or should be routed to NeurIPS, ICML, AAAI, AISTATS, ACL, CVPR, KDD, or another venue. Use when a project lacks a clear representation-learning insight, when an application result needs a learning contribution to fit ICLR, or when weighing ICLR's deep-learning center of gravity against a better-matched venue.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - iclr
  - topic
  - selection
examples:
  - Use iclr topic selection for this task
  - Help me apply iclr topic selection to my current project
name_zh: "ICLR 选题定位"
description_ar: "استخدمه عند تحديد ما إذا كان المشروع تقديمًا قويًا لـ ICLR، أو يجب إعادة تأطيره لـ ICLR، أو يجب توجيهه إلى NeurIPS أو ICML أو AAAI أو AISTATS أو ACL أو CVPR أو KDD أو منصة أخرى. استخدمه عندما يفتقر المشروع إلى رؤية واضحة لتمثيل التعلم، أو عندما تحتاج نتيجة تطبيقية إلى مساهمة تعلم لتناسب ICLR، أو عند الموازنة بين ثقل ICLR في التعلم العميق ومنصة أكثر ملاءمة."
description_zh: "判断项目是否适合投 ICLR、是否需要改写成表示学习叙事，或分流到 NeurIPS、ICML、AAAI、AISTATS、ACL、CVPR、KDD 等会议：在项目缺少清晰表示学习洞见、应用成果需要学习贡献才契合时给出取舍建议。"
examples_zh:
  - "我这个偏应用的模型工作适不适合投 ICLR，还是应该改投别的会议？"
  - "帮我把项目重新定位成符合 ICLR 口味的表示学习贡献"
examples_ar:
  - "استخدم اختيار موضوع ICLR لهذه المهمة"
  - "ساعدني في تطبيق اختيار موضوع ICLR على مشروعي الحالي"
---

# ICLR Topic Selection

Use this when a project is still movable. ICLR is broad, but the paper should teach the learning
community something about representations, objectives, models, data, optimization, evaluation, or
deployment.

## Strong ICLR signals

- A clear representation-learning, model-behavior, optimization, generative modeling, RL, theory, or
  evaluation contribution.
- Evidence that changes how researchers should build, analyze, or judge learning systems.
- A simple central claim that can be verified by focused theory, experiments, or artifacts.
- Interest beyond one dataset, product, or application vertical.
- Honest limitations and ethics treatment for high-impact model or data claims.

## Weak ICLR signals

- Pure application paper with little learning insight.
- Incremental benchmark bump without mechanism, analysis, or robust evidence.
- Closed system claim that reviewers cannot inspect or reproduce.
- Dataset-only paper without a learning-representation or evaluation advance.
- Theory result disconnected from modern learning practice and not routed to a theory-focused venue.

## Routing logic

- Prefer NeurIPS or ICML for broader ML method/theory work with less ICLR-specific representation
  framing.
- Prefer AISTATS or UAI for statistics, uncertainty, causal, or probabilistic emphasis.
- Prefer ACL, CVPR, KDD, or robotics/HCI venues when the contribution is primarily domain-specific.
- Prefer workshops when the idea is timely but under-evidenced.

## Fit-versus-route decision table

ICLR's center of gravity is deep representation learning: architectures, self-supervision,
generative models, foundation models, RL with deep function approximation, optimization for deep
nets, interpretability, and alignment. Score the project against that center before routing.

| Project shape | ICLR fit | Better route if not ICLR |
| --- | --- | --- |
| New self-supervised objective with analysis | Strong | — |
| Theory explaining a deep-net phenomenon | Strong | AISTATS/UAI if purely statistical |
| LLM/foundation-model behavior study | Strong | ACL if narrowly language-specific |
| Benchmark bump, no mechanism | Weak | Domain venue or workshop |
| Causal/uncertainty emphasis | Plausible | AISTATS or UAI |
| Deployed application, little learning insight | Weak | KDD, CVPR, robotics/HCI venue |

## Worked vignette

A team has a method that improves recommendation click-through in production. As written it is an
application paper. To make it ICLR-shaped, they extract the representation-learning claim: a new
contrastive objective that yields embeddings transferring across catalogs, demonstrated with an
ablation and a probe on a public dataset. The product result becomes one validation point, not the
contribution. If that reframing fails to surface a learning insight, the honest route is KDD.

## Reviewer-pushback patterns

- "No learning insight, just engineering." Reframe around the mechanism or route to a domain venue.
- "Dataset-only paper." Add an evaluation or representation advance, or target a datasets-and-
  benchmarks track instead.
- "Theory disconnected from practice." Tie the result to an observed deep-learning phenomenon.

## Output format

```text
[ICLR fit] strong / plausible / weak / no
[Core learning insight] <one sentence>
[Evidence required] <theory, experiment, benchmark, artifact>
[Best venue route] ICLR / NeurIPS / ICML / AISTATS / UAI / domain venue / workshop
[Reframe] <how to make the paper more ICLR-shaped>
```

