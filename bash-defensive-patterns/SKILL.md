---
name: bash-defensive-patterns
name_ar: "أنماط Bash الدفاعية"
description: >-
  Master defensive Bash programming techniques for production-grade scripts. Use
  when writing robust shell scripts, CI/CD pipelines, or system utilities
  requiring fault tolerance and safety.
author: wshobson
version: 1.0.0
license: MIT
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
tags:
  - bash
  - defensive
  - patterns
examples:
  - Use bash defensive patterns for this task
  - Help me apply bash defensive patterns to my current project
name_zh: "Bash 防御式编程"
description_ar: "إتقان تقنيات برمجة Bash الدفاعية للسكربتات الجاهزة للإنتاج. تُستخدم عند كتابة سكربتات shell قوية أو خطوط أنابيب CI/CD أو أدوات نظام تتطلب تحمّل الأخطاء والأمان."
description_zh: >-
  讲解防御式 Bash 编程模式，涵盖错误处理、安全最佳实践和容错设计，适合编写生产级 shell 脚本、CI/CD 流水线和系统运维工具。
examples_zh:
  - "帮我写一个部署脚本，出错就立即停止并清理临时文件"
  - "我的 CI 脚本遇到空变量会误删文件，怎么加上安全防护"
examples_ar:
  - "استخدم أنماط Bash الدفاعية لهذه المهمة"
  - "ساعدني في تطبيق أنماط Bash الدفاعية على مشروعي الحالي"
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
