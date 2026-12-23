---
name: bazel-build-optimization
name_ar: "تحسين بناء Bazel"
description: >-
  Optimize Bazel builds for large-scale monorepos. Use when configuring Bazel,
  implementing remote execution, or optimizing build performance for enterprise
  codebases.
author: wshobson
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - bazel
  - build
  - optimization
examples:
  - Use bazel build optimization for this task
  - Help me apply bazel build optimization to my current project
name_zh: "Bazel 构建优化"
description_ar: "تحسين عمليات بناء Bazel للمستودعات الأحادية واسعة النطاق. تُستخدم عند تهيئة Bazel أو تنفيذ التنفيذ البعيد أو تحسين أداء البناء لقواعد الأكواد المؤسسية."
description_zh: >-
  面向大型 monorepo 的 Bazel 构建优化实践，包括远程缓存与远程执行配置、构建提速、自定义规则编写和迁移排查。
examples_zh:
  - "我们的 monorepo 用 Bazel 全量构建要 20 分钟，怎么开启远程缓存提速"
  - "帮我写一条自定义 Bazel 规则来生成 protobuf 代码"
examples_ar:
  - "استخدم تحسين بناء Bazel لهذه المهمة"
  - "ساعدني في تطبيق تحسين بناء Bazel على مشروعي الحالي"
---

# Bazel Build Optimization

Production patterns for Bazel in large-scale monorepos.

## When to Use This Skill

- Setting up Bazel for monorepos
- Configuring remote caching/execution
- Optimizing build times
- Writing custom Bazel rules
- Debugging build issues
- Migrating to Bazel

## Core Concepts

### 1. Bazel Architecture

```
workspace/
├── WORKSPACE.bazel       # External dependencies
├── .bazelrc              # Build configurations
├── .bazelversion         # Bazel version
├── BUILD.bazel           # Root build file
├── apps/
│   └── web/
│       └── BUILD.bazel
├── libs/
│   └── utils/
│       └── BUILD.bazel
└── tools/
    └── bazel/
        └── rules/
```

### 2. Key Concepts

| Concept     | Description                            |
| ----------- | -------------------------------------- |
| **Target**  | Buildable unit (library, binary, test) |
| **Package** | Directory with BUILD file              |
| **Label**   | Target identifier `//path/to:target`   |
| **Rule**    | Defines how to build a target          |
| **Aspect**  | Cross-cutting build behavior           |

## Templates and detailed worked examples

Full template library and detailed worked examples live in `references/details.md`. Read that file when you need the concrete templates.

## Best Practices

### Do's

- **Use fine-grained targets** - Better caching
- **Pin dependencies** - Reproducible builds
- **Enable remote caching** - Share build artifacts
- **Use visibility wisely** - Enforce architecture
- **Write BUILD files per directory** - Standard convention

### Don'ts

- **Don't use glob for deps** - Explicit is better
- **Don't commit bazel-\* dirs** - Add to .gitignore
- **Don't skip WORKSPACE setup** - Foundation of build
- **Don't ignore build warnings** - Technical debt
