---
name: bash-defensive-patterns
description: >-
  Master defensive Bash programming techniques for production-grade scripts. Use
  when writing robust shell scripts, CI/CD pipelines, or system utilities
  requiring fault tolerance and safety.
author: wshobson
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/wshobson/agents/tree/31c8c6b062bfdd68486c5af0792d050ea0157213/plugins/shell-scripting/skills/bash-defensive-patterns
category: content
category_name: Content Creation
category_name_zh: 内容创作
tags:
  - bash
  - defensive
  - patterns
examples:
  - Use bash defensive patterns for this task
  - Help me apply bash defensive patterns to my current project
name_zh: Bash 防御式编程
description_zh: 掌握生产级防御式 Bash 编程技巧，编写高容错、安全可靠的 Shell 脚本与 CI/CD 流水线。
examples_zh:
  - 在当前任务中使用 Bash 防御式编程
  - 帮我将 Bash 防御式编程应用到当前项目中
---

# Bash Defensive Patterns

Comprehensive guidance for writing production-ready Bash scripts using defensive programming techniques, error handling, and safety best practices to prevent common pitfalls and ensure reliability.

## When to Use This Skill

- Writing production automation scripts
- Building CI/CD pipeline scripts
- Creating system administration utilities
- Developing error-resilient deployment automation
- Writing scripts that must handle edge cases safely
- Building maintainable shell script libraries
- Implementing comprehensive logging and monitoring
- Creating scripts that must work across different platforms

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices Summary

1. **Always use strict mode** - `set -Eeuo pipefail`
2. **Quote all variables** - `"$variable"` prevents word splitting
3. **Use [[]] conditionals** - More robust than [ ]
4. **Implement error trapping** - Catch and handle errors gracefully
5. **Validate all inputs** - Check file existence, permissions, formats
6. **Use functions for reusability** - Prefix with meaningful names
7. **Implement structured logging** - Include timestamps and levels
8. **Support dry-run mode** - Allow users to preview changes
9. **Handle temporary files safely** - Use mktemp, cleanup with trap
10. **Design for idempotency** - Scripts should be safe to rerun
11. **Document requirements** - List dependencies and minimum versions
12. **Test error paths** - Ensure error handling works correctly
13. **Use `command -v`** - Safer than `which` for checking executables
14. **Prefer printf over echo** - More predictable across systems
