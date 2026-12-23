---
name: "joe-contribution-framing"
name_ar: "صياغة المساهمة — JoE"
description: >-
  Use when a Journal of Econometrics (JoE) manuscript has a correct result but fails to articulate why it matters to econometrics. Frames the methodological contribution as a general, reusable advance rather than a narrow technical fix.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - joe
  - contribution
  - framing
examples:
  - Use joe contribution framing for this task
  - Help me apply joe contribution framing to my current project
name_zh: "《Journal of Econometrics》贡献凝练"
description_ar: "استخدمها عندما تحتوي مخطوطة Journal of Econometrics (JoE) على نتيجة صحيحة لكنها تفشل في بيان لماذا تهم الاقتصاد القياسي. تؤطّر المساهمة المنهجية كتقدم عام قابل لإعادة الاستخدام لا كإصلاح تقني ضيق."
description_zh: "当《Journal of Econometrics》（JoE）稿件的结果正确却没说清为什么对计量经济学重要时，把方法贡献框定为可推广、可复用的普适推进，而不是一次性的技术修补。"
examples_zh:
  - "审稿人说我的估计量承认正确但不知道谁会用，帮我重写贡献陈述让它成为通用方法"
  - "帮我把这个计量方法的小修正提炼成对计量经济学领域有普遍意义的贡献"
examples_ar:
  - "استخدم صياغة المساهمة — JoE لهذه المهمة"
  - "ساعدني في تطبيق صياغة المساهمة — JoE على مشروعي الحالي"
---

# Contribution Framing (joe-contribution-framing)

## When to trigger

- The paper proves something true but the "so what for econometrics?" is unstated
- The abstract/intro describe *what you did* but not *what the field gains*
- The method looks like a one-off fix rather than a reusable tool
- A referee could say "correct, but why should anyone use this?"

## Why framing matters at JoE

The *Journal of Econometrics* rewards **substantive methodological contributions** — advances that change how econometricians identify, estimate, test, decide, or predict. A technically correct result that is framed as a narrow patch reads as incremental; the same result framed as a **general principle with a class of applications** reads as a contribution. Editors screen first and send only suitable papers to referees, so the framing in the abstract and introduction is part of clearing that screen. The contribution must be legible to a methodologist who does not work on your exact model.

## Framing the contribution

1. **Name the general problem class.** Not "an estimator for model M," but "a way to do valid inference whenever [condition] holds" — then show M is a leading instance.
2. **State the advance as a property, not a procedure.** Weaker assumptions, broader validity, an oracle/efficiency property, uniform size control, computational feasibility with the same guarantees.
3. **Map the reach.** Which existing methods does this improve, generalize, or correct? Where else does the same idea transfer? Reuse the lineage from `joe-literature-positioning`.
4. **Anchor in economics.** JoE prizes methods motivated by and useful for economic data — say which econometric settings (endogeneity, dependence, heterogeneity, high dimension, nonstationarity) the advance unlocks.
5. **Be honest about scope.** Over-claimed generality invites a one-citation rebuttal; a precisely-bounded contribution is more credible and more publishable.

## Calibrating to the venue

- A purely empirical payoff is **not** the contribution here; the methodological advance is. If the only novelty is an application, the paper is out of scope (see `joe-topic-selection`).
- If the contribution is a clean theorem with no application, consider adding an econometric anchor and illustration — pure statistical theory may be steered toward a statistics-oriented venue.
- If the work fits an active **Themed or Annals Issue**, frame the contribution to that theme's question (see `joe-review-process`).

## Anti-patterns

- "We propose an estimator for [narrow model]" with no statement of the general principle
- Listing technical steps as if they were the contribution
- Claiming sweeping generality the theorems do not support
- Burying the contribution under notation instead of stating it in the abstract


## Contribution pass for Journal of Econometrics

Use this as a second-pass capability check. First lock the estimand or theorem, assumptions, asymptotic/simulation evidence, and applied relevance; then test whether the manuscript addresses econometrics reviewers who expect methodological novelty, assumptions, simulation or empirical illustration, and reproducibility.

- **Primary move:** Translate the result into who learns what, which mechanism changes, and which rival explanation is ruled out; keep the claim narrower than the evidence.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against Econometric Theory for proof-first work, JBES for applied statistical methods, Quantitative Economics for economics-theory methods; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Problem class】the general problem solved (not the single model)
【Advance as a property】weaker assumptions / efficiency / uniform validity / feasibility
【Reach】methods improved/generalized; where the idea transfers
【Economic anchor】settings this unlocks
【Scope honesty】what it does NOT cover
【One-sentence contribution】for the abstract
【Next step】joe-tables-figures
```
