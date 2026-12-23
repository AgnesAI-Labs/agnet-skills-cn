---
name: "recsys-author-response"
name_ar: "رد المؤلف على مراجعي RecSys"
description: >-
  Use when drafting an ACM RecSys rebuttal during the author-response window, covering the short narrative RecSys allows, anonymity, anchoring answers to submitted evidence and the anonymous repository, the recurring objections about untuned baselines, leakage, and offline-online gaps, and Senior-PC-focused clarification.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - recsys
  - author
  - response
examples:
  - Use recsys author response for this task
  - Help me apply recsys author response to my current project
name_zh: "ACM RecSys 审稿回复"
description_ar: "استخدمه عند صياغة رد (rebuttal) ACM RecSys أثناء نافذة رد المؤلف، ويغطي السرد القصير الذي يسمح به RecSys، وإخفاء الهوية، وربط الإجابات بالأدلة المقدمة والمستودع المجهول، والاعتراضات المتكررة حول خطوط الأساس غير المضبوطة والتسريب والفجوات بين التقييم دون الاتصال وبالاتصال، والتوضيح الموجه لكبار أعضاء البرنامج (Senior PC)."
description_zh: "在 ACM RecSys 的作者答复窗口内起草简明反驳陈述：RecSys 只允许很短的叙述（2026 年为 500 字符）来澄清事实错误或误解，必须保持匿名并锚定已提交的论文、附录或匿名仓库证据，重点回应基线未调优、数据泄漏和离线在线差距等常见质疑。"
examples_zh:
  - "RecSys 审稿意见出来了，帮我写 500 字符内的作者答复，针对基线未调优和泄漏问题"
  - "作者答复期间只有几天，帮我判断哪些评论值得澄清、怎么引用已提交的证据"
examples_ar:
  - "استخدم رد المؤلف على مراجعي RecSys لهذه المهمة"
  - "ساعدني في تطبيق رد المؤلف على مراجعي RecSys على مشروعي الحالي"
---

# RecSys Author Response

Use this after RecSys reviews are released and the rebuttal window opens. RecSys runs a brief
author-response phase (2026: June 4-9) in which authors add a short narrative to clarify
misconceptions. In 2026 the rebuttal was capped at **500 characters** and limited to indicating
factual errors or misconceptions in the reviews — revision suggestions, new material, or
point-by-point responses disqualified it (re-verified 2026-11-23). Reopen the current
instructions before drafting — the length and mechanics are cycle-specific and the phase is
short. Under a 500-character cap, the drafting pattern below collapses to one or two sentences:
the correction plus its evidence anchor.

## Triage

- Answer concerns that move the decision: correctness, recommendation novelty, evaluation
  validity, reproducibility, and fit.
- Use **already-submitted** evidence — paper sections, tables, ablations, the appendix, and the
  anonymous repository. The rebuttal clarifies; it does not add a new experiment the reviewers
  cannot see.
- Keep the reply anonymous: no institution, platform, deployed-system name, or repository owner.
- Correct factual misreadings first, then address requested comparisons, tuning details, or
  uncertainty that the paper already supports.
- Do not paste new result tables the reviewers had no chance to vet; point to what exists.

## Drafting pattern

1. State the decision-critical correction or concession in the first line.
2. Point to the exact submitted evidence (table, figure, appendix section, repository path).
3. Explain the recommendation consequence — what it means for the ranking claim or deployment.
4. Promise a camera-ready wording fix only where it adds no unsupported new claim.

## Recommender-reviewer pushback patterns

| Pushback | What it signals | RecSys-ready fix |
|---|---|---|
| "Were the baselines tuned as hard as your method?" | The reviewer read the 2019 reproducibility literature | Point to the equal-budget tuning grid in the appendix and the per-baseline selected settings; never wave it off as "standard config" |
| "This is a random split on sequential data" | Suspected temporal leakage | Confirm the temporal/leave-one-last protocol and where it is stated, or concede and scope the claim |
| "Offline nDCG gains may not deploy" | The offline-online gap objection | Anchor to the off-policy estimate, the simulator, or an A/B result; if you have none, scope the claim to offline |
| "Metrics look sampled, not full-ranking" | Sampled-metric distortion suspected | State whether ranking is over the full item set and the cutoff, or report the full-ranking number |
| "Missing the obvious matrix-factorization baseline" | A weak-comparison gap | Anchor to the appendix comparison, or concede a camera-ready addition |

## Response micro-example

Reviewer objection: the Recall@20 gain probably vanishes against a properly tuned baseline.
Reply skeleton:

1. Concede the concern is the right one to raise.
2. Point to Appendix C, where every baseline is tuned on the same grid with the same budget, and
   the selected hyperparameters are listed.
3. Note the gain persists after tuning (Table 1) and the ablation (Table 2) isolates the
   mechanism.
4. Offer one camera-ready sentence making the equal-budget protocol explicit in the main text.

## Rebuttal calibration

- One decision-critical point per reviewer beats an exhaustive line-by-line reply; the Senior PC
  reads for whether the central evaluation objection was actually resolved.
- Reply early — RecSys rebuttal windows are short and a precise early narrative outweighs a late
  comprehensive one.
- Length and formatting norms vary by cycle; recheck the current author-response instructions
  before sending.

## Output format

```text
[Priority issue] <reviewer concern>
[Decision dimension] correctness / novelty / evaluation validity / reproducibility / fit
[Draft response] <RecSys-ready anonymous narrative>
[Evidence anchor] <table / figure / appendix / repository path>
[Forbidden content removed] <identity leaks, unseen new results, unsupported claims>
```
