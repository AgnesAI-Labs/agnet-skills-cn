---
name: find-bugs
name_ar: "العثور على الأخطاء"
name_zh: 缺陷与安全隐患排查
description_ar: "العثور على الأخطاء والثغرات الأمنية ومشكلات جودة الكود في تغييرات الفرع المحلي. يُستخدم عند الطلب لمراجعة التغييرات أو اكتشاف الأخطاء أو مراجعة الأمن أو تدقيق الكود في الفرع الحالي."
description: >-
  Find bugs, security vulnerabilities, and code quality issues in local branch
  changes. Use when asked to review changes, find bugs, security review, or
  audit code on the current branch.
description_zh: >-
  针对当前分支的改动找问题：潜在缺陷、安全隐患、代码质量隐患，按严重程度列出来并指出位置。适合提交前自查，或者接手一段改动想先摸清风险。
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples_zh:
  - 看看这次改动有没有 bug
  - 这段 diff 有什么风险
  - 查一下有没有安全问题
examples_ar:
  - "ابحث عن الأخطاء في تغييرات فرعي"
  - "دقّق هذا الفرق بحثًا عن مشكلات"
  - "هل توجد مشكلات أمنية في هذه التغييرات"
examples:
  - Find bugs in my branch changes
  - Audit this diff for problems
  - Any security issues in these changes
author: getsentry
version: '1.0'
tags:
  - bug
  - security
  - review
  - quality
installation_notes: >-
  This skill installs directly from the Skills Marketplace in Agnes Code
  Desktop with no additional dependencies.
installation_notes_zh: >-
  该技能从 Agnes Code 桌面端技能市场直接安装，无额外依赖。
license: Complete terms in LICENSE.txt
---

# Find Bugs

Review changes on this branch for bugs, security vulnerabilities, and code quality issues.

## Phase 1: Complete Input Gathering

1. Get the FULL diff: `git diff $(gh repo view --json defaultBranchRef --jq '.defaultBranchRef.name')...HEAD`
2. If output is truncated, read each changed file individually until you have seen every changed line
3. List all files modified in this branch before proceeding

## Phase 2: Attack Surface Mapping

For each changed file, identify and list:

* All user inputs (request params, headers, body, URL components)
* All database queries
* All authentication/authorization checks
* All session/state operations
* All external calls
* All cryptographic operations

## Phase 3: Security Checklist (check EVERY item for EVERY file)

* [ ] **Injection**: SQL, command, template, header injection
* [ ] **XSS**: All outputs in templates properly escaped?
* [ ] **Authentication**: Auth checks on all protected operations?
* [ ] **Authorization/IDOR**: Access control verified, not just auth?
* [ ] **CSRF**: State-changing operations protected?
* [ ] **Race conditions**: TOCTOU in any read-then-write patterns?
* [ ] **Session**: Fixation, expiration, secure flags?
* [ ] **Cryptography**: Secure random, proper algorithms, no secrets in logs?
* [ ] **Information disclosure**: Error messages, logs, timing attacks?
* [ ] **DoS**: Unbounded operations, missing rate limits, resource exhaustion?
* [ ] **Business logic**: Edge cases, state machine violations, numeric overflow?

## Phase 4: Verification

For each potential issue:

* Check if it's already handled elsewhere in the changed code
* Search for existing tests covering the scenario
* Read surrounding context to verify the issue is real

## Phase 5: Pre-Conclusion Audit

Before finalizing, you MUST:

1. List every file you reviewed and confirm you read it completely
2. List every checklist item and note whether you found issues or confirmed it's clean
3. List any areas you could NOT fully verify and why
4. Only then provide your final findings

## Output Format

**Prioritize**: security vulnerabilities > bugs > code quality

**Skip**: stylistic/formatting issues

For each issue:

* **File:Line** - Brief description
* **Severity**: Critical/High/Medium/Low
* **Problem**: What's wrong
* **Evidence**: Why this is real (not already fixed, no existing test, etc.)
* **Fix**: Concrete suggestion
* **References**: OWASP, RFCs, or other standards if applicable

If you find nothing significant, say so - don't invent issues.

Do not make changes - just report findings. I'll decide what to address.
