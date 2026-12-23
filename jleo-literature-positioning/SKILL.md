---
name: "jleo-literature-positioning"
name_ar: "تحديد الموقع في الأدبيات — JLEO"
description: >-
  Use when staking a Journal of Law, Economics, and Organization (JLEO) manuscript's contribution against the new-institutional / positive-political-economy frontier — locating it relative to Williamson/North/Weingast and to sibling journals. Sharpens the contribution claim; it does not write the literature review prose.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jleo
  - literature
  - positioning
examples:
  - Use jleo literature positioning for this task
  - Help me apply jleo literature positioning to my current project
name_zh: "《Journal of Law, Economics, and Organization》文献定位"
description_ar: "استخدمها عند تثبيت مساهمة مخطوطة Journal of Law, Economics, and Organization (JLEO) مقابل حدود الاقتصاد المؤسسي الجديد/الاقتصاد السياسي الإيجابي — بتحديد موقعها نسبيًا إلى Williamson/North/Weingast والمجلات الشقيقة. تصقل ادعاء المساهمة؛ ولا تكتب نص مراجعة الأدبيات."
description_zh: "为新制度经济学与实证政治经济学前沿的 JLEO 稿件定位（Williamson、North、Weingast 等）和邻近期刊，精确说明概念贡献而非首次在某地研究某主题。"
examples_zh:
  - "帮我重写 JLEO 稿件的贡献定位，说清它相对 Williamson 和 North 的新意"
  - "审稿人说到制度经济学文献里看不出新在哪，帮我画清文献坐标和贡献"
examples_ar:
  - "استخدم تحديد الموقع في الأدبيات — JLEO لهذه المهمة"
  - "ساعدني في تطبيق تحديد الموقع في الأدبيات — JLEO على مشروعي الحالي"
---

# Literature Positioning (jleo-literature-positioning)

## When to trigger

- A referee or coauthor says "what is new here relative to the existing institutional-economics literature?"
- The paper cites the canon (Williamson, Coase, Hart–Moore, North–Weingast) but does not say where it sits among them
- The contribution reads as "first to study X in setting Y" rather than a conceptual advance
- The literature review is a list of papers, not a map with the paper's coordinates marked
- You are unsure whether the relevant frontier is the TCE/firm-theory literature or the PPE/institutions literature

## How to position at JLEO

JLEO's readers are institutional and organizational economists and PPE scholars. A contribution lands when it is placed precisely on the **right frontier** and named as one of a small number of recognized move-types. Work through this:

1. **Pick the frontier, not "the literature."** JLEO spans at least four conversations: (a) transaction-cost economics / governance choice; (b) theory of the firm and contracts (property rights, incomplete contracts, residual control); (c) positive political economy (legislatures, courts, bureaucracies, federalism, separation of powers); (d) institutions and economic performance (credible commitment, rule of law, development). State which conversation you are joining; secondary frontiers come second.
2. **Name the canonical anchors.** Position relative to the load-bearing references — Coase, Williamson, Klein–Crawford–Alchian, Grossman–Hart–Moore, Holmström, North, North–Weingast, McCubbins–Noll–Weingast, Tirole. Not as a name-drop, but as "the closest prior result is ___; I differ because ___."
3. **Classify your contribution.** JLEO rewards: a new mechanism, a new institutional comparison (governance form A vs. B), a formalization of a previously verbal institutional argument, a credible empirical test of a previously untested institutional prediction, or a measurement of an organizational object. State which.
4. **Distinguish from the price-theory and org-theory neighbors.** Make explicit why this is JLEO and not JLE (market/price effects), Org Science (behavioral org-theory), or a pure-theory journal.

## Contribution-type table

| Contribution type | What the positioning must show | JLEO referee's question |
|-------------------|--------------------------------|-------------------------|
| New institutional mechanism | The mechanism is absent from the named anchors | "Is this genuinely new, or a relabeling of hold-up/agency?" |
| New governance comparison | Why form A vs. B was not previously adjudicated | "Is the comparison clean, or confounded by selection?" |
| Formalizing a verbal argument | The prior argument was informal; your model adds discipline | "Does the model deliver predictions the words could not?" |
| Testing an institutional prediction | The prediction was untested with credible design | "Is the test a fair test of the theory?" |
| Measuring an organizational object | The object was unmeasured / poorly measured | "Does the measure capture the governance construct?" |

## Checklist

- [ ] The exact frontier (TCE / firm-theory / PPE / institutions-and-growth) is named, not "the literature"
- [ ] The two or three closest prior papers are named, with the delta to each stated in one line
- [ ] The contribution is classified as one recognized move-type, not "first to study"
- [ ] Canonical anchors (Williamson/Coase/GHM/North-Weingast etc.) are engaged, not just cited
- [ ] The positioning makes clear why JLEO and not JLE / Org Science / a pure-theory outlet
- [ ] No invented citations; exemplar papers verified before being named

## Anti-patterns

- "First to study X in country/industry Y" as the whole contribution — JLEO wants a conceptual delta
- A literature review that lists papers without marking the manuscript's own coordinates
- Citing Williamson/North as decoration while the actual frontier is a narrow applied-micro literature
- Claiming novelty against a frontier you have not actually surveyed (the assigned referee wrote it)
- Positioning against JLE's price-theory literature when the paper is organizational, blurring the boundary

## Worked vignette (illustrative)

A paper on franchising contracts starts its positioning as "we study franchising in retail" — a setting, not a frontier. The fix names the conversation (transaction-cost / contract-theory on the make-or-buy and royalty-vs-fee margin), then the two closest anchors: the prior TCE work explaining ownership by outlet monitoring cost, and the agency work explaining royalty rates by effort substitutability. The delta is stated in one line each ("we differ because we observe a within-chain shock to monitoring cost that prior cross-sectional work could not exploit"), and the contribution is classified as a *test* of a previously cross-sectional governance prediction. Now a JLEO referee can place the paper and judge the test, instead of asking "what is new?"

## Output format

```text
【Journal】The Journal of Law, Economics, and Organization (JLEO)
【Skill】jleo-literature-positioning
【Frontier joined】TCE / theory-of-the-firm / PPE / institutions-and-growth
【Closest prior (2-3) + delta】___ ; I differ because ___
【Contribution type】mechanism / governance comparison / formalization / test / measurement
【Canonical anchors engaged】Coase / Williamson / GHM / North-Weingast / ...
【Sibling boundary】why JLEO and not JLE / Org Science / pure theory
【Verdict】pass / revise / reroute
【Next skill】jleo-identification
```
