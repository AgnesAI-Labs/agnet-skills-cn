---
name: react-audit-grep-patterns
name_zh: "React 升级审计命令"
description: Provides the complete, verified grep scan command library for auditing React codebases before a React 18.3.1 or React 19 upgrade. Use this skill whenever running a migration audit - for both the react18-auditor and react19-auditor agents. Contains every grep pattern needed to find deprecated APIs, removed APIs, unsafe lifecycle methods, batching vulnerabilities, test file issues, dependency conflicts, and React 19 specific removals. Always use this skill when writing audit scan commands - do not rely on memory for grep syntax, especially for the multi-line async setState patterns which require context flags.
description_zh: "React 18.3.1/19 升级前审计的完整已验证 grep 命令库：弃用与移除 API、不安全生命周期、批量更新脆弱点、测试文件与依赖冲突；多行异步 setState 需上下文标志，勿凭记忆写 grep。做迁移审计时使用。"
category: content
category_name: Content Creation
category_name_zh: 内容创作
examples:
  - "Audit our codebase for React 19 removals"
  - "Scan for unsafe lifecycle methods"
examples_zh:
  - "审计一下代码库里 React 19 会移除的用法"
  - "扫一遍不安全的生命周期方法"
author: GitHub
version: 1.0.0
tags:
  - react
  - audit
  - grep
  - patterns
  - content
source_url: "https://github.com/github/awesome-copilot/tree/248b8a4c2574212218cf6b219c9d8c6eca1eefca/skills/react-audit-grep-patterns"
license: MIT
---

# React Audit Grep Patterns

Complete scan command library for React 18.3.1 and React 19 migration audits.

## Usage

Read the relevant section for your target:
- **`references/react18-scans.md`** - all scans for React 16/17 → 18.3.1 audit
- **`references/react19-scans.md`** - all scans for React 18 → 19 audit
- **`references/test-scans.md`** - test file specific scans (used by both auditors)
- **`references/dep-scans.md`** - dependency and peer conflict scans

## Base Patterns Used Across All Scans

```bash
# Standard flags used throughout:
# -r = recursive
# -n = show line numbers
# -l = show filenames only (for counting affected files)
# --include="*.js" --include="*.jsx" = JS/JSX files only
# | grep -v "\.test\.\|\.spec\.\|__tests__" = exclude test files
# | grep -v "node_modules" = safety (usually handled by not scanning node_modules)
# 2>/dev/null = suppress "no files found" errors

# Source files only (exclude tests):
SRC_FLAGS='--include="*.js" --include="*.jsx"'
EXCLUDE_TESTS='grep -v "\.test\.\|\.spec\.\|__tests__"'

# Test files only:
TEST_FLAGS='--include="*.test.js" --include="*.test.jsx" --include="*.spec.js" --include="*.spec.jsx"'
```
