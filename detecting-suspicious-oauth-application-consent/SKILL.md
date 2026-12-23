---
name: "detecting-suspicious-oauth-application-consent"
name_ar: "كشف موافقة تطبيقات OAuth المشبوهة"
description: >-
  Detect risky OAuth application consent grants in Azure AD / Microsoft Entra ID using Microsoft Graph API, audit logs, and permission analysis to identify illicit consent grant attacks.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - suspicious
  - oauth
  - application
  - consent
examples:
  - Use detecting suspicious oauth application consent for this task
  - Help me apply detecting suspicious oauth application consent to my current project
name_zh: "可疑 OAuth 应用授权检测"
description_ar: "اكتشف منح موافقة تطبيقات OAuth المحفوفة بالمخاطر في Azure AD / Microsoft Entra ID باستخدام Microsoft Graph API وسجلات التدقيق وتحليل الأذونات لتحديد هجمات منح الموافقة غير المشروعة."
description_zh: "使用 Microsoft Graph API、审计日志和权限分析，检测 Azure AD/Entra ID 中高风险的 OAuth 应用同意授权，识别非法的 consent grant 攻击。"
examples_zh:
  - "查审计日志里有哪些用户给陌生 OAuth 应用授予了高权限"
  - "分析 Graph API 的授权记录，找出可疑的非法同意授权攻击"
examples_ar:
  - "استخدم كشف موافقة تطبيقات OAuth المشبوهة لهذه المهمة"
  - "ساعدني في تطبيق كشف موافقة تطبيقات OAuth المشبوهة على مشروعي الحالي"
---

# Detecting Suspicious OAuth Application Consent

## Overview

Illicit consent grant attacks trick users into granting excessive permissions to malicious OAuth applications in Azure AD / Microsoft Entra ID. This skill uses the Microsoft Graph API to enumerate OAuth2 permission grants, analyze application permissions for overly broad scopes, review directory audit logs for consent events, and flag high-risk applications based on publisher verification status and permission scope.


## When to Use

- When investigating security incidents that require detecting suspicious oauth application consent
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Azure AD / Entra ID tenant with Global Reader or Security Reader role
- Microsoft Graph API access with `Application.Read.All`, `AuditLog.Read.All`, `Directory.Read.All`
- Python 3.9+ with `msal`, `requests`
- App registration with client secret or certificate for authentication

## Steps

1. Authenticate to Microsoft Graph using MSAL client credentials flow
2. Enumerate all OAuth2 permission grants via `/oauth2PermissionGrants`
3. List service principals and their assigned application permissions
4. Query directory audit logs for `Consent to application` events
5. Flag applications with high-risk scopes (Mail.Read, Files.ReadWrite.All, etc.)
6. Check publisher verification status for each application
7. Generate risk report with remediation recommendations

## Expected Output

- JSON report listing all OAuth apps with granted permissions, risk scores, unverified publishers, and suspicious consent patterns
- Audit trail of consent grant events with user and IP details
