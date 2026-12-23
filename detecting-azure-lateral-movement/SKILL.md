---
name: "detecting-azure-lateral-movement"
name_ar: "كشف الحركة الجانبية في Azure"
description: >-
  Detect lateral movement in Azure AD/Entra ID environments using Microsoft Graph API audit logs, Azure Sentinel KQL hunting queries, and sign-in anomaly correlation to identify privilege escalation, token theft, and cross-tenant pivoting.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - azure
  - lateral
  - movement
examples:
  - Use detecting azure lateral movement for this task
  - Help me apply detecting azure lateral movement to my current project
name_zh: "Azure Entra ID 横向移动检测"
description_ar: "اكتشف الحركة الجانبية في بيئات Azure AD/Entra ID باستخدام سجلات تدقيق Microsoft Graph API، واستعلامات الصيد KQL في Azure Sentinel، وربط شذوذ تسجيل الدخول لتحديد تصعيد الامتيازات وسرقة الرموز والتحوّل بين المستأجرين."
description_zh: "结合 Microsoft Graph 审计日志、Sentinel KQL 狩猎查询和登录异常关联，识别 Azure AD/Entra ID 环境中的横向移动，覆盖应用冒用、邮箱委派滥用、条件访问绕过以及令牌窃取和跨租户跳转。"
examples_zh:
  - "用 Graph 审计日志和 Sentinel KQL 排查 Azure AD 里的横向移动迹象"
  - "分析租户登录日志，找出可能被盗的刷新令牌和跨租户访问"
examples_ar:
  - "استخدم كشف الحركة الجانبية في Azure لهذه المهمة"
  - "ساعدني في تطبيق كشف الحركة الجانبية في Azure على مشروعي الحالي"
---

# Detecting Azure Lateral Movement

## Overview

Lateral movement in Azure AD/Entra ID differs from on-premises environments. Attackers pivot through OAuth application consent grants, service principal abuse, cross-tenant access policies, and stolen refresh tokens rather than SMB/RDP connections. Detection requires correlating Microsoft Graph API audit logs, Azure AD sign-in logs, and Entra ID protection risk events using KQL queries in Microsoft Sentinel. This skill covers building detection analytics for common Azure lateral movement techniques including application impersonation, mailbox delegation abuse, and conditional access policy bypasses.


## When to Use

- When investigating security incidents that require detecting azure lateral movement
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Azure subscription with Microsoft Sentinel workspace configured
- Azure AD P2 or Entra ID P2 license for risk-based sign-in detection
- Microsoft Graph API permissions: AuditLog.Read.All, Directory.Read.All, SecurityEvents.Read.All
- Log Analytics workspace ingesting AuditLogs, SigninLogs, and AADServicePrincipalSignInLogs
- Familiarity with KQL (Kusto Query Language)

## Steps

### Step 1: Configure Log Ingestion

Enable diagnostic settings to stream Azure AD logs to Log Analytics:
- Sign-in logs (interactive and non-interactive)
- Audit logs (directory changes, app consent)
- Service principal sign-in logs
- Provisioning logs
- Risky users and risk detections

### Step 2: Build Detection Queries

Create KQL analytics rules in Sentinel for:
- Unusual service principal credential additions
- OAuth application consent grants to unknown apps
- Cross-tenant sign-ins from new tenants
- Token replay from different IP/user-agent combinations
- Mailbox delegation changes (FullAccess, SendAs)

### Step 3: Correlate Events

Chain multiple low-confidence indicators into high-confidence lateral movement detections by correlating sign-in anomalies with directory changes within time windows.

### Step 4: Automate Response

Create Sentinel playbooks (Logic Apps) to automatically revoke suspicious OAuth grants, disable compromised service principals, and enforce step-up authentication.

## Expected Output

JSON report containing detected lateral movement indicators, correlated event chains, affected identities, and recommended containment actions with MITRE ATT&CK technique mappings.
