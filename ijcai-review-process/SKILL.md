---
name: "ijcai-review-process"
name_ar: "عملية مراجعة IJCAI"
description: >-
  Use when explaining or planning around IJCAI or IJCAI-ECAI two-phase review, summary rejection, PC/SPC/AC/SAC roles, author response visibility, reviewer confidentiality, conflict-of-interest policy, ethics checks, and decision dynamics.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - ijcai
  - review
  - process
examples:
  - Use ijcai review process for this task
  - Help me apply ijcai review process to my current project
name_zh: "IJCAI 审稿流程"
description_ar: "استخدمه عند شرح مراجعة IJCAI أو IJCAI-ECAI ذات المرحلتين أو التخطيط حولها، والرفض الملخص، وأدوار PC/SPC/AC/SAC، وظهور رد المؤلف، وسرية المراجع، وسياسة تضارب المصالح، وفحوص الأخلاقيات، وديناميكيات القرار."
description_zh: "解释 IJCAI、IJCAI-ECAI 的两阶段评审、summary rejection、PC/SPC/AC/SAC 角色分工、作者回复可见性、审稿人保密与利益冲突政策、伦理审查及录用动态，帮助安排投稿策略。"
examples_zh:
  - "IJCAI 的两阶段评审是怎么筛选的，summary reject 一般发生在什么时候？"
  - "IJCAI 的作者回复评委会看到多少？互审义务没完成会怎样？"
examples_ar:
  - "استخدم عملية مراجعة IJCAI لهذه المهمة"
  - "ساعدني في تطبيق عملية مراجعة IJCAI على مشروعي الحالي"
---

# IJCAI Review Process

Use this to reason about review-stage strategy. Reopen the current CFP, FAQ, peer-review
principles, and conflict policy before making process claims.

## Process model

- Phase 1 can be decisive. The IJCAI 2027 CFP keeps the two-phase design: papers with two
  good-quality but insufficiently positive Phase 1 reviews are summarily rejected without
  author response (summary-reject notification February 25, 2027).
- Reciprocal reviewing binds the submission: if the designated author-reviewer misses Phase 1
  or Phase 2 duties, the IJCAI 2027 submission is desk rejected.
- Papers advancing to full review receive additional review and discussion by PC/SPC members,
  with AC coordination and SAC cross-checking.
- The response is concise and visible to the decision group specified by current rules; it is
  not a dialogue with reviewers.
- Ethics concerns can be flagged by reviewers and escalated to the Ethics Chair.
- Conflicts include recent coauthors, advisor/student relationships, same institution,
  current grants/projects, sponsorship, personal relationships, or animosity under the IJCAI
  COI policy.
- Authors must not try to identify or contact reviewers, and reviewers must preserve
  submission confidentiality.

## Decision actors and where leverage lives

| Stage | Who decides | Author leverage | Forbidden |
| --- | --- | --- | --- |
| Phase 1 summary reject | Two PC reviewers, AC | None: there is usually no response here | Treating phase 1 as if a rebuttal will save it |
| Full review | PC, SPC, AC discussion | Concise response on pressing questions and factual errors | New experiments, code links, or scope changes |
| Decision | AC recommends, SAC cross-checks, chairs finalize | Clarity already in the paper, ethics flags resolved | Contacting or guessing reviewer identity |
| Ethics escalation | Ethics Chair | Confidential channel for unethical-review concerns | Using ethics box to argue scores |

Because IJCAI spans many AI subcommunities, a paper can draw one in-area and one out-of-area
reviewer; the out-of-area reviewer is often where summary-reject risk concentrates, so the
phase-1 readability of the contribution matters more than at single-topic venues.

## Worked vignette: surviving phase 1

A constraint-reasoning paper gets two competent reviews that are lukewarm because the second
reviewer, from a learning background, could not locate the contribution by page two. Under
IJCAI rules this profile is a summary-reject candidate before any response. The leverage is not
in the rebuttal: it is in writing so a non-specialist PC member sees the novel claim on page
one. Diagnose this risk pre-submission, since phase 1 may give no chance to reply.

## Reviewer pushback and the venue-specific fix

- "Reviewer misread the method." If it is decision-critical, correct it precisely in the
  response with a pointer to the submitted section; do not relitigate the score.
- "Two okay-but-tepid reviews." Recognize this as the classic IJCAI summary-reject pattern and
  fix readability upstream; you cannot count on a response stage.
- "Suspected reviewer is a competitor." Do not investigate; raise a conflict or ethics concern
  through the official channel only.

## Output format

```text
[Current stage] submitted / phase 1 / full review / response / decision
[Decision actors] <PC/SPC/AC/SAC/chairs>
[Likely leverage] <paper clarity / factual correction / ethics / reproducibility>
[Forbidden moves] <contact reviewers / new results / identity leakage>
```
