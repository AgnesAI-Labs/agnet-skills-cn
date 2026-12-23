---
name: "ecopol-theory-model"
name_ar: "نموذج Economic Policy"
description: >-
  Use when building or tightening the conceptual frame or quantitative model that disciplines an Economic Policy (EP) manuscript's policy logic. Keeps the model minimal-but-honest and legible to a policy audience; it does not invent evidence or citations.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - ecopol
  - theory
  - model
examples:
  - Use ecopol theory model for this task
  - Help me apply ecopol theory model to my current project
name_zh: "《Economic Policy》理论构建"
description_ar: "استخدمها عند بناء أو تشديد الإطار المفاهيمي أو النموذج الكمي الذي يضبط منطق السياسة في مخطوطة Economic Policy (EP). تُبقي النموذج بسيطًا لكن صادقًا ومقروءًا لجمهور السياسات؛ ولا تختلق أدلة أو استشهادات."
description_zh: "为 Economic Policy 稿件构建或收紧支撑政策逻辑的概念框架或定量模型：保持模型简洁诚实且对政策读者可读，说清哪个假设驱动了核心数字，避免机械过度复杂。"
examples_zh:
  - "我的 EP 实证结果需要模型映射到福利或政策成本，帮我搭一个简洁的框架"
  - "我的定量政策模型对非专家太晦涩，讨论人会问为什么要这么多机制，帮我精简并讲清关键假设"
examples_ar:
  - "استخدم نموذج Economic Policy لهذه المهمة"
  - "ساعدني في تطبيق نموذج Economic Policy على مشروعي الحالي"
---

# Theory and Model Craft (ecopol-theory-model)

## When to trigger

- The empirical results need a model to map estimates into a welfare or policy-cost statement
- A quantitative/structural model runs the counterfactual policy but its mechanism is opaque to a non-specialist
- The model is more elaborate than the policy question requires (a discussant will ask "why all this machinery?")
- The counterfactual policy scenario is computed but the policymaker cannot see *which assumption* drives the headline number
- Reviewers/discussants want the welfare interpretation, not just reduced-form effects

## EP's model standard: minimal, transparent, policy-bearing

EP is not a theory journal. A model earns its place only if it does policy work: it converts estimates into **welfare, fiscal cost, or distributional** statements; it disciplines a **counterfactual policy**; or it clarifies a **mechanism** that the reduced form cannot. The house style is accessible, so the model in the main text should be the **smallest model that carries the policy conclusion**, with derivations and extensions in the technical appendix. Two tests every EP model must pass:

1. **The transparency test.** Can a policymaker see which assumption produces the headline number, and how the number moves if that assumption changes? If the model is a black box, the policy discussant will not trust the recommendation.
2. **The necessity test.** Remove the model — does the policy claim survive? If yes, the model is decoration; cut it to the appendix. If no, the model *is* the contribution and must be defended.

## Decision table: how much model does this paper need?

| The paper's job | Model role | Where it lives |
|-----------------|-----------|----------------|
| Estimate a causal policy effect, no welfare claim | none / a one-equation framing | main text, a paragraph |
| Turn effects into welfare or fiscal cost | a small sufficient-statistic / accounting model | main text, few equations; derivation in appendix |
| Simulate a not-yet-enacted reform | a calibrated/estimated structural model | mechanism in main text, full model in appendix |
| Explain a surprising mechanism | a stylized model isolating the channel | main text, deliberately minimal |

## Craft moves

- **Lead with the mechanism in words**, then formalize. The policy reader should grasp the channel before seeing a single equation.
- **Expose the key elasticity / sufficient statistic.** EP readers want to know "the answer depends mostly on parameter θ, which we estimate / take from the literature as X." Make θ visible and its source explicit.
- **Show the counterfactual's sensitivity** to the one or two assumptions that matter, in the main text — this is what a policymaker actually needs.
- **Calibration discipline:** every calibrated parameter gets a source and a sensitivity range; "standard values" without citation invites a discussant takedown.
- **Welfare framing:** state whose welfare, under what social objective, and what is omitted (distributional incidence, GE feedback, political constraints).

## Checklist

- [ ] The model passes the necessity test — without it the policy claim would not hold
- [ ] The mechanism is stated in plain words before formalization
- [ ] The key elasticity / sufficient statistic is named, sourced, and its value justified
- [ ] Counterfactual policy sensitivity to the one or two driving assumptions is shown in the main text
- [ ] Every calibrated parameter has a source and a sensitivity range
- [ ] Welfare/cost claims state whose welfare, the objective, and what is omitted
- [ ] Heavy derivations are in the technical appendix, not crowding the main text

## Anti-patterns

- A general-equilibrium apparatus where a one-line sufficient-statistic argument would do — over-modeling for a policy audience
- A black-box structural model whose headline number the reader cannot trace to an assumption
- "Standard calibration" with no citations and no sensitivity range
- A welfare statement that hides the distributional incidence a policymaker most cares about
- Model derivations dominating the main text and burying the policy message

## Output format

```text
【Journal】Economic Policy (EP)
【Skill】ecopol-theory-model
【Model role】framing / welfare-accounting / structural-counterfactual / mechanism
【Necessity test】does the policy claim need the model? Y/N
【Key parameter】θ = <value> (source) ; headline sensitivity to θ
【Welfare framing】whose welfare / objective / what is omitted
【Main-text vs appendix】what stays / what moves to appendix
【Next skill】ecopol-robustness
```
