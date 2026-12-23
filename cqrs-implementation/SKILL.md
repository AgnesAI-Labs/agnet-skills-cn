---
name: cqrs-implementation
name_ar: "تنفيذ CQRS"
description: >-
  Implement Command Query Responsibility Segregation for scalable architectures.
  Use when separating read and write models, optimizing query performance, or
  building event-sourced systems.
author: wshobson
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - cqrs
  - implementation
examples:
  - Use cqrs implementation for this task
  - Help me apply cqrs implementation to my current project
name_zh: "CQRS 架构实现"
description_ar: "نفّذ فصل مسؤولية الأمر والاستعلام (CQRS) للمعماريات القابلة للتوسع. استخدمه عند فصل نماذج القراءة والكتابة، أو تحسين أداء الاستعلامات، أو بناء أنظمة مصدرها الأحداث."
description_zh: >-
  讲解并实现 CQRS（命令查询职责分离）模式：拆分读写模型、独立扩展读端、构建事件溯源系统、优化复杂查询，并给出实现模板与实践建议。
examples_zh:
  - "帮我把这个订单系统的读写模型拆开，设计一套 CQRS 架构"
  - "我们报表查询越来越慢，用 CQRS 优化读模型并给出实现模板"
examples_ar:
  - "استخدم تنفيذ CQRS لهذه المهمة"
  - "ساعدني في تطبيق تنفيذ CQRS على مشروعي الحالي"
---

# CQRS Implementation

Comprehensive guide to implementing CQRS (Command Query Responsibility Segregation) patterns.

## When to Use This Skill

- Separating read and write concerns
- Scaling reads independently from writes
- Building event-sourced systems
- Optimizing complex query scenarios
- Different read/write data models needed
- High-performance reporting requirements

## Core Concepts

### 1. CQRS Architecture

```
                    ┌─────────────┐
                    │   Client    │
                    └──────┬──────┘
                           │
              ┌────────────┴────────────┐
              │                         │
              ▼                         ▼
       ┌─────────────┐          ┌─────────────┐
       │  Commands   │          │   Queries   │
       │    API      │          │    API      │
       └──────┬──────┘          └──────┬──────┘
              │                         │
              ▼                         ▼
       ┌─────────────┐          ┌─────────────┐
       │  Command    │          │   Query     │
       │  Handlers   │          │  Handlers   │
       └──────┬──────┘          └──────┬──────┘
              │                         │
              ▼                         ▼
       ┌─────────────┐          ┌─────────────┐
       │   Write     │─────────►│    Read     │
       │   Model     │  Events  │   Model     │
       └─────────────┘          └─────────────┘
```

### 2. Key Components

| Component           | Responsibility                  |
| ------------------- | ------------------------------- |
| **Command**         | Intent to change state          |
| **Command Handler** | Validates and executes commands |
| **Event**           | Record of state change          |
| **Query**           | Request for data                |
| **Query Handler**   | Retrieves data from read model  |
| **Projector**       | Updates read model from events  |

## Templates and detailed worked examples

Full template library and detailed worked examples live in `references/details.md`. Read that file when you need the concrete templates.

## Best Practices

### Do's

- **Separate command and query models** - Different needs
- **Use eventual consistency** - Accept propagation delay
- **Validate in command handlers** - Before state change
- **Denormalize read models** - Optimize for queries
- **Version your events** - For schema evolution

### Don'ts

- **Don't query in commands** - Use only for writes
- **Don't couple read/write schemas** - Independent evolution
- **Don't over-engineer** - Start simple
- **Don't ignore consistency SLAs** - Define acceptable lag
