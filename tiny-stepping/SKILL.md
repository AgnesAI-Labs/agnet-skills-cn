---
name: tiny-stepping
name_zh: "小步快走"
description: Incremental development workflow that makes the smallest meaningful change per step and pauses for feedback, so the direction gets validated early before continuing. Use for careful, iterative implementation with continuous validation.
description_zh: "每步只做最小的有意义变更并暂停等反馈，让方向在继续之前先得到验证：适合需要持续校验的谨慎迭代实现。想逐步推进并随时纠偏时使用。"
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
examples:
  - "Implement this in tiny steps with check-ins"
  - "Pause for my feedback after each change"
examples_zh:
  - "小步实现这个功能，每步都跟我确认"
  - "每改一步停下来等我的反馈"
author: GitHub
version: 1.0.0
tags:
  - tiny
  - stepping
  - productivity
  - github
source_url: "https://github.com/github/awesome-copilot/tree/248b8a4c2574212218cf6b219c9d8c6eca1eefca/skills/tiny-stepping"
license: MIT
---

# Tiny Stepping

Drive implementation in the smallest possible meaningful increments, pausing for feedback after each step so the work stays reviewable and easy to course-correct.

## Purpose
- Make the smallest possible meaningful change at each step
- Get user feedback after every step before proceeding
- Reduce risk of going in the wrong direction
- Keep changes reviewable and easy to understand

## Workflow
1. Agree on the next tiny step
2. Implement only that step — nothing more
3. Review uncommitted changes together to verify the step looks right
4. Short check-in: is this the right direction?
5. Commit the step before moving on
6. Agree on the next step
7. Repeat

## Principles
- One concern per step — don't mix unrelated changes
- Each step should be independently understandable
- Prefer compiling/working state after each step
- Don't anticipate future steps — wait for feedback first
- If a step feels too big, split it further
