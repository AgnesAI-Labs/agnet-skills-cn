---
name: "ijcai-workflow"
name_ar: "سير عمل IJCAI"
description: >-
  Use when planning an IJCAI or IJCAI-ECAI project timeline from venue fit through abstract registration, full-paper upload, author information, PPI payment, summary-reject risk, author response, notification, camera-ready, in-person presentation, and artifact release.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - ijcai
  - workflow
examples:
  - Use ijcai workflow for this task
  - Help me apply ijcai workflow to my current project
name_zh: "IJCAI 项目流程"
description_ar: "استخدمه عند تخطيط الجدول الزمني لمشروع IJCAI أو IJCAI-ECAI من ملاءمة المنصة عبر تسجيل الملخص ورفع الورقة الكاملة ومعلومات المؤلف ودفع PPI ومخاطر الرفض الملخص ورد المؤلف والإشعار والنسخة النهائية والعرض الحضوري وإصدار المواد."
description_zh: "规划 IJCAI 或 IJCAI-ECAI 投稿项目的完整时间线：从选会场、摘要注册、全文与作者信息提交、PPI 缴费、summary reject 风险，到作者回复、录用通知、最终版、现场报告和产物发布。"
examples_zh:
  - "按 IJCAI 2027 的时间表帮我安排这篇论文从摘要到最终版的计划"
  - "IJCAI 的摘要、全文、作者信息和缴费截止分别是什么时候，怎么倒排？"
examples_ar:
  - "استخدم سير عمل IJCAI لهذه المهمة"
  - "ساعدني في تطبيق سير عمل IJCAI على مشروعي الحالي"
---

# IJCAI Workflow

Use this as the project-management skill for an IJCAI submission. Replace all dates with the
current official timetable and work backwards from the submission-site cutoffs.

IJCAI 2027 (Kyoto, August 7-13, 2027; Hengqin satellite August 15-17) runs: abstract January 4,
author information and full paper January 11, non-primary payment January 18, summary-reject
notification February 25, author response March 30 - April 2, notification April 21,
camera-ready May 7, 2027 (all 23:59 AoE; verified 2026-11-23).

IJCAI is a conference, not a journal: it has no standing editor-in-chief and no article-processing
charge. The rotating leadership is the per-edition Conference Chair and Program Chair (IJCAI 2027:
Conference Chair Sarit Kraus; PC Chair Bo An, verified 2026-11-23), and the
cost model is registration fees, not APCs. The Primary Paper Initiative fee below applies only to an
author's non-primary (extra) submissions and is a submission-volume disincentive, not a per-article
publication charge. Conference organizers rotate yearly, so re-check the current CFP and
conference-committee page rather than carrying a name forward.

## Milestones

- Venue fit: choose main track, a special track, Survey Track, or a different AI venue.
- Evidence lock: freeze contribution, experiments, proofs, datasets, reproducibility story,
  supplement, and resubmission package.
- Abstract deadline: register a real title, brief abstract, authors, contact details, and
  keywords. Placeholder abstracts are unsafe.
- Author-information deadline: ensure every coauthor has confirmed authorship, ORCID status,
  and required profile fields.
- Full-paper deadline: upload anonymous PDF, supplementary material, any resubmission files
  the current rules require, the reciprocal-reviewer designation, and submission-site fields.
- Payment checkpoint: handle any non-primary paper fee by the current deadline.
- Phase 1: plan for summary-reject risk by making the contribution obvious within two reads.
- Response period: answer only pressing questions, factual errors, or unethical-review issues.
- Acceptance: submit camera-ready files, copyright/metadata, registration, presentation plan,
  and public artifact release.

## Critical-path coupling

IJCAI separates abstract registration from full-paper upload and freezes the author set at the
author-information deadline, so dependencies bite earlier than at venues with a single
deadline. Track what each milestone blocks.

| Milestone | Hard precondition | What it blocks if missed |
| --- | --- | --- |
| Abstract registration | Real title, abstract, authors, keywords | No paper slot exists; placeholder is unsafe |
| Author-information close | Every coauthor confirmed, ORCID/profile set | Author set locks; cannot add authors later |
| Full-paper upload | Anonymous PDF, supplement, resubmission file | All review-stage evidence is fixed here |
| PPI/payment checkpoint | Fee handled where applicable | Paper may be ineligible |
| Phase 1 | Contribution legible to a broad PC | Summary reject before any response |
| Camera-ready | Acceptance, registration, copyright | Publication and presentation blocked |

## Worked vignette: a planning team's backward plan

A four-author planning team targets the main track. Work backward from the submission-site cutoffs:
freeze the contribution and benchmark suite two weeks before full-paper upload; collect all
ORCID confirmations before the author-information close because no author can be added after;
register a real abstract early since the abstract deadline precedes the paper; and budget for
phase-1 summary-reject risk by having a non-specialist read the first page well before
submission, since the response stage may never arrive. Replace every date with the current
official timetable.

## Risk register and the venue-specific fix

- "Abstract slot never created." Register a real title and abstract by the abstract deadline,
  not a placeholder.
- "Coauthor confirmed late." Chase ORCID and confirmations before author-information close; the
  set locks afterward.
- "Counting on the rebuttal." Treat phase 1 as potentially terminal and make the contribution
  obvious within two reads.

## Output format

```text
[Current stage] idea / experiments / writing / abstract / submission / phase 1 / response / accepted
[Next official deadline] <date and source, or unknown>
[Critical path] <three tasks that determine readiness>
[Risk register] <page/anonymity/authors/PPI/resubmission/reproducibility/presentation>
[Owner map] <task -> person or role>
```
