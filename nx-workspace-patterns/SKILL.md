---
name: nx-workspace-patterns
name_ar: "أنماط مساحات عمل Nx"
description: >-
  Configure and optimize Nx monorepo workspaces. Use when setting up Nx,
  configuring project boundaries, optimizing build caching, or implementing
  affected commands.
author: wshobson
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - nx
  - workspace
  - patterns
examples:
  - Use nx workspace patterns for this task
  - Help me apply nx workspace patterns to my current project
name_zh: "Nx 工作区模式"
description_ar: "هيّئ وحسّن مساحات عمل Nx الأحادية. استخدمه عند إعداد Nx، أو تهيئة حدود المشاريع، أو تحسين تخزين البناء المؤقت، أو تنفيذ الأوامر المتأثرة."
description_zh: >-
  配置和优化 Nx monorepo 工作区的工程模式，涵盖项目边界标签、构建缓存优化、affected 命令以及项目间依赖管理。
examples_zh:
  - "给这个 Nx 工作区配置模块边界规则，禁止应用直接引用内部库。"
  - "帮我把 Nx 的 affected 命令接进 CI，只构建和测试受影响的包。"
examples_ar:
  - "استخدم أنماط مساحات عمل Nx لهذه المهمة"
  - "ساعدني في تطبيق أنماط مساحات عمل Nx على مشروعي الحالي"
---

# Nx Workspace Patterns

Production patterns for Nx monorepo management.

## When to Use This Skill

- Setting up new Nx workspaces
- Configuring project boundaries
- Optimizing CI with affected commands
- Implementing remote caching
- Managing dependencies between projects
- Migrating to Nx

## Core Concepts

### 1. Nx Architecture

```
workspace/
├── apps/              # Deployable applications
│   ├── web/
│   └── api/
├── libs/              # Shared libraries
│   ├── shared/
│   │   ├── ui/
│   │   └── utils/
│   └── feature/
│       ├── auth/
│       └── dashboard/
├── tools/             # Custom executors/generators
├── nx.json            # Nx configuration
└── workspace.json     # Project configuration
```

### 2. Library Types

| Type            | Purpose                          | Example             |
| --------------- | -------------------------------- | ------------------- |
| **feature**     | Smart components, business logic | `feature-auth`      |
| **ui**          | Presentational components        | `ui-buttons`        |
| **data-access** | API calls, state management      | `data-access-users` |
| **util**        | Pure functions, helpers          | `util-formatting`   |
| **shell**       | App bootstrapping                | `shell-web`         |

## Templates and detailed worked examples

Full template library and detailed worked examples live in `references/details.md`. Read that file when you need the concrete templates.

## Best Practices

### Do's

- **Use tags consistently** - Enforce with module boundaries
- **Enable caching early** - Significant CI savings
- **Keep libs focused** - Single responsibility
- **Use generators** - Ensure consistency
- **Document boundaries** - Help new developers

### Don'ts

- **Don't create circular deps** - Graph should be acyclic
- **Don't skip affected** - Test only what changed
- **Don't ignore boundaries** - Tech debt accumulates
- **Don't over-granularize** - Balance lib count
