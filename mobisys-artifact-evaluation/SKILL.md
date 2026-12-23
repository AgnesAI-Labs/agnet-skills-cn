---
name: "mobisys-artifact-evaluation"
name_ar: "تقييم قطع MobiSys"
description: >-
  Use when packaging a MobiSys artifact for the Artifact Evaluation Committee — choosing among the three independent ACM badges (Available, Evaluated–Functional, Results Reproduced), building the workflow scripts the single-blind AEC runs on its own machines, and providing a hardware-optional path for evaluators who lack the exact phone, wearable, or board.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - mobisys
  - artifact
  - evaluation
examples:
  - Use mobisys artifact evaluation for this task
  - Help me apply mobisys artifact evaluation to my current project
name_zh: "MobiSys 产物评估"
description_ar: "استخدمه عند تجميع قطعة أثرية لـ MobiSys للجنة تقييم القطع الأثرية — الاختيار بين شارات ACM المستقلة الثلاث (Available، Evaluated–Functional، Results Reproduced)، وبناء نصوص سير العمل التي تشغّلها AEC أحادية التعمية على أجهزتها، وتوفير مسار اختياري العتاد للمقيّمين الذين يفتقدون الهاتف أو الجهاز القابل للارتداء أو اللوحة المحددة."
description_zh: "按 MobiSys 产物评估委员会的要求打包 artifact：在三枚独立 ACM 徽章（Available、Evaluated-Functional、Results Reproduced）中选择目标，编写单盲 AEC 能在自己的机器上运行的工作流脚本，并为缺少同款手机、可穿戴设备或板卡的评审提供替代路径。"
examples_zh:
  - "MobiSys 录用了，帮我写一套 artifact evaluation 能在自己机器上跑的 workflow 脚本"
  - "评审没有我们用的那块开发板，帮我设计一个不依赖特定硬件的 artifact 复现路径"
examples_ar:
  - "استخدم تقييم قطع MobiSys لهذه المهمة"
  - "ساعدني في تطبيق تقييم قطع MobiSys على مشروعي الحالي"
---

# MobiSys Artifact Evaluation

Use this for the MobiSys artifact submission. MobiSys has a strong, **script-first** artifact
culture: the single-blind AEC runs the authors' workflow scripts on the reviewers' own
systems, so an artifact that only works on your bench is not an artifact. The MobiSys 2027
CFP (re-verified 2026-11-24) confirms artifact evaluation is optional and runs after acceptance
decisions; the 2027 Artifact Evaluation call (badges, dates) was not yet published, so the
mechanics below follow the latest published call, MobiSys 2026 (2027 details 待核实).

## The three ACM badges

Authors may seek one, two, or all three independent badges; passing badges are printed on the
paper and recorded in the ACM DL:

| Badge | What it certifies | What the AEC does |
|---|---|---|
| Artifacts Available | The artifact is publicly archived at a stable location | Checks the archival link and license |
| Artifacts Evaluated — Functional | The artifact runs and does what the paper says | Runs your workflow scripts on the AEC's machines |
| Results Reproduced | Key paper results are reproduced independently | Regenerates headline numbers/figures from your package |

Choose badges as **claim calibration**: *Available* is a release commitment; *Functional*
needs a runnable package; *Results Reproduced* needs the headline device results to come back
on machines you do not control — the hardest badge for on-device work.

## Artifact plan

- Decide what evidence supports each badge: source, build scripts, model files, workload
  traces, and the measurement/plotting pipeline.
- Provide a **top-level workflow script** and a README that orients an evaluator in one minute:
  environment, dependencies, one command to smoke-test, one to reproduce a headline figure,
  expected outputs, and runtime.
- Paper review and artifact evaluation are both single-blind toward the authors (evaluators
  know who you are), so no anonymization is needed — but strip credentials, personal accounts,
  and any human-subject data you are not cleared to share.
- Pin framework, runtime, and model checkpoint hashes; on-device results drift across
  framework minor versions.

## The hardware-optional path (the MobiSys-specific move)

On-device artifacts fail *Functional* most often because the evaluator lacks the exact phone,
wearable, or board. Design for that from the start:

```text
Hardware-optional package layout:
  /device      full pipeline for the exact hardware (Results Reproduced target)
  /emulated    downscaled or emulator path an evaluator can run without the device
  /logs        recorded runs so plots regenerate even if nothing executes
  /README      states which claims each path can and cannot reproduce
```

State plainly which headline numbers the emulated path *cannot* reproduce (typically absolute
energy and thermal behavior) so the AEC grades the right badge instead of failing the whole
package.

## What AEC reviewers open first

- The README and the top-level workflow script — if these do not run cleanly, the badge stalls
  regardless of how good the system is.
- The one-command smoke test — make it fast and hermetic.
- The plotting pipeline for a headline figure — emit figures directly from logged results so
  the paper numbers and artifact numbers cannot drift.

## Calibration anchors

- Artifact evaluation is single-blind and separate from paper review; the badge names and the
  artifact deadline are cycle-specific — verify against the current Artifact Evaluation page
  rather than past years.
- Absolute on-device energy and latency are the least portable results; scope
  *Results Reproduced* claims to what survives on another evaluator's hardware.

## Output format

```text
[Badges sought] Available / Functional / Results Reproduced
[Package contents] <source/scripts/models/traces/plotting>
[Hardware-optional path] present? which claims it cannot reproduce
[Privacy risks] <credentials/participant data/personal accounts>
[Reproduction level] turnkey / scripted / descriptive / weak
[Fixes before upload] <ordered list>
```
