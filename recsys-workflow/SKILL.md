---
name: "recsys-workflow"
name_ar: "سير عمل أبحاث RecSys"
description: >-
  Use when planning an ACM RecSys project timeline from venue fit through abstract, full paper, the anonymous repository, rebuttal, decision, ACM camera-ready, registration, and presentation, with backward-planning offsets for an offline-evaluation recommender paper and per-track date awareness (Main, Reproducibility, Industry, Resource, R&P Notes).
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - recsys
  - workflow
examples:
  - Use recsys workflow for this task
  - Help me apply recsys workflow to my current project
name_zh: "ACM RecSys 项目流程"
description_ar: "استخدمه عند التخطيط لجدول زمني لمشروع ACM RecSys من ملاءمة المكان مرورًا بالملخص والورقة الكاملة والمستودع المجهول والرد والقرار ونسخة ACM camera-ready والتسجيل والعرض، مع إزاحات للتخطيط العكسي لورقة توصية بتقييم دون اتصال ووعي بالتواريخ لكل مسار (Main وReproducibility وIndustry وResource وR&P Notes)."
description_zh: "为 ACM RecSys 投稿做项目排期：从选会定位、摘要与全文、匿名仓库、作者答复、录用决定到 ACM 终稿、注册与报告，按截止日期倒推时间线，并区分 Main、Reproducibility、Industry、Resource、R&P Notes 各轨道的日期差异。"
examples_zh:
  - "帮我把 RecSys 投稿从摘要到 camera-ready 按日期倒排一个时间表"
  - "RecSys 各轨道的截止日期不一样，我该按哪个时间线准备？"
examples_ar:
  - "استخدم سير عمل أبحاث RecSys لهذه المهمة"
  - "ساعدني في تطبيق سير عمل أبحاث RecSys على مشروعي الحالي"
---

# RecSys Workflow

Use this as the project-management skill for a RecSys submission. Replace all dates with the
current official timetable and work backwards from the submission-system cutoffs.

RecSys is a conference, not a journal: it has no standing editor-in-chief. Since ACM's move to
full open access (January 1, 2026), Main, Reproducibility and Industry papers from institutions
outside ACM Open carry an article-processing charge ($250 ACM/SIG member / $350 non-member at the
2026 subsidised rate; re-verified 2026-11-23). The rotating leadership is the per-edition General Chairs and Program Chairs (2026 General
Chairs: Joseph A. Konstan, George Karypis, Gediminas Adomavicius; Program Chairs: Minmin Chen, Bart
Goethals, Martijn Willemsen — verified 2026-07-09), and the cost model is registration fees, with
proceedings in the ACM Digital Library. Chairs rotate yearly, so re-check the current committees
page rather than carrying a name forward.

## Per-track dates are not the same

The 2026 cycle ran several tracks on **different** timetables — do not assume the Main Track dates
apply to your track.

| Track (2026, AoE) | Abstract | Paper | Notification | Camera-ready |
|---|---|---|---|---|
| Main (long/short/PPF) | Apr 14 | Apr 21 | Jul 9 | 待核实 |
| Reproducibility | Apr 28 | May 5 | Jul 9 | Jul 27 |
| Industry | (site Mar 2) | May 21 | Jul 9 | Jul 27 |
| Resource / Dataset | Apr 28 | May 5 | Jul 9 | 待核实 |
| R&P Notes / Demos | — | Jul 15 | — | — |

The Main-Track rebuttal window was June 4-9, 2026. Anchor every one of these to the current CFP;
they are historical anchors, not permanent rules.

## Milestones

- Venue fit: confirm the contribution is genuinely a recommendation result (see
  `recsys-topic-selection`).
- Evidence lock: freeze datasets, the split protocol, tuned baselines, seeds, ablations, and the
  anonymous repository contents.
- Abstract deadline: submit real title, abstract, authors, and topic areas.
- Paper deadline: upload the anonymous PDF, the in-paper anonymous repository link, and required
  fields.
- Rebuttal: draft a concise anonymous narrative on the central evaluation objection.
- Decision: archive reviews, rebuttal, and the submitted version.
- Acceptance: prepare the ACM camera-ready, rights form, registration, presentation, and the
  public artifact release.

## Backward plan from the paper deadline

| Weeks out (heuristic) | Offline-evaluation recommender milestone |
|---|---|
| 8+ | Datasets, versions, and split protocol frozen |
| 6 | Baselines tuned under an equal budget; grids logged |
| 4 | Ablations and the off-policy/simulator bridge complete, seeds logged |
| 3 | Full draft in the ACM two-column template |
| 2 | Internal mock review by a reproducibility-minded reader |
| 1 | Anonymity sweep; anonymous repository builds on a clean machine |
| 0 | Abstract then full paper on the submission system |

These offsets are planning heuristics only — anchor them to the current official timetable.

## Failure modes by stage

- Baselines still on default configs at week 3 forces an unfair-comparison reject in the making.
- Leaving template conversion to the final week surfaces two-column overflow late.
- Skipping the mock review forfeits the only chance to hear "this split leaks the future" from a
  friend instead of a reviewer.
- Building the anonymous repository under deadline pressure is how commit-author leaks ship.

## Coordination notes

- Assign one owner for the tuning-and-seeds protocol and another for the anonymity sweep.
- Archive the exact submitted PDF and repository state, since the rebuttal must quote them.

## Output format

```text
[Current stage] idea / experiments / writing / abstract / submission / rebuttal / accepted
[Track + next deadline] <track> - <date and source, or unknown>
[Critical path] <three tasks that determine readiness>
[Risk register] <baseline tuning / split / anonymity / repository / presentation>
[Owner map] <task -> person or role>
```
