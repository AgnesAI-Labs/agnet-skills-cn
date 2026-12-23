---
name: git-pr-reviewer
name_ar: "مراجع طلبات السحب"
description: >-
  Review pull requests for code quality, security issues, and best practices.
  Use when reviewing PRs, checking code changes, or analyzing diffs before
  merge.
author: OneWave-AI
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - git
  - pr
  - reviewer
examples:
  - Use git pr reviewer for this task
  - Help me apply git pr reviewer to my current project
name_zh: "Git PR 代码审查"
description_ar: "راجع طلبات السحب لجودة الشيفرة والمشكلات الأمنية وأفضل الممارسات. يُستخدم عند مراجعة طلبات السحب، أو فحص تغييرات الشيفرة، أو تحليل الفروق قبل الدمج."
description_zh: >-
  审查 pull request 中的代码质量、安全漏洞、性能问题和测试覆盖，按检查清单逐项核对并输出问题汇总与审批建议。
examples_zh:
  - "审查当前分支相对 main 的改动，重点看安全问题和测试覆盖。"
  - "合并前检查这个 PR 有没有 SQL 注入、硬编码密钥之类的隐患。"
examples_ar:
  - "استخدم مراجع طلبات السحب لهذه المهمة"
  - "ساعدني في تطبيق مراجع طلبات السحب على مشروعي الحالي"
---

# Git PR Reviewer

## Instructions

When reviewing a pull request:

1. **Get the diff**: Run `git diff main...HEAD` or `git diff <base-branch>...HEAD`
2. **Analyze changed files**: Identify all modified, added, and deleted files
3. **Review each file** for:
   - Logic errors and bugs
   - Security vulnerabilities (SQL injection, XSS, hardcoded secrets)
   - Performance issues (N+1 queries, unnecessary re-renders, memory leaks)
   - Code style and consistency
   - Missing error handling
   - Test coverage gaps

## Review Checklist

### Security
- [ ] No hardcoded credentials or API keys
- [ ] Input validation on user data
- [ ] Proper authentication/authorization checks
- [ ] No SQL injection vulnerabilities
- [ ] XSS prevention in place

### Code Quality
- [ ] Functions are small and focused
- [ ] No code duplication
- [ ] Clear variable/function naming
- [ ] Proper error handling
- [ ] No unused imports or dead code

### Performance
- [ ] No unnecessary database queries
- [ ] Efficient algorithms used
- [ ] Proper caching where needed
- [ ] No memory leaks

### Testing
- [ ] New code has tests
- [ ] Edge cases covered
- [ ] Tests are meaningful, not just for coverage

## Output Format

```markdown
## PR Review Summary

### Overview
[Brief summary of changes]

### Issues Found
#### Critical
- [Issue description + file:line]

#### Warnings
- [Issue description + file:line]

#### Suggestions
- [Improvement ideas]

### Approval Status
[APPROVE / REQUEST CHANGES / NEEDS DISCUSSION]
```

## Example

```bash
# Review current branch against main
git diff main...HEAD --stat
git diff main...HEAD
```
