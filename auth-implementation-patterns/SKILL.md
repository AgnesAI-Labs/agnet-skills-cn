---
name: auth-implementation-patterns
name_ar: "أنماط تنفيذ المصادقة"
description: >-
  Master authentication and authorization patterns including JWT, OAuth2,
  session management, and RBAC to build secure, scalable access control systems.
  Use when implementing auth systems, securing APIs, or debugging security
  issues.
author: wshobson
version: 1.0.0
license: MIT
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - auth
  - implementation
  - patterns
examples:
  - Use auth implementation patterns for this task
  - Help me apply auth implementation patterns to my current project
name_zh: "认证授权设计模式"
description_ar: "أتقن أنماط المصادقة والتفويض بما في ذلك JWT وOAuth2 وإدارة الجلسات وRBAC لبناء أنظمة تحكم بالوصول آمنة وقابلة للتوسع. يُستخدم عند تنفيذ أنظمة مصادقة أو تأمين APIs أو تصحيح مشكلات أمنية."
description_zh: >-
  讲解并实现 JWT、OAuth2、会话管理与 RBAC 等认证授权模式，用于构建安全可扩展的访问控制系统、保护 API 或排查鉴权问题。
examples_zh:
  - "帮我给这个 REST API 设计一套基于 JWT 和 RBAC 的权限方案"
  - "我们的 OAuth2 登录流程存在什么问题，帮我检查一下"
examples_ar:
  - "استخدم أنماط تنفيذ المصادقة لهذه المهمة"
  - "ساعدني في تطبيق أنماط تنفيذ المصادقة على مشروعي الحالي"
---

# Authentication & Authorization Implementation Patterns

Build secure, scalable authentication and authorization systems using industry-standard patterns and modern best practices.

## When to Use This Skill

- Implementing user authentication systems
- Securing REST or GraphQL APIs
- Adding OAuth2/social login
- Implementing role-based access control (RBAC)
- Designing session management
- Migrating authentication systems
- Debugging auth issues
- Implementing SSO or multi-tenancy

## Core Concepts

### 1. Authentication vs Authorization

**Authentication (AuthN)**: Who are you?

- Verifying identity (username/password, OAuth, biometrics)
- Issuing credentials (sessions, tokens)
- Managing login/logout

**Authorization (AuthZ)**: What can you do?

- Permission checking
- Role-based access control (RBAC)
- Resource ownership validation
- Policy enforcement

### 2. Authentication Strategies

**Session-Based:**

- Server stores session state
- Session ID in cookie
- Traditional, simple, stateful

**Token-Based (JWT):**

- Stateless, self-contained
- Scales horizontally
- Can store claims

**OAuth2/OpenID Connect:**

- Delegate authentication
- Social login (Google, GitHub)
- Enterprise SSO

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

1. **Never Store Plain Passwords**: Always hash with bcrypt/argon2
2. **Use HTTPS**: Encrypt data in transit
3. **Short-Lived Access Tokens**: 15-30 minutes max
4. **Secure Cookies**: httpOnly, secure, sameSite flags
5. **Validate All Input**: Email format, password strength
6. **Rate Limit Auth Endpoints**: Prevent brute force attacks
7. **Implement CSRF Protection**: For session-based auth
8. **Rotate Secrets Regularly**: JWT secrets, session secrets
9. **Log Security Events**: Login attempts, failed auth
10. **Use MFA When Possible**: Extra security layer

## Common Pitfalls

- **Weak Passwords**: Enforce strong password policies
- **JWT in localStorage**: Vulnerable to XSS, use httpOnly cookies
- **No Token Expiration**: Tokens should expire
- **Client-Side Auth Checks Only**: Always validate server-side
- **Insecure Password Reset**: Use secure tokens with expiration
- **No Rate Limiting**: Vulnerable to brute force
- **Trusting Client Data**: Always validate on server
