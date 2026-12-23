---
name: wiki-changelog
name_ar: "سجل تغييرات الويكي"
name_zh: "Git 变更日志生成"
description_ar: "يحلل سجل commit في Git ويولّد سجلات تغييرات منظمة مصنفة حسب نوع التغيير. يُستخدم عندما يسأل المستخدم عن التغييرات الأخيرة، أو يريد سجل تغييرات، أو يحتاج إلى فهم ما تغيّر في المستودع."
description: Analyzes git commit history and generates structured changelogs categorized by change type. Use when the user asks about recent changes, wants a changelog, or needs to understand what changed in the repository.
description_zh: "分析 git 提交历史生成按变更类型分类的结构化 changelog：先确定源仓库上下文再生成。要回顾仓库最近改了什么时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Generate a changelog from our commits"
  - "What changed in the last release?"
examples_zh:
  - "根据提交历史生成 changelog"
  - "看看上个版本都改了什么"
examples_ar:
  - "ولّد سجل تغييرات من الـ commits الخاصة بنا"
  - "ما الذي تغيّر في الإصدار الأخير؟"
author: Microsoft
version: 1.0.0
tags:
  - wiki
  - changelog
  - development
  - microsoft
license: MIT
---

# Wiki Changelog

Generate structured changelogs from git history.

## Source Repository Resolution (MUST DO FIRST)

Before generating any changelog, you MUST determine the source repository context:

1. **Check for git remote**: Run `git remote get-url origin` to detect if a remote exists
2. **Ask the user**: _"Is this a local-only repository, or do you have a source repository URL (e.g., GitHub, Azure DevOps)?"_
   - Remote URL provided → store as `REPO_URL`, use **linked citations** for commit hashes and file references
   - Local-only → use plain commit hashes and file references
3. **Do NOT proceed** until source repo context is resolved

## When to Activate

- User asks "what changed recently", "generate a changelog", "summarize commits"
- User wants to understand recent development activity

## Procedure

1. Examine git log (commits, dates, authors, messages)
2. Group by time period: daily (last 7 days), weekly (older)
3. Classify each commit: Features (🆕), Fixes (🐛), Refactoring (🔄), Docs (📝), Config (🔧), Dependencies (📦), Breaking (⚠️)
4. Generate concise user-facing descriptions using project terminology

## Constraints

- Focus on user-facing changes
- Merge related commits into coherent descriptions
- Use project terminology from README
- Highlight breaking changes prominently with migration notes
- When `REPO_URL` is available, link commit hashes: `[abc1234](REPO_URL/commit/abc1234)` and changed files: `[file_path](REPO_URL/blob/BRANCH/file_path)`
