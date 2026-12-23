---
name: workflow-patterns
name_ar: "أنماط سير العمل"
description: >-
  Use this skill when implementing tasks according to Conductor's TDD workflow,
  handling phase checkpoints, managing git commits for tasks, or understanding
  the verification protocol.
author: wshobson
version: 1.0.0
license: MIT
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
tags:
  - workflow
  - patterns
examples:
  - Use workflow patterns for this task
  - Help me apply workflow patterns to my current project
name_zh: "Conductor TDD 工作流"
description_ar: "استخدم هذه المهارة عند تنفيذ المهام وفق سير عمل TDD الخاص بـ Conductor، أو التعامل مع نقاط تفتيش المراحل، أو إدارة commits في Git للمهام، أو فهم بروتوكول التحقق."
description_zh: >-
  按 Conductor 的测试驱动开发工作流推进任务，处理阶段检查点、为每个任务管理 git 提交并遵循验证协议。
examples_zh:
  - "按 Conductor 的 TDD 流程实现这个新功能并处理阶段检查点"
  - "这个任务完成后该怎么提交 git 并通过验证协议"
examples_ar:
  - "استخدم أنماط سير العمل لهذه المهمة"
  - "ساعدني في تطبيق أنماط سير العمل على مشروعي الحالي"
---

# Workflow Patterns

Guide for implementing tasks using Conductor's TDD workflow, managing phase checkpoints, handling git commits, and executing the verification protocol that ensures quality throughout implementation.

## When to Use This Skill

- Implementing tasks from a track's plan.md
- Following TDD red-green-refactor cycle
- Completing phase checkpoints
- Managing git commits and notes
- Understanding quality assurance gates
- Handling verification protocols
- Recording progress in plan files

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

1. **Never skip RED**: Always write failing tests first
2. **Small commits**: One logical change per commit
3. **Immediate updates**: Update plan.md right after task completion
4. **Wait for approval**: Never skip checkpoint verification
5. **Rich git notes**: Include context that helps future understanding
6. **Coverage discipline**: Don't accept coverage below target
7. **Quality gates**: Check all gates before marking complete
8. **Sequential phases**: Complete phases in order
9. **Document deviations**: Note any changes from original plan
10. **Clean state**: Each commit should leave code in working state
11. **Fast feedback**: Run relevant tests frequently during development
12. **Clear blockers**: Address blockers promptly, don't work around them
