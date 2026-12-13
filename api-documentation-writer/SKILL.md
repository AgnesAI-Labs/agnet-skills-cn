---
name: api-documentation-writer
description: >-
  Generate comprehensive API documentation including endpoint descriptions,
  request/response examples, authentication guides, error codes, and SDKs.
  Creates OpenAPI/Swagger specs, REST API docs, and developer-friendly reference
  materials. Use when users need to document APIs, create technical references,
  or write developer documentation.
author: OneWave-AI
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/OneWave-AI/claude-skills/tree/57e9c62bc97c0e941c79811f2a460bcb109bfa72/api-documentation-writer
category: content
category_name: Content Creation
category_name_zh: 内容创作
tags:
  - api
  - documentation
  - writer
examples:
  - Use api documentation writer for this task
  - Help me apply api documentation writer to my current project
name_zh: API 文档撰写
description_zh: 生成全面的 API 文档，涵盖接口说明、请求响应示例、鉴权指南、错误码与 SDK，支持输出 OpenAPI/Swagger 规范。
examples_zh:
  - 使用 API 文档撰写完成此任务
  - 帮我将 API 文档撰写应用到当前项目中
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
