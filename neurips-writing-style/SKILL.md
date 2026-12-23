---
name: "neurips-writing-style"
name_ar: "أسلوب كتابة NeurIPS"
description: >-
  Use when rewriting a machine-learning paper for NeurIPS-style contribution framing, calibrated claims, contribution-type alignment, limitations, broader-impact prose, and language that pre-fills the mandatory NeurIPS Paper Checklist, for either the main track or the Datasets & Benchmarks track.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - neurips
  - style
examples:
  - Use neurips writing style for this task
  - Help me apply neurips writing style to my current project
name_zh: "NeurIPS 写作规范"
description_ar: "استخدمه عند إعادة كتابة ورقة تعلّم آلة لتأطير مساهمة بأسلوب NeurIPS، وادعاءات معايرة، ومواءمة نوع المساهمة، والحدود، ونثر الأثر الأوسع، ولغة تعبّئ مسبقًا Paper Checklist الإلزامية في NeurIPS، للمسار الرئيسي أو مسار Datasets & Benchmarks."
description_zh: "按 NeurIPS 的偏好重写机器学习论文：突出单一明确的贡献框架、校准论断强度、对齐贡献类型、如实报告局限与广泛影响，并让表述预先回应必填的 Paper Checklist。适用于主会与 Datasets & Benchmarks 轨道，也便于跨子领域的审稿人读懂技术贡献。"
examples_zh:
  - "帮我把这篇 ML 论文的引言改成 NeurIPS 喜欢的贡献导向写法"
  - "审稿人说我的结论说过头了，按 NeurIPS 风格怎么改成可证伪的表述？"
examples_ar:
  - "استخدم أسلوب كتابة NeurIPS لهذه المهمة"
  - "ساعدني في تطبيق أسلوب كتابة NeurIPS على مشروعي الحالي"
---

# NeurIPS Writing Style

NeurIPS writing must make a technical contribution legible to reviewers outside the authors' exact
subfield. Good style is precise, evidence-calibrated, and checklist-aware.

## Introduction pattern

1. Name the problem and why current ML practice cannot solve it.
2. Identify the specific gap in method, theory, data, evaluation, system, or understanding.
3. State the contribution type and why it fits NeurIPS.
4. Preview the evidence that supports the claim.
5. Bound the claim with limitations, assumptions, or failure modes.

## Style rules

- Prefer falsifiable claims over broad adjectives.
- Tie every headline result to a baseline, dataset, theorem, ablation, or user/deployment context.
- Use "we show" only when the paper actually proves or demonstrates the claim.
- Do not bury limitations; NeurIPS reviewers are instructed to reward honest limitation reporting.
- Avoid "state of the art" unless the comparison set, metric, and time boundary are explicit.
- Document non-standard agent or LLM use in the method when it is part of the research procedure.

## Write so the prose pre-answers the checklist

The mandatory NeurIPS Paper Checklist asks each "yes" answer to point at where the paper supports
it. Treat checklist items as a prose target, not a postscript: every "yes" should already have a
sentence reviewers can find. Drafting against these anchors removes most "claim broader than
evidence" comments before review.

| Checklist theme | Sentence the body should already contain |
| --- | --- |
| Claims match results | "We show X under assumptions A; we do not claim X holds when B." |
| Limitations | a labeled limitations paragraph naming failure modes and unscaled regimes |
| Theory assumptions | each theorem states its assumptions and forward-references the proof |
| Reproducibility | one sentence pointing at code, configs, seeds, and compute |
| Broader impact | concrete, non-boilerplate discussion of misuse or societal effect, not "no impact" |
| Datasets & Benchmarks | provenance, license, consent, and intended-use sentences for any released data |

The broader-impact statement is a NeurIPS norm, not a generic ethics paragraph: hedge to the current
year's checklist for exact wording and required placement.

## Reviewer-pushback rewrites

| Reviewer comment | Root cause in prose | NeurIPS-specific fix |
| --- | --- | --- |
| "Claims exceed evidence" | adjectives where a baseline should be | scope the claim to the tested regime; cite the table |
| "Where is the limitation?" | limitations hidden or absent | a visible labeled paragraph reviewers can reward |
| "Impact statement is boilerplate" | generic "no societal impact" | a specific misuse/benefit tied to this method or dataset |
| "Contribution type unclear" | intro reads as generic ML | name the declared type and what evidence it demands |
| "Novelty over a topic, not a mechanism" | abstract sells a label | state the technical delta against the closest method |

## Worked vignette: a new optimizer paper

A paper proposes a curvature-aware optimizer and writes "our method achieves state-of-the-art on
language modeling." A NeurIPS reviewer reads this as an unbounded claim. Rewrite as: "On three
autoregressive benchmarks at the 1B-parameter scale, our optimizer reaches the validation loss of
tuned AdamW in 30% fewer steps; we do not test beyond 1B or on vision, and the gain narrows under
aggressive learning-rate schedules (Appendix C)." The rewrite names the comparison set, the scale
boundary, the failure regime, and forward-references evidence, pre-answering the claims-match-results
and limitations checklist items in one move.

## Rewrite output

```text
[Claim before] <original claim>
[Claim after] <NeurIPS-calibrated claim>
[Evidence anchor] <experiment/proof/ablation/dataset/checklist>
[Limitation sentence] <plain limitation text>
[Reviewer concern reduced] <novelty/clarity/significance/reproducibility/ethics>
```

