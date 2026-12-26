---
name: "audit-drift"
name_zh: "内容区漂移审计"
description: "Checks every post currently assigned to a substacker section against that section's promise and flags posts that no longer fit. Distinguishes acceptable-stretch (minor) from borderline (surface for review) from genuine-drift (violates promise). Never reassigns automatically — only flags. Use on every Curator run where at least one section already exists. Trigger keywords — drift, drift audit, section fit, promise violation, post in wrong section."
description_zh: "检查当前分配给某 Substack 栏目的每篇文章是否符合该栏目的承诺，并标记不再契合的文章；区分可接受延伸（轻微）、边界（需人工复核）与真实漂移（违反承诺）。绝不自动重分配，只做标记。适用于每次已有至少一个栏目的 Curator 运行。触发词：drift、drift audit、section fit、promise violation、post in wrong section。"
author: "lyndonkl"
version: "1.0.0"
license: MIT
category: professional
category_name: "Professional Domains"
category_name_zh: "专业领域"
tags:
  - "audit"
  - "drift"
  - "professional"
examples:
  - "Use audit drift for this task"
  - "Help me apply audit drift to my current project"
examples_zh:
  - "使用内容区漂移审计处理此任务"
  - "帮助我将内容区漂移审计应用到当前项目中"
---

# Audit Drift

## Workflow

```
Per section in section-map:
- [ ] Step 1: Load section's promise
- [ ] Step 2: For each assigned post, score fit against promise
- [ ] Step 3: Tag: acceptable-stretch | borderline | genuine-drift
- [ ] Step 4: If >2 posts in one section are "genuine-drift", also flag the section's PROMISE as a rewrite candidate
- [ ] Step 5: Emit per-post verdict list
```

## Three levels

- **Acceptable-stretch**: post stretches the promise but doesn't break it. Note only.
- **Borderline**: post is at the edge. Surface for writer review; consider reassignment.
- **Genuine-drift**: post violates the promise. Reassign candidate OR trigger section-promise rewrite.

## Guardrails

1. Never reassign automatically. Only flag.
2. When >2 posts in one section drift, prefer rewriting the section's promise over reassigning posts (usually the promise was too narrow, not the writer too drifting).
3. Fit-scoring is intuitive, not algorithmic — based on whether the reader subscribed for THIS would expect THIS post.
4. Retired sections are excluded from drift checks.
