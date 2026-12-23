---
name: "iros-related-work"
name_ar: "الأعمال ذات الصلة في IROS"
description: >-
  Use when positioning an IROS submission against robotics-systems literature across ICRA, IROS, RSS, CoRL, RA-L, and T-RO, covering the lanes embodied-systems reviewers check, concurrent arXiv work, prior-version overlap, IEEE Xplore archival status, and keeping self-citations anonymous under the double-anonymous cycle.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - iros
  - related
  - work
examples:
  - Use iros related work for this task
  - Help me apply iros related work to my current project
name_zh: "IROS 相关工作"
description_ar: "استخدم عند تحديد موقع تقديم IROS تجاه أدبيات أنظمة الروبوتات عبر ICRA وIROS وRSS وCoRL وRA-L وT-RO، بما يغطي المسارات التي يفحصها مراجعو الأنظمة المتجسدة، والأعمال المتزامنة على arXiv، وتداخل النسخ السابقة، وحالة الأرشفة على IEEE Xplore، والحفاظ على إخفاء الاقتباسات الذاتية في دورة التعمية المزدوجة."
description_zh: "把 IROS 投稿放进机器人系统文献中定位，覆盖 ICRA、IROS、RSS、CoRL、RA-L 和 T-RO 等场所，核对具身系统审稿人关注的定位维度、并发 arXiv 工作、旧版本重叠和 IEEE Xplore 归档状态，并在双盲周期内保持自引匿名。"
examples_zh:
  - "帮我写 IROS 论文的相关工作，说清楚和最近的机器人系统工作差在哪里"
  - "这篇和同一个实验室的旧会议版本有重叠，双盲下该怎么在相关工作里处理？"
examples_ar:
  - "استخدم الأعمال ذات الصلة في IROS لهذه المهمة"
  - "ساعدني في تطبيق الأعمال ذات الصلة في IROS على مشروعي الحالي"
---

# IROS Related Work

Use this to audit novelty and eligibility. Reopen the current CFP for dual-submission, anonymity, and
prior-publication rules before advising authors. At IROS the question a reviewer asks is not only "is
this new?" but "does the paper know the nearest *systems* it resembles and say what it does
differently?"

## Positioning checks

- Separate a **systems contribution** from a component tweak: a new integration, a new capability under a
  constraint, a new reliability level, or a deployment insight — not merely a swapped module.
- Cover the robotics-systems lanes, not just the one nearest your method; a manipulation paper still owes
  the perception and planning neighbors it builds on.
- Treat **IEEE Xplore proceedings, RA-L, and T-RO** as archival; position against them honestly rather
  than around them.
- Cite arXiv and prior workshop versions so **double-anonymous review survives** — never point a reviewer
  to an identity-revealing page or repository.
- Explain overlap with any prior or concurrent version of your own work, and do not submit duplicate
  archival material.

## The lanes robotics reviewers check

| Lane | Typical sources | What IROS reviewers check |
|---|---|---|
| Conference systems | ICRA, prior IROS, RSS, CoRL | Whether the nearest deployed system is compared or explicitly distinguished |
| Robotics journals | RA-L, T-RO, T-ASE, IJRR, Autonomous Robots | Whether mature, revised results are acknowledged, not dodged |
| Perception/learning | CVPR/ICCV, NeurIPS/ICML when a component derives from them | Whether a borrowed component is credited and evaluated in the robotics setting |
| Field/application | Domain venues (field robotics, medical, aerial) | Whether deployment realities and prior fielded systems are cited |

A bibliography citing only your own subfield tells a reviewer the paper may be re-deriving a neighboring
system's idea — a recognizable IROS weakness no amount of demo polish repairs.

## Concurrent-work judgment calls

- Independently concurrent arXiv work: cite neutrally, state the technical difference, and avoid
  priority claims a reviewer cannot verify.
- Your own workshop version: usually non-archival and citable, but verify against the current CFP and
  phrase the citation so anonymity holds.
- When unsure whether a venue counts as archival for dual-submission, declare the overlap in the
  submission form rather than gambling on an editor's read.

## Positioning vignette

Imagine the paper presents a lidar-inertial state estimator that runs on an embedded computer. Its
nearest neighbors: a prior IROS lidar-odometry system it extends, an RA-L fusion method with a heavier
compute footprint, and a CVPR learned-odometry component it borrows a front end from. The novelty
sentence should name all three contrasts — tighter fusion than the IROS predecessor, a smaller compute
budget than the RA-L method, and the learned front end credited and re-evaluated on real field data.

```text
Novelty sentence template:
  "Unlike <nearest system> which <limitation>, our system <capability>
   under <embodiment constraint>, evidenced by <embodied result>."
```

## Output format

```text
[Eligibility] clear / needs declaration / risky
[Closest lanes] <conference/journal/perception/field>
[Nearest 3 systems] <system -> distinction>
[Archival-overlap risk] <none/issues>
[Novelty sentence] <IROS-ready systems contrast>
```
