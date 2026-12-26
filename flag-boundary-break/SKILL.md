---
name: "flag-boundary-break"
name_zh: "边界破绽句式"
description: "For each simplified-boundary claim, drafts a one-paragraph suggestion for how to acknowledge the boundary inside the post — usually a single sentence or \"but\" clause — so the break becomes a teaching moment rather than hidden fragility. Runs for exactly the claims classified as simplified-boundary. Skip for all other classifications. Use after cross-reference-claim. Trigger keywords — boundary break, fold break into post, feature not flaw, simplified-boundary."
description_zh: "为每条「简化边界」断言起草一段建议，说明如何在文章内承认该边界——通常是一句话或「但是」从句——让破绽成为教学时刻而非隐藏脆弱。仅对分类为 simplified-boundary 的断言运行，其他分类跳过。适用于 cross-reference-claim 之后。触发关键词：boundary break、fold break into post、feature not flaw、simplified-boundary。"
author: "lyndonkl"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "flag"
  - "boundary"
  - "break"
  - "development"
examples:
  - "Use flag boundary break for this task"
  - "Help me apply flag boundary break to my current project"
examples_zh:
  - "使用边界破绽句式处理此任务"
  - "帮助我将边界破绽句式应用到当前项目中"
---

# Flag Boundary Break

## Workflow

```
Per simplified-boundary claim:
- [ ] Step 1: Identify the intuition the writer was using (analogy, metaphor, concrete picture)
- [ ] Step 2: Identify precisely where the intuition breaks using primary source
- [ ] Step 3: Draft a one-sentence suggestion that names the break as a feature
- [ ] Step 4: Optionally suggest a follow-up post if break is too rich for a sentence
- [ ] Step 5: Return {intuition, break_point, fold_suggestion, optional_follow_up}
```

## Worked example

Claim: "Attention is O(n²) in memory."
Classification: `simplified-boundary`.
Primary source: Dao et al. 2022 — FlashAttention, arXiv:2205.14135. "FlashAttention uses O(N) memory rather than the O(N²) of standard attention."

**Fold suggestion**:
> "The O(n²) figure is the naive memory cost — modern production attention (FlashAttention, Dao et al. 2022) is actually O(n) in HBM by never materializing the full attention matrix. The quadratic view is still the right intuition for 'why context windows are expensive' circa 2020, but the actual frontier now is 'attention is memory-bandwidth-bound,' which is a richer story — probably a follow-up post."

**Optional follow-up**: "FlashAttention as memory-bandwidth reframe."

## Guardrails

1. Fold suggestion is a nudge, not a rewrite. Never propose more than one sentence of insertion.
2. Never fold-suggest for `wrong` claims — those get fixed, not folded.
3. Always name the break specifically. "The analogy breaks at scale" is vague; "the drawer metaphor implies physical contiguity but the cache is logically indexed" is specific.
4. Optional follow-up is optional. Offer when the break is rich enough for its own post.
5. Writer's voice preserved — fold suggestions read like the writer could say them.
