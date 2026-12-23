---
name: "iros-workflow"
name_ar: "سير عمل IROS"
description: >-
  Use when planning an IROS project timeline from venue fit through the spring paper deadline, the separate video deadline, the summer review silence, the June notification, the July camera-ready, IEEE Xplore publication, registration, and presentation, with backward-planning offsets for a real-robot paper on the fall IEEE/RSJ calendar.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - iros
  - workflow
examples:
  - Use iros workflow for this task
  - Help me apply iros workflow to my current project
name_zh: "IROS 项目流程"
description_ar: "استخدم عند تخطيط الجدول الزمني لمشروع IROS من ملاءمة المنبر عبر موعد الورقة الربيعي، وموعد الفيديو المنفصل، وصمت المراجعة الصيفي، وإشعار يونيو، والنسخة النهائية في يوليو، والنشر على IEEE Xplore، والتسجيل، والعرض، مع إزاحات التخطيط العكسي لورقة روبوت حقيقي في تقويم IEEE/RSJ الخريفي."
description_zh: "按 IEEE/RSJ 秋季日历规划 IROS 项目时间线：从会议匹配合适、春季论文截止、单独的视频截止、夏季审稿静默、6 月通知、7 月最终版、IEEE Xplore 出版到注册和现场报告，为真机论文倒排各阶段准备量。"
examples_zh:
  - "以 IROS 为目标帮我倒排真机论文的时间表，包括视频截止和最终版"
  - "IROS 6 月才出结果、7 月就交最终版，这段时间要做哪些准备？"
examples_ar:
  - "استخدم سير عمل IROS لهذه المهمة"
  - "ساعدني في تطبيق سير عمل IROS على مشروعي الحالي"
---

# IROS Workflow

Use this as the project-management skill for an IROS submission. Replace every date with the current
official timetable and work backward from PaperPlaza cutoffs.

IROS is a conference, not a journal: there is no article-processing charge, and review runs under an
IROS Editor-in-Chief (2026: Eiichi Yoshida) rather than a journal masthead.
It is **co-sponsored by IEEE RAS and the Robotics Society of Japan (RSJ)** — hence "IEEE/RSJ" — and the
organizing committee rotates yearly between regions, so re-check the current CFP and committee page
rather than carrying names or rules forward. The cost model is registration (IROS 2026 dropped paid
extra pages), and proceedings go to IEEE Xplore.

## The fall-venue rhythm (2026 shape)

IROS is the **fall** IEEE-RAS mega-venue, the seasonal counterpart to ICRA's spring cycle. The 2026
edition ran a spring submission into an autumn conference:

- Paper deadline in **early spring** (2026: March 2).
- Video attachment a few days later (2026: March 7 on the dates page, March 5 in the CFP text) — a
  distinct cutoff, not tied to the paper.
- A long **summer review silence**, then notification in **mid-June** (2026: June 16).
- **Camera-ready in July** (2026: July 16, also the author-registration deadline), then the conference
  in **late September/October** (2026: Sept 27 - Oct 1, Pittsburgh; 2027: Sept 27 - Oct 1, Florence —
  call not yet published on 2026-11-24).

Knowing you are on the fall calendar changes routing: a project that misses IROS's spring deadline has
CoRL and the next ICRA as nearer alternatives than waiting a full IROS year.

## Milestones

- Venue fit: confirm the contribution is an integrated intelligent system with credible robot evidence.
- Evidence lock: freeze the platform, task distribution, trial protocol, baselines, and the video plan.
- Paper deadline: upload the anonymous PDF (references counted in the page budget) and PaperPlaza fields.
- Video deadline: upload the ≤ 60 s / ≤ 10 MB attachment by its own cutoff.
- Review silence: nothing to do but keep the robot and logs intact for camera-ready.
- Notification: triage reviews; there is traditionally no rebuttal, so plan camera-ready edits instead.
- Camera-ready: de-anonymize, integrate meta-review asks, file the IEEE copyright form, register.
- Presentation: at least one author presents in person; prepare the talk and any live/updated video.

## Backward plan from the paper deadline

| Weeks out (heuristic) | Real-robot systems milestone |
|---|---|
| 10+ | Platform frozen; task distribution and success criterion defined |
| 8 | Baselines implemented on the same hardware for a fair comparison |
| 6 | Main trials run, resets logged, failures categorized |
| 4 | Sim-to-real study complete; the gap is a number, not a hope |
| 3 | Full draft in IEEE two-column format; references budgeted as content |
| 2 | Video footage banked from real sessions; rough 60 s cut assembled |
| 1 | Anonymity sweep across PDF, figures, and video; PaperPlaza PINs collected |
| 0 | Paper uploaded; video by its separate cutoff |

These offsets are planning heuristics only — anchor each to the current official timetable, never to a
previous cycle's calendar.

## Failure modes by stage

- Filming on deadline week produces worse footage and worse anonymity than banking clips all along.
- Treating references as free space overruns the budget, because IROS counts them in.
- Assuming a rebuttal exists wastes the notification window; IROS traditionally ships reviews with the
  decision, so the only lever is camera-ready.
- Letting the robot get reconfigured before camera-ready makes a requested extra trial impossible.

## Coordination notes

- Assign one named owner for the video and one for the anonymity sweep; shared ownership is how both
  slip.
- Archive the exact submitted PDF and video, since the camera-ready must trace to the reviewed version.

## Output format

```text
[Current stage] idea / experiments / writing / submission / video / review / notified / camera-ready
[Next official deadline] <date and source, or unknown>
[Critical path] <three tasks that determine readiness>
[Risk register] <page-budget/anonymity/robot-evidence/video/transfer>
[Owner map] <task -> person or role>
```
