---
name: "optimize-threejs-games"
name_zh: "《Three.js》游戏优化"
description: "Profile, diagnose, and improve Three.js or WebGL game performance without regressing gameplay. Use for frame-time drops, CPU/GPU pressure, draw calls, texture and geometry budgets, animation loops, adaptive quality, mobile performance, and browser performance verification."
description_zh: "在不影响玩法的前提下剖析、诊断并改进 Three.js 或 WebGL 游戏性能。适用于帧时间下降、CPU/GPU 压力、绘制调用、贴图与几何体预算、动画循环、自适应画质、移动端性能以及浏览器性能验证。"
author: "MengTo"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "optimize"
  - "threejs"
  - "games"
  - "development"
examples:
  - "Use optimize threejs games for this task"
  - "Help me apply optimize threejs games to my current project"
examples_zh:
  - "使用优化 Three.js 游戏处理此任务"
  - "帮助我将优化 Three.js 游戏应用到当前项目中"
---

# Optimize Three.js Games

Measure before changing behavior, then validate the same gameplay path after every optimization.

## Establish a repeatable scene

Choose a deterministic representative encounter and record device, viewport, quality level, player position, enemies, active effects, frame-time sample, draw calls, triangles, texture count, and warnings. Compare like with like.

## Diagnose the limiting side

- Suspect CPU when simulation, allocations, React work, pathfinding, or per-frame scans grow with actors.
- Suspect GPU when resolution, overdraw, shadows, transparent particles, post-processing, draw calls, geometry, or texture bandwidth dominate.
- Inspect before optimizing; do not lower quality blindly.

## Apply low-risk fixes first

Reuse geometry/materials, pool transient effects, cull inactive/offscreen work, throttle noncritical UI updates, cap particle counts, avoid per-frame allocation, and update only changed transforms. Keep render quality settings explicit and reversible. Degrade decorative effects before combat readability or controls.

## Guard the result

Re-run the original encounter and verify frame time, visual correctness, collision/contact behavior, memory stability, mobile controls, reduced motion, and console health. Close temporary servers, benchmarks, and browser tabs once they are no longer needed.
