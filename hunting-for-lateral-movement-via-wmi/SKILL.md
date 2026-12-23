---
name: "hunting-for-lateral-movement-via-wmi"
name_ar: "صيد الحركة الجانبية عبر WMI"
description: >-
  Detects WMI-based lateral movement (e.g. wmic process call create, Win32_Process.Create()) by analyzing Windows Event ID 4688 and Sysmon Event ID 1 for WmiPrvSE.exe spawning suspicious child processes like cmd.exe or powershell.exe, plus WMI-Activity/Operational events 5857/5860/5861 for subscription-based persistence. Use when hunting for remote code execution via WMI or investigating lateral movement across Windows hosts.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - lateral
  - movement
  - wmi
examples:
  - Use hunting for lateral movement via wmi for this task
  - Help me apply hunting for lateral movement via wmi to my current project
name_zh: "WMI 横向移动狩猎"
description_ar: "يكتشف الحركة الجانبية القائمة على WMI (مثل wmic process call create وWin32_Process.Create()) بتحليل Windows Event ID 4688 وSysmon Event ID 1 بحثًا عن WmiPrvSE.exe الذي ينشئ عمليات فرعية مشبوهة مثل cmd.exe أو powershell.exe، إضافة إلى أحداث WMI-Activity/Operational 5857/5860/5861 للثبات القائم على الاشتراك. استخدمه عند صيد تنفيذ الكود عن بُعد عبر WMI أو التحقيق في الحركة الجانبية عبر مضيفات Windows."
description_zh: "分析 Windows 事件 ID 4688 与 Sysmon 事件 ID 1，找出 WmiPrvSE.exe 衍生的 cmd.exe、powershell.exe 等可疑子进程，并结合 WMI-Activity/Operational 5857/5860/5861 事件检测基于订阅的持久化与远程 WMI 执行。"
examples_zh:
  - "在 Sysmon 日志里筛选 WmiPrvSE.exe 拉起 powershell 的进程树，排查 WMI 横向移动"
  - "检查 WMI-Activity 日志里的 5857/5860/5861 事件，看有没有事件订阅持久化"
examples_ar:
  - "استخدم صيد الحركة الجانبية عبر WMI لهذه المهمة"
  - "ساعدني في تطبيق صيد الحركة الجانبية عبر WMI على مشروعي الحالي"
---
# Hunting for Lateral Movement via WMI

## Overview

Windows Management Instrumentation (WMI) is commonly abused for lateral movement via `wmic process call create` or Win32_Process.Create() to execute commands on remote hosts. Detection focuses on identifying WmiPrvSE.exe spawning child processes (cmd.exe, powershell.exe) in Windows Security Event ID 4688 and Sysmon Event ID 1 logs, along with WMI-Activity/Operational events (5857, 5860, 5861) for event subscription persistence.


## When to Use

- When investigating security incidents that require hunting for lateral movement via wmi
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Windows Security Event Logs with Process Creation auditing enabled (Event 4688 with command line)
- Sysmon installed with Event ID 1 (Process Creation) configured
- Python 3.9+ with `python-evtx`, `lxml` libraries
- Understanding of WMI architecture and WmiPrvSE.exe behavior

## Steps

### Step 1: Parse Process Creation Events
Extract Event ID 4688 and Sysmon Event 1 entries from EVTX files.

### Step 2: Detect WmiPrvSE Child Processes
Flag processes where ParentImage/ParentProcessName is WmiPrvSE.exe, indicating remote WMI execution.

### Step 3: Analyze Command Line Patterns
Identify suspicious command lines matching WMI lateral movement patterns (cmd.exe /q /c, output redirection to admin$ share).

### Step 4: Check WMI Event Subscriptions
Parse WMI-Activity/Operational log for event consumer creation indicating persistence.

## Expected Output

JSON report with WMI-spawned processes, suspicious command lines, WMI event subscription alerts, and timeline of lateral movement activity.
