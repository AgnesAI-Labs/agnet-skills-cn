---
name: "analyzing-office365-audit-logs-for-compromise"
name_ar: "تحليل سجلات تدقيق Office 365"
description: >-
  Parse Office 365 Unified Audit Logs via Microsoft Graph API to detect email forwarding rule creation, inbox delegation, suspicious OAuth app grants, and other indicators of account compromise.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - office365
  - audit
  - logs
  - compromise
examples:
  - Use analyzing office365 audit logs for compromise for this task
  - Help me apply analyzing office365 audit logs for compromise to my current project
name_zh: "Office 365 审计日志失陷检测"
description_ar: "يحلل سجلات التدقيق الموحدة في Office 365 عبر Microsoft Graph API لاكتشاف إنشاء قواعد إعادة توجيه البريد وتفويض البريد الوارد ومنح تطبيقات OAuth المشبوهة وغيرها من مؤشرات اختراق الحساب."
description_zh: "通过 Microsoft Graph API 解析 Office 365 统一审计日志，检测收件箱转发规则创建、邮箱委派变更、可疑 OAuth 应用授权等账号失陷迹象，特别适合调查商务邮件欺诈（BEC）事件。"
examples_zh:
  - "怀疑邮箱被 BEC 攻破了，帮我查 O365 审计日志里的收件箱转发规则和委派设置"
  - "用 Graph API 查一下最近有哪些邮箱被授权了可疑的 OAuth 应用"
examples_ar:
  - "استخدم تحليل سجلات تدقيق Office 365 لهذه المهمة"
  - "ساعدني في تطبيق تحليل سجلات تدقيق Office 365 على مشروعي الحالي"
---

# Analyzing Office 365 Audit Logs for Compromise

## Overview

Business Email Compromise (BEC) attacks often leave traces in Office 365 audit logs: suspicious inbox rule creation, email forwarding to external addresses, mailbox delegation changes, and unauthorized OAuth application consent grants. This skill uses the Microsoft Graph API to query the Unified Audit Log, enumerate inbox rules across mailboxes, detect forwarding configurations, and identify compromised account indicators.


## When to Use

- When investigating security incidents that require analyzing office365 audit logs for compromise
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Azure AD app registration with `AuditLog.Read.All`, `MailboxSettings.Read`, `Mail.Read` (application permissions)
- Python 3.9+ with `msal`, `requests`
- Client secret or certificate for authentication
- Global Reader or Security Reader role

## Steps

1. Authenticate to Microsoft Graph using MSAL client credentials flow
2. Query Unified Audit Log for suspicious operations (Set-Mailbox, New-InboxRule)
3. Enumerate inbox rules across mailboxes and flag forwarding rules
4. Detect mailbox delegation changes (Add-MailboxPermission)
5. Identify OAuth consent grants to suspicious applications
6. Check for suspicious sign-in patterns from audit logs
7. Generate compromise indicator report with timeline

## Expected Output

- JSON report listing forwarding rules, delegation changes, OAuth grants, and suspicious audit events with risk scores
- Timeline of compromise indicators with affected mailboxes
