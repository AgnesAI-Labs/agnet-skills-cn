---
name: "configuring-active-directory-tiered-model"
name_ar: "تهيئة نموذج AD الطبقي"
description: >-
  Implement Microsoft's Enhanced Security Admin Environment (ESAE) tiered administration model for Active Directory, covering Tier 0/1/2 separation, privileged access workstations (PAWs), administrative forest design, and authentication policy silos. Use when designing or hardening AD privileged-access architecture, segmenting Domain/Enterprise Admin accounts into tiers, or containing lateral movement and credential theft (pass-the-hash, Kerberoasting, golden tickets).
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - active
  - directory
  - tiered
  - model
examples:
  - Use configuring active directory tiered model for this task
  - Help me apply configuring active directory tiered model to my current project
name_zh: "Active Directory 分层管理模式"
description_ar: "طبّق نموذج الإدارة الطبقية Enhanced Security Admin Environment (ESAE) من Microsoft لـ Active Directory، ويغطي فصل Tier 0/1/2، ومحطات عمل الوصول المميز (PAWs)، وتصميم الغابة الإدارية، وصواميل سياسة المصادقة. استخدمه عند تصميم أو تحصين معمارية الوصول المميز في AD، أو تقسيم حسابات Domain/Enterprise Admin إلى طبقات، أو احتواء الحركة الجانبية وسرقة بيانات الاعتماد (pass-the-hash، Kerberoasting، golden tickets)."
description_zh: "在 Active Directory 中落地微软增强安全管理环境（ESAE）分层管理模式，划分 Tier 0/1/2、部署特权访问工作站（PAW）、设计管理林与认证策略隔离，限制横向移动和凭据窃取。"
examples_zh:
  - "帮我把现在的 AD 管理账号按 Tier 0/1/2 分层，并规划特权访问工作站"
  - "设计一套 ESAE 分层管理架构，隔离域管账号并缓解哈希传递和 Kerberoasting 风险"
examples_ar:
  - "استخدم تهيئة نموذج AD الطبقي لهذه المهمة"
  - "ساعدني في تطبيق تهيئة نموذج AD الطبقي على مشروعي الحالي"
---
# Configuring Active Directory Tiered Model

## Overview
Implement Microsoft's Enhanced Security Admin Environment (ESAE) tiered administration model for Active Directory. Covers Tier 0/1/2 separation, privileged access workstations (PAWs), administrative forest design, authentication policy silos, and credential theft mitigation.


## When to Use

- When deploying or configuring configuring active directory tiered model capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Familiarity with identity access management concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Objectives
- Implement comprehensive configuring active directory tiered model capability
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
