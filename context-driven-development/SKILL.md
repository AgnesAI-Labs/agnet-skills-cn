---
name: context-driven-development
name_ar: "التطوير المدفوع بالسياق"
description: >-
  Creates and maintains project context artifacts (product.md, tech-stack.md,
  workflow.md, tracks.md) in a `conductor/` directory. Scaffolds new projects
  from scratch, extracts context from existing codebases, validates artifact
  consistency before implementation, and synchronizes documents as the project
  evolves. Use when setting up a project, creating or updating product docs,
  managing a tech stack file, defining development workflows, tracking work
  units, onboarding to an existing codebase, or running project scaffolding.
author: wshobson
version: 1.0.0
license: MIT
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
tags:
  - context
  - driven
  - development
examples:
  - Use context driven development for this task
  - Help me apply context driven development to my current project
name_zh: "上下文驱动开发"
description_ar: "ينشئ ويصون مخرجات سياق المشروع (product.md، tech-stack.md، workflow.md، tracks.md) في دليل `conductor/`. يبني المشاريع الجديدة من الصفر، ويستخرج السياق من قواعد الكود القائمة، ويتحقق من اتساق المخرجات قبل التنفيذ، ويزامن الوثائق مع تطور المشروع. استخدمه عند إعداد مشروع، أو إنشاء/تحديث وثائق المنتج، أو إدارة ملف مكدس التقنية، أو تعريف سير عمل التطوير، أو تتبع وحدات العمل، أو التعريف بقاعدة كود قائمة، أو تشغيل بناء المشروع."
description_zh: >-
  在 conductor 目录中创建和维护产品、技术栈、工作流和任务追踪等项目上下文文档，支持新项目脚手架、从现有代码库提取上下文以及文档一致性校验。
examples_zh:
  - "帮我给这个新项目初始化 conductor 目录和产品上下文文档"
  - "从现有代码库提取技术栈和工作流，生成项目上下文"
examples_ar:
  - "استخدم التطوير المدفوع بالسياق لهذه المهمة"
  - "ساعدني في تطبيق التطوير المدفوع بالسياق على مشروعي الحالي"
---

# Context-Driven Development

Guide for implementing and maintaining context as a managed artifact alongside code, enabling consistent AI interactions and team alignment through structured project documentation.

## When to Use This Skill

- Setting up new projects with Conductor
- Understanding the relationship between context artifacts
- Maintaining consistency across AI-assisted development sessions
- Onboarding team members to an existing Conductor project
- Deciding when to update context documents
- Managing greenfield vs brownfield project contexts

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

1. **Read context first**: Always read relevant artifacts before starting work
2. **Small updates**: Make incremental context changes, not massive rewrites
3. **Link decisions**: Reference context when making implementation choices
4. **Version context**: Commit context changes alongside code changes
5. **Review context**: Include context artifact reviews in code reviews
6. **Validate regularly**: Run context validation checklist before major work
7. **Communicate changes**: Notify team when context artifacts change significantly
8. **Preserve history**: Use git to track context evolution over time
9. **Question staleness**: If context feels wrong, investigate and update
10. **Keep it actionable**: Every context item should inform a decision or behavior
