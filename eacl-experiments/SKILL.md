---
name: "eacl-experiments"
name_ar: "تجارب EACL"
description: >-
  Use when designing or auditing the empirical evidence for an EACL paper, covering tuned and LLM baselines, multilingual breadth matched to the claim, significance and variance floors, human-evaluation agreement, data-contamination controls, ablations, and error taxonomies, so that every stated result is measured rather than asserted.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - eacl
  - experiments
examples:
  - Use eacl experiments for this task
  - Help me apply eacl experiments to my current project
name_zh: "EACL 实验设计"
description_ar: "استخدمها عند تصميم أو تدقيق الدليل التجريبي لورقة EACL، بما يغطي خطوط أساس منسّقة وLLMs، واتساع متعدد اللغات مطابق للادعاء، وحدود الدلالة والتباين، واتفاق التقييم البشري، وضوابط تلوث البيانات، والاستئصال (ablation)، وتصنيفات الأخطاء، بحيث تكون كل نتيجة معلنة مقيسة لا مُدّعاة."
description_zh: "设计或审查 EACL 论文的实证部分：包括调优基线与 LLM 基线、与主张匹配的多语言覆盖、显著性与方差下限、人工评测一致性、数据污染控制、消融实验和错误分类体系。"
examples_zh:
  - "帮我审查这篇 EACL 投稿的实验设计，基线有没有调优、显著性检验和消融够不够？"
  - "审稿人质疑训练数据污染，我该补哪些控制和误差分析来支撑 EACL 论文的结果？"
examples_ar:
  - "استخدم تجارب EACL لهذه المهمة"
  - "ساعدني في تطبيق تجارب EACL على مشروعي الحالي"
---

# EACL Experiments

Use this to make an EACL paper's evidence hold up under NLP review. EACL rewards **well-scoped
questions answered with careful controls** over leaderboard maximalism — its best papers include
analyses and critiques, not only state-of-the-art systems (see
`../../resources/exemplars/library.md`). Design the evidence to match the claim exactly, no
broader.

## Baselines that make a comparison fair

- Include a **tuned** baseline, not a strawman: an under-tuned competitor makes a win
  meaningless. State the search space for both your method and the baselines.
- For LLM-based work, include the **obvious prompt/few-shot baseline** and report its prompts and
  decoding settings; a gain over an unreported baseline is not credible.

## Match breadth to the claim

| Claim | Required breadth |
|---|---|
| "Works for language L" | Solid results on L, honestly scoped |
| "Cross-lingual / multilingual" | Enough languages across resource levels; per-language results |
| "General method" | Multiple tasks/datasets, not one convenient benchmark |
| "Robust" | Stress tests / shifts, not just in-distribution |

A multilingual claim backed by two high-resource languages is the classic EACL over-reach — the
morphology-across-57-languages exemplar shows the bar.

## Significance and variance floor

```text
Evidence floor for a headline comparison:
  seeds:        >= 3-5 runs
  report:       mean +/- CI (or std), never a lone run
  significance: a test when systems are close
  ablations:    isolate each component's contribution
```

## Contamination controls

- For any benchmark evaluated with LLMs, **address whether the test data could have leaked**.
  Report an overlap/decontamination check where feasible, or bound the risk honestly for
  closed models. This is a live EACL concern, not a formality.

## Human evaluation done properly

- If human judgments are a result, report the **number of annotators, guidelines, pay, and
  inter-annotator agreement** — an unmeasured human eval is a soft target for reviewers.
- Release the annotation materials (see `eacl-artifact-evaluation`).

## Error analysis as a first-class result

- A **quantified error taxonomy** ("X% agreement errors, Y% named-entity errors, examples in
  Table N") often carries more scientific weight than another decimal of accuracy, and plays to
  EACL's analysis-friendly reviewing.

## Audit checklist

```text
[ ] Baselines tuned, search spaces stated
[ ] LLM baselines with verbatim prompts + decoding
[ ] Breadth matches the claim (per-language results if multilingual)
[ ] >= 3-5 seeds; variance/CIs reported
[ ] Significance test where systems are close
[ ] Ablations isolate each component
[ ] Contamination addressed
[ ] Human eval: annotators, agreement, pay reported
[ ] Error analysis quantified
```

## Output format

```text
[Evidence strength] Strong / Adequate / Weak
[Baseline fairness] <tuned? LLM baseline reported?>
[Breadth vs claim] <matched / over-reaching>
[Variance + significance] <seeds, CIs, tests>
[Contamination + human eval] <controls present?>
[Fix order] <experiments to add/scope before the cycle deadline>
```
