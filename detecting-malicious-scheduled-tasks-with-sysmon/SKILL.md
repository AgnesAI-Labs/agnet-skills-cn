---
name: "detecting-malicious-scheduled-tasks-with-sysmon"
name_ar: "كشف المهام المجدولة الخبيثة بـ Sysmon"
description: >-
  'Detect malicious scheduled task creation and modification using Sysmon Event IDs 1 (Process Create for schtasks.exe), 11 (File Create for task XML), and Windows Security Event 4698/4702. The analyst correlates task creation with suspicious parent processes, public directory paths, and encoded command arguments to identify persistence and lateral movement via scheduled tasks. Activates for requests involving scheduled task detection, Sysmon persistence hunting, or T1053.005 Scheduled Task/Job analysis. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - malicious
  - scheduled
  - tasks
  - sysmon
examples:
  - Use detecting malicious scheduled tasks with sysmon for this task
  - Help me apply detecting malicious scheduled tasks with sysmon to my current project
name_zh: "Sysmon 恶意计划任务检测"
description_ar: "اكتشف إنشاء وتعديل المهام المجدولة الخبيثة باستخدام Sysmon Event IDs 1 (إنشاء العملية لـ schtasks.exe) و11 (إنشاء ملف لـ XML المهمة) وWindows Security Event 4698/4702. يربط المحلل إنشاء المهمة بالعمليات الأب المشبوهة ومسارات المجلدات العامة ومعاملات الأوامر المُرمّزة لتحديد الاستمرار والحركة الجانبية عبر المهام المجدولة. يتفعّل للطلبات المتعلقة بكشف المهام المجدولة، أو صيد استمرار Sysmon، أو تحليل T1053.005 Scheduled Task/Job."
description_zh: "结合 Sysmon 事件 ID 1（schtasks.exe 进程创建）、11（任务 XML 文件创建）和 Windows 安全事件 4698/4702，关联可疑父进程、公共目录路径和编码命令行参数，发现计划任务持久化与横向移动（T1053.005）。"
examples_zh:
  - "分析 Sysmon 日志，找出由可疑父进程调用 schtasks 创建的计划任务"
  - "排查系统里指向公共目录且带编码参数的可疑计划任务"
examples_ar:
  - "استخدم كشف المهام المجدولة الخبيثة بـ Sysmon لهذه المهمة"
  - "ساعدني في تطبيق كشف المهام المجدولة الخبيثة بـ Sysmon على مشروعي الحالي"
---
# Detecting Malicious Scheduled Tasks with Sysmon

## Overview

Adversaries abuse Windows Task Scheduler (schtasks.exe, at.exe) for persistence (T1053.005)
and lateral movement. Sysmon Event ID 1 captures schtasks.exe process creation with full
command-line arguments, while Event ID 11 captures task XML files written to
C:\Windows\System32\Tasks\. Windows Security Event 4698 logs task registration details.
This skill covers building detection rules that correlate these events to identify
malicious scheduled tasks created from suspicious paths, with encoded payloads, or
targeting remote systems.


## When to Use

- When investigating security incidents that require detecting malicious scheduled tasks with sysmon
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Sysmon installed with a detection-focused configuration (e.g., SwiftOnSecurity or Olaf Hartong)
- Windows Event Log forwarding to SIEM (Splunk, Elastic, or Sentinel)
- PowerShell ScriptBlock Logging enabled (Event 4104)

## Steps

1. Configure Sysmon to log Event IDs 1, 11, 12, 13 with task-related filters
2. Build detection rules for schtasks.exe /create with suspicious arguments
3. Correlate Event 4698 (task registered) with Sysmon Event 1 (process create)
4. Hunt for tasks executing from public directories or with encoded commands
5. Alert on remote task creation (schtasks /s) for lateral movement detection

## Expected Output

```
[CRITICAL] Suspicious Scheduled Task Detected
  Task: \Microsoft\Windows\UpdateCheck
  Command: powershell.exe -enc SQBuAHYAbwBrAGUALQBXAGUAYgBSAGU...
  Created By: DOMAIN\compromised_user
  Parent Process: cmd.exe (PID 4532)
  Source: \\192.168.1.50 (remote creation)
  MITRE: T1053.005 - Scheduled Task/Job
```
