---
name: "cps-theory-building"
name_ar: "بناء نظرية CPS"
description: >-
  Use when building or sharpening the theoretical argument of a Comparative Political Studies (CPS) manuscript so it yields portable, testable comparative implications. Builds the mechanism and its observable implications; it does not run the empirics.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - cps
  - theory
examples:
  - Use cps theory building for this task
  - Help me apply cps theory building to my current project
name_zh: "《Comparative Political Studies》理论构建"
description_ar: "استخدمه عند بناء أو شحذ الحجة النظرية لمخطوطة Comparative Political Studies (CPS) بحيث تنتج آثاراً مقارنة قابلة للنقل والاختبار. يبني الآلية وآثارها القابلة للملاحظة؛ ولا يشغّل الجانب التجريبي."
description_zh: "为 CPS 稿件构建可迁移、可检验的比较政治理论，把机制、适用边界和可观察含义写清，能预测跨案例差异及机制何时失效，适用于把比较谜题转化为理论的阶段。"
examples_zh:
  - "帮我把这个比较政治谜题提炼成带边界条件的机制理论"
  - "审稿人说我的理论只是贴标签，帮我补上可检验的跨案例含义"
examples_ar:
  - "استخدم بناء نظرية CPS لهذه المهمة"
  - "ساعدني في تطبيق بناء نظرية CPS على مشروعي الحالي"
---

# Theory Building (cps-theory-building)

CPS rewards arguments that travel. A good CPS theory is a **mechanism with scope conditions** that
generates observable implications a comparativist can test in more than one setting. Theory can be
verbal-causal, formal/game-theoretic, or comparative-historical — but it must do more than label; it
must predict *what should differ across cases* and *when the mechanism turns off*.

## When to trigger

- Turning a comparative puzzle into a stated argument with implications
- A reviewer said the paper "lacks a theory," "is descriptive," or "the mechanism is a black box"
- Your finding has no portable claim — nothing another comparativist could import
- You need to specify scope conditions and the contrast with the rival from `cps-literature-positioning`

## What a CPS argument must deliver

1. **A named mechanism.** State the causal process in one sentence: *actor → incentive/constraint →
   behavior → outcome*. Give it a portable name so it can be cited and carried.
2. **Observable implications.** List 2–4 predictions, including at least one that **distinguishes your
   mechanism from the rival** (not just "outcome happens").
3. **Scope conditions.** Say where the mechanism should hold and where it should *fail*. A theory that
   predicts everything predicts nothing; scope conditions make it comparative and falsifiable.
4. **Comparative statics / variation.** State how the outcome should change as the key cause varies
   across cases or over time — this is what the design (`cps-research-design`) will exploit.
5. **Micro-foundations where the claim is macro.** If the argument is about regimes or systems, name the
   actor-level behavior that must hold for the macro pattern to obtain.

## Modes of theorizing in CPS

| Mode | Strength | Watch out for |
|------|----------|---------------|
| Verbal-causal | Accessible, flexible | vague mechanism, unfalsifiable scope |
| Formal / game-theoretic | Precise comparative statics | model-empirics gap; assumptions doing all the work |
| Comparative-historical | Process and sequence, path dependence | selection on the outcome; ad hoc periodization |
| Typological | Organizes variation | categories without a mechanism behind them |

## The portability test (CPS-specific)

Write one sentence: *"In a different region/regime — say ___ — the same mechanism predicts ___."* If you
cannot, the argument is a local description, not a comparative theory. Then write the **distinguishing
implication**: *"If the rival account were right instead of mine, we would see ___; my mechanism
predicts ___ instead."*

## Checklist

- [ ] Mechanism stated in one sentence, with a portable name
- [ ] 2–4 observable implications, at least one distinguishing the rival
- [ ] Scope conditions: where it holds and where it fails
- [ ] Comparative statics stated (how outcome moves with the cause)
- [ ] Micro-foundations supplied if the claim is macro-level
- [ ] Portability sentence written for a second setting

## Anti-patterns

- A label masquerading as a mechanism ("institutions matter")
- No scope conditions — the theory "explains" every case, so it is unfalsifiable
- Formal model whose comparative statics are never tested, or a loose analogy to the empirics
- Comparative-historical narrative that selects on the outcome
- A finding with no portable claim — nothing another comparativist could carry to a new case

## Output format

```
【Mechanism】one sentence: actor → incentive → behavior → outcome (+ portable name)
【Observable implications】incl. the one distinguishing the rival
【Scope conditions】holds where / fails where
【Comparative statics】how outcome moves with the cause
【Portability】a named second setting where it should also hold
【Next】cps-research-design
```

## Supplementary resources

- [`../../resources/exemplars/library.md`](../../resources/exemplars/library.md) — verified CPS papers with portable mechanisms
- [`../../resources/worked-examples/01-introduction.md`](../../resources/worked-examples/01-introduction.md) — argument stated early in CPS house style
