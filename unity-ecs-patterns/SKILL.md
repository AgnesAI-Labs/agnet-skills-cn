---
name: unity-ecs-patterns
name_ar: "أنماط Unity ECS"
description: >-
  Master Unity ECS (Entity Component System) with DOTS, Jobs, and Burst for
  high-performance game development. Use when building data-oriented games,
  optimizing performance, or working with large entity counts.
author: wshobson
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - unity
  - ecs
  - patterns
examples:
  - Use unity ecs patterns for this task
  - Help me apply unity ecs patterns to my current project
name_zh: "Unity ECS 开发模式"
description_ar: "أتقن نظام Unity ECS (نظام المكوّنات والكيانات) مع DOTS وJobs وBurst لتطوير ألعاب عالي الأداء. يُستخدم عند بناء ألعاب موجّهة للبيانات أو تحسين الأداء أو العمل مع أعداد كبيرة من الكيانات."
description_zh: >-
  掌握 Unity 的 DOTS 数据导向技术栈，包括 Entity Component System、Job System 和 Burst 编译器，用于高实体数量、CPU 受限场景的游戏性能优化与 OOP 到 ECS 的迁移。
examples_zh:
  - "帮我把这个生成上千个敌人的 OOP 系统改写成 Unity ECS 加 Job 的实现"
  - "这个 ECS 系统帧率上不去，检查下哪些地方破坏了 Burst 编译"
examples_ar:
  - "استخدم أنماط Unity ECS لهذه المهمة"
  - "ساعدني في تطبيق أنماط Unity ECS على مشروعي الحالي"
---

# Unity ECS Patterns

Production patterns for Unity's Data-Oriented Technology Stack (DOTS) including Entity Component System, Job System, and Burst Compiler.

## When to Use This Skill

- Building high-performance Unity games
- Managing thousands of entities efficiently
- Implementing data-oriented game systems
- Optimizing CPU-bound game logic
- Converting OOP game code to ECS
- Using Jobs and Burst for parallelization

## Core Concepts

### 1. ECS vs OOP

| Aspect      | Traditional OOP   | ECS/DOTS        |
| ----------- | ----------------- | --------------- |
| Data layout | Object-oriented   | Data-oriented   |
| Memory      | Scattered         | Contiguous      |
| Processing  | Per-object        | Batched         |
| Scaling     | Poor with count   | Linear scaling  |
| Best for    | Complex behaviors | Mass simulation |

### 2. DOTS Components

```
Entity: Lightweight ID (no data)
Component: Pure data (no behavior)
System: Logic that processes components
World: Container for entities
Archetype: Unique combination of components
Chunk: Memory block for same-archetype entities
```

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

### Do's

- **Use ISystem over SystemBase** - Better performance
- **Burst compile everything** - Massive speedup
- **Batch structural changes** - Use ECB
- **Profile with Profiler** - Identify bottlenecks
- **Use Aspects** - Clean component grouping

### Don'ts

- **Don't use managed types** - Breaks Burst
- **Don't structural change in jobs** - Use ECB
- **Don't over-architect** - Start simple
- **Don't ignore chunk utilization** - Group similar entities
- **Don't forget disposal** - Native collections leak
