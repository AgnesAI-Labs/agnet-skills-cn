---
name: "eacl-reproducibility"
name_ar: "قابلية تكرار EACL"
description: >-
  Use when running the Responsible NLP checklist as a claims audit for an EACL paper, covering hyperparameter and compute disclosure, verbatim prompt and decoding reporting, data-contamination stance, variance and significance reporting, multilingual coverage claims, and consistency between the checklist answers and what the paper actually contains.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - eacl
  - reproducibility
examples:
  - Use eacl reproducibility for this task
  - Help me apply eacl reproducibility to my current project
name_zh: "EACL 可复现性"
description_ar: "استخدمها عند إجراء قائمة Responsible NLP كتدقيق ادعاءات لورقة EACL، بما يغطي الإفصاح عن المعاملات الفائقة والحوسبة، والإبلاغ الحرفي عن المطالبة وفك التشفير، وموقف تلوث البيانات، والإبلاغ عن التباين والدلالة، وادعاءات التغطية متعددة اللغات، والاتساق بين إجابات القائمة وما تحتويه الورقة فعلًا."
description_zh: "把 Responsible NLP 清单当作 EACL 稿件的主张核验来逐条审查：超参数与算力披露、提示词与解码设置原文、数据污染立场、方差与显著性报告、多语言覆盖声明，以及清单答案与正文是否一致。"
examples_zh:
  - "帮我逐条核对这篇 EACL 投稿的 Responsible NLP 检查表，看答案和正文有没有对不上的地方"
  - "审稿前自检：我的 EACL 论文对提示词、算力和数据污染的披露够不够充分？"
examples_ar:
  - "استخدم قابلية تكرار EACL لهذه المهمة"
  - "ساعدني في تطبيق قابلية تكرار EACL على مشروعي الحالي"
---

# EACL Reproducibility

Use this to audit an EACL paper against the **Responsible NLP checklist**, which ARR files at
submission and which the action editor and reviewers read alongside the PDF. The checklist is
not paperwork: **misleading answers are desk-rejection grounds**, and inconsistencies between
the checklist and the paper are what careful EACL reviewers hunt for. Reopen the current
checklist at `aclrollingreview.org/responsibleNLPresearch` before auditing.

## Treat the checklist as a claims audit

Every "yes" in the checklist implies a location in the paper. Walk the paper claim by claim and
confirm each is backed:

| Claim type | Must disclose | Common EACL failure |
|---|---|---|
| Model results | Hyperparameters, tuning, model size | "Default settings" with no numbers |
| Compute | Hardware, run time, total budget | Silent on cost of large runs |
| LLM prompts | Verbatim prompts + decoding params | Paraphrased or omitted prompts |
| Data | Source, license, splits, preprocessing | Undocumented or "on request" data |
| Metrics | Variance over seeds / significance test | Single-run deltas reported as wins |
| Multilingual | Languages, resource levels, per-language results | Aggregate hides where it fails |

## Contamination stance (LLM era)

- State explicitly whether evaluation data could have leaked into training — for closed LLMs
  this is often unknowable, and the honest move is to **say so and bound the risk** rather than
  claim clean evaluation. The "Leak, Cheat, Repeat" exemplar in
  `../../resources/exemplars/library.md` is the reference discipline.
- Where feasible, run an **overlap or decontamination check** and report it.

## Variance and significance floor

```text
Reporting rule of thumb:
  - >= 3-5 seeds for any headline comparison
  - report mean +/- CI or std, not a single run
  - a significance test when two systems are "close"
  - never claim a win on an unreplicated single-run delta
```

## Multilingual coverage honesty

- If the paper claims a **cross-lingual** or **multilingual** result, the checklist audit must
  confirm the languages are named, the resource levels are stated, and **per-language results**
  exist somewhere — an aggregate average is not evidence for every language.
- For lower-resourced languages, confirm dataset provenance and annotation context are
  documented; this is a recurring EACL reviewer expectation.

## Checklist-to-paper consistency sweep

```text
[ ] Every checklist "yes" maps to a section/appendix number
[ ] Hyperparameters + search space stated
[ ] Compute budget stated for expensive runs
[ ] Prompts + decoding params verbatim (if LLMs used)
[ ] Data source, license, splits, preprocessing documented
[ ] Variance/significance reported for headline claims
[ ] Contamination risk addressed honestly
[ ] Per-language results present for multilingual claims
[ ] AI-assistance use disclosed truthfully
```

## Output format

```text
[Reproducibility risk] Low / Medium / High
[Checklist-paper mismatches] <specific "yes" answers not backed in text>
[Disclosure gaps] <hyperparameters/compute/prompts/data>
[Evidence floor] <seeds/variance/significance findings>
[Contamination] <stance + any check run>
[Fix order] <what to add before the cycle deadline>
```
