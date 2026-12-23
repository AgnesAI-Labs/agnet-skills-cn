---
name: "aamas-writing-style"
name_ar: "أسلوب الكتابة AAMAS"
description: >-
  Use when revising an AAMAS paper so the interaction contribution leads the first page, the solution concept or incentive property is named, the game and agents are legible, claims are paired with proofs or multiagent experiments, the argument fits eight two-column pages plus references, and the wording stays double-blind.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aamas
  - style
examples:
  - Use aamas writing style for this task
  - Help me apply aamas writing style to my current project
name_zh: "AAMAS 写作规范"
description_ar: "يُستخدم عند مراجعة ورقة AAMAS بحيث تتصدر مساهمة التفاعل الصفحة الأولى، ويُسمّى مفهوم الحل أو خاصية الحوافز، وتكون اللعبة والوكلاء واضحين، وتُقرن الادعاءات بالبراهين أو تجارب متعددة الوكلاء، وتناسب الحجة ثماني صفحات بعمودين إضافة إلى المراجع، وتبقى الصياغة مزدوجة الإخفاء."
description_zh: "按 AAMAS 口径修改论文：第一页先讲清交互贡献、点名解概念或激励性质、让博弈与智能体易于理解、每项主张配证明或多智能体实验，并压进 8 页双栏正文加参考文献且保持双盲。"
examples_zh:
  - "帮我改写 AAMAS 论文第一页，让多智能体交互贡献更突出"
  - "这篇 AAMAS 稿件超页了，帮我压缩同时保留博弈定义和实验"
examples_ar:
  - "استخدم أسلوب الكتابة AAMAS لهذه المهمة"
  - "ساعدني في تطبيق أسلوب الكتابة AAMAS على مشروعي الحالي"
---

# AAMAS Writing Style

Use this when revising the main paper. AAMAS papers need a compact statement of why an
*interaction* result matters and enough detail for a game theorist and an empiricist to both
validate it.

## Revision rules

- Put the interaction contribution on the first page: the multiagent problem, why single-agent
  or centralized fixes fail, the mechanism or learning rule, the strategic property, and the
  evidence.
- Name the solution concept or incentive property (Nash, correlated, coarse-correlated,
  no-regret, dominant-strategy truthful, Pareto); an unnamed "equilibrium" is a review flag.
- Make the game legible: agents, actions, information structure, and payoffs stated once and
  clearly.
- Pair every major claim with a proof sketch, a self-play or population experiment, or a
  deployment result.
- Use the 8-page body for the core argument and push long proofs, extra opponents, and extended
  ablations to the appendix (references are unlimited, so cite generously).
- Keep double-blind wording in self-citations, prior-system references, acknowledgements, and
  artifact descriptions.

## Interaction-first discipline

- State early why the result is genuinely multiagent - what breaks if the other agents are
  frozen into a static environment. If nothing breaks, the AAMAS framing does not hold.
- Give each theorem a body-level proof sketch; the appendix proof supports the sketch but never
  replaces it.
- Keep the game's information structure visible; who knows what and when is where multiagent
  proofs live or die.
- Separate a *proved* strategic property from an *observed* one; mixing "is truthful" and
  "appears cooperative" in one paragraph is a credibility leak here.

## Sentence-level rewrites

| Draft pattern | AAMAS-safe rewrite |
|---|---|
| "Our agents outperform the baselines..." | "reduce social cost by X (SE Y) over Z seeds against held-out opponents" |
| "The agents reach equilibrium..." | "converge to a coarse-correlated equilibrium (Def. 2) under Assumptions 1-3" |
| "The mechanism is fair and efficient..." | "is dominant-strategy truthful (Thm. 1) with efficiency loss bounded by ... (Thm. 2)" |
| "In a multiagent setting..." | Name the game, the number of agents, and the information structure |

## Vignette: compressing into eight two-column pages

A draft with two theorems, a mechanism, six figures, and a sprawling related-work section: keep
both theorem statements with one sketch each, the mechanism definition, and the two
decision-critical figures (truthfulness-under-learning and the efficiency gap); compress related
work into precise contrasts; move secondary lemmas and four figures to the appendix with forward
references. The test of a good cut: a reviewer reconstructs the whole interaction argument
without opening the supplement.

## Output format

```text
[Writing diagnosis] clear / interaction-buried / concept-unnamed / overloaded
[First-page fix] <new interaction framing>
[Claim discipline] <claim -> proof / experiment / limitation>
[Compression cuts] <move / delete / merge>
[Anonymity edits] <phrases to rewrite>
```
