---
name: track-management
name_ar: "إدارة مسارات Conductor"
description: >-
  Use this skill when creating, managing, or working with Conductor tracks - the
  logical work units for features, bugs, and refactors. Applies to spec.md,
  plan.md, and track lifecycle operations.
author: wshobson
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - track
  - management
examples:
  - Use track management for this task
  - Help me apply track management to my current project
name_zh: "Conductor Track 管理"
description_ar: "استخدم هذه المهارة عند إنشاء مسارات Conductor (tracks) أو إدارتها أو العمل معها — وحدات العمل المنطقية للميزات والأخطاء وإعادة الهيكلة. تنطبق على spec.md وplan.md وعمليات دورة حياة المسار."
description_zh: >-
  用于创建、管理和推进 Conductor 中的 track，即组织功能、缺陷修复和重构的逻辑工作单元，涵盖编写与审阅 spec.md、维护 plan.md、跟踪生命周期状态标记以及更新 tracks.md 注册表。
examples_zh:
  - "帮我为这次重构新建一个 Conductor track，并写出对应的 spec.md"
  - "这个功能 track 的 plan.md 该更新了，帮我补上实施步骤并标记状态"
examples_ar:
  - "استخدم إدارة مسارات Conductor لهذه المهمة"
  - "ساعدني في تطبيق إدارة مسارات Conductor على مشروعي الحالي"
---

# Track Management

Guide for creating, managing, and completing Conductor tracks - the logical work units that organize features, bugs, and refactors through specification, planning, and implementation phases.

## When to Use This Skill

- Creating new feature, bug, or refactor tracks
- Writing or reviewing spec.md files
- Creating or updating plan.md files
- Managing track lifecycle from creation to completion
- Understanding track status markers and conventions
- Working with the tracks.md registry
- Interpreting or updating track metadata

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

1. **One track, one concern**: Keep tracks focused on a single logical change
2. **Small phases**: Break work into phases of 3-5 tasks maximum
3. **Verification after phases**: Always include verification tasks
4. **Update markers immediately**: Mark task status as you work
5. **Record SHAs**: Always note commit SHAs for completed tasks
6. **Review specs before planning**: Ensure spec is complete before creating plan
7. **Link dependencies**: Explicitly note track dependencies
8. **Archive, don't delete**: Preserve completed tracks for reference
9. **Size appropriately**: Keep tracks between 1-5 days of work
10. **Clear acceptance criteria**: Every requirement must be testable
