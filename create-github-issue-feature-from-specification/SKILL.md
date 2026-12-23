---
name: create-github-issue-feature-from-specification
name_ar: "إنشاء مشكلة ميزة من المواصفة"
name_zh: "规格转 Feature Issue"
description_ar: "أنشئ GitHub Issue لطلب ميزة من ملف مواصفة باستخدام قالب feature_request.yml."
description: Create GitHub Issue for feature request from specification file using feature_request.yml template.
description_zh: "用 feature_request.yml 模板把规格文件中的需求转成 GitHub feature 请求 issue。规格已写好、需要建跟踪单时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Create issues from this specification"
  - "Turn the spec requirements into a feature issue"
examples_zh:
  - "按这份规格建 issue"
  - "把规格里的需求转成 feature 单"
examples_ar:
  - "أنشئ مشكلات من هذه المواصفة"
  - "حوّل متطلبات المواصفة إلى مشكلة ميزة"
author: GitHub
version: 1.0.0
tags:
  - create
  - github
  - issue
  - feature
  - from
license: MIT
---

# Create GitHub Issue from Specification

Create GitHub Issue for the specification at `${file}`.

## Process

1. Analyze specification file to extract requirements
2. Check existing issues using `search_issues`
3. Create new issue using `create_issue` or update existing with `update_issue`
4. Use `feature_request.yml` template (fallback to default)

## Requirements

- Single issue for the complete specification
- Clear title identifying the specification
- Include only changes required by the specification
- Verify against existing issues before creation

## Issue Content

- Title: Feature name from specification
- Description: Problem statement, proposed solution, and context
- Labels: feature, enhancement (as appropriate)
