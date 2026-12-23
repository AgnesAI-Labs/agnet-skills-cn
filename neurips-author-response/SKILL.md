---
name: "neurips-author-response"
name_ar: "رد المؤلف في NeurIPS"
description: >-
  Use when drafting or triaging NeurIPS OpenReview author responses, rebuttals, and discussion-period replies under the current year's response mechanics and double-blind constraints.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - neurips
  - author
  - response
examples:
  - Use neurips author response for this task
  - Help me apply neurips author response to my current project
name_zh: "NeurIPS 审稿回复"
description_ar: "استخدمه عند صياغة أو فرز ردود مؤلفي NeurIPS على OpenReview والردود والردود في فترة النقاش وفق آليات الرد للسنة الحالية وقيود التعمية المزدوجة."
description_zh: "在 NeurIPS 评审意见公布后，借助 OpenReview 撰写作者回应、反驳信和讨论期答复。依据当年回应规则（每轮 10,000 字符上限、不得上传文件、不得泄露身份、仅可向 AC 提供匿名代码链接）做优先级分诊，澄清误解并推动审稿人与领域主席形成准确判断。"
examples_zh:
  - "NeurIPS 审稿人质疑我的 baseline 不够强，帮我写一段回应并控制字数"
  - "三条审稿意见互相矛盾，怎么在讨论期逐一回应才不浪费字符？"
examples_ar:
  - "استخدم رد المؤلف في NeurIPS لهذه المهمة"
  - "ساعدني في تطبيق رد المؤلف في NeurIPS على مشروعي الحالي"
---

# NeurIPS Author Response

Use this skill after reviews are released. The goal is to clarify, correct misunderstandings, and
move reviewers and ACs toward a technically accurate decision without implying a revised paper has
replaced the submitted version.

## 2026 response mechanics to re-check

The 2026 handbook describes a three-phase response/discussion process: initial author response,
author-reviewer-AC discussion, then reviewer/AC discussion. It also states that authors respond
through OpenReview rebuttal buttons, with a per-review 10,000-character limit, no file uploads, no
identity-revealing content, and no links except an anonymized code link to the AC in an Official
Comment when reviewers ask for code. Reopen the current handbook before using these limits.

## Response triage

- Start from decision leverage, not reviewer score. Identify the few objections that ACs can use to
  justify rejection: correctness, missing baseline, unclear novelty, weak significance, anonymity,
  ethics, or reproducibility.
- Separate misunderstandings from real gaps. Correct the former directly; acknowledge the latter and
  explain what existing evidence in the original submission supports.
- Do not promise a new paper. New results can clarify, but the original submission remains the basis
  for the recommendation.
- Keep every response anonymous and link-free unless the current official policy gives an explicit
  exception.

## Drafting pattern

1. Thank reviewers briefly, then state the central clarification.
2. Answer the highest-leverage technical objection first.
3. Point to exact sections, equations, figures, appendix items, or checklist answers.
4. If adding a small result, state that it supports an existing claim and can be incorporated if
   accepted.
5. Close with the concrete change that would appear in camera-ready, not a broad promise.

## Pitfalls

- Arguing with tone instead of evidence.
- Spending space on low-confidence praise or score complaints.
- Uploading files, posting links, or identifying authors.
- Treating the response as a full revision.
- Ignoring the meta-review, AC questions, or reviewer-author professional obligations.

## Output format

```text
[Response priority] <reviewer/AC issue to address first>
[Decision leverage] High / Medium / Low
[Draft response] <anonymous OpenReview-ready text>
[Evidence cited] <paper section / appendix / checklist item>
[Do not say] <phrases or promises to avoid>
```

