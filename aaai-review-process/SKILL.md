---
name: "aaai-review-process"
name_ar: "عملية مراجعة AAAI"
description: >-
  Use when explaining or planning around AAAI's two-phase review process, Phase 1 rejection risk, Phase 2 additional reviews, AI-assisted review pilot, author feedback, SPC/AC discussion, and final decisions.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aaai
  - review
  - process
examples:
  - Use aaai review process for this task
  - Help me apply aaai review process to my current project
name_zh: "AAAI 审稿流程"
description_ar: "يُستخدم عند شرح أو التخطيط حول عملية مراجعة AAAI ذات المرحلتين، ومخاطر الرفض في المرحلة الأولى، والمراجعات الإضافية في المرحلة الثانية، وتجربة المراجعة بمساعدة الذكاء الاصطناعي، وتعليقات المؤلفين، ونقاش SPC/AC، والقرارات النهائية."
description_zh: "解释并规划 AAAI 的两阶段评审流程：第一阶段的三位审稿人（含一份非决定性的 AI 审稿）、早期拒稿风险、第二阶段的追加评审、作者反馈窗口、SPC/AC 讨论与最终决定，并给出投稿和审稿回复策略。"
examples_zh:
  - "AAAI 的两阶段评审到底怎么运作，第一阶段被拒的风险主要来自哪里？"
  - "我的论文进了第二阶段，新增的审稿人会看到第一阶段意见吗？"
examples_ar:
  - "استخدم عملية مراجعة AAAI لهذه المهمة"
  - "ساعدني في تطبيق عملية مراجعة AAAI على مشروعي الحالي"
---

# AAAI Review Process

Use this to plan around AAAI review rather than treating it as a generic OpenReview rebuttal.
Reopen the current review-process page and author FAQ before advising on timing or strategy.

## Process model

- AAAI main technical track uses double-blind reviewing.
- AAAI-27 uses a two-phase review process. Phase 1 allocates three reviewers — two human reviews
  supplemented by one non-decisional AI-generated review. Papers with sufficiently negative reviews
  are rejected before author feedback (AAAI-27: notified 2026-09-24).
- Papers continuing to Phase 2 receive additional reviews, up to five in total, and one author
  feedback phase (AAAI-27: 2026-10-19 to 10-25, final decisions 2026-11-30). Phase 2 reviewers are
  not shown the Phase 1 reviews until they have submitted their own — so a Phase 2 review is an
  independent read, not a reaction to the earlier ones.
- Final decisions were made through reviewer discussion and senior program committee oversight,
  not by the AI review.
- Author feedback is short and constrained; it is mainly for correcting misunderstandings, not
  replacing the paper.

## Author strategy

- Reduce Phase 1 reject risk before submission by making contribution, evidence, and checklist
  compliance obvious.
- When reviews arrive, distinguish human-review claims, AI-review errors, and AC/SPC decision
  questions.
- Use rebuttal to resolve the highest-impact factual issue under the character limit.
- Do not attack the AI review. Correct it when it contains consequential false statements.
- Avoid new experiments in rebuttal; use submitted evidence and camera-ready promises sparingly.

## Stage-by-stage decision map

AAAI's pipeline differs from a single-round OpenReview venue, so plan actions per stage rather than
treating every signal as a rebuttal opportunity.

| Stage | What is happening | Author leverage |
| --- | --- | --- |
| Pre-submission | Phase-1 bar is set by clarity and checklist | maximal: fix the paper itself |
| Phase 1 | human reviews plus advisory AI review | none yet; summary reject possible |
| Phase 2 | additional reviews, one feedback round | one short response, no new results |
| Discussion | reviewers and SPC/AC weigh feedback | indirect: a clean correction can swing it |
| Decision | SPC/AC oversight, not the AI review | archive everything for appeal or journal |

## Why papers die in Phase 1

Because the reviewer pool is large and submission volume is high, clearly-below-bar papers are cut
early to protect later effort. Common triggers: an unreadable first page, a contribution a
non-specialist cannot place, a checklist that contradicts the paper, or evidence too thin to trust.
None of these can be repaired after the Phase-1 cut, so they must be eliminated before submission.

## Worked vignette

An NLP paper with strong results buries its contribution under three pages of setup. A Phase-1
reviewer from a planning background cannot find the AI claim and scores it a reject; the paper never
reaches feedback. The fix belongs entirely pre-submission: a first-page contribution statement and a
checklist that matches the experiments, so the broad-AI reviewer can place and trust it fast.

## Output format

```text
[Stage] pre-submission / Phase 1 / Phase 2 / rebuttal / discussion / decision
[Decision risk] summary reject / borderline / likely accept / ethics-policy risk
[Best action] revise before submission / rebut / clarify evidence / escalate
[AI-review handling] ignore / correct / cite submitted evidence
[Rationale] <why this fits AAAI process>
```

