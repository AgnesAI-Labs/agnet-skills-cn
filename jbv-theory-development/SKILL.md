---
name: "jbv-theory-development"
name_ar: "بناء النظرية — JBV"
description: >-
  Use when building the theoretical argument for a Journal of Business Venturing (JBV) manuscript — constructing a multidisciplinary mechanism (economics, psychology, sociology) for an entrepreneurial phenomenon, and choosing between hypothesis-testing and narrative/interpretive theorizing. Builds the argument; it does not pick the question (jbv-topic-selection) or run the analysis (jbv-data-analysis).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jbv
  - theory
  - development
examples:
  - Use jbv theory development for this task
  - Help me apply jbv theory development to my current project
name_zh: "《Journal of Business Venturing》理论构建"
description_ar: "استخدمها عند بناء الحجة النظرية لمخطوطة في Journal of Business Venturing (JBV) — تركيب آلية متعددة التخصصات (اقتصاد، علم نفس، علم اجتماع) لظاهرة ريادية، والاختيار بين اختبار الفرضيات والتأطير النظري السردي/التفسيري. تبني الحجة؛ ولا تختار السؤال (jbv-topic-selection) ولا تجري التحليل (jbv-data-analysis)."
description_zh: "为 Journal of Business Venturing 稿件搭建创业现象的理论论证：用经济学、心理学或社会学构建跨学科机制，并在假设检验式推理与叙事或解释型理论之间做选择。"
examples_zh:
  - "我的假设只是说 A 和 B 相关，帮我按 JBV 的要求补一个关于创业者机会识别的跨学科机制"
  - "这篇 Journal of Business Venturing 论文到底该走演绎假设还是叙事型理论，帮我判断一下"
examples_ar:
  - "استخدم بناء النظرية — JBV لهذه المهمة"
  - "ساعدني في تطبيق بناء النظرية — JBV على مشروعي الحالي"
---

# Theory Development (jbv-theory-development)

## When to trigger

- Your "hypotheses" are descriptive ("A relates to B in startups") with no entrepreneurial mechanism
- You need to choose the disciplinary engine — agency/real-options (economics), cognition/affect (psychology), networks/legitimacy (sociology)
- A handling editor or reviewer says the theory "could be about any organization, not entrepreneurship"
- You are deciding whether to write a deductive model or a narrative/interpretive theory

## JBV's theory bar

JBV elevates **"theories, narratives, and interpretations"** of the antecedents, mechanisms, and consequences of entrepreneurship. Two legitimate paths:

- **Hypothetico-deductive**: derive testable hypotheses from an explicit mechanism. The mechanism must be *about the entrepreneurial phenomenon* — opportunity, judgment under Knightian uncertainty, resource assembly under resource constraints, legitimacy of the new and unknown (liability of newness), founder identity, etc. — not a generic organizational process.
- **Narrative / interpretive**: build an interesting, internally coherent account or process theory of how entrepreneurial action unfolds. JBV's stance is broader than the strict deductive template of many top management journals — a compelling reconceptualization can be the contribution.

## Pick the disciplinary engine (and combine deliberately)

JBV is multidisciplinary *by design*. Make the lens explicit and consider integrating two:

- **Economics**: uncertainty vs. risk, search and experimentation, real options, information asymmetry and signaling in financing, incentives, selection markets.
- **Psychology**: entrepreneurial cognition, judgment and heuristics, self-efficacy, passion, affect, regulatory focus, grit, overconfidence.
- **Sociology**: networks, embeddedness, institutional logics, legitimacy, categories, status, social movements, regional/ecosystem structure.

State a clear mechanism: a causal/process chain with a why, scope conditions, and the entrepreneurial actor or activity at its center.

## Build moderation/mediation around the phenomenon

- Moderators should reflect entrepreneurial context — uncertainty, resource scarcity, novelty, ecosystem support, founder/team attributes — not generic firm covariates.
- Mediators should trace the entrepreneurial process (opportunity belief → action → outcome), making the mechanism observable.

## Checklist

- [ ] Mechanism is specific to the entrepreneurial phenomenon (not any organization)
- [ ] Primary disciplinary engine named; integration justified if multidisciplinary
- [ ] Mode chosen (deductive hypotheses vs. narrative/interpretive theory) and executed consistently
- [ ] Scope/boundary conditions of the theory stated
- [ ] Moderators/mediators reflect entrepreneurial context, not generic covariates
- [ ] Assumptions surfaced; a tension or orthodoxy is challenged, not just confirmed

## Anti-patterns

- **Generic-org theory in a startup costume** — the mechanism would read identically for an incumbent.
- **Hypothesis salad** — many predictions, no unifying entrepreneurial mechanism.
- **Borrowing a construct without a boundary** — importing a psychology/sociology construct with no scope for the entrepreneurial setting.
- **Pretend deduction (HARKing)** — hypotheses reverse-engineered from results.


## Theory pass for Journal of Business Venturing

Treat this skill as an executable review pass, not a prose hint. First lock the entrepreneurial mechanism, level of analysis, evidence design, and boundary conditions for ventures; then judge whether the current manuscript answers the venue's real reader: entrepreneurship reviewers who ask whether the paper advances venture formation, opportunity, founder, or ecosystem theory.

- **Do the pass:** Name the construct, mechanism, boundary condition, and falsifiable implication separately; do not let a literature summary masquerade as theory.
- **Return a ledger:** give `claim / evidence / risk / manuscript location` rows, so the next agent can edit rather than rediscover the issue.
- **Sibling guard:** compare against Entrepreneurship Theory and Practice for broader entrepreneurship, Strategic Entrepreneurship Journal for strategy interface, AMJ for general management; if a sibling owns the contribution, recommend re-routing before polishing format.
- **Stop condition:** do not give submission-ready advice until the pack's `resources/official-source-map.md` has been checked for volatile rules and the manuscript has one concrete fix for the largest venue-specific risk.

## Output format

```
【Phenomenon mechanism】the entrepreneurial why, in one chain ...
【Engine】economics / psychology / sociology (+ integration) ...
【Mode】deductive hypotheses | narrative-interpretive theory ...
【Hypotheses or propositions】H1..Hk / P1..Pk ...
【Boundary conditions】...
【Tension challenged】...
【Next step】jbv-literature-positioning
```
