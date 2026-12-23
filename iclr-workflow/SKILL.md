---
name: "iclr-workflow"
name_ar: "سير عمل ICLR"
description: >-
  Use when planning an ICLR project timeline from topic selection through OpenReview submission, discussion, revision, decision, camera-ready, poster, video, and public artifact release. Use when sequencing milestones against the current cycle's OpenReview deadlines, budgeting time for the long public discussion phase, or assigning owners for anonymity audits and reviewer-verifiable evidence paths.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - iclr
  - workflow
examples:
  - Use iclr workflow for this task
  - Help me apply iclr workflow to my current project
name_zh: "ICLR 项目流程"
description_ar: "استخدمه عند تخطيط الجدول الزمني لمشروع ICLR من اختيار الموضوع عبر تقديم OpenReview والنقاش والمراجعة والقرار والنسخة النهائية والملصق والفيديو وإصدار المواد العام. استخدمه عند ترتيب المحطات مقابل مواعيد OpenReview للدورة الحالية، أو وضع ميزانية زمنية لمرحلة النقاش العامة الطويلة، أو تعيين مسؤولين لتدقيقات التعمية ومسارات الأدلة القابلة للتحقق من المراجع."
description_zh: "规划 ICLR 从选题到 OpenReview 投稿、公开讨论、修订、决定、最终版、海报、视频和公开产物发布的全周期时间线：按当届截止日期倒排节点，为较长的公开讨论期留时间，并为匿名审查和可验证证据路径分配负责人。"
examples_zh:
  - "帮我用 ICLR 这届的 OpenReview 截止日期倒排一个带负责人的时间表"
  - "ICLR 投稿后讨论期很长，这段时间该提前准备哪些材料？"
examples_ar:
  - "استخدم سير عمل ICLR لهذه المهمة"
  - "ساعدني في تطبيق سير عمل ICLR على مشروعي الحالي"
---

# ICLR Workflow

Use this as the project-management skill for an ICLR submission. Always replace dates with the
current cycle's official deadlines and work backwards from OpenReview cutoffs.

ICLR is a conference, not a journal: it has no standing editor-in-chief and no article-processing
charge. The rotating leadership is the per-edition General Chair, Senior Program Chair, and Program
Chairs, and the cost model is registration fees, not APCs — proceedings are open-access on
OpenReview. The ICLR 2027 committee is not recorded in this pack: the 2027 committees page 404s at
the source map's access date, so no official page names it (the 2026 committee was General Chair Carl
Vondrick, Senior PC Bharath Hariharan, and PCs Raffel, Pinto, Yang and Faust, and those appointments
rotate). Program chairs are reachable at program-chairs@iclr.cc. Re-check the current CFP and
committees page rather than carrying a name forward.

## Milestones

- Fit decision: confirm the paper has a learning-representation contribution and a credible ICLR
  audience.
- Evidence lock: freeze the main claim, core baselines, ablations, and reproducibility path.
- Abstract deadline: submit a real abstract and verify author list, conflicts, subject areas, and
  OpenReview profiles.
- Paper deadline: upload anonymized PDF, supplement, code/data package, disclosures, and required
  fields.
- Review release: triage reviewer concerns and assign owners for evidence, wording, and revision.
- Discussion: respond, upload allowed revisions, maintain a concise changelog, and escalate only
  through official channels.
- Decision: archive reviews, meta-review, author discussion, and final submitted version.
- Acceptance: complete camera-ready, poster, slides, video, project page, public artifacts, and
  registration.

## Operating rules

- Maintain one source-of-truth checklist for OpenReview fields and file names.
- Run an anonymity audit after every PDF, supplement, code, or demo change.
- Keep a "reviewer can verify this in five minutes" path for each major claim.
- Do not add new experiments during discussion unless they clarify an already submitted claim and
  current rules allow the revision.

## Phase ownership and risk

ICLR's timeline differs from venues with a short rebuttal: the public discussion phase is long, and
revisions you upload remain visible. Plan for an extended, public exchange, not a one-shot rebuttal.

| Phase | Owner focus | ICLR-specific risk |
| --- | --- | --- |
| Abstract deadline | Profiles, conflicts, real abstract | Placeholder abstract or incomplete profile |
| Paper deadline | Anonymized PDF, supplement, disclosures | Identity leak in code or links |
| Review release | Triage, assign evidence owners | Reacting to every score instead of the AC's concern |
| Discussion | Replies, allowed revisions, changelog | Promising runs the cycle's rules disallow |
| Camera-ready | De-anonymize, fulfill promises | Final PDF drifts from the meta-review |

## Worked vignette

A two-person team plans backward from the OpenReview paper deadline for an interpretability paper.
They lock the main claim and core ablation early, reserve the final days for an anonymity audit of
the PDF and code ZIP, and pre-assign discussion roles: one owns evidence replies, one owns wording
and the changelog. When reviews land they already have a "verify in five minutes" probe script, so
the public thread stays concrete.

## Reviewer-pushback patterns to schedule around

- "We need a new experiment fast." Pre-build a probe or ablation harness so small results are cheap.
- "Anonymity slipped after an edit." Re-run the audit after every PDF, supplement, or code change.
- "Deadline confusion." Treat the current cycle's OpenReview dates as the single source of truth.

## Output format

```text
[Current stage] idea / experiments / writing / submission / discussion / accepted
[Next deadline] <official date and source, or unknown>
[Critical path] <three tasks that determine readiness>
[Anonymity checkpoint] pass / needs audit
[Owner map] <task -> person or role>
```

