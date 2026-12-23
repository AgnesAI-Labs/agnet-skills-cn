---
name: "icde-review-process"
name_ar: "عملية مراجعة ICDE"
description: >-
  Use when explaining or planning around IEEE ICDE peer review: the two-round-per-edition structure, area-chair-coordinated assignment with at least three reviewers, the rebuttal and binary Accept/Reject of ICDE 2027 (Revise & Resubmit in ICDE 2026), single-blind dynamics, how a builder-heavy committee reads a systems paper, and how outcomes feed IEEE Xplore.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - icde
  - review
  - process
examples:
  - Use icde review process for this task
  - Help me apply icde review process to my current project
name_zh: "ICDE 审稿流程"
description_ar: "استخدمه عند شرح مراجعة الأقران في IEEE ICDE أو التخطيط حولها: بنية الجولتين لكل طبعة، والإسناد المنسق من رئيس المجال مع ثلاثة مراجعين على الأقل، والرد والقرار الثنائي قبول/رفض في ICDE 2027 (مراجعة وإعادة تقديم في ICDE 2026)، وديناميكيات التعمية الأحادية، وكيف تقرأ لجنة كثيفة البنّائين ورقة أنظمة، وكيف تغذي النتائج IEEE Xplore."
description_zh: "解释和规划 IEEE ICDE 的审稿机制：每届两轮投稿、领域主席协调至少三位审稿人、ICDE 2027 的审稿回复后二选一（2026 届为修改重投）、单盲评审的实际影响，以及偏重系统实现的委员会如何读一篇数据系统论文并最终进入 IEEE Xplore。"
examples_zh:
  - "ICDE 的两轮审稿分别在什么时候？我该选哪一轮投"
  - "ICDE 审稿人都是系统方向，他们最看重论文里的哪些部分？"
examples_ar:
  - "استخدم عملية مراجعة ICDE لهذه المهمة"
  - "ساعدني في تطبيق عملية مراجعة ICDE على مشروعي الحالي"
---

# ICDE Review Process

Use this to reason about review-stage strategy. Reopen the current call, important-dates page,
and any reviewer instructions before making process claims; ICDE re-declares its review model
each edition.

## Process model

- ICDE takes research papers in **two rounds per edition** (ICDE 2027: ≈June and November).
  Each paper draws **at least three reviewers**, coordinated by an **area chair** who
  synthesizes the reviews into a recommendation.
- ICDE 2027 runs each round as reviews → **author rebuttal** (Round 1: August 8-15, 2026;
  Round 2: January 8-15, 2027) → **Accept or Reject**, with a meta-review: "There will be no
  revisions." The ICDE 2026 model had instead run **two reviewing phases** inside a round
  (Revise & Resubmit, Accept, or Reject, then a ≈4-week revision and re-review). The review
  model is re-declared each edition; read the live call.
- Review is **single-blind**: reviewers see author identity; authors do not see reviewers. This
  changes the calculus — reputational priors exist, so the paper must earn belief on evidence,
  not on names.
- A **Round 1 reject is terminal for the edition**; the paper cannot re-enter Round 2. That
  raises the stakes on getting the evaluation right the first time.
- Accepted papers publish in **IEEE Xplore**; camera-ready compliance and IEEE metadata matter
  as much as the acceptance itself.

## Who reviews here

- The committee is **builder-heavy**: reviewers who have implemented indexes, optimizers, and
  storage engines. They read an evaluation the way an engineer reads a benchmark — skeptical of
  untuned baselines, single-point results, and hidden costs.
- Because scope overlaps SIGMOD and VLDB, at least one reviewer will likely know the nearest
  prior system intimately; a novelty claim that ignores it is caught, not skimmed past.
- Borderline systems papers usually fail on one of three edges: an untuned or unfair baseline, a
  performance claim with no operating point, or a mechanism whose benefit is never isolated by
  an ablation.

## Scoring leverage table

| Review dimension | What raises it | What sinks it |
|---|---|---|
| Novelty | A named mechanism a builder could not have trivially derived | "Yet another index" with no isolable new idea |
| Evaluation | Tuned baselines, scale curves, variance, disclosed cost | Single-point wins on one synthetic workload |
| Soundness | Ablations that isolate the mechanism's contribution | Gains that could come from unrelated engineering |
| Reproducibility | Runnable supplement whose availability is evident | Empty or unrunnable supplemental material |
| Significance | A primitive an ecosystem can adopt | A narrow tweak with no downstream reach |

## Stage-by-stage realism

- **Reviews + rebuttal:** read them as the area chair will — is the central evaluation objection
  answerable in a one-week rebuttal from evidence already in the paper? In ICDE 2027 there is
  no later revision, so the rebuttal is the only lever.
- **Revision re-review (editions with R&R, e.g. ICDE 2026):** the same reviewers check the
  list; unrequested scope changes hurt.
- **Decision:** one unresolved fairness or cost objection outweighs several resolved clarity
  nits, because a builder-heavy committee anchors on the evaluation.
- **Round choice as strategy:** since Round 1 rejects skip the edition, aiming an immature
  evaluation at the earlier round is a common self-inflicted loss.

## Output format

```text
[Current stage] submitted / reviews + rebuttal / revision (R&R editions only) / decision / camera-ready
[Round] Round 1 or Round 2 (edition)
[Decision actors] <reviewers / area chair / program chairs>
[Likely leverage] <novelty / evaluation / soundness / reproducibility>
[Central objection] <the one thing the area chair will weigh most>
[Next response move] <one action>
```
