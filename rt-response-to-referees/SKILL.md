---
name: "rt-response-to-referees"
description: >-
  Use after an R&R (or the simulated rehearsal) to turn a referee report into a point-by-point response letter plus a revision plan — editor first, every comment answered, each empirical fix backed by a real re-run via the target pack's skill and the execution bridge. Defers the venue's response format to the pack + source-map.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
tags:
  - rt
  - response
  - referees
examples:
  - Use rt response to referees for this task
  - Help me apply rt response to referees to my current project
name_zh: "RT 响应 Referees"
description_zh: >-
  RT 响应 Referees：面向Research Toolkit的学术投稿与评审技能，围绕RT 响应 Referees提供可执行的操作步骤、写作规范与检查要点。
examples_zh:
  - 使用RT 响应 Referees处理此任务
  - 帮我将RT 响应 Referees应用到当前项目中
---

# Response-to-Referees (rt-response-to-referees)

Draft the reply that decides the second round. Full method:
[`shared-resources/submission-readiness/response-to-referees.md`](../../resources/shared/submission-readiness/response-to-referees.md).

## When to trigger

- An R&R letter has arrived and needs a point-by-point response + revision.
- You want to convert `rt-simulated-referee` output into a rehearsed reply.

## What it does

1. **Inventory every comment** (per referee + AE), tag major/minor, substantive/clarification.
2. **Editor first** — lead with the AE's decisive concerns.
3. **Classify each response** honestly: concede & fix / address partially / push back with
   evidence (rarely, and only when right).
4. **Back substantive fixes with a real re-run** — map each empirical comment to the pack
   skill + `rt-execution-bridge`; the number in the reply must be one you actually computed.
5. **Write the letter** — quote each comment, respond beneath it, point to the exact change.
6. **Summarize the changes** in a scannable table.

## Hard rules

1. **Editor first**, then referees.
2. **Every claimed fix corresponds to a real change/re-run**; empirical claims cite a number
   produced via the execution bridge.
3. **Answer every comment** — none silently dropped.
4. **Venue response format from the pack + source-map** (some cap length / want a structure).
5. It drafts a *reply*; the author owns final scientific sign-off.

## Output format

```
【Cover note to editor】how the decisive concerns were addressed
【Referee 1】R1.1 (quote) → concede&fix / partial / push-back · what changed · where · new number
【Referee 2】… 【AE】(decisive points first)
【Summary of changes】comment → change → location
【Open/declined】comments not fully addressed, with the honest reason
```

## Anti-patterns

- Silent omission; defensive tone / blanket push-back; "we addressed this" with no real
  edit; burying the AE's load-bearing concern.

Next: regenerate affected outputs in `rt-replication-package` so the package matches the revision.
