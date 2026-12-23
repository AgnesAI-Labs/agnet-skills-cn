---
name: "implementing-jwt-signing-and-verification"
name_ar: "توقيع JWT والتحقق منه"
description: >-
  Implements secure JWT (RFC 7519) signing and verification using HMAC-SHA256, RSA-PSS, ES256, and EdDSA, including token expiration, claims validation, and defenses against algorithm-confusion, none-algorithm, and key-injection attacks. Use when adding or hardening JWT-based authentication/authorization, or when auditing token verification code for common JWT vulnerabilities.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - jwt
  - signing
  - verification
examples:
  - Use implementing jwt signing and verification for this task
  - Help me apply implementing jwt signing and verification to my current project
name_zh: "JWT 签名与验证"
description_ar: "ينفذ توقيع والتحقق الآمنين من JWT (RFC 7519) باستخدام HMAC-SHA256 وRSA-PSS وES256 وEdDSA، بما في ذلك انتهاء الرموز والتحقق من المطالبات والدفاعات ضد هجمات التباس الخوارزمية وخوارزمية none وحقن المفاتيح. يُستخدم عند إضافة أو تقوية المصادقة/التفويض القائم على JWT، أو عند تدقيق شيفرة التحقق من الرموز بحثًا عن ثغرات JWT الشائعة."
description_zh: "按 RFC 7519 实现安全的 JWT 签发与验签，支持 HMAC-SHA256、RSA-PSS、ES256 和 EdDSA，覆盖过期时间、声明校验以及防御算法混淆、none 算法和密钥注入攻击。"
examples_zh:
  - "审查我们的 JWT 验证代码，看有没有接受 alg=none 或算法混淆的漏洞"
  - "用 RS256 签发并验证 JWT，加上过期校验和 kid 轮换密钥"
examples_ar:
  - "استخدم توقيع JWT والتحقق منه لهذه المهمة"
  - "ساعدني في تطبيق توقيع JWT والتحقق منه على مشروعي الحالي"
---
# Implementing JWT Signing and Verification

## Overview

JSON Web Tokens (JWT) defined in RFC 7519 are compact, URL-safe tokens used for authentication and authorization in web applications. This skill covers implementing secure JWT signing with HMAC-SHA256, RSA-PSS, and EdDSA algorithms, along with verification, token expiration, claims validation, and defense against common JWT attacks (algorithm confusion, none algorithm, key injection).


## When to Use

- When deploying or configuring implementing jwt signing and verification capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Familiarity with cryptography concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Objectives

- Implement JWT signing with HS256, RS256, ES256, and EdDSA
- Verify JWT signatures and validate standard claims
- Implement token expiration, not-before, and audience validation
- Defend against algorithm confusion and none algorithm attacks
- Implement JWT key rotation with JWK Sets
- Build a complete authentication middleware

## Key Concepts

### JWT Algorithms

| Algorithm | Type | Key | Security Level |
|-----------|------|-----|---------------|
| HS256 | Symmetric (HMAC) | Shared secret | 128-bit |
| RS256 | Asymmetric (RSA) | RSA key pair | 112-bit |
| ES256 | Asymmetric (ECDSA) | P-256 key pair | 128-bit |
| EdDSA | Asymmetric (Ed25519) | Ed25519 pair | 128-bit |

### Common JWT Attacks

- **Algorithm confusion**: Switching from RS256 to HS256, using public key as HMAC secret
- **None algorithm**: Setting alg=none to bypass signature verification
- **Key injection**: Embedding key in JWK header
- **Weak secrets**: Brute-forcing short HMAC secrets
- **Token replay**: Reusing valid tokens without expiration

## Security Considerations

- Always validate the algorithm header against an allowlist
- Never accept alg=none in production
- Use asymmetric algorithms (RS256, ES256) for distributed systems
- Set short expiration times (15 min for access tokens)
- Implement token refresh mechanism
- Store secrets securely (not in source code)

## Validation Criteria

- [ ] JWT signing produces valid tokens for all algorithms
- [ ] Signature verification rejects tampered tokens
- [ ] Expired tokens are rejected
- [ ] Algorithm confusion attack is prevented
- [ ] None algorithm is rejected
- [ ] JWK key rotation works correctly
- [ ] Claims validation enforces all required claims
