---
name: "aamas-supplementary"
name_ar: "المواد التكميلية AAMAS"
description: >-
  Use when preparing AAMAS supplementary material - proofs, extended game and mechanism definitions, extra multiagent experiments, opponent-set details, and the anonymized artifact zip - under the size cap, anonymity, and reviewer-discretion limits, including how to split a game-theory-plus-experiments paper across the 8-page body and the supplement.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aamas
  - supplementary
examples:
  - Use aamas supplementary for this task
  - Help me apply aamas supplementary to my current project
name_zh: "AAMAS 补充材料"
description_ar: "يُستخدم عند إعداد المواد التكميلية لـ AAMAS — البراهين، وتعريفات الألعاب والآليات الموسعة، وتجارب متعددة الوكلاء إضافية، وتفاصيل مجموعة الخصوم، وملف ZIP المجهول للمخرجات — ضمن حد الحجم، وإخفاء الهوية، وحدود تقدير المحكمين، بما في ذلك كيفية تقسيم ورقة تجمع نظرية الألعاب والتجارب بين متن من 8 صفحات والملحق."
description_zh: "组织 AAMAS 补充材料：完整证明、扩展的博弈与机制定义、额外的多智能体实验、对手集合说明和匿名制品 zip，在大小上限、匿名和审稿人自行取舍的限制下，决定哪些内容留在 8 页正文。"
examples_zh:
  - "这篇博弈论加实验的 AAMAS 论文，哪些证明该放正文哪些放补充材料？"
  - "帮我整理 AAMAS 的匿名补充材料 zip，附上对手集合和额外实验"
examples_ar:
  - "استخدم المواد التكميلية AAMAS لهذه المهمة"
  - "ساعدني في تطبيق المواد التكميلية AAMAS على مشروعي الحالي"
---

# AAMAS Supplementary

Use this when assembling AAMAS supplementary material. The supplement can support the paper, but
the 8-page main submission must stand on its own; a body that is unintelligible without the
appendix reads as unreviewable within the page limit.

## Supplement structure

- Put full proofs, extended game and mechanism definitions, extra ablations, opponent-set
  documentation, and robustness tables in a clean appendix or supplementary document.
- Put executable assets - game code, environments, learning rules - in the anonymized zip when
  the current OpenReview form allows it.
- Respect the current supplement size cap (25 MB single zip in 2026) and the deadline.
- Keep every supplementary file double-blind: no authors, institutions, acknowledgements,
  private paths, repository owners, or identifying metadata.
- Do not hide essential motivation, the core game definition, the main theorem statements, or
  the primary interaction results in the supplement.
- Verify the archive opens on a clean machine and carries no credentials, caches, or OS
  metadata.

## Appendix architecture for proofs and games

- Order appendix sections to mirror the body: game and notation, main proofs, auxiliary lemmas,
  additional agents/opponents, then extended experiments.
- Restate each theorem and the relevant game before its proof so the appendix reads standalone
  without flipping back to the two-column body.
- Keep one proof sketch and the full game definition in the body itself; an AAMAS paper whose
  entire strategic argument lives in the appendix cannot be judged in eight pages.
- Cross-reference every appendix table, lemma, and opponent set from the body at least once;
  orphaned supplement material is invisible under reviewer discretion.

## What gets opened first

| Supplement item | Inspection likelihood | Practical implication |
|---|---|---|
| Proof of the headline equilibrium/mechanism result | High | Polish to main-text standard |
| Extended game or environment definition | High | Reviewers reconstruct the interaction from it |
| Extra opponent/population results | Medium | Reference each from the body |
| Code/environment archive | Variable, reviewer discretion | README must orient a reader in one minute |
| Raw episode logs | Low | Include for completeness, never rely on them |

## Vignette: splitting a mechanism-design paper

A submission proving a truthful decentralized mechanism plus a self-play study: the body keeps
the mechanism definition, the dominant-strategy theorem, one proof sketch, and the two
decision-critical figures (truthfulness under learning and the efficiency gap); the appendix
holds full proofs and sensitivity sweeps; the zip carries the game generator and the
strategic-deviation harness. Nothing decision-critical lives only in the zip, because archive
inspection is discretionary.

## Output format

```text
[Supplement status] Ready / Needs fixes / Not ready
[Files] <appendix/proofs/game-defs/code/logs>
[Size/deadline] <current cap and deadline with source>
[Anonymity checks] <passed/issues>
[Main-paper dependency] <what breaks if supplement is ignored>
```
