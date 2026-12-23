---
name: projection-patterns
name_ar: "أنماط الإسقاط"
description: >-
  Build read models and projections from event streams. Use when implementing
  CQRS read sides, building materialized views, or optimizing query performance
  in event-sourced systems.
author: wshobson
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - projection
  - patterns
examples:
  - Use projection patterns for this task
  - Help me apply projection patterns to my current project
name_zh: "事件投影与读模型"
description_ar: "أنشئ نماذج قراءة وإسقاطات من تدفقات الأحداث. يُستخدم عند تنفيذ جوانب القراءة في CQRS، أو بناء عروض مادية، أو تحسين أداء الاستعلام في الأنظمة القائمة على الأحداث."
description_zh: >-
  讲解如何从事件流构建读模型和投影，涵盖 CQRS 读端、物化视图、实时看板、搜索索引等场景，强调幂等性、检查点、事务与延迟监控等实践。
examples_zh:
  - "我在做 CQRS 读端，帮我设计一个带检查点和幂等保证的事件投影"
  - "怎么从事件流构建物化视图来优化查询性能？"
examples_ar:
  - "استخدم أنماط الإسقاط لهذه المهمة"
  - "ساعدني في تطبيق أنماط الإسقاط على مشروعي الحالي"
---

# Projection Patterns

Comprehensive guide to building projections and read models for event-sourced systems.

## When to Use This Skill

- Building CQRS read models
- Creating materialized views from events
- Optimizing query performance
- Implementing real-time dashboards
- Building search indexes from events
- Aggregating data across streams

## Core Concepts

### 1. Projection Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│ Event Store │────►│ Projector   │────►│ Read Model  │
│             │     │             │     │ (Database)  │
│ ┌─────────┐ │     │ ┌─────────┐ │     │ ┌─────────┐ │
│ │ Events  │ │     │ │ Handler │ │     │ │ Tables  │ │
│ └─────────┘ │     │ │ Logic   │ │     │ │ Views   │ │
│             │     │ └─────────┘ │     │ │ Cache   │ │
└─────────────┘     └─────────────┘     └─────────────┘
```

### 2. Projection Types

| Type           | Description                 | Use Case               |
| -------------- | --------------------------- | ---------------------- |
| **Live**       | Real-time from subscription | Current state queries  |
| **Catchup**    | Process historical events   | Rebuilding read models |
| **Persistent** | Stores checkpoint           | Resume after restart   |
| **Inline**     | Same transaction as write   | Strong consistency     |

## Templates and detailed worked examples

Full template library and detailed worked examples live in `references/details.md`. Read that file when you need the concrete templates.

## Best Practices

### Do's

- **Make projections idempotent** - Safe to replay
- **Use transactions** - For multi-table updates
- **Store checkpoints** - Resume after failures
- **Monitor lag** - Alert on projection delays
- **Plan for rebuilds** - Design for reconstruction

### Don'ts

- **Don't couple projections** - Each is independent
- **Don't skip error handling** - Log and alert on failures
- **Don't ignore ordering** - Events must be processed in order
- **Don't over-normalize** - Denormalize for query patterns
