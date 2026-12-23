---
name: "mobicom-artifact-evaluation"
name_ar: "تقييم قطع MobiCom"
description: >-
  Use when packaging a MobiCom artifact for the evaluation committee — choosing among the three ACM badges as a calibration of what you can prove, building a hardware-optional reproduction path for evaluators without radios, writing the smoke run that establishes functionality, and making code, data, and traces available.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - mobicom
  - artifact
  - evaluation
examples:
  - Use mobicom artifact evaluation for this task
  - Help me apply mobicom artifact evaluation to my current project
name_zh: "MobiCom 产物评估"
description_ar: "استخدمه عند تجميع قطعة أثرية لـ MobiCom للجنة التقييم — الاختيار بين شارات ACM الثلاث كمعايرة لما يمكنك إثباته، وبناء مسار تكرار اختياري العتاد للمقيّمين بلا أجهزة راديو، وكتابة تشغيل دخاني يثبت الوظائف، وإتاحة الكود والبيانات والآثار."
description_zh: "打包 MobiCom 制品交给产物评估委员会：在三枚 ACM 徽章之间按能证明的程度做取舍，为没有 radios 的评审设计硬件可选的复现路径，写出证明功能可用的 smoke run，并公开代码、数据与 trace。"
examples_zh:
  - "MobiCom 录用了，帮我根据没有无线测试床的评审条件准备 artifact 和 smoke run"
  - "三枚 ACM 徽章里我们能冲 Results Reproduced 吗？帮我评估需要准备什么"
examples_ar:
  - "استخدم تقييم قطع MobiCom لهذه المهمة"
  - "ساعدني في تطبيق تقييم قطع MobiCom على مشروعي الحالي"
---

# MobiCom Artifact Evaluation

MobiCom accepted papers may earn the three **ACM badges** — *Artifacts Available*,
*Artifacts Evaluated — Functional*, and *Results Reproduced* — from a separate
artifact-evaluation committee (AEC). The badges are independent: you may pursue one, some, or
all. The engineering problem specific to MobiCom is that the evaluation depends on a **radio
testbed the AEC does not have**, so the packaging must let an evaluator get as far as
possible without one.

## Choose badges as a claim of what you can prove

| Badge | What it asserts | What the AEC needs |
|---|---|---|
| Artifacts Available | the artifact is publicly and permanently retrievable | a stable public archive (DOI-backed) |
| Artifacts Evaluated — Functional | the artifact runs and does what the paper describes | a working build + smoke run on reachable hardware |
| Results Reproduced | the paper's key results regenerate | a path from artifact to the headline numbers |

Pick badges honestly. *Available* is almost always worth claiming and is the lowest-friction.
*Functional* requires a path that runs without your specific radios. *Results Reproduced* is
hardest for a wireless paper because the channel is not portable — claim it only where a
trace-replay or downscaled path can regenerate the numbers (`mobicom-reproducibility`).

MobiCom 2027 artifact call (re-verified 2026-11-24): open to **accepted and conditionally
accepted** papers from either round; the three badges are independent; submission on
`mobicom27ae.hotcrp.com`; **summer round artifacts due January 17, 2027 (23:59 AoE),
notification February 17, 2027; winter round due July 24, 2027, notification August 24,
2027**. Review is **best-effort double-blind** (anonymize the package), the artifact
description is at most **three pages**, software-only artifacts ship as a container, and
hardware artifacts are evaluated through anonymous remote access. Statistical results that
need many repeated runs may be shown with an agreed demo video or a reduced but representative
scope.

## The hardware-optional path is the core deliverable

Most AEC members will not have your SDRs, tags, or testbed. Design the package so a reviewer
without hardware still reaches *Functional*:

```text
artifact/
  README            # claims, badge targets, hardware needed vs optional, time budget
  env/              # container or pinned deps; no radio required to build
  smoke/            # runs in ~minutes on a laptop, no radio; proves the pipeline
  replay/           # recorded captures + decode/analysis -> regenerates key figures
  hardware/         # optional: scripts + exact radio/firmware to reproduce on a testbed
  data/             # traces that can legally ship (or a loader + instructions)
  expected/         # expected outputs AND expected variance ranges
```

- The **smoke run** is the functionality proof: a short, laptop-only command that exercises
  the pipeline end-to-end on bundled data and prints a recognizable result.
- The **replay path** feeds recorded captures through the same processing that produced the
  paper's figures, so results regenerate without the radio.
- The **hardware path** is documented for the rare evaluator (or future reader) with a
  matching testbed, with exact radio model, firmware, and channel setup.

## Make availability real

- Deposit in a **permanent, DOI-backed archive**, not a personal URL that rots.
- Confirm what can legally ship: firmware and proprietary radio stacks often cannot;
  user-identifiable captures must be stripped or aggregated; site data may be bound by an
  agreement (`mobicom-reproducibility`).
- If part of the artifact cannot be released, say so explicitly and ship the largest
  functional subset rather than a broken whole.

## Document variance honestly

An over-the-air result differs run to run. Ship **expected-variance** files alongside
expected outputs so a rerun that lands within a stated margin reads as a reproduction, not a
failure. An AEC member who sees a number move and has no variance guidance will log it as a
non-reproduction.

## Pre-submission checklist

- [ ] Badge targets chosen to match what the package can actually prove.
- [ ] Smoke run works on a clean laptop with no radio, in a stated time budget.
- [ ] Replay path regenerates the key figures from bundled captures.
- [ ] Hardware path documents exact radio/firmware/channel for testbed reproduction.
- [ ] Available artifact is in a permanent DOI-backed archive.
- [ ] Legal/ethical shipping decision made for firmware, traces, and site data.
- [ ] Expected outputs and expected variance both provided.

## Output format

```text
[Badges] targeted vs justified by the package
[Smoke] laptop-only run present + time budget
[Replay] key figures regenerate without hardware? y/n
[Hardware path] radio/firmware/channel documented? y/n
[Availability] archive + DOI + legal-shipping decision
[Gaps] what blocks each targeted badge
```
