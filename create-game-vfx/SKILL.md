---
name: "create-game-vfx"
name_zh: "创建游戏 VFX"
description: "Create readable, performance-safe Three.js game visual effects. Use for attacks, impacts, damage feedback, status effects, spell trails, particles, shaders, telegraphs, quality tiers, and reduced-motion alternatives."
description_zh: "创建可读、性能安全的 Three.js 游戏视觉效果。用于攻击、冲击、伤害反馈、状态效果、法术轨迹、粒子、着色器、电报、质量层和简化运动替代方案。"
author: "MengTo"
version: "1.0.0"
license: MIT
category: fun
category_name: "Fun"
category_name_zh: "趣味"
tags:
  - "create"
  - "game"
  - "vfx"
  - "fun"
examples:
  - "Use create game vfx for this task"
  - "Help me apply create game vfx to my current project"
examples_zh:
  - "使用创建游戏 VFX处理此任务"
  - "帮助我将创建游戏 VFX应用到当前项目中"
---

# Create Game VFX

Make the gameplay meaning visible before adding spectacle.

## Specify

For every effect define trigger, owner, duration, gameplay meaning, camera-distance silhouette, color hierarchy, spawn cap, cleanup rule, and reduced-motion equivalent. Separate telegraph, contact, success, failure, and lingering status visuals.

## Implement safely

Pool short-lived objects, reuse materials/geometry, cap particles, and avoid per-frame allocation. Use additive/transparency sparingly around important UI and targets. Make cleanup idempotent so reset, death, and pause cannot leak effects.

## Verify

Test overlaps, multiple targets, rapid repetition, pause/resume, lowest quality, reduced motion, and touch viewports. Sample the live encounter for warnings, draw calls, frame time, and visual readability.
