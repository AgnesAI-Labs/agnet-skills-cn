---
name: "joc-theory-building"
name_ar: "بناء النظرية — JoC"
description: >-
  Use when building the theoretical argument of a Journal of Communication (JoC) manuscript into a field-level contribution — whether the work is mechanistic-empirical, computational, interpretive, or critical. JoC rewards a clear, portable communication-theory argument over a bare finding. Structures the argument; it does not run analyses.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - joc
  - theory
examples:
  - Use joc theory building for this task
  - Help me apply joc theory building to my current project
name_zh: "《Journal of Communication》理论构建"
description_ar: "استخدمها عند بناء الحجة النظرية لمخطوطة Journal of Communication (JoC) إلى مساهمة على مستوى المجال — سواء كان العمل ميكانيكيًا تجريبيًا أو حسابيًا أو تفسيريًا أو نقديًا. تكافئ JoC حجة نظرية اتصال واضحة وقابلة للنقل أكثر من مجرد نتيجة. تنظم الحجة؛ ولا تجري التحليلات."
description_zh: "把《Journal of Communication》（JoC）稿件的论证提升为领域级贡献：无论是机理实证、计算、解释还是批判路径，都要给出清晰的传播学理论机制、范围条件和可观察含义，而不是只报告某个平台上的效应。"
examples_zh:
  - "审稿人说我的论文只是报告了某个平台的效应，帮我补上可迁移的传播学理论论证"
  - "帮我把这项实验的发现提炼成带机制和范围条件的传播学理论贡献"
examples_ar:
  - "استخدم بناء النظرية — JoC لهذه المهمة"
  - "ساعدني في تطبيق بناء النظرية — JoC على مشروعي الحالي"
---

# Theory & Argument Building (joc-theory-building)

At JoC a result is not a contribution until it is attached to an **argument communication researchers
can use elsewhere.** This skill turns findings into theory: explicit mechanisms, scope conditions, and
observable implications, in the idiom appropriate to your kind of work. Communication theory is the
journal's core — a paper that only documents an effect on one platform rarely clears the bar.

## When to trigger

- The empirics are strong but the "so what / why" is thin
- A reviewer said the paper is "atheoretical," "ad hoc," or "just an effect"
- You need to state mechanisms, assumptions, and scope conditions explicitly
- Connecting your work to (or revising) an established communication theory

## Build the argument (by mode of work)

### Empirical paper with a theory
1. **Concept** — define the key constructs precisely (e.g., exposure, framing, presence); distinguish
   from neighbors.
2. **Mechanism** — the communication process: who sends/receives what, through which channel, with what
   cognitive/affective/social step.
3. **Observable implications** — what we should see if the mechanism operates (and what we should
   *not* see). These become the tests in `joc-research-design`.
4. **Scope conditions** — which audiences, messages, and contexts the argument holds for. Portability ≠ universality.

### Computational / text-as-data paper
- State the **substantive communication question** before the pipeline; the method serves the theory.
- Make latent constructs (topics, frames, stance) **theoretically interpretable and validated**, not
  just statistically extracted.
- Translate computational patterns into **claims about communication processes** a reader can recognize.

### Interpretive / critical paper
- Make the **conceptual, cultural, or normative stakes** explicit and connect them to communicative life.
- Build the argument through **texts, practices, and reasons**, engaging the strongest counter-reading.
- Show what the argument lets the field **see or critique** that it could not before.

## The "portability" test (JoC-specific)

Ask: *Could a researcher in another communication subfield import this mechanism/concept to their own
problem?* If yes, you have a field-level contribution. If the argument only works for your exact
platform or message, tighten it into a general communication logic or reframe (back to
`joc-topic-selection`).

## The theory-contribution bar at JoC (calibration anchor, hedged)

A common substantive rejection at the ICA flagship is **"communication theory invoked but not
advanced."** Citing a theory is not moving it. Calibrate where a paper sits:

| Level | What the paper does to theory | JoC verdict (typical) |
|-------|-------------------------------|-----------------------|
| Applies | uses an existing framing/cultivation/agenda-setting account as-is | rarely enough alone |
| Extends | adds a scope condition or moderator to a known mechanism | competitive if consequential |
| Specifies | opens a mediating process a prior account left as a black box | strong fit |
| Reconceptualizes / adjudicates | redefines a construct, or pits two mechanisms | high-end contribution |

Quantitative, computational, and interpretive/critical papers can all reach the top tiers; the bar
is the **theoretical move**, not the method. A heuristic, not an editorial rule.

## Reviewer-pushback patterns and the theory-level fix

| Referee comment | Underlying gap | Fix at the argument stage |
|-----------------|----------------|---------------------------|
| "Theory invoked but not advanced" | applies, does not extend | name the boundary or black box opened |
| "Effect without a mechanism" | no process | state the cognitive/affective/social step and how it is observed |
| "Why doesn't this travel?" | scope conditions absent | give where the mechanism holds and breaks |
| "Construct slippage" | measured thing isn't the construct | re-anchor the definition; split from neighbors |

## Worked micro-example: from effect to mechanism (illustrative)

A computational study finds local-news outlets covering a wildfire used **more thematic than episodic
framing** — descriptive as a bare finding. Lifted to a JoC argument: **outlet resource constraints**
drive a shift toward episodic framing under breaking-news pressure (mechanism), observable as a
within-outlet move in an event's first 48 hours (implication), holding for **under-staffed local
outlets** but not national desks (scope condition). A health-crisis or political-scandal scholar can
now import the resource-pressure → framing-shift mechanism — the portability test passes.

## Anti-patterns

- "Hypothesizing after results are known" (HARKing) — state theory before tests; preregister where possible
- A finding tied so tightly to one platform that it cannot travel
- Mechanisms named but never made observable
- Universal claims with no scope conditions (which audiences? which messages? which contexts?)
- Burying the argument under the empirics — the contribution paragraph must state it plainly

## Output format

```
【Core claim】one sentence
【Mechanism】the communication process / causal-logical story
【Constructs】defined + distinguished from neighbors
【Observable implications】testable consequences → research-design
【Scope conditions】which audiences / messages / contexts
【Portability】who else in communication can use this argument
【Next】joc-research-design
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — measurement, SEM, and text-as-data tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — JoC scope and contribution expectations
