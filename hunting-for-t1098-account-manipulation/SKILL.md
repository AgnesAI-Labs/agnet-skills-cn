---
name: "hunting-for-t1098-account-manipulation"
name_ar: "صيد التلاعب بالحسابات T1098"
description: >-
  Hunts for MITRE ATT&CK T1098 account manipulation - shadow admin creation, SID history injection, group membership changes, and credential modifications - by analyzing Windows Security Event Log IDs 4738, 4728, 4732, 4756, 4670, and 5136. Use when investigating suspected privilege persistence in Active Directory, after detecting anomalous group/credential changes, or during incident response to trace account tampering.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - t1098
  - account
  - manipulation
examples:
  - Use hunting for t1098 account manipulation for this task
  - Help me apply hunting for t1098 account manipulation to my current project
name_zh: "T1098 账户操纵狩猎"
description_ar: "يصطاد التلاعب بالحسابات MITRE ATT&CK T1098 — إنشاء مشرف ظل، وحقن تاريخ SID، وتغييرات عضوية المجموعات، وتعديلات بيانات الاعتماد — بتحليل Windows Security Event Log IDs 4738 و4728 و4732 و4756 و4670 و5136. استخدمه عند التحقيق في اشتباه ثبات الصلاحيات في Active Directory، أو بعد اكتشاف تغييرات شاذة في المجموعات/بيانات الاعتماد، أو أثناء الاستجابة للحوادث لتتبع العبث بالحسابات."
description_zh: "分析 Windows 安全事件日志 4738、4728、4732、4756、4670、5136，狩猎 MITRE ATT&CK T1098 账户操纵行为，包括影子管理员创建、SID History 注入、组成员变更与凭据修改，适用于 Active Directory 权限持久化调查。"
examples_zh:
  - "从 4728/4732 和 5136 日志里找把账号加进高权限组并附带 SID History 的操作"
  - "排查有没有针对 4738 密码重置和 4670 权限修改的异常操作，怀疑存在影子管理员"
examples_ar:
  - "استخدم صيد التلاعب بالحسابات T1098 لهذه المهمة"
  - "ساعدني في تطبيق صيد التلاعب بالحسابات T1098 على مشروعي الحالي"
---
# Hunting for T1098 Account Manipulation

## Overview

MITRE ATT&CK T1098 (Account Manipulation) covers adversary actions to maintain or expand access to compromised accounts, including adding credentials, modifying group memberships, SID history injection, and creating shadow admin accounts. This skill covers detecting these techniques through Windows Security Event Log analysis (Event IDs 4738, 4728, 4732, 4756, 4670, 5136), correlating group membership changes with privilege escalation indicators, and identifying anomalous account modification patterns.


## When to Use

- When investigating security incidents that require hunting for t1098 account manipulation
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Windows Security Event Logs (EVTX format) or SIEM access
- Python 3.9+ with `python-evtx`, `lxml` libraries
- Understanding of Active Directory group structure and SID architecture
- Familiarity with MITRE ATT&CK T1098 sub-techniques

## Steps

### Step 1: Parse Account Modification Events
Extract Event IDs 4738 (user account changed), 4728/4732/4756 (member added to security groups), and 5136 (directory service object modified).

### Step 2: Detect Privileged Group Changes
Flag additions to Domain Admins, Enterprise Admins, Schema Admins, Administrators, and Backup Operators groups.

### Step 3: Identify Shadow Admin Indicators
Detect accounts receiving AdminSDHolder protection, direct privilege assignment, or SID history injection.

### Step 4: Correlate with Attack Timeline
Cross-reference account changes with authentication events to identify initial compromise and persistence establishment.

## Expected Output

JSON report with detected account manipulation events, privileged group changes, shadow admin indicators, and timeline correlation.
