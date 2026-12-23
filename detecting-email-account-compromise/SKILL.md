---
name: "detecting-email-account-compromise"
name_ar: "كشف اختراق حساب البريد الإلكتروني"
description: >-
  Detect compromised O365 and Google Workspace email accounts by analyzing Unified Audit Logs and Azure AD sign-in logs for impossible travel, inbox rule creation/deletion (Set-InboxRule, New-InboxRule), external mail forwarding rules, and unusual Microsoft Graph API access or OAuth token use. Use when investigating suspected business email compromise (BEC), account takeover, or mailbox persistence via malicious inbox rules.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - email
  - account
  - compromise
examples:
  - Use detecting email account compromise for this task
  - Help me apply detecting email account compromise to my current project
name_zh: "邮箱账户失陷检测"
description_ar: "اكتشف اختراق حسابات البريد الإلكتروني في O365 وGoogle Workspace بتحليل سجلات التدقيق الموحّدة وسجلات تسجيل الدخول في Azure AD بحثًا عن السفر المستحيل، وإنشاء/حذف قواعد صندوق الوارد (Set-InboxRule، New-InboxRule)، وقواعد تحويل البريد الخارجية، والوصول غير المعتاد إلى Microsoft Graph API أو استخدام رمز OAuth. استخدمها عند التحقيق في اختراق بريد إلكتروني للأعمال (BEC) مشتبه به، أو الاستيلاء على حساب، أو استمرار صندوق البريد عبر قواعد وارد خبيثة."
description_zh: "分析 O365 统一审计日志和 Azure AD 登录日志，通过不可能旅行、收件箱规则创建与删除、外部转发规则、异常 Microsoft Graph API 访问或 OAuth 令牌使用，发现被入侵的 O365 和 Google Workspace 邮箱账户。"
examples_zh:
  - "检查 O365 审计日志里有没有账号创建了隐藏的收件箱转发规则"
  - "排查 Azure AD 登录日志里的不可能旅行和异常 OAuth 令牌使用"
examples_ar:
  - "استخدم كشف اختراق حساب البريد الإلكتروني لهذه المهمة"
  - "ساعدني في تطبيق كشف اختراق حساب البريد الإلكتروني على مشروعي الحالي"
---
# Detecting Email Account Compromise

## Overview

Email account compromise (EAC) is a prevalent attack vector where adversaries gain unauthorized access to mailboxes to exfiltrate sensitive data, conduct business email compromise (BEC), or establish persistence through inbox rule manipulation. Attackers commonly create forwarding rules to siphon emails, delete rules to hide evidence, or use OAuth tokens for persistent access. Detection relies on analyzing Microsoft 365 Unified Audit Logs, Azure AD sign-in logs for impossible travel or suspicious locations, inbox rule creation events (Set-InboxRule, New-InboxRule), and Microsoft Graph API access patterns. Key indicators include forwarding rules to external addresses, rules that delete or move messages matching keywords like "invoice" or "payment", and sign-ins from unusual user agents such as python-requests.


## When to Use

- When investigating security incidents that require detecting email account compromise
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Microsoft 365 with Unified Audit Logging enabled
- Azure AD P1/P2 for risk detection APIs
- Python 3.9+ with `requests`, `msal` libraries
- Microsoft Graph API application registration with Mail.Read, AuditLog.Read.All permissions
- Understanding of OAuth2 client credential flows

## Steps

1. Export audit logs or connect to Microsoft Graph API using MSAL authentication
2. Query inbox rules for all monitored mailboxes via `/users/{id}/mailFolders/inbox/messageRules`
3. Analyze rules for external forwarding (ForwardTo, RedirectTo external addresses)
4. Detect suspicious rule patterns: deletion rules, keyword-matching rules targeting financial terms
5. Query sign-in logs via `/auditLogs/signIns` for unusual locations and impossible travel
6. Check for suspicious user agent strings (python-requests, PowerShell, curl)
7. Identify OAuth application consent grants for suspicious third-party apps
8. Correlate findings across users to detect campaign-level compromise
9. Generate compromise indicators report with severity scores

## Expected Output

A JSON report listing compromised or suspicious accounts, malicious inbox rules detected, impossible travel events, suspicious OAuth grants, and recommended containment actions with severity ratings.
