---
name: "configuring-certificate-authority-with-openssl"
name_ar: "تهيئة سلطة الشهادات بـ OpenSSL"
description: >-
  Build a two-tier PKI Certificate Authority hierarchy (offline Root CA plus issuing Intermediate CA) using OpenSSL and the Python cryptography library, covering certificate extensions, CRL distribution points, OCSP responder configuration, and certificate policy management. Use when standing up an internal CA, issuing or revoking X.509 certificates, or designing PKI trust hierarchies for TLS, code-signing, or client-authentication use cases.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - certificate
  - authority
  - openssl
examples:
  - Use configuring certificate authority with openssl for this task
  - Help me apply configuring certificate authority with openssl to my current project
name_zh: "OpenSSL 证书颁发机构配置"
description_ar: "ابنِ هرمية PKI Certificate Authority من طبقتين (Root CA دون اتصال زائد Intermediate CA مُصدرة) باستخدام OpenSSL ومكتبة Python cryptography، ويغطي امتدادات الشهادات ونقاط توزيع CRL وتكوين مستجيب OCSP وإدارة سياسة الشهادات. استخدمه عند إنشاء CA داخلية، أو إصدار أو إبطال شهادات X.509، أو تصميم هرميات ثقة PKI لـ TLS أو توقيع الكود أو حالات مصادقة العميل."
description_zh: "用 OpenSSL 和 Python cryptography 库搭建离线根 CA 加中间 CA 的两级 PKI 体系，涵盖证书扩展、CRL 分发点、OCSP 响应器配置和证书策略管理，适用于 TLS、代码签名或客户端认证。"
examples_zh:
  - "帮我用 OpenSSL 搭一套离线 Root CA 加中间 CA 的两级证书体系并配置 CRL"
  - "给内部服务签发和吊销 X.509 证书，同时配好 OCSP 响应器和证书策略"
examples_ar:
  - "استخدم تهيئة سلطة الشهادات بـ OpenSSL لهذه المهمة"
  - "ساعدني في تطبيق تهيئة سلطة الشهادات بـ OpenSSL على مشروعي الحالي"
---
# Configuring Certificate Authority with OpenSSL

## Overview

A Certificate Authority (CA) is the trust anchor in a PKI hierarchy, responsible for issuing, signing, and revoking digital certificates. This skill covers building a two-tier CA hierarchy (Root CA + Intermediate CA) using OpenSSL and the Python cryptography library, including CRL distribution, OCSP responder configuration, and certificate policy management.


## When to Use

- When deploying or configuring configuring certificate authority with openssl capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Familiarity with cryptography concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Objectives

- Create a Root CA with self-signed certificate
- Create an Intermediate CA signed by the Root CA
- Issue server and client certificates from the Intermediate CA
- Configure Certificate Revocation Lists (CRLs)
- Implement certificate policies and constraints
- Build a complete PKI hierarchy programmatically

## Key Concepts

### CA Hierarchy

```
Root CA (offline, air-gapped)
  |
  +-- Intermediate CA (online, operational)
        |
        +-- Server Certificates
        +-- Client Certificates
        +-- Code Signing Certificates
```

### Certificate Extensions

| Extension | Purpose | Critical |
|-----------|---------|----------|
| basicConstraints | CA:TRUE/FALSE, pathLenConstraint | Yes |
| keyUsage | keyCertSign, cRLSign, digitalSignature | Yes |
| extendedKeyUsage | serverAuth, clientAuth, codeSigning | No |
| subjectKeyIdentifier | Hash of public key | No |
| authorityKeyIdentifier | Issuer's key identifier | No |
| crlDistributionPoints | URL to CRL | No |
| authorityInfoAccess | OCSP responder URL | No |

## Security Considerations

- Root CA private key must be stored offline (air-gapped HSM)
- Use minimum 4096-bit RSA or P-384 ECDSA for CA keys
- Set path length constraints on intermediate CAs
- Implement certificate policies (OIDs)
- Enable CRL and OCSP for revocation checking
- Audit all certificate issuance operations

## Validation Criteria

- [ ] Root CA self-signed certificate is valid
- [ ] Intermediate CA certificate chains to Root CA
- [ ] Issued certificates chain to Intermediate -> Root
- [ ] Path length constraints are enforced
- [ ] CRL is generated and accessible
- [ ] Revoked certificates appear in CRL
- [ ] Certificate policies are correctly embedded
