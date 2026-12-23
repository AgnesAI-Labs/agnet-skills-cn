---
name: "iros-artifact-evaluation"
name_ar: "تقييم المخرجات البحثية IROS"
description: >-
  Use when packaging IROS evidence for a skeptical reviewer even though IROS runs no formal artifact track — the robotics artifact stack of hardware ledger, logs, configs, code, and data, what an embodied-systems reviewer opens first, review-time anonymity versus acceptance-time public release, and making a claim auditable not asserted.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - iros
  - artifact
  - evaluation
examples:
  - Use iros artifact evaluation for this task
  - Help me apply iros artifact evaluation to my current project
name_zh: "IROS 证据包准备"
description_ar: "استخدم عند تجهيز أدلة IROS لمراجع متشكك رغم أن IROS لا تدير مسار مخرجات رسمي — حزمة مخرجات الروبوتات من سجل العتاد والسجلات والإعدادات والكود والبيانات، وما يفتحه مراجع الأنظمة المتجسدة أولًا، وإخفاء الهوية وقت المراجعة مقابل الإصدار العام وقت القبول، وجعل الادعاء قابلًا للتدقيق لا مجرد تأكيد."
description_zh: "虽然 IROS 没有正式的产物评审赛道，本技能帮作者整理可供怀疑派审稿人核查的机器人证据包：硬件清单、日志、配置、代码和数据，弄清具身系统审稿人最先打开什么，并区分评审期的匿名材料与录用后的公开释放。"
examples_zh:
  - "IROS 没有产物评审，但我想给审稿人准备一套可核查的硬件和日志材料，怎么组织？"
  - "帮我按 IROS 审稿人能读懂的方式整理机器人实验日志、配置和硬件清单"
examples_ar:
  - "استخدم تقييم المخرجات البحثية IROS لهذه المهمة"
  - "ساعدني في تطبيق تقييم المخرجات البحثية IROS على مشروعي الحالي"
---

# IROS Artifact Evaluation

IROS has no formal artifact-evaluation track or badge, so "artifact" here means the evidence bundle a
reviewer *could* inspect and that a careful author prepares anyway. The audience is an embodied-systems
reviewer who trusts a logged trajectory over a claimed one, and who cannot rerun your robot but can read
your logs, configs, and code.

## The robotics artifact stack

- **Hardware ledger:** platform, sensors (make/model/firmware), actuators, onboard computer, and power
  budget — the embodiment the result depends on.
- **Logs:** time-stamped rosbag-equivalent recordings for representative trials, so a claim about a
  contact force or trajectory is auditable.
- **Configs:** the exact parameters, calibration, and launch files that produced the reported runs.
- **Code:** the system as run, with an entry point and a one-minute orientation in the README.
- **Data:** any dataset or object set, with provenance and licensing; for restricted data, enough detail
  for credible reproduction without violating terms.

## What an IROS reviewer inspects first

| Claim type | First artifact inspected | Common failure caught |
|---|---|---|
| "Runs onboard at rate X" | Timing logs and the compute/power spec | Rate measured on a desktop, not the robot |
| "Reliable across trials" | The trial log and failure record | Success rate with resets and failures omitted |
| "Transfers from sim" | Paired sim and real logs | Only sim logs exist; the gap is asserted |
| "Beats prior system" | Baseline configs on the same platform | Baseline run with different hardware or tuning |

Because a reviewer will read a log far sooner than rebuild a robot, make the **logs and configs**
legible first, and polish the code second.

## Review-time versus acceptance-time states

- **Review time (double-anonymous):** strip organization names, cluster paths, calibration files tagged
  with a lab, commit authorship, and any URL carrying a lab identity. If you link code, use an anonymized
  mirror or omit the link and describe the artifact.
- **Acceptance time:** replace anonymized stand-ins with a public, licensed, citable release; test every
  link from a logged-out browser; and add the DOI or archival link the IEEE Xplore record can point to.

## Worked vignette: packaging a field-robot result

A submission claims a lidar-inertial system runs onboard across three outdoor sites.

- Ship one representative rosbag per site plus the launch/config that processed it, so a reviewer can see
  the sensor streams and the estimated trajectory line up.
- Record the compute-and-power measurement method, not just a headline rate.
- Emit the trajectory-error tables directly from the logged runs so the paper numbers and the artifact
  cannot drift apart.
- State which site is easy and which stresses the system, since that mapping is what a reviewer grades.

```text
Artifact layout:
  /hardware.md      platform, sensors, compute, power
  /logs/<site>/     time-stamped bags for representative trials
  /config/          calibration, params, launch files
  /src/             system as run + README (1-minute orientation)
  /data/            provenance + license (or access instructions)
```

## Output format

```text
[Artifact role] review-time anonymous / acceptance-time public
[Contents] <hardware/logs/configs/code/data>
[Anonymity risks] <paths/metadata/URLs/calibration tags>
[Auditability] logged / scripted / described / asserted
[Fixes before upload] <ordered list>
```
