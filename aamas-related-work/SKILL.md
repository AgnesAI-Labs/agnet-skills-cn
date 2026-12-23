---
name: "aamas-related-work"
name_ar: "الأعمال ذات الصلة AAMAS"
description: >-
  Use when positioning an AAMAS submission against multiagent, game-theory, and reinforcement-learning literature spread across AAMAS, AAAI, IJCAI, NeurIPS, ICML, EC, and JAAMAS, including arXiv and workshop versions, concurrent submissions, prior conference versions, and the cross-community citation coverage AAMAS reviewers expect.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aamas
  - related
  - work
examples:
  - Use aamas related work for this task
  - Help me apply aamas related work to my current project
name_zh: "AAMAS 相关工作"
description_ar: "يُستخدم عند تحديد موقع تقديم AAMAS مقابل أدبيات الوكلاء المتعددين ونظرية الألعاب والتعلم المعزز الموزعة على AAMAS وAAAI وIJCAI وNeurIPS وICML وEC وJAAMAS، بما في ذلك إصدارات arXiv وورش العمل، والتقديمات المتزامنة، وإصدارات المؤتمرات السابقة، وتغطية الاستشهادات العابرة للمجتمعات التي يتوقعها محكّمو AAMAS."
description_zh: "帮助把 AAMAS 投稿放在多智能体、博弈论和强化学习文献中定位：覆盖 AAMAS、AAAI、IJCAI、NeurIPS、ICML、EC、JAAMAS 及 arXiv/workshop 版本，检查并发投稿、先前会议版本与跨社区引用覆盖。"
examples_zh:
  - "帮我按 AAMAS、NeurIPS、EC 的文献重新梳理这篇多智能体论文的新颖性"
  - "这篇论文的方法去年发过 workshop，投 AAMAS 时相关工作该怎么写？"
examples_ar:
  - "استخدم الأعمال ذات الصلة AAMAS لهذه المهمة"
  - "ساعدني في تطبيق الأعمال ذات الصلة AAMAS على مشروعي الحالي"
---

# AAMAS Related Work

Use this to audit novelty and eligibility. Reopen the current CFP for dual-submission,
anonymity, and prior-publication rules before advising authors; much of the nearest multiagent
work lives at *other* venues, which shapes both positioning and eligibility.

## Positioning checks

- Separate the interaction novelty from engineering improvement: a new solution concept,
  mechanism, learning-dynamics result, coordination protocol, negotiation strategy, or empirical
  multiagent finding.
- Compare across communities: AAMAS itself, the AI conferences (AAAI, IJCAI), the ML conferences
  (NeurIPS, ICML), and economics-and-computation venues (EC), plus the JAAMAS journal. Many
  landmark multiagent papers are *not* at AAMAS, so a bibliography that only cites AAMAS is as
  suspicious as one that ignores it.
- Treat conference proceedings and journals as archival unless the current rules say otherwise.
- Cite arXiv and workshop versions without breaking double-blind; do not point reviewers to an
  identity-revealing page.
- Explain overlap with any concurrent or prior version, and do not submit duplicate archival
  work.

## Cross-community coverage table

| Literature lane | Typical sources | What AAMAS reviewers check |
|---|---|---|
| Agents / multiagent core | AAMAS, JAAMAS, IJCAI, AAAI agent tracks | Whether the nearest multiagent method is compared or explicitly distinguished |
| Multiagent RL | NeurIPS, ICML, ICLR, prior AAMAS | Whether MADDPG/QMIX/COMA-style cousins are cited even though they are not AAMAS papers |
| Game theory / mechanism design | EC, GEB, algorithmic game-theory venues | Whether the solution concept and known impossibility results are acknowledged |
| Social choice / negotiation | AAMAS, AAAI, COMSOC, ADT | Whether standard axioms and strategyproofness usage are followed |

A bibliography citing only deep-MARL benchmarks tells a game-theory reviewer that known
equilibrium or mechanism results may be getting rediscovered - a recognizable AAMAS reject
pattern no amount of benchmark strength repairs. The mirror failure - only citing classical game
theory while ignoring the deep-MARL wave - loses the empirical reviewer.

## Positioning vignette

Imagine the paper proposes a communication protocol that improves cooperation in a mixed-motive
game. Its nearest neighbors: a NeurIPS MARL paper with emergent communication but no incentive
analysis, an EC paper with a cheap-talk equilibrium but no learning, and a prior AAMAS paper on
the same game with a weaker coordination result. The novelty sentence should name all three:
incentives where the MARL line had none, learning where the game-theory line stayed static, and
stronger coordination than the direct AAMAS predecessor.

## Concurrent-work judgment calls

- Independently concurrent arXiv work: cite neutrally, state the technical difference, and avoid
  priority claims reviewers cannot verify.
- Your own workshop version: usually non-archival and citable, but verify against the current
  CFP and phrase the citation so double-blind survives.
- When unsure about a venue's archival status, declare the overlap in the submission form rather
  than gambling on a chair's reading.

## Output format

```text
[Eligibility] clear / needs declaration / risky
[Closest literatures] <agents / MARL / game-theory / social-choice>
[Nearest 3 works] <work -> distinction>
[Archival-overlap risk] <none / issues>
[Novelty sentence] <AAMAS-ready interaction contrast>
```
