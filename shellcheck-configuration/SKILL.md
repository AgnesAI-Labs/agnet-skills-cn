---
name: shellcheck-configuration
description: >-
  Master ShellCheck static analysis configuration and usage for shell script
  quality. Use when setting up linting infrastructure, fixing code issues, or
  ensuring script portability.
author: wshobson
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/wshobson/agents/tree/31c8c6b062bfdd68486c5af0792d050ea0157213/plugins/shell-scripting/skills/shellcheck-configuration
category: development
category_name: Developer Tools
category_name_zh: 开发工具
tags:
  - shellcheck
  - configuration
examples:
  - Use shellcheck configuration for this task
  - Help me apply shellcheck configuration to my current project
name_zh: ShellCheck配置
description_zh: 配置并应用 ShellCheck 静态分析工具，保障 Shell 脚本代码质量、规范与跨平台可移植性。
examples_zh:
  - 在当前任务中使用 ShellCheck 配置
  - 帮我将 ShellCheck 配置应用到当前项目中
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
