---
name: create-github-issues-feature-from-implementation-plan
name_ar: "إنشاء مشكلات من خطة التنفيذ"
name_zh: "实现计划转 Issue"
description_ar: "أنشئ GitHub Issues من مراحل خطة التنفيذ باستخدام قالبي feature_request.yml أو chore_request.yml."
description: Create GitHub Issues from implementation plan phases using feature_request.yml or chore_request.yml templates.
description_zh: "用 feature_request.yml 或 chore_request.yml 模板，把实现计划的各阶段拆成 GitHub issues。计划已定稿、需要建跟踪单时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Create issues per phase of this plan"
  - "Break the plan into tracked issues"
examples_zh:
  - "按这份计划的阶段建 issue"
  - "把计划拆成可追踪的任务单"
examples_ar:
  - "أنشئ مشكلات لكل مرحلة من هذه الخطة"
  - "قسّم الخطة إلى مشكلات متتبعة"
author: GitHub
version: 1.0.0
tags:
  - create
  - github
  - issues
  - feature
  - from
license: MIT
---

# Create GitHub Issue from Implementation Plan

Create GitHub Issues for the implementation plan at `${file}`.

## Process

1. Analyze plan file to identify phases
2. Check existing issues using `search_issues`
3. Create new issue per phase using `create_issue` or update existing with `update_issue`
4. Use `feature_request.yml` or `chore_request.yml` templates (fallback to default)

## Requirements

- One issue per implementation phase
- Clear, structured titles and descriptions
- Include only changes required by the plan
- Verify against existing issues before creation

## Issue Content

- Title: Phase name from implementation plan
- Description: Phase details, requirements, and context
- Labels: Appropriate for issue type (feature/chore)
