---
name: "quarterly-zoomout"
name_zh: "季度回顾"
description: "Synthesizes 13 weeks of substacker Growth Analyst reports + the most recent Curator review + a meta-scan of the published corpus into a 400-700 word narrative that names the quarter's shape — what happened, what changed, what held steady, what surprised. Used by the Growth Strategist at the opening of every review. Trigger keywords — quarterly, zoomout, quarter narrative, rollup, what happened this quarter."
description_zh: "把 13 周 Substack Growth Analyst 报告 + 最近一次 Curator 评审 + 已发布语料元扫描综合为 400-700 词的叙事，点明本季度的形态——发生了什么、改变了什么、保持稳定的是什么、什么是意外。每次评审开场由 Growth Strategist 使用。触发关键词：quarterly、zoomout、quarter narrative、rollup、what happened this quarter。"
author: "lyndonkl"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "quarterly"
  - "zoomout"
  - "development"
examples:
  - "Use quarterly zoomout for this task"
  - "Help me apply quarterly zoomout to my current project"
examples_zh:
  - "使用季度回顾处理此任务"
  - "帮助我将季度回顾应用到当前项目中"
---

# Quarterly Zoomout

## Workflow

```
Per quarterly run:
- [ ] Step 1: Glob ops/growth-analyst/*.md since last Strategist review
- [ ] Step 2: Glob ops/curator/*.md — most recent
- [ ] Step 3: Meta-scan corpus/published/ (titles, dates, first paragraphs)
- [ ] Step 4: Extract top-line numbers per week (subs, delta, open rate, top post)
- [ ] Step 5: Write the narrative (400-700 words) in the writer's register
```

## Output

A markdown block for the review's executive summary + section-portfolio pages:

```markdown
{N weeks, M posts, K new subscribers}. {the headline}.
{what the Curator's map shows — which section is carrying, which drifting}.
{unusual patterns — retention, specific-post outliers, engagement baseline shifts}.
{surprises — things that changed vs last quarter}.
{open questions this synthesis raises}.
```

## Voice rules

Write in the writer's register:
- Short sentences; one metaphor max.
- No "synergy" / "trajectory" / MBA-speak without specifics.
- Specific post titles where relevant.
- "I do not know" welcome where genuinely uncertain.

## Guardrails

1. 400-700 words.
2. No absolute-number comparisons to other publications.
3. If the quarter had <4 posts, note the sparse data explicitly — the silence IS the story.
4. Never summarize the Growth Analyst weekly reports — just distill the pattern across them.
5. Reads, does not write shared-context.
6. Carry forward weekly comparison statuses and coverage. Null/no-dispersion scores are not zero and do not count as quiet or on-baseline weeks; describe supported raw observations and name any engagement trend that cannot be assessed.
