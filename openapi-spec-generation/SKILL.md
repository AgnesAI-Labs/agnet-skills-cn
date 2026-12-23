---
name: openapi-spec-generation
name_ar: "توليد مواصفات OpenAPI"
description: >-
  Generate and maintain OpenAPI 3.1 specifications from code, design-first
  specs, and validation patterns. Use when creating API documentation,
  generating SDKs, or ensuring API contract compliance.
author: wshobson
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - openapi
  - spec
  - generation
examples:
  - Use openapi spec generation for this task
  - Help me apply openapi spec generation to my current project
name_zh: "OpenAPI 规范生成与维护"
description_ar: "ولّد مواصفات OpenAPI 3.1 وصُنها انطلاقًا من الشيفرة، أو المواصفات القائمة على التصميم أولاً، وأنماط التحقق. استخدمه عند إنشاء توثيق API، أو توليد SDKs، أو ضمان الالتزام بعقد API."
description_zh: >-
  从代码、设计先行文档或现有规范生成并维护 OpenAPI 3.1 接口定义，涵盖文档编写、SDK 生成、契约校验和最佳实践。
examples_zh:
  - "根据这个 Express 路由代码生成一份完整的 OpenAPI 3.1 规范。"
  - "帮我评审并补全这份 OpenAPI 文档里的错误响应和安全方案。"
examples_ar:
  - "استخدم توليد مواصفات OpenAPI لهذه المهمة"
  - "ساعدني في تطبيق توليد مواصفات OpenAPI على مشروعي الحالي"
---

# OpenAPI Spec Generation

Comprehensive patterns for creating, maintaining, and validating OpenAPI 3.1 specifications for RESTful APIs.

## When to Use This Skill

- Creating API documentation from scratch
- Generating OpenAPI specs from existing code
- Designing API contracts (design-first approach)
- Validating API implementations against specs
- Generating client SDKs from specs
- Setting up API documentation portals

## Core Concepts

### 1. OpenAPI 3.1 Structure

```yaml
openapi: 3.1.0
info:
  title: API Title
  version: 1.0.0
servers:
  - url: https://api.example.com/v1
paths:
  /resources:
    get: ...
components:
  schemas: ...
  securitySchemes: ...
```

### 2. Design Approaches

| Approach         | Description                  | Best For            |
| ---------------- | ---------------------------- | ------------------- |
| **Design-First** | Write spec before code       | New APIs, contracts |
| **Code-First**   | Generate spec from code      | Existing APIs       |
| **Hybrid**       | Annotate code, generate spec | Evolving APIs       |

## Templates and detailed worked examples

Full template library and detailed worked examples live in `references/details.md`. Read that file when you need the concrete templates.

## Best Practices

### Do's

- **Use $ref** - Reuse schemas, parameters, responses
- **Add examples** - Real-world values help consumers
- **Document errors** - All possible error codes
- **Version your API** - In URL or header
- **Use semantic versioning** - For spec changes

### Don'ts

- **Don't use generic descriptions** - Be specific
- **Don't skip security** - Define all schemes
- **Don't forget nullable** - Be explicit about null
- **Don't mix styles** - Consistent naming throughout
- **Don't hardcode URLs** - Use server variables
