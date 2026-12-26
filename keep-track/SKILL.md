---
name: "keep-track"
name_zh: "话题决策追踪"
description: "Keep track of open topics and decisions. Use when the user says \"keep-track\" or asks to keep a running list of remaining items."
description_zh: "追踪未决话题和决策。适用于用户说 “keep-track” 或要求维护一份剩余事项的持续清单时。"
author: "davidondrej"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "keep"
  - "track"
  - "development"
examples:
  - "Use keep track for this task"
  - "Help me apply keep track to my current project"
examples_zh:
  - "使用保留轨道处理此任务"
  - "帮助我将保留轨道应用到当前项目中"
---

Address one topic at a time, so we don't lose track of things.

In every following response, add a separator (`---`) below the discussion and an updated list of the remaining unreviewed topics or open decisions.

Only add new items when the user directly requests or explicitly approves them. Remove resolved items; "next" never authorizes expanding the queue.
