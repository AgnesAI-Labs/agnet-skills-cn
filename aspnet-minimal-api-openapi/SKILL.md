---
name: aspnet-minimal-api-openapi
name_ar: "ASP.NET Minimal API مع OpenAPI"
name_zh: "Minimal API 设计"
description_ar: "ينشئ نقاط نهاية ASP.NET Minimal API مع توثيق OpenAPI مناسب."
description: Create ASP.NET Minimal API endpoints with proper OpenAPI documentation
description_zh: "创建结构良好的 ASP.NET Minimal API 端点，类型正确并附带完整的 OpenAPI/Swagger 文档。在用 ASP.NET Minimal API 写接口时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Create a Minimal API endpoint with OpenAPI docs"
  - "Group these endpoints with MapGroup and document them"
examples_zh:
  - "写一个带 OpenAPI 文档的 Minimal API 端点"
  - "用 MapGroup 分组这些端点并补全文档"
examples_ar:
  - "أنشئ نقطة نهاية Minimal API مع توثيق OpenAPI"
  - "جمّع نقاط النهاية هذه باستخدام MapGroup ووثّقها"
author: GitHub
version: 1.0.0
tags:
  - aspnet
  - minimal
  - api
  - openapi
  - development
license: MIT
---

# ASP.NET Minimal API with OpenAPI

Your goal is to help me create well-structured ASP.NET Minimal API endpoints with correct types and comprehensive OpenAPI/Swagger documentation.

## API Organization

- Group related endpoints using `MapGroup()` extension
- Use endpoint filters for cross-cutting concerns
- Structure larger APIs with separate endpoint classes
- Consider using a feature-based folder structure for complex APIs

## Request and Response Types

- Define explicit request and response DTOs/models
- Create clear model classes with proper validation attributes
- Use record types for immutable request/response objects
- Use meaningful property names that align with API design standards
- Apply `[Required]` and other validation attributes to enforce constraints
- Use the ProblemDetailsService and StatusCodePages to get standard error responses

## Type Handling

- Use strongly-typed route parameters with explicit type binding
- Use `Results<T1, T2>` to represent multiple response types
- Return `TypedResults` instead of `Results` for strongly-typed responses
- Leverage C# 10+ features like nullable annotations and init-only properties

## OpenAPI Documentation

- Use the built-in OpenAPI document support added in .NET 9
- Define operation summary and description
- Add operationIds using the `WithName` extension method
- Add descriptions to properties and parameters with `[Description()]`
- Set proper content types for requests and responses
- Use document transformers to add elements like servers, tags, and security schemes
- Use schema transformers to apply customizations to OpenAPI schemas
