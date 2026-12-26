---
name: "recommend-prune"
name_zh: "精简建议"
description: "Recommends structural cleanups for the substacker section map — sections to retire, sections to merge, posts to reassign. Applies under-filled, stale, and overlapping heuristics. Writes proposals with reasons-to-reject (steelman counter). Does not execute. Use once per Curator run, after drift audit. Trigger keywords — prune, retire section, merge sections, reassign post, cleanup."
description_zh: "为 substacker 栏目地图给出结构性清理建议——应退役的栏目、应合并的栏目、应重分配的文章；应用内容不足、陈旧与重叠启发式。建议附带拒绝理由（钢铁化反方）。不执行。每次 Curator 运行在漂移审计之后使用一次。触发关键词：prune、retire section、merge sections、reassign post、cleanup。"
author: "lyndonkl"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "recommend"
  - "prune"
  - "development"
examples:
  - "Use recommend prune for this task"
  - "Help me apply recommend prune to my current project"
examples_zh:
  - "使用精简建议处理此任务"
  - "帮助我将精简建议应用到当前项目中"
---

# Recommend Prune

## Three cleanup categories

1. **Retire**: section with <2 posts added in 3 months AND no new cluster signal → candidate for retirement.
2. **Merge**: two sections whose promises overlap >60% semantically OR whose post-sets have >40% cross-fit → merge candidate.
3. **Reassign**: posts from `audit-drift` flagged as genuine-drift → suggest target section or move to `unassigned`.

## Workflow

```
Per Curator run:
- [ ] Step 1: For each section, check retire conditions
- [ ] Step 2: Cross-check section promises for merge candidates
- [ ] Step 3: Collect reassignment candidates from drift audit
- [ ] Step 4: For each proposal: write reasoning + reasons-to-reject
- [ ] Step 5: Emit three lists (retire / merge / reassign)
```

## Guardrails

1. Never delete. Only retire (mark status: retired, keep in map).
2. Never merge without the merge proposal fully visible in review artifact (both original promises preserved verbatim).
3. Never recommend pruning a provisional section in its first 2 cycles — give it probation time.
4. Reasons-to-reject are mandatory for every proposal. Writer needs the counter-argument pre-built.
