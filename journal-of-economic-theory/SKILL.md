---
name: "journal-of-economic-theory"
name_ar: "دليل التقديم إلى مجلة النظرية الاقتصادية (JET)"
description: >-
  Use when targeting Journal of Economic Theory (JET) or deciding whether a pure economic theory manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - journal
  - economic
  - theory
examples:
  - Use journal of economic theory for this task
  - Help me apply journal of economic theory to my current project
name_zh: "《Journal of Economic Theory》期刊匹配"
description_ar: "استخدم هذه المهارة عند استهداف مجلة النظرية الاقتصادية (JET) أو عند تحديد ما إذا كانت مخطوطة في النظرية الاقتصادية الخالصة تناسب هذه المجلة. تضمّن ملاءمة المجلة، وصياغة الإطار، ومعيار المنهج والأدلة، وأسلوب المجلة، وإعادة التحقق الرسمي من التقديم، ومبادئ الرفض المكتبي."
description_zh: "《Journal of Economic Theory》（JET）发表决策理论、一般均衡、博弈论、机制设计和经济学基础理论等领域的纯理论文章，胜出的论文必须证明一个正确、一般且有分量的定理；该技能评估纯经济理论稿件是否适合本刊，评判标准是结果的普遍性、新颖性和深度，而非实证相关性。"
examples_zh:
  - "我的机制设计定理够不够投 Journal of Economic Theory？帮我评估理论贡献"
  - "帮我把这篇博弈论论文按 JET 对定理通用性和深度的要求打磨引言"
examples_ar:
  - "استخدم دليل التقديم إلى مجلة النظرية الاقتصادية (JET) لهذه المهمة"
  - "ساعدني في تطبيق دليل التقديم إلى مجلة النظرية الاقتصادية (JET) على مشروعي الحالي"
---

# Journal of Economic Theory (journal-of-economic-theory)

## Journal positioning

The Journal of Economic Theory (JET) is a field-defining outlet for pure economic theory — decision theory, general equilibrium, game theory, mechanism design, and the foundations of economic reasoning. The paper that wins here proves a theorem that is correct, general, and consequential, advancing the theory itself rather than illustrating it with an application. The readership is economic theorists, so the contribution is judged on generality, novelty, and the depth of the result, not on empirical relevance.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the publisher's own site or submission system.

## When to trigger

- The author names JET (or a top theory outlet) as the target venue.
- A paper proves a general theoretical result and the author is choosing among theory venues.
- An applied-theory or modeling paper needs re-framing to make clear whether the contribution is the theory (here) or the application (elsewhere).
- The author needs JET's desk-reject risks and a credible theory / general-interest alternative list before submitting.

## Scope & topic fit

- Decision theory: choice under risk and uncertainty, ambiguity, time preference, and the axiomatic foundations of preferences.
- General equilibrium: existence, efficiency, dynamics, incomplete markets, and the structure of competitive economies.
- Game theory: solution concepts, equilibrium refinements, learning, repeated and dynamic games, and information.
- Mechanism and market design, social choice, and the theory of contracts, matching, and information economics.

## Method & evidence bar

- Theorems with complete, rigorous, correct proofs are the entire deliverable; assumptions must be stated precisely and their necessity made transparent.
- Results should be general — robust to the natural extensions a theorist would ask about — and positioned as advancing the relevant theoretical frontier.
- Examples and counterexamples are expected to delimit the result; the proof technique itself can be part of the contribution.
- No empirical or quantitative evidence is required; the bar is the importance, generality, and correctness of the theory.

## Structure & house style

- The introduction states the theoretical question, the existing gap, the main result in words, and why it matters for theory, before the formal development.
- Make the contribution explicit against the closest theoretical work; separate primitives, the main theorem, and corollaries cleanly.
- The journal uses an unstructured abstract and JEL codes; a supplementary appendix may carry long proofs and additional results while the main text stays readable.
- Notation must be standard and consistent; the logical flow from assumptions to theorem to discussion should be transparent.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Search the live site for "Journal of Economic Theory guide for authors / submission guidelines" and follow the current Elsevier version, not a third-party broker's copy.
- Re-check formatting, abstract/JEL codes, reference style, and the supplementary-appendix / proof policy.
- Re-check any structured-submission requirements and the current expectations for supplementary material on the editorial system.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why a theorist should care — what the theorem establishes that was not known or general before.
- [ ] The contribution is stated as a theorem / general result / proof technique, not as an application or empirical claim.
- [ ] The introduction positions the paper against the relevant theoretical literature and frontier.
- [ ] Proofs are complete and correct; assumptions are minimal and their roles transparent; examples delimit the result.
- [ ] The result's generality and robustness to natural extensions are addressed.

## Common desk-reject triggers

- A narrow extension of a known result with no new technique and no added generality.
- Proofs that are incomplete, hand-waved, or wrong.
- An applied or empirical paper with a thin model dressed up as a theory contribution.
- A modeling exercise whose "result" is a numerical example rather than a general theorem.

## Re-routing decision

- Game theory and behavioral/experimental-adjacent theory → `games-and-economic-behavior`; econometric/identification theory → `journal-of-econometrics`.
- General-interest theory with a consequential result → `american-economic-review` or `aej-microeconomics`; finished, field-defining theory → `econometrica`.
- IO-flavored strategic theory with market application → `rand-journal-of-economics`; quantitative macro mechanism → `journal-of-monetary-economics`.
- A theory built mainly to deliver an empirical or policy point → the relevant applied/field journal (`journal-of-public-economics`, `journal-of-international-economics`).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of Economic Theory
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the theorem's generality and rigor clear this venue's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / JEL / supplementary proof appendix / formatting>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
