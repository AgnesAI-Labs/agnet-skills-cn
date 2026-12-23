---
name: "vis-workflow"
name_ar: "سير عمل IEEE VIS"
description: >-
  Use when planning an IEEE VIS project timeline from area fit through the abstract and full-paper deadlines, the two-phase review, the conditional-accept second round, the IEEE TVCG camera-ready, the Graphics Replicability Stamp, and presentation, with backward-planning offsets for a visualization paper and honest handling of the annual cycle and the second-round revision window.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - vis
  - workflow
examples:
  - Use vis workflow for this task
  - Help me apply vis workflow to my current project
name_zh: "IEEE VIS 项目流程"
description_ar: "يُستخدم عند تخطيط الجدول الزمني لمشروع IEEE VIS من ملاءمة المجال حتى موعدي الملخص والورقة الكاملة، والمراجعة ذات المرحلتين، والجولة الثانية للقبول المشروط، والنسخة النهائية لـ IEEE TVCG، وختم قابلية تكرار الرسوميات، والعرض، مع إزاحات تخطيط رجعي لورقة تصور والتعامل بصدق مع الدورة السنوية ونافذة مراجعة الجولة الثانية."
description_zh: "为 IEEE VIS 投稿编排项目时间线：从领域匹配、摘要与全文截稿、两阶段评审、有条件录用第二轮、IEEE TVCG 最终版、图形可复现印章到现场报告，按可视化论文倒排缓冲，并如实处理年度周期和第二轮修订窗口。"
examples_zh:
  - "帮我从 IEEE VIS 摘要截稿倒排到开会的完整时间线"
  - "VIS 很可能给 conditional accept，项目计划里该怎么预留第二轮修订时间？"
examples_ar:
  - "استخدم سير عمل IEEE VIS لهذه المهمة"
  - "ساعدني في تطبيق سير عمل IEEE VIS على مشروعي الحالي"
---

# VIS Workflow

Use this as the project-management skill for an IEEE VIS submission. Replace every date with the
current official timetable and work backwards from the **abstract** deadline — which precedes the
full-paper deadline and locks your author list. VIS publishes in **IEEE TVCG**, so plan for a likely
**conditional-accept second round** inside the review cycle, not just an accept/reject.

VIS is a conference whose full papers are journal articles: the **conference** has no standing
editor-in-chief, and the rotating analogue is the per-edition VIS Executive Committee, Overall Paper
Chairs, and the six areas' Area Paper Chairs (VIS 2026 OPCs: Melanie Tory, Tobias Isenberg, Alex
Endert; the full APC roster is on the 2026 conference-committee page — re-check it for VIS 2027). The cost model is conference registration; at least one author presents.

## Milestones

- **Area fit:** confirm VIS over a sibling venue and pick the **primary area** among the six
  (`vis-topic-selection`).
- **Evidence lock:** freeze the contribution type, the design rationale, the study/benchmark design,
  and the supplemental video plan.
- **Abstract:** submit real title, abstract, **final author list**, primary area, and keywords by
  the abstract deadline (VIS 2026: 21 March 2026).
- **Full paper:** upload the PDF (VIS 2026: 31 March 2026); title/abstract/PDF then freeze.
- **Supplemental:** finish and anonymize the video, code, and data in the one-week window (VIS 2026:
  7 April 2026).
- **First-round reviews:** triage each comment by criterion (novelty, impact, evidence, methodology,
  encoding rationale, reproducibility).
- **Conditional accept (if issued):** execute a revision plus a summary-of-changes, re-read by the
  same reviewers against the required changes.
- **Decision:** archive reviews, response, and every submitted version.
- **Acceptance:** prepare the TVCG camera-ready, complete Open Practices disclosures, pursue the
  Graphics Replicability Stamp on its own track, register, and present.

## Backward plan from the paper deadline

| Weeks out (heuristic) | Visualization-paper milestone |
|---|---|
| 10+ | Contribution type fixed; data/task abstraction and design rationale settled |
| 8 | Technique/system implemented; study or benchmark designed; preregistration filed if used |
| 6 | Study run / benchmark complete; effect sizes and CIs computed; figures drafted |
| 4 | Full draft in the VGTC/TVCG template; supplemental video shot |
| 3 | Internal mock review by a visualization reader |
| 2 | Encoding rationale hardened, related-work delta sharpened, 9-page budget met |
| 1 | Abstract submitted with final authors; anonymity sweep on PDF + video (if double-blind) |
| 0 | Full PDF uploaded; supplemental finished and anonymized in its extra week |

These offsets are planning heuristics only — anchor every one to the current call, never to a
previous cycle's calendar.

## The annual-cycle reality

VIS runs a single annual full-paper cycle. Two planning consequences:

- **A conditional accept has a hard second-round window.** Under-budgeting the revision turns a
  winnable R&R into a reject; treat the required changes as a scored deadline, not a formality.
- **Missing the annual deadline costs roughly a year** at VIS; a sibling venue (EuroVis, PacificVis)
  or the **TVCG journal track** may have a nearer date — factor that into routing rather than idling.

## Failure modes by stage

- **Evidence still moving at week 4** forces last-minute studies nobody has audited — the classic
  methodology reject in the making.
- **Leaving the video to the final week** wastes VIS's extra supplemental week and ships an
  unpolished or identity-leaking video that reviewers judge harshly.
- **Skipping the mock review** forfeits the one chance to hear "your encoding is not justified" from
  a friend instead of a reviewer.
- **Treating a conditional accept as an accept** and under-budgeting the revision turns it into a
  rejection.
- **Adding an author after the abstract deadline** — not permitted; finalize authorship early.

## Coordination notes

- Assign one owner for the supplemental video/code and another for the anonymity sweep; shared
  ownership is how both slip.
- Archive the exact submitted PDF, supplemental, and (later) summary-of-changes — the second round
  must quote them precisely and, if double-blind, stay anonymous through phase one.

## Output format

```text
[Current stage] idea / evidence / writing / abstract / submitted / conditional accept / accepted
[Next official deadline] <date and source, or unknown>
[Critical path] <three tasks that determine readiness>
[Risk register] <page budget / anonymity / evidence / encoding rationale / video / second round>
[Owner map] <task -> person or role>
```
