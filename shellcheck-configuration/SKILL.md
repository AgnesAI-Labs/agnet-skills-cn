---
name: shellcheck-configuration
name_ar: "تهيئة ShellCheck"
description: >-
  Master ShellCheck static analysis configuration and usage for shell script
  quality. Use when setting up linting infrastructure, fixing code issues, or
  ensuring script portability.
author: wshobson
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - shellcheck
  - configuration
examples:
  - Use shellcheck configuration for this task
  - Help me apply shellcheck configuration to my current project
name_zh: "ShellCheck 配置与使用"
description_ar: "إتقان تهيئة التحليل الساكن ShellCheck واستخدامه لجودة نصوص shell. استخدمه عند إعداد بنية اللينت أو إصلاح مشكلات الشيفرة أو ضمان قابلية نقل النصوص."
description_zh: >-
  指导配置和使用 ShellCheck 静态分析来提升 Shell 脚本质量，涵盖 CI/CD 集成、错误码解读、按目标 Shell 配置规则、误报抑制和可移植性检查。
examples_zh:
  - "给项目配置 ShellCheck，让 CI 在合并前检查所有 shell 脚本"
  - "这条 ShellCheck 警告是什么意思，应该怎么修复"
examples_ar:
  - "استخدم تهيئة ShellCheck لهذه المهمة"
  - "ساعدني في تطبيق تهيئة ShellCheck على مشروعي الحالي"
---

# ShellCheck Configuration and Static Analysis

Comprehensive guidance for configuring and using ShellCheck to improve shell script quality, catch common pitfalls, and enforce best practices through static code analysis.

## When to Use This Skill

- Setting up linting for shell scripts in CI/CD pipelines
- Analyzing existing shell scripts for issues
- Understanding ShellCheck error codes and warnings
- Configuring ShellCheck for specific project requirements
- Integrating ShellCheck into development workflows
- Suppressing false positives and configuring rule sets
- Enforcing consistent code quality standards
- Migrating scripts to meet quality gates

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

1. **Run ShellCheck in CI/CD** - Catch issues before merging
2. **Configure for your target shell** - Don't analyze bash as sh
3. **Document exclusions** - Explain why violations are suppressed
4. **Address violations** - Don't just disable warnings
5. **Enable strict mode** - Use `--enable=all` with careful exclusions
6. **Update regularly** - Keep ShellCheck current for new checks
7. **Use pre-commit hooks** - Catch issues locally before pushing
8. **Integrate with editors** - Get real-time feedback during development
