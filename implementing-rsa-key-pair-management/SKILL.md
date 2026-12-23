---
name: "implementing-rsa-key-pair-management"
name_ar: "إدارة أزواج مفاتيح RSA"
description: >-
  Generates, stores, rotates, and manages RSA key pairs following NIST SP 800-57 guidelines, covering serialization formats (PEM, DER, PKCS#8), passphrase protection, and key strength validation. Use when creating or rotating RSA keys for signatures, key exchange, or encryption, or when auditing existing keys for proper storage and NIST-compliant strength.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - rsa
  - key
  - pair
  - management
examples:
  - Use implementing rsa key pair management for this task
  - Help me apply implementing rsa key pair management to my current project
name_zh: "RSA 密钥对管理"
description_ar: "يولد ويخزن ويدير أزواج مفاتيح RSA وفق إرشادات NIST SP 800-57، ويغطي صيغ التسلسل (PEM، DER، PKCS#8)، وحماية عبارة المرور، والتحقق من قوة المفتاح. يُستخدم عند إنشاء أو تدوير مفاتيح RSA للتوقيع أو تبادل المفاتيح أو التشفير، أو عند تدقيق المفاتيح الحالية للتأكد من تخزينها المناسب وقوتها المتوافقة مع NIST."
description_zh: "按 NIST SP 800-57 生成、存储、轮换和管理 RSA 密钥对，涵盖 PEM、DER、PKCS#8 序列化格式、口令保护和密钥强度校验，也用于审计现有密钥的存储方式与合规性。"
examples_zh:
  - "按 NIST SP 800-57 生成 3072 位 RSA 密钥，用 PKCS#8 加密存储并设计轮换周期"
  - "审计我们服务里的 RSA 密钥，看长度是否合规、私钥有没有加口令保护"
examples_ar:
  - "استخدم إدارة أزواج مفاتيح RSA لهذه المهمة"
  - "ساعدني في تطبيق إدارة أزواج مفاتيح RSA على مشروعي الحالي"
---
# Implementing RSA Key Pair Management

## Overview

RSA (Rivest-Shamir-Adleman) is the most widely deployed asymmetric cryptographic algorithm, used for digital signatures, key exchange, and encryption. This skill covers generating, storing, rotating, and managing RSA key pairs following NIST SP 800-57 key management guidelines, including key serialization formats (PEM, DER, PKCS#8), passphrase protection, and key strength validation.


## When to Use

- When deploying or configuring implementing rsa key pair management capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Familiarity with cryptography concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Objectives

- Generate RSA key pairs with appropriate key sizes (2048, 3072, 4096 bits)
- Serialize keys in PEM and DER formats with PKCS#8
- Protect private keys with strong passphrase encryption
- Implement key rotation with versioning
- Extract public key components and fingerprints
- Validate key strength and detect weak keys
- Sign and verify data using RSA-PSS

## Key Concepts

### RSA Key Sizes and Security Strength

| Key Size (bits) | Security Strength (bits) | Recommended Until |
|-----------------|-------------------------|-------------------|
| 2048            | 112                     | 2030              |
| 3072            | 128                     | Beyond 2030       |
| 4096            | ~140                    | Beyond 2030       |

### RSA Padding Schemes

| Scheme | Use Case | Standard |
|--------|----------|----------|
| OAEP   | Encryption | PKCS#1 v2.2 (RFC 8017) |
| PSS    | Signatures | PKCS#1 v2.2 (RFC 8017) |
| PKCS#1 v1.5 | Legacy only | Deprecated for new systems |

### Key Storage Formats

- **PEM**: Base64-encoded with headers, human-readable
- **DER**: Binary ASN.1 encoding, compact
- **PKCS#8**: Standard for private key encapsulation
- **PKCS#12/PFX**: Bundled key + certificate, password-protected

## Security Considerations

- Minimum 3072-bit keys for new deployments (NIST recommendation)
- Always protect private keys with AES-256-CBC passphrase encryption
- Use RSA-PSS for signatures (not PKCS#1 v1.5)
- Use RSA-OAEP for encryption (not PKCS#1 v1.5)
- Store private keys with restrictive file permissions (0600)
- Implement key rotation at least annually

## Validation Criteria

- [ ] Key generation produces valid RSA key pair
- [ ] Public key can be extracted from private key
- [ ] Private key is protected with passphrase
- [ ] RSA-PSS signature verification succeeds
- [ ] Tampered signature verification fails
- [ ] Key fingerprint is computed correctly
- [ ] Key rotation maintains old key access for verification
