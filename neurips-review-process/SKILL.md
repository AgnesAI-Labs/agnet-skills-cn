---
name: "neurips-review-process"
name_ar: "عملية مراجعة NeurIPS"
description: >-
  Use when explaining or diagnosing the NeurIPS main-track review process, including OpenReview, reviewer and AC roles, contribution-type review, ethics flags, reciprocal reviewing, discussion, and LLM-review policy.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - neurips
  - review
  - process
examples:
  - Use neurips review process for this task
  - Help me apply neurips review process to my current project
name_zh: "NeurIPS 审稿流程"
description_ar: "استخدمه عند شرح أو تشخيص عملية مراجعة المسار الرئيسي في NeurIPS، بما يشمل OpenReview، وأدوار المراجعين وAC، ومراجعة نوع المساهمة، وعلامات الأخلاقيات، والمراجعة المتبادلة، والنقاش، وسياسة مراجعة LLM."
description_zh: "解释并诊断 NeurIPS 主会的审稿机制：OpenReview 双盲评审、审稿人与领域主席的分工、按贡献类型评审、伦理标记、互惠审稿义务以及 LLM 写审稿的政策。适合投稿前预判审稿人关注点，或收到决定信后理解决定背后的依据。"
examples_zh:
  - "NeurIPS 的审稿人和 AC 在评审时最看重什么？"
  - "收到 NeurIPS 的分区决定，帮我分析审稿人的关注点和拒稿理由"
examples_ar:
  - "استخدم عملية مراجعة NeurIPS لهذه المهمة"
  - "ساعدني في تطبيق عملية مراجعة NeurIPS على مشروعي الحالي"
---

# NeurIPS Review Process

Use this skill to reason about what reviewers and ACs are likely to do with a submission. Do not use
it to infer acceptance odds from folklore; use it to identify decision-relevant weaknesses.

## Process model

- Reviews happen in OpenReview under double blind.
- Reviewers are asked to evaluate quality, clarity, significance, and the submission's declared
  contribution type.
- ACs coordinate reviewers, handle conflicts and quality issues, write or supervise meta-reviews,
  and make recommendations.
- Ethics concerns can be flagged and routed to ethics reviewers; severe cases can affect decisions.
- Authors who are also reviewers or ACs face reciprocal-reviewing obligations; gross negligence can
  create sanctions affecting their own submissions.

## Reviewer mental model

Reviewers are overloaded cross-area specialists. They need to see:

- what the contribution is;
- why it is new relative to close NeurIPS/ICML/ICLR/ACL/CVPR/KDD-style work;
- whether the evidence supports the exact claim;
- whether limitations, safety, data, and reproducibility are handled responsibly;
- whether the paper can be trusted as a scientific artifact.

## Diagnosis workflow

1. Map each likely review concern to quality, clarity, significance, ethics, reproducibility, or fit.
2. Predict which concerns the AC can use in a meta-review.
3. Decide whether the problem is fixable by clarification, extra analysis, better framing, or
   re-routing.
4. For author response, prioritize issues that change decision logic rather than issues that only
   improve tone.

## Output format

```text
[Likely review split] enthusiastic / borderline / skeptical
[AC-level issue] <one issue most likely to drive the meta-review>
[Ethics/reproducibility flags] <none or list>
[Response strategy] clarify / concede / add small result / reroute
```

