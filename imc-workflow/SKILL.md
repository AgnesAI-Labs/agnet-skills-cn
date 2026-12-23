---
name: "imc-workflow"
name_ar: "سير عمل IMC"
description: >-
  Use when planning an ACM IMC campaign end to end, covering the choice between the two annual deadlines, backward planning from the target cutoff, the registration step, the One-Shot-Revision path across deadlines, availability shepherding, the camera-ready and dataset release, and the Replicability Track calendar.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - imc
  - workflow
examples:
  - Use imc workflow for this task
  - Help me apply imc workflow to my current project
name_zh: "IMC 项目流程"
description_ar: "استخدمه عند تخطيط حملة ACM IMC من البداية إلى النهاية، ويغطي الاختيار بين الموعدين السنويين، والتخطيط العكسي من القطع المستهدف، وخطوة التسجيل، ومسار One-Shot-Revision عبر المواعيد، ورعاية التوفر، والنسخة النهائية وإصدار مجموعة البيانات، وتقويم Replicability Track."
description_zh: "为 ACM IMC 投稿做端到端时间规划：在一年两个截稿周期中选档，从目标截止日倒排计划，安排论文注册、跨截稿的 One-Shot-Revision 路径、可用性 shepherd、最终版与数据集发布，以及 Replicability Track 日程。"
examples_zh:
  - "我打算投 IMC 2027，帮我按两个截稿周期倒推数据采集和伦理审批的时间线"
  - "如果走 IMC 的 One-Shot-Revision，后续最终版和数据集发布怎么排期？"
examples_ar:
  - "استخدم سير عمل IMC لهذه المهمة"
  - "ساعدني في تطبيق سير عمل IMC على مشروعي الحالي"
---

# IMC Workflow

Use this to plan an IMC campaign against the calendar. IMC runs **two submission deadlines a year**
with a shared review pipeline and a **One-Shot-Revision** path that resubmits to the next deadline.
Planning backward from the right deadline — and reserving time for ethics approvals and dataset
release that cannot be rushed — is the difference between a smooth cycle and a missed one.

## Choose the deadline first

IMC 2027 offers two cycles (AoE, re-verified 2026-11-23): cycle 1 register 10 Nov 2026, submit
17 Nov 2026, early reject 5 Jan 2027, **rebuttal 26 Jan - 2 Feb 2027** (new for IMC 2027),
notification 25 Feb 2027, camera-ready 14 Apr 2027; cycle 2 register 31 Mar 2027, submit 7 Apr
2027, early reject 19 May 2027, notification 22 Jul 2027, camera-ready 2 Sep 2027. Choose by
data-collection readiness, not optimism:

- If measurement and ethics approvals will be solid by the earlier cutoff, target cycle 1 — and a
  One-Shot-Revision still lands you in cycle 2.
- If data collection or IRB is unfinished, target cycle 2 rather than submitting thin work that
  earns a reject instead of a revision — a rejected paper must wait roughly 12 months before
  resubmitting to IMC, so a cycle-1 reject cannot return in cycle 2.

## Backward plan from the target cutoff

```text
[T-0]     Submission deadline (AoE). PDF + BBL uploaded; availability declaration set.
[T-1wk]   Registration cutoff (title/abstract/authors/conflicts) — precedes submission by ~a week.
[T-2wk]   Final anonymity sweep (incl. vantage points); Ethics, Open Science and Generative AI
          appendix sections finalized; artifact anonymized.
[T-4wk]   Freeze the measurement narrative; draft complete; limitations argued per-result.
[T-8wk]   Finish the decision-critical measurements; validate ground-truth subsamples.
[T-earlier] Obtain IRB determination; run active measurements safely; pin provenance as you collect.
```

Ethics approvals and longitudinal windows are the long poles — they cannot be compressed in the
final weeks.

## The review-to-decision arc

```text
[Submit] -> multi-round double-blind review
[Early reject] consensus-reject papers notified early -> reroute promptly (imc-topic-selection)
[Decision] Accept / One-Shot-Revision / Reject
   Accept            -> shepherding + camera-ready
   One-Shot-Revision -> execute the bounded action points; resubmit NEXT deadline, same reviewers
   Reject            -> reroute to SIGCOMM/NSDI/CoNEXT/PAM or a journal
```

## The One-Shot-Revision leg

If you receive a One-Shot-Revision (`imc-review-process`, `imc-author-response`):

- You have until the **next deadline** to execute a **bounded** action list (up to a few concrete
  additions/changes) for the **same reviewers**.
- Plan the additional measurements immediately — a new vantage point or a longitudinal extension
  takes real calendar time.
- Do exactly the named action points; resist scope creep that could cost the champion's support.

## After acceptance

```text
[Shepherding]   deliver the artifact you declared; the shepherd checks availability
[Camera-ready]  de-anonymize; finalize Ethics + availability statements; permanentize dataset/code
                links to a DOI archive (IMC 2027: cycle 1 camera-ready 14 Apr 2027; cycle 2 2 Sep 2027)
[Award]         for the Community Contribution Award, the dataset/tool must be public + usable by
                the camera-ready deadline
[Present]       at least one author presents at IMC 2027 (Atlanta, Georgia, USA, Oct 25-29, 2027)
```

## The Replicability Track calendar (if applicable)

If the contribution is replicating a prior measurement study, the path differs: submit an
**Expression of Interest** by its (earlier) deadline (IMC 2027 EoI 13 Jan 2027, EoI notification 10 Feb 2027; invited full papers follow the cycle-2 deadlines), a small committee
screens it, and strong abstracts are invited to a full submission judged like the main track. Plan
the EoI well before you complete the replication.

## Calibration

- Every date is a per-edition snapshot — confirm both cycles' deadlines, the registration gap, and
  the camera-ready dates on the current Important Dates page before committing.
- Do not assume the One-Shot-Revision mechanics, the number of action points, or the Replicability
  Track dates carry over between editions.

## Output format

```text
[Target] cycle 1 / cycle 2, with the reason (data + ethics readiness)
[Backward plan] <dates from data collection -> registration -> submission>
[Long poles] <IRB / longitudinal window / dataset release>
[Post-decision path] accept / one-shot-revision (next deadline) / reroute
[Release plan] shepherding + DOI archive by camera-ready; award eligibility
```
