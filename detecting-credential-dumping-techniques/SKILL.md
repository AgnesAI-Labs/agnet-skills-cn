---
name: "detecting-credential-dumping-techniques"
name_ar: "كشف تقنيات تفريغ بيانات الاعتماد"
description: >-
  Detect LSASS credential dumping, SAM database extraction, and NTDS.dit theft (e.g. via Mimikatz) using Sysmon Event ID 10 process-access logging, Windows Security logs, and SIEM correlation rules. Use when hunting for credential-theft activity on Windows/Active Directory hosts or triaging EDR alerts on LSASS access.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - credential
  - dumping
  - techniques
examples:
  - Use detecting credential dumping techniques for this task
  - Help me apply detecting credential dumping techniques to my current project
name_zh: "Windows 凭据转储检测"
description_ar: "اكتشف تفريغ بيانات اعتماد LSASS، واستخراج قاعدة بيانات SAM، وسرقة NTDS.dit (مثلًا عبر Mimikatz) باستخدام سجل وصول العمليات Sysmon Event ID 10، وسجلات أمان Windows، وقواعد ربط SIEM. استخدمها عند البحث عن نشاط سرقة بيانات الاعتماد على مضيفي Windows/Active Directory أو فرز تنبيهات EDR حول الوصول إلى LSASS."
description_zh: "通过 Sysmon 事件 ID 10 进程访问日志、Windows 安全日志和 SIEM 关联规则，检测 Mimikatz 等工具对 LSASS 内存、SAM 数据库和 NTDS.dit 的凭据窃取行为。"
examples_zh:
  - "用 Sysmon 事件 ID 10 排查哪台主机有人读取 LSASS 内存"
  - "在 SIEM 里写关联规则检测 SAM 和 NTDS.dit 转储痕迹"
examples_ar:
  - "استخدم كشف تقنيات تفريغ بيانات الاعتماد لهذه المهمة"
  - "ساعدني في تطبيق كشف تقنيات تفريغ بيانات الاعتماد على مشروعي الحالي"
---

# Detecting Credential Dumping Techniques

## Overview

Credential dumping (MITRE ATT&CK T1003) is a post-exploitation technique where adversaries extract authentication credentials from OS memory, registry hives, or domain controller databases. This skill covers detection of LSASS memory access via Sysmon Event ID 10 (ProcessAccess), SAM registry hive export via reg.exe, NTDS.dit extraction via ntdsutil/vssadmin, and comsvcs.dll MiniDump abuse. Detection rules analyze GrantedAccess bitmasks, suspicious calling processes, and known tool signatures.


## When to Use

- When investigating security incidents that require detecting credential dumping techniques
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Sysmon v14+ deployed with ProcessAccess logging (Event ID 10) for lsass.exe
- Windows Security audit policy enabling process creation (Event ID 4688) with command line logging
- Splunk or Elastic SIEM ingesting Sysmon and Windows Security logs
- Python 3.8+ for log analysis

## Steps

1. Configure Sysmon to log ProcessAccess events targeting lsass.exe
2. Forward Sysmon Event ID 10 and Windows Event ID 4688 to SIEM
3. Create detection rules for known GrantedAccess patterns (0x1010, 0x1FFFFF)
4. Detect comsvcs.dll MiniDump and procdump.exe targeting LSASS PID
5. Alert on reg.exe SAM/SECURITY/SYSTEM hive export commands
6. Detect ntdsutil/vssadmin shadow copy creation for NTDS.dit theft
7. Correlate detections with user/host context for risk scoring

## Expected Output

JSON report containing detected credential dumping indicators with technique classification, severity ratings, process details, MITRE ATT&CK mapping, and Splunk/Elastic detection queries.
