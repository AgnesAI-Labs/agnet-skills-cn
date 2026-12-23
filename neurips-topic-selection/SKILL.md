---
name: "neurips-topic-selection"
name_ar: "اختيار موضوع NeurIPS"
description: >-
  Use when deciding whether a paper belongs at NeurIPS, choosing main-track versus another NeurIPS track, selecting contribution type, or rerouting to a better AI/ML venue.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - neurips
  - topic
  - selection
examples:
  - Use neurips topic selection for this task
  - Help me apply neurips topic selection to my current project
name_zh: "NeurIPS 选题定位"
description_ar: "استخدمه عند تقرير ما إذا كانت ورقة تنتمي إلى NeurIPS، أو الاختيار بين المسار الرئيسي ومسار NeurIPS آخر، أو اختيار نوع المساهمة، أو إعادة التوجيه إلى منصة AI/ML أفضل."
description_zh: "在决定投 NeurIPS 之前判断选题是否匹配：该会真正看重的是能引起评审社区共鸣的机器学习贡献，而非笼统的“好 AI 论文”。技能分析适配信号，帮助在主会与其他 NeurIPS 轨道间做选择、确定贡献类型，或建议改投更合适的 AI/ML 会议。"
examples_zh:
  - "我这个课题到底适不适合 NeurIPS，还是该改投 ICML 或 ICLR？"
  - "这篇负结果论文在 NeurIPS 选哪个贡献类型和 track 比较合适？"
examples_ar:
  - "استخدم اختيار موضوع NeurIPS لهذه المهمة"
  - "ساعدني في تطبيق اختيار موضوع NeurIPS على مشروعي الحالي"
---

# NeurIPS Topic Selection

Use this skill before committing to NeurIPS. The target is not "any good AI paper"; it is a paper
whose contribution will matter to the NeurIPS reviewer community and survive the current official
track rules.

## Fit signals

Strong NeurIPS candidates usually have one of these cores:

- a general ML method, model, objective, optimization, inference, or learning principle;
- a theory result that changes understanding of ML behavior or limits;
- a high-quality empirical finding about models, data, evaluation, robustness, or scaling;
- a use-inspired result with a real scientific, social, health, robotics, sustainability, or
  creative-AI problem and a clear ML contribution;
- a dataset, benchmark, or evaluation contribution that belongs in the correct current NeurIPS
  track rather than being forced into main track;
- a rigorous negative result that changes community understanding.

## Poor fit signals

- Engineering integration without a research insight.
- Domain application where the ML contribution is ordinary.
- Benchmark improvement without mechanism, error analysis, or generality.
- Safety, fairness, or societal claim with thin evidence.
- Reproduction or replication study better suited to MLRC/TMLR.
- Dataset or evaluation paper that should use the E&D track.
- Position argument that should use the Position Papers track.

## Contribution-type choice

Choose the contribution type that changes reviewer expectations. A theory paper should make proofs
central. A use-inspired paper needs a real task and ML novelty. A concept-and-feasibility paper
needs high-risk/high-reward framing and credible preliminary evidence. A negative-results paper
needs a lesson that matters beyond one failed run.

## Output format

```text
[Fit] High / Medium / Low
[Recommended track] Main / E&D / Position / MLRC / workshop / other venue
[Contribution type] General / Theory / Use-Inspired / Concept & Feasibility / Negative Results
[Why NeurIPS] <one sentence>
[Main upgrade needed] <evidence, framing, related work, artifact, ethics, or reroute>
```
