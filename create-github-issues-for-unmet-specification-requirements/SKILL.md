---
name: create-github-issues-for-unmet-specification-requirements
name_ar: "مشكلات المتطلبات غير المستوفاة"
name_zh: "未实现需求建单"
description_ar: "أنشئ GitHub Issues للمتطلبات غير المنفذة من ملفات المواصفات باستخدام قالب feature_request.yml."
description: Create GitHub Issues for unimplemented requirements from specification files using feature_request.yml template.
description_zh: "从规格文件中找出尚未实现的需求，用 feature_request.yml 模板为它们创建 GitHub issues。做规格符合性检查、补建缺失跟踪单时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Find unmet requirements and open issues"
  - "Check which spec items aren't implemented"
examples_zh:
  - "找出没实现的需求并建 issue"
  - "查一下规格里哪些项还没落地"
examples_ar:
  - "اعثر على المتطلبات غير المستوفاة وافتح مشكلات"
  - "تحقق من عناصر المواصفة غير المنفذة"
author: GitHub
version: 1.0.0
tags:
  - create
  - github
  - issues
  - for
  - unmet
license: MIT
---

# Create GitHub Issues for Unmet Specification Requirements

Create GitHub Issues for unimplemented requirements in the specification at `${file}`.

## Process

1. Analyze specification file to extract all requirements
2. Check codebase implementation status for each requirement
3. Search existing issues using `search_issues` to avoid duplicates
4. Create new issue per unimplemented requirement using `create_issue`
5. Use `feature_request.yml` template (fallback to default)

## Requirements

- One issue per unimplemented requirement from specification
- Clear requirement ID and description mapping
- Include implementation guidance and acceptance criteria
- Verify against existing issues before creation

## Issue Content

- Title: Requirement ID and brief description
- Description: Detailed requirement, implementation method, and context
- Labels: feature, enhancement (as appropriate)

## Implementation Check

- Search codebase for related code patterns
- Check related specification files in `/spec/` directory
- Verify requirement isn't partially implemented
