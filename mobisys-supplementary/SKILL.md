---
name: "mobisys-supplementary"
name_ar: "المواد التكميلية في MobiSys"
description: >-
  Use when preparing MobiSys supplementary material — appendices, extra device sweeps, protocol details, demo video and media, and artifacts under the 12-page-body, single-blind, and reviewer-discretion constraints, including how to split a mobile-systems paper between body, references-and-appendix overflow, and HotCRP fields.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - mobisys
  - supplementary
examples:
  - Use mobisys supplementary for this task
  - Help me apply mobisys supplementary to my current project
name_zh: "MobiSys 补充材料"
description_ar: "استخدمه عند إعداد المواد التكميلية لـ MobiSys — الملاحق، ومسوحات الأجهزة الإضافية، وتفاصيل البروتوكول، وفيديو ووسائط العرض التوضيحي، والقطع الأثرية ضمن قيود متن الـ12 صفحة والتعمية الأحادية وتقدير المراجعين، بما يشمل كيفية تقسيم ورقة أنظمة هواتف بين المتن وفائض المراجع والملاحق وحقول HotCRP."
description_zh: "准备 MobiSys 补充材料：在 12 页正文、参考文献与无页数限制的附录及 HotCRP 字段之间划分附录、额外设备扫测、协议细节、demo 视频与媒体，以及由评审自行决定是否查看的产物。"
examples_zh:
  - "哪些内容该放 MobiSys 正文、哪些放附录？帮我按评审可能不读附录的原则划分"
  - "我们的 MobiSys 系统交互性强，帮我规划 demo 视频和补充材料该怎么准备"
examples_ar:
  - "استخدم المواد التكميلية في MobiSys لهذه المهمة"
  - "ساعدني في تطبيق المواد التكميلية في MobiSys على مشروعي الحالي"
---

# MobiSys Supplementary

Use this when assembling MobiSys supplementary material. The supplement can support the paper,
but the 12-page double-column body must stand on its own — a reviewer may never open it. The
MobiSys 2027 CFP (re-verified 2026-11-24) allows appendix and reference sections without page
limits, but reviewers are not required to read the appendix, and main content over 12 pages is
not reviewed regardless of appendix length.

## Supplement structure

- Put full protocols, extra device sweeps, additional ablations, and per-device tables in a
  clean appendix after the references (outside the 12-page cap).
- Put a **demo video or media** where the contribution is an interactive service or a
  user-facing behavior a static figure cannot convey; MobiSys work often lives or dies on the
  demo.
- Put executable assets in the artifact package rather than the appendix when the current
  HotCRP form separates them (`mobisys-artifact-evaluation`).
- Review is **single-blind** (since 2026), so supplementary files need not hide the authors —
  but still strip credentials, personal account data, device serials of study participants,
  and anything that would breach human-subject privacy commitments.
- Do not use the supplement to hide essential motivation, the core system description, the
  headline device results, or the key design decisions.
- Verify archives and media open on a clean machine, render without your account, and contain
  no credentials, caches, or hidden OS metadata.

## Body / appendix / media split

| Content | Where it goes | Why |
|---|---|---|
| System design, headline latency + energy figures, accuracy-cost table | 12-page body | The paper must be judgeable without the supplement |
| Full workload traces, per-device sweeps, extended ablations | Appendix after references | Supports the body under reviewer discretion |
| Interactive behavior, UI, real-time feel | Demo video/media | A CDF cannot show a user-facing service |
| Runnable code, scripts, model files | Artifact package | Evaluated by the AEC, not read as prose |

## Appendix architecture

- Order appendix sections to mirror the body's experiment order; systems reviewers navigate by
  figure and section number, not by page.
- Restate the setup before each extended result so the appendix reads standalone without
  flipping back to the double-column body.
- Cross-reference every appendix table and figure from the body at least once; orphaned
  supplement material is invisible under reviewer discretion.
- Keep the demo media short and self-explanatory; assume it is watched once, muted, at speed.

## Vignette: splitting an on-device runtime paper

A submission presenting a thermal-aware inference runtime, plus device studies: the body keeps
the design, the latency-under-load curve, the energy-per-frame figure, and the accuracy-cost
table; the appendix holds the four-device sweep and the full workload traces; a 90-second demo
video shows the frame rate holding as the phone heats; the artifact carries the runtime and
the measurement scripts. Nothing decision-critical lives only in the appendix or the video,
because both are discretionary.

## Output format

```text
[Supplement status] Ready / Needs fixes / Not ready
[Body/appendix/media split] <what sits where, gaps flagged>
[Files] <appendix / demo video / traces / artifact>
[Privacy checks] <credentials, participant data, account details removed>
[Main-paper dependency] <what breaks if the supplement is ignored>
```
