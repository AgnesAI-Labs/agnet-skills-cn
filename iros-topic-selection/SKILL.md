---
name: "iros-topic-selection"
name_ar: "اختيار موضوع IROS"
description: >-
  Use when deciding whether a project is a strong IROS fit, routing among ICRA, RSS, CoRL, RA-L, T-RO, HRI, and CASE from IROS's seat on the fall IEEE/RSJ calendar, identifying the integrated-system contribution and its embodiment constraint, and sharpening the intelligent-robots-and-systems framing before writing begins.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - iros
  - topic
  - selection
examples:
  - Use iros topic selection for this task
  - Help me apply iros topic selection to my current project
name_zh: "IROS 选题定位"
description_ar: "استخدم عند تقرير ما إذا كان المشروع مناسبًا بقوة لـ IROS، والتوجيه بين ICRA وRSS وCoRL وRA-L وT-RO وHRI وCASE من موقع IROS في تقويم IEEE/RSJ الخريفي، وتحديد مساهمة النظام المتكامل وقيود تجسده، وشحذ تأطير الروبوتات الذكية والأنظمة قبل البدء بالكتابة."
description_zh: "确认一个机器人项目值不值得投 IROS，并从 IROS 在秋季 IEEE/RSJ 会议季的位置出发，在 ICRA、RSS、CoRL、RA-L、T-RO、HRI 和 CASE 之间分流；帮助识别集成系统贡献及其具身约束，在动笔前把智能机器人与系统的框架讲清楚。"
examples_zh:
  - "我这个带机械臂感知到控制全链路的系统项目适合投 IROS 还是 CoRL？"
  - "帮我判断论文的贡献是不是 IROS 喜欢的集成系统类型，以及具身约束怎么突出"
examples_ar:
  - "استخدم اختيار موضوع IROS لهذه المهمة"
  - "ساعدني في تطبيق اختيار موضوع IROS على مشروعي الحالي"
---

# IROS Topic Selection

Use this before writing. IROS is strongest for an **integrated intelligent system** — perception,
estimation, planning, learning, or control working together on a robot — validated under a real
embodiment constraint. The house question is not "is the idea novel?" but "does the system run, on
stated hardware, and is that demonstrably hard?"

## Fit test

- Prefer IROS when the contribution is a working system for perception-action integration, autonomy,
  navigation, manipulation, robot learning deployed on hardware, human-aware robotics, or fielded
  systems — and the embodiment (sensors, compute, power, latency) shapes the design.
- Route to **ICRA** when the work is a fine automation/robotics contribution whose natural slot is the
  spring cycle; IROS and ICRA overlap heavily, so timing and program fit often decide.
- Route to **RSS** when the contribution is a single, foundational, science-first claim that wants a
  single-track audience and a rebuttal, rather than deployed-system breadth.
- Route to **CoRL** when the learning method *is* the contribution and robots are the testbed, more than
  the system integration being the point.
- Route to **RA-L / T-RO** when the work wants journal review and revision, then optionally a conference
  presentation via the transfer window.
- Route to **HRI / RO-MAN** for interaction studies with human-subjects methodology, and to **CASE** for
  automation-science and factory-scale problems.

## Fit signal table

| Signal in the project | IROS reading |
|---|---|
| A system that runs on real hardware under a compute/power/latency budget | Core fit — the house genre |
| Perception + planning + control integrated and evaluated end to end | Core fit |
| A single foundational theorem or model, science-first, best with rebuttal | Better served at RSS |
| A learning algorithm whose novelty carries the paper, robot as testbed | Better served at CoRL |
| A polished demo with no trials, resets, or failure analysis | Not yet IROS-shaped — build evidence |
| Journal-length exposition or need for revision cycles | RA-L or T-RO, then transfer to present |

## Vignette: where a legged-locomotion project goes

A project delivers a controller that keeps a quadruped upright on loose gravel, on the robot, with trial
counts and a failure taxonomy. IROS reading: strong fit — an integrated system meeting a terrain
constraint with embodied evidence. Strip the hardware and keep only a simulation policy-learning result,
and it drifts toward CoRL; distill it to one provable stability claim wanting single-track scrutiny, and
RSS becomes the better home; grow it into a journal-length treatment with revisions, and RA-L or T-RO
fits, after which the transfer window can still put it on an IROS stage.

## Sharpening moves before committing

- Name the **embodiment constraint** the system respects — onboard compute, power budget, sensor noise,
  contact uncertainty, or real-time latency. If nothing physical constrains the design, the IROS framing
  is thin.
- Confirm the argument fits the **body alone**: IROS has no supplementary PDF, so a system that only
  makes sense with an appendix is mis-sized.
- Verify you can produce **embodied evidence** — real trials, resets, failures, and a stated sim-to-real
  gap — not just a curve or a single hero run.
- Robotics program emphasis drifts between cycles and cities; scan the current CFP topic list before
  final routing.

```text
Quick router:
  system on real hardware under a physical constraint? ---> IROS (or ICRA by season)
  single foundational science claim, wants rebuttal? ----> RSS
  the learning method is the contribution? -------------> CoRL
  wants journal review + revisions? --------------------> RA-L / T-RO (then transfer to present)
```

## Output format

```text
[Fit] strong IROS / possible IROS / better elsewhere
[Best venue] IROS / ICRA / RSS / CoRL / RA-L / T-RO / HRI / CASE / other
[System sentence] <one sentence naming the integrated system>
[Embodiment constraint] <compute / power / latency / contact / sensing>
[Top rejection risk] <evidence / integration / novelty / scope>
[Next action] <build evidence, reframe, or switch venue>
```
