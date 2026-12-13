---
name: nodejs-backend-patterns
description: >-
  Build production-ready Node.js backend services with Express/Fastify,
  implementing middleware patterns, error handling, authentication, database
  integration, and API design best practices. Use when creating Node.js servers,
  REST APIs, GraphQL backends, or microservices architectures.
author: wshobson
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/wshobson/agents/tree/31c8c6b062bfdd68486c5af0792d050ea0157213/plugins/javascript-typescript/skills/nodejs-backend-patterns
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
tags:
  - nodejs
  - backend
  - patterns
examples:
  - Use nodejs backend patterns for this task
  - Help me apply nodejs backend patterns to my current project
name_zh: Node 后端模式
description_zh: 使用 Express/Fastify 构建生产级 Node.js 后端服务，落地中间件、错误处理、鉴权、数据库集成与 API 规范。
examples_zh:
  - 使用 Node 后端模式处理此任务
  - 帮我将 Node 后端模式应用到当前项目
---

# Node.js Backend Patterns

Comprehensive guidance for building scalable, maintainable, and production-ready Node.js backend applications with modern frameworks, architectural patterns, and best practices.

## When to Use This Skill

- Building REST APIs or GraphQL servers
- Creating microservices with Node.js
- Implementing authentication and authorization
- Designing scalable backend architectures
- Setting up middleware and error handling
- Integrating databases (SQL and NoSQL)
- Building real-time applications with WebSockets
- Implementing background job processing

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

1. **Use TypeScript**: Type safety prevents runtime errors
2. **Implement proper error handling**: Use custom error classes
3. **Validate input**: Use libraries like Zod or Joi
4. **Use environment variables**: Never hardcode secrets
5. **Implement logging**: Use structured logging (Pino, Winston)
6. **Add rate limiting**: Prevent abuse
7. **Use HTTPS**: Always in production
8. **Implement CORS properly**: Don't use `*` in production
9. **Use dependency injection**: Easier testing and maintenance
10. **Write tests**: Unit, integration, and E2E tests
11. **Handle graceful shutdown**: Clean up resources
12. **Use connection pooling**: For databases
13. **Implement health checks**: For monitoring
14. **Use compression**: Reduce response size
15. **Monitor performance**: Use APM tools

## Testing Patterns

See `javascript-testing-patterns` skill for comprehensive testing guidance.
