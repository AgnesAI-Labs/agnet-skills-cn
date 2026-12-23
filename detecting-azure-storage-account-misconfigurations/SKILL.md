---
name: "detecting-azure-storage-account-misconfigurations"
name_ar: "كشف سوء تهيئة تخزين Azure"
description: >-
  Audit Azure Blob and ADLS storage accounts for public access exposure, weak or long-lived SAS tokens, missing encryption at rest, disabled HTTPS-only traffic, and outdated TLS versions, using the azure-mgmt-storage Python SDK to generate a risk-scored report. Use when assessing an Azure subscription's storage accounts for misconfiguration, building cloud security posture checks, or investigating a suspected data exposure via public blob access.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - azure
  - storage
  - account
  - misconfigurations
examples:
  - Use detecting azure storage account misconfigurations for this task
  - Help me apply detecting azure storage account misconfigurations to my current project
name_zh: "Azure 存储账户配置错误检测"
description_ar: "دقّق حسابات تخزين Azure Blob وADLS بحثًا عن تعرض للوصول العام، ورموز SAS ضعيفة أو طويلة العمر، وغياب التشفير عند السكون، وتعطيل حركة HTTPS فقط، وإصدارات TLS القديمة، باستخدام Azure SDK (azure-mgmt-storage) في Python لتوليد تقرير مُقيّم بالمخاطر. استخدمها عند تقييم حسابات تخزين اشتراك Azure بحثًا عن سوء تهيئة، أو بناء فحوص وضع الأمان السحابي، أو التحقيق في تعرض مشتبه به للبيانات عبر وصول blob العام."
description_zh: "使用 azure-mgmt-storage Python SDK 审计 Azure Blob 和 ADLS 存储账户，检查公开访问暴露、弱或长期有效的 SAS 令牌、静态加密缺失、未强制 HTTPS 流量和过期 TLS 版本，并生成带风险评分的报告。"
examples_zh:
  - "审计我订阅下所有 Azure 存储账户的公开访问和 TLS 配置"
  - "生成一份带风险评分的 Azure Blob 存储配置检查报告"
examples_ar:
  - "استخدم كشف سوء تهيئة تخزين Azure لهذه المهمة"
  - "ساعدني في تطبيق كشف سوء تهيئة تخزين Azure على مشروعي الحالي"
---

# Detecting Azure Storage Account Misconfigurations

## Overview

Azure Storage accounts are a frequent target for attackers due to misconfigured public access, long-lived SAS tokens, missing encryption, and outdated TLS versions. This skill uses the azure-mgmt-storage Python SDK with StorageManagementClient to enumerate all storage accounts in a subscription, inspect their security properties, list blob containers for public access settings, and generate a risk-scored audit report identifying critical misconfigurations.


## When to Use

- When investigating security incidents that require detecting azure storage account misconfigurations
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Python 3.9+ with `azure-mgmt-storage`, `azure-identity`
- Azure service principal with Reader role on target subscription
- Environment variables: AZURE_CLIENT_ID, AZURE_TENANT_ID, AZURE_CLIENT_SECRET, AZURE_SUBSCRIPTION_ID

## Key Detection Areas

1. **Public blob access** — `allow_blob_public_access` enabled on storage account or individual containers set to Blob/Container access level
2. **HTTPS enforcement** — `enable_https_traffic_only` disabled, allowing unencrypted HTTP traffic
3. **Minimum TLS version** — accounts accepting TLS 1.0 or TLS 1.1 instead of minimum TLS 1.2
4. **Encryption at rest** — storage service encryption not enabled or missing customer-managed keys
5. **Network rules** — default action set to Allow instead of Deny, exposing storage to all networks
6. **SAS token risks** — account-level SAS with overly broad permissions or excessive lifetime

## Output

JSON report with per-account findings, severity ratings (Critical/High/Medium/Low), and remediation recommendations aligned with CIS Azure Benchmark controls.
