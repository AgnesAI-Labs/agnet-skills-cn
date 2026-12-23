---
name: api-documentation-writer
name_ar: "كاتب توثيق API"
description: >-
  Generate comprehensive API documentation including endpoint descriptions,
  request/response examples, authentication guides, error codes, and SDKs.
  Creates OpenAPI/Swagger specs, REST API docs, and developer-friendly reference
  materials. Use when users need to document APIs, create technical references,
  or write developer documentation.
author: OneWave-AI
version: 1.0.0
license: MIT
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
tags:
  - api
  - documentation
  - writer
examples:
  - Use api documentation writer for this task
  - Help me apply api documentation writer to my current project
name_zh: "API 文档编写"
description_ar: "يولّد توثيق API شاملًا بما في ذلك أوصاف نقاط النهاية وأمثلة الطلب/الاستجابة وأدلة المصادقة ورموز الأخطاء وحزم SDK. يُنشئ مواصفات OpenAPI/Swagger وتوثيق REST API ومواد مرجعية ملائمة للمطورين. يُستخدم عندما يحتاج المستخدمون إلى توثيق APIs أو إنشاء مراجع تقنية أو كتابة توثيق للمطورين."
description_zh: >-
  生成完整的 API 文档，包括端点说明、请求响应示例、鉴权指南、错误码与 SDK 用法，支持 OpenAPI/Swagger 规范、REST 接口文档和技术参考手册。
examples_zh:
  - "根据这份 OpenAPI 文件写一套开发者 API 文档，包含鉴权说明和错误码表"
  - "帮我给用户服务接口写技术文档，每个端点都要有请求响应示例"
examples_ar:
  - "استخدم كاتب توثيق API لهذه المهمة"
  - "ساعدني في تطبيق كاتب توثيق API على مشروعي الحالي"
---

# API Documentation Writer

Generate comprehensive, developer-friendly API documentation.

## Contents
- `references/documentation-structure.md` — every section to cover (overview, auth, endpoints, errors, rate limits, SDKs, webhooks, GraphQL)
- `references/output-template.md` — canonical REST Markdown template with worked examples
- `references/best-practices.md` — best practices, developer-experience tips, and the output quality checklist

## Workflow

1. Gather API information. Determine the API type (REST, GraphQL, WebSocket, gRPC), authentication method (API key, OAuth, JWT), base URL and versioning strategy, available endpoints and their purposes, request/response formats, and any rate limiting or usage restrictions.

2. Build the documentation structure. Cover every section in `references/documentation-structure.md`, ordering the most common operations first.

3. Generate the output. Follow `references/output-template.md` for REST APIs; adapt to schema, query, mutation, and subscription examples for GraphQL. Replace all placeholders with realistic example data and show both request and response.

4. Document errors and rate limits. Include the standard error response format, common error codes, troubleshooting guidance, limits, headers to check, and how to handle `429` responses.

5. Provide code samples in multiple languages (curl, JavaScript, Python) and link SDKs, Postman collections, or OpenAPI specs where available.

6. Verify quality against the checklist in `references/best-practices.md` before delivering.

## Example Triggers
- "Write API documentation for my REST endpoints"
- "Create OpenAPI spec for my API"
- "Document this GraphQL schema"
- "Generate developer docs for my webhook API"
- "Write authentication guide for API"
