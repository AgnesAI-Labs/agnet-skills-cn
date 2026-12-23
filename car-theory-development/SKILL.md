---
name: "car-theory-development"
name_ar: "تطوير نظرية CAR"
description: >-
  Use when building the conceptual engine of a Contemporary Accounting Research (CAR) manuscript — the economic or behavioral mechanism, predictions/hypotheses, or the formal model — adapted to whether the paper is archival, experimental, analytical, or qualitative. Builds the argument; it does not run estimation (car-data-analysis) or frame the contribution (car-contribution-framing).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - car
  - theory
  - development
examples:
  - Use car theory development for this task
  - Help me apply car theory development to my current project
name_zh: "《Contemporary Accounting Research》理论构建"
description_ar: "تُستخدم عند بناء المحرك المفاهيمي لمخطوطة Contemporary Accounting Research (CAR) — الآلية الاقتصادية أو السلوكية، أو التوقعات/الفرضيات، أو النموذج الشكلي — مع التكيّف بحسب ما إذا كان البحث أرشيفيًا أو تجريبيًا أو تحليليًا أو نوعيًا. يبني الحجة؛ ولا ينفذ التقدير (car-data-analysis) أو يؤطر المساهمة (car-contribution-framing)."
description_zh: "为 Contemporary Accounting Research 稿件构建概念引擎，依据档案、实验、分析或定性传统发展经济/行为机制、预测假设或形式模型，避免没有机制的相关性陈述。"
examples_zh:
  - "我的 CAR 档案研究只有关联没有机制，帮我构建理论预测"
  - "这篇 CAR 实验缺少能定方向的理论，帮我补上机制和假设"
examples_ar:
  - "استخدم تطوير نظرية CAR لهذه المهمة"
  - "ساعدني في تطبيق تطوير نظرية CAR على مشروعي الحالي"
---

# Theory & Prediction Development (car-theory-development)

## When to trigger

- Predictions are descriptive ("X is associated with Y") with no mechanism
- An analytical paper has equations but no clear economic intuition
- An experiment lacks a theory that pins down the predicted direction and the process
- A reviewer says "this is atheoretical" or "the predictions don't follow from the framework"

## CAR develops theory differently by tradition

Because CAR is method-agnostic, "theory development" means different things across its traditions, and a reader should never be able to swap in a generic management-theory template:

- **Archival / capital-markets.** Ground predictions in economics-based frameworks (information asymmetry and disclosure, agency and contracting, market efficiency and the properties of accounting numbers). Derive *directional, falsifiable* predictions and, critically, predict **cross-sectional variation** — the moderators that make the effect stronger or weaker are where the theoretical content lives. State the maintained assumptions linking the accounting construct to the market outcome.
- **Experimental.** Specify the **psychological/economic process** (e.g., motivated reasoning, mental accounting, ambiguity, incentives) that produces the effect, then design predictions that *isolate* that process — including a predicted mediator and the conditions under which the effect reverses or vanishes. Theory must justify the manipulation, not just the dependent variable.
- **Analytical / modeling.** The model *is* the theory. State the setting, players, information structure, timing, and equilibrium concept; derive results as propositions with proofs; and translate each comparative static into an **empirical or institutional implication**. The contribution is the economic insight, not the algebra.
- **Field / qualitative.** Build theory inductively from the data; make the abductive logic from observations to constructs explicit and traceable.

## Predictions and hypotheses

- Write each prediction so the data could falsify it; state sign and, where possible, relative magnitude.
- For mediation/process claims, theorize the mechanism *before* testing it.
- Distinguish the maintained assumptions (untested) from the tested predictions.

## Checklist

- [ ] The mechanism is named and its logic is explicit, not assumed
- [ ] Predictions are directional and falsifiable; cross-sectional/conditional predictions stated
- [ ] (Analytical) assumptions, equilibrium concept, and the intuition behind each result are stated
- [ ] (Experimental) the predicted process/mediator and reversal conditions are specified
- [ ] Predictions map cleanly to constructs the chosen method can measure or manipulate

## Anti-patterns

- **Association dressed as theory**: "we expect X relates to Y" with no why.
- **Algebra without intuition** (analytical) or **DV-only theory** (experimental) that ignores the process.
- **Borrowed-template theory** that ignores accounting's information/contracting context.


## Operating pass for Contemporary Accounting Research

Use this as a second-pass capability check. First lock the accounting construct, setting, identification or theory, and disclosure/market/organizational implication; then test whether the manuscript addresses accounting reviewers who expect accounting-specific constructs, credible design, and contribution to reporting, auditing, tax, or governance debates.

- **Primary move:** Return a claim-evidence-risk ledger; every recommendation must point to a manuscript location or missing artifact.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against The Accounting Review for US flagship breadth, JAR for Chicago-style accounting research, JAE for economics/accounting interface; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Tradition】archival / experimental / analytical / qualitative
【Mechanism】the economic/behavioral logic ...
【Predictions/Hypotheses】H1..Hn, signs, conditional/cross-sectional ...
【Assumptions】maintained vs. tested (or model primitives) ...
【Process】predicted mediator / equilibrium intuition ...
【Next step】car-literature-positioning or car-methods
```
