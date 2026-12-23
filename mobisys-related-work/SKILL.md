---
name: "mobisys-related-work"
name_ar: "العمل ذو الصلة في MobiSys"
description: >-
  Use when positioning a MobiSys submission against the mobile-systems literature — offload, on-device ML, mobile OS and runtimes, sensing services, and energy — covering the right lanes, handling concurrent work, verifying that cited "MobiSys papers" are MobiSys rather than MobiCom/SenSys/OSDI, and self-citing transparently under single-blind review.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - mobisys
  - related
  - work
examples:
  - Use mobisys related work for this task
  - Help me apply mobisys related work to my current project
name_zh: "MobiSys 相关工作"
description_ar: "استخدمه عند تحديد موقع تقديم MobiSys مقابل أدبيات أنظمة الهواتف — التفريغ، وML على الجهاز، وأنظمة ومحركات تشغيل الهواتف، وخدمات الاستشعار، والطاقة — بتغطية المسارات الصحيحة، والتعامل مع الأعمال المتزامنة، والتحقق من أن «أوراق MobiSys» المستشهد بها هي MobiSys لا MobiCom/SenSys/OSDI، والاستشهاد الذاتي بشفافية ضمن المراجعة أحادية التعمية."
description_zh: "把 MobiSys 投稿在移动系统文献中定位：覆盖卸载、端侧机器学习、移动操作系统与运行时、感知服务和能耗各条脉络，处理同时期工作，核实所引“MobiSys 论文”确实发表在本会议而非 MobiCom、SenSys 或 OSDI，并在单盲评审下透明自引。"
examples_zh:
  - "帮我检查 MobiSys 的 related work 是否漏掉端侧推理或卸载方向的近邻系统"
  - "我引用的几篇 MobiSys 论文其实是 MobiCom 的，帮我核对并改过来"
examples_ar:
  - "استخدم العمل ذو الصلة في MobiSys لهذه المهمة"
  - "ساعدني في تطبيق العمل ذو الصلة في MobiSys على مشروعي الحالي"
---

# MobiSys Related Work

Use this to audit novelty and coverage. Reopen the current CFP for dual-submission,
review-mode, and prior-publication rules before advising authors (MobiSys 2027 CFP re-verified
2026-11-24: single-blind review; a workshop paper counts as prior work only if published before
the submission date; arXiv is not prior publication). At MobiSys the failure mode is
usually a **too-narrow** related-work section that misses a sibling-venue predecessor.

## Positioning checks

- Separate the **system contribution** from an engineering improvement: a new runtime
  mechanism, scheduling policy, on-device inference system, sensing service, or platform.
- Cover the mobile-systems lanes below; a bibliography that cites only machine-learning papers
  tells a systems reviewer that known mobile-systems work may be getting rediscovered.
- Treat ACM DL, USENIX, and IEEE proceedings as archival unless current rules say otherwise.
- Review is single-blind, so cite your own arXiv and workshop versions openly and state the
  delta; the CFP encourages a different system name between an arXiv report and the
  submission, and asks authors not to publicize the report during review.
- Use related work to sharpen what is new: a tighter energy budget, a lower latency tail, an
  on-device capability that previously required the cloud, or a deployment others only
  simulated.

## Literature lanes to sweep

| Lane | Typical venues | What MobiSys reviewers check |
|---|---|---|
| Computation offload / edge | MobiSys, MobiCom, NSDI, EuroSys | Whether the nearest offload system is compared or distinguished |
| On-device ML systems | MobiSys, SenSys, MLSys, ASPLOS | Whether prior on-device runtimes/schedulers are acknowledged |
| Mobile OS / runtime | MobiSys, OSDI, SOSP, EuroSys | Whether the platform mechanism has an OS-systems predecessor |
| Mobile sensing / ubicomp | MobiSys, SenSys, IMWUT | Whether the sensing-service line is covered without misfiling |
| Energy / measurement | MobiSys, SenSys, IMC | Whether energy methodology follows established practice |

A related-work section that ignores the SenSys or OSDI predecessor of a mobile-systems idea is
a recognizable MobiSys reject pattern that no amount of on-device polish repairs.

## Venue-verification discipline

The mobile-systems canon is easy to misattribute because MobiSys, MobiCom, and SenSys share
the SIGMOBILE umbrella:

- Verify each cited "MobiSys paper" on the **ACM DL** and **dblp** by matching the
  `conf/mobisys` record; TaintDroid is OSDI, CenceMe is SenSys, RF-sensing classics are
  MobiCom/SIGCOMM (see [`../../resources/exemplars/library.md`](../../resources/exemplars/library.md)).
- Do not cite a paper as MobiSys from memory; a misattributed venue signals careless
  scholarship to a specialist reviewer.

## Concurrent-work judgment calls

- Independently concurrent arXiv work: cite neutrally, state the technical difference, and
  avoid priority claims reviewers cannot verify.
- Your own workshop (e.g., HotMobile) version: MobiSys 2027 accepts overlap with an earlier
  workshop paper only if it was **published (not just accepted)** before the submission date
  and the submission adds significant new contributions; cite it and state the delta.
- When in doubt about the archival status of a venue, declare the overlap in the submission
  form rather than gambling on a chair's interpretation.

## Positioning vignette

Imagine the paper proposes a thermal-aware on-device inference runtime. Its nearest neighbors:
an on-device DNN scheduler at MobiSys with no thermal model, a mobile-GPU inference framework
at MobiSys tuned for peak not sustained load, and an OS-level DVFS mechanism at OSDI. The
novelty sentence should name all three contrasts — thermal-awareness where the scheduler had
none, sustained-load stability where the GPU framework optimized peak, and application-level
control where the OS mechanism was generic.

## Output format

```text
[Eligibility] clear / needs declaration / risky
[Closest lanes] <offload / on-device ML / mobile OS / sensing / energy>
[Nearest 3 works] <work -> distinction>
[Venue-verification risk] <none / misattribution issues>
[Novelty sentence] <MobiSys-ready contribution contrast>
```
