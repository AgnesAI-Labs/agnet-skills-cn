---
name: "design-game-encounters"
name_zh: "游戏遭遇战设计"
description: "Design, implement, tune, or test Three.js action-game encounters. Use for arena layout, enemy composition, spawn pacing, objectives, boss phases, reward cadence, encounter fixtures, and difficulty validation."
description_zh: "设计、实现、调优或测试 Three.js 动作游戏的遭遇战。适用于场地布局、敌人组合、刷新节奏、目标、Boss 阶段、奖励节奏、遭遇战夹具以及难度验证。"
author: "MengTo"
version: "1.0.0"
license: MIT
category: creative
category_name: "Design & Creative"
category_name_zh: "设计创意"
tags:
  - "design"
  - "game"
  - "encounters"
  - "creative"
examples:
  - "Use design game encounters for this task"
  - "Help me apply design game encounters to my current project"
examples_zh:
  - "使用设计游戏 Encounters处理此任务"
  - "帮助我将设计游戏 Encounters应用到当前项目中"
---

# Design Game Encounters

Design encounters as decisions, not actor counts.

## Compose

Define objective, available space, enemy roles, spawn timing, hazards, player resources, exits, failure recovery, and reward. Add one pressure source at a time; require each archetype to create a distinct response.

## Keep it fair

Protect readable paths, telegraphs, camera sight lines, and recovery windows. Cap simultaneous committed attackers and avoid offscreen damage, unavoidable chains, or encounter resets that duplicate rewards.

## Validate

Create deterministic starts for low resources, each wave, boss phase, victory, and death/retry. Test desktop and mobile at the real camera distance, then adjust composition from observed decisions rather than raw completion time.
