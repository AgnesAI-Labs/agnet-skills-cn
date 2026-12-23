---
name: "performing-privileged-account-discovery"
name_ar: "اكتشاف الحسابات المميزة"
description: >-
  Discovers and inventories privileged accounts across enterprise infrastructure, including domain admins, local admins, service accounts, database admins, cloud IAM roles, and application admin accounts, using automated scanning and risk classification. Use when building a privileged account inventory, onboarding accounts to a PAM solution, or scoping which accounts need privileged-access controls.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - privileged
  - account
  - discovery
examples:
  - Use performing privileged account discovery for this task
  - Help me apply performing privileged account discovery to my current project
name_zh: "特权账号发现"
description_ar: "يكتشف الحسابات المميزة عبر بنية المؤسسة ويجردها، بما فيها مديرو النطاق ومديرو الأجهزة المحلية وحسابات الخدمة ومديرو قواعد البيانات وأدوار IAM السحابية وحسابات مديري التطبيقات، باستخدام الفحص الآلي وتصنيف المخاطر. استخدمه عند بناء جرد الحسابات المميزة، أو إدخال الحسابات إلى حل PAM، أو تحديد نطاق الحسابات التي تحتاج ضوابط وصول مميزة."
description_zh: "通过自动化扫描和风险分级，盘点企业内的域管理员、本地管理员、服务账号、数据库管理员、云 IAM 角色和应用管理员账号，用于建立特权账号清单和 PAM 接入范围界定。"
examples_zh:
  - "扫描全网，把域管、本地管理员和云 IAM 高权限角色都盘点出来"
  - "准备接入 PAM，先摸清哪些账号属于特权账号需要纳管"
examples_ar:
  - "استخدم اكتشاف الحسابات المميزة لهذه المهمة"
  - "ساعدني في تطبيق اكتشاف الحسابات المميزة على مشروعي الحالي"
---
# Performing Privileged Account Discovery

## Overview
Discover and inventory all privileged accounts across enterprise infrastructure including domain admins, local admins, service accounts, database admins, cloud IAM roles, and application admin accounts. Covers automated scanning, risk classification, and onboarding to PAM.


## When to Use

- When conducting security assessments that involve performing privileged account discovery
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Familiarity with identity access management concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Objectives
- Implement comprehensive performing privileged account discovery capability
- Establish automated discovery and monitoring processes
- Integrate with enterprise IAM and security tools
- Generate compliance-ready documentation and reports
- Align with NIST 800-53 access control requirements

## Security Controls
| Control | NIST 800-53 | Description |
|---------|-------------|-------------|
| Account Management | AC-2 | Lifecycle management |
| Access Enforcement | AC-3 | Policy-based access control |
| Least Privilege | AC-6 | Minimum necessary permissions |
| Audit Logging | AU-3 | Authentication and access events |
| Identification | IA-2 | User and service identification |

## Verification
- [ ] Implementation tested in non-production environment
- [ ] Security policies configured and enforced
- [ ] Audit logging enabled and forwarding to SIEM
- [ ] Documentation and runbooks complete
- [ ] Compliance evidence generated
