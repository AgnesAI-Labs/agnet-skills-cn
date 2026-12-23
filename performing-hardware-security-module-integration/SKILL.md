---
name: "performing-hardware-security-module-integration"
name_ar: "تكامل وحدة أمان العتاد"
description: >-
  Integrates Hardware Security Modules (HSMs) via the PKCS#11 interface using python-pkcs11, performing key generation, signing, encryption, verification, and token/slot queries against SoftHSM2, AWS CloudHSM, or YubiHSM2. Use when implementing HSM-backed key management or validating HSM configuration for FIPS 140-2/3 compliance.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - hardware
  - security
  - module
  - integration
examples:
  - Use performing hardware security module integration for this task
  - Help me apply performing hardware security module integration to my current project
name_zh: "硬件安全模块（HSM）集成"
description_ar: "يدمج وحدات أمان العتاد (HSMs) عبر واجهة PKCS#11 باستخدام python-pkcs11، وينفّذ توليد المفاتيح والتوقيع والتشفير والتحقق واستعلامات الرموز/الفتحات على SoftHSM2 أو AWS CloudHSM أو YubiHSM2. استخدمه عند تنفيذ إدارة مفاتيح مدعومة بـ HSM أو التحقق من إعداد HSM لامتثال FIPS 140-2/3."
description_zh: "通过 PKCS#11 接口和 python-pkcs11 集成 HSM，执行密钥生成、签名、加密、验签以及 token/slot 查询，适用于 SoftHSM2、AWS CloudHSM、YubiHSM2 以及 FIPS 140-2/3 合规验证。"
examples_zh:
  - "用 python-pkcs11 连上 SoftHSM2，写个生成密钥并签名的示例"
  - "验证我们的 YubiHSM2 配置是否符合 FIPS 140-2/3 要求"
examples_ar:
  - "استخدم تكامل وحدة أمان العتاد لهذه المهمة"
  - "ساعدني في تطبيق تكامل وحدة أمان العتاد على مشروعي الحالي"
---

# Performing Hardware Security Module Integration

## Overview

Hardware Security Modules (HSMs) provide tamper-resistant cryptographic key storage and operations. This skill covers integrating with HSMs via the PKCS#11 standard interface using python-pkcs11, performing key generation, signing, encryption, and verification operations, querying token and slot information, and validating HSM configuration for compliance with FIPS 140-2/3 requirements.


## When to Use

- When conducting security assessments that involve performing hardware security module integration
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- HSM device or software HSM (SoftHSM2 for testing)
- PKCS#11 shared library (.so/.dll) for the HSM vendor
- Python 3.9+ with `python-pkcs11`
- Token initialized with SO PIN and user PIN
- For AWS CloudHSM: `cloudhsm-pkcs11` provider configured

## Steps

1. Load PKCS#11 library and enumerate available slots and tokens
2. Open session and authenticate with user PIN
3. Generate RSA 2048-bit or EC P-256 key pairs on the HSM
4. Perform signing and verification using on-device keys
5. List all objects (keys, certificates) stored on the token
6. Query mechanism list to verify supported algorithms
7. Generate compliance report with key inventory and algorithm audit

## Expected Output

- JSON report listing HSM slots, tokens, stored keys, supported mechanisms, and compliance status
- Signing test results with key metadata and algorithm details
