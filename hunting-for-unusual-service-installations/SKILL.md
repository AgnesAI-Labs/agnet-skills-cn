---
name: "hunting-for-unusual-service-installations"
name_ar: "صيد تثبيت الخدمات غير المعتاد"
description: >-
  Detects suspicious Windows service installations (MITRE ATT&CK T1543.003) by parsing System event log Event ID 7045, analyzing service binary paths, and flagging indicators of persistence mechanisms via Sysmon/EDR telemetry. Use when hunting for new-service persistence after a suspected compromise, when Event ID 7045 fires for an unfamiliar service, or during incident response to enumerate service-based persistence on Windows hosts.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - unusual
  - service
  - installations
examples:
  - Use hunting for unusual service installations for this task
  - Help me apply hunting for unusual service installations to my current project
name_zh: "异常服务安装检测"
description_ar: "يكتشف تثبيت خدمات Windows المشبوه (MITRE ATT&CK T1543.003) بتحليل سجل أحداث النظام Event ID 7045، وتحليل مسارات ثنائيات الخدمات، والإشارة إلى مؤشرات آليات الثبات عبر تتبع Sysmon/EDR. استخدمه عند صيد ثبات الخدمات الجديدة بعد اشتباه اختراق، أو عندما يُطلق Event ID 7045 لخدمة غير مألوفة، أو أثناء الاستجابة للحوادث لتعداد الثبات القائم على الخدمات على مضيفات Windows."
description_zh: "解析系统事件日志中的 Event ID 7045 并分析服务二进制路径，结合 Sysmon/EDR 遥测标记可疑 Windows 服务安装（MITRE ATT&CK T1543.003），用于排查基于新服务的持久化。"
examples_zh:
  - "解析 .evtx 里的 7045 事件，筛出二进制路径在临时目录或命令行包含编码参数的服务安装"
  - "刚收到一条陌生服务的 7045 告警，帮我判断是正常软件安装还是恶意持久化"
examples_ar:
  - "استخدم صيد تثبيت الخدمات غير المعتاد لهذه المهمة"
  - "ساعدني في تطبيق صيد تثبيت الخدمات غير المعتاد على مشروعي الحالي"
---

# Hunting for Unusual Service Installations

## Overview

Attackers frequently install malicious Windows services for persistence and privilege escalation (MITRE ATT&CK T1543.003 — Create or Modify System Process: Windows Service). Event ID 7045 in the System event log records every new service installation. This skill parses .evtx log files to extract service installation events, flags suspicious binary paths (temp directories, PowerShell, cmd.exe, encoded commands), and correlates with known attack patterns.


## When to Use

- When investigating security incidents that require hunting for unusual service installations
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Python 3.9+ with `python-evtx`, `lxml`
- Windows System event log (.evtx) files
- Access to live System event log (optional, for real-time monitoring)
- Sysmon logs for enhanced process tracking (optional)

## Steps

1. Parse System.evtx for Event ID 7045 (new service installed)
2. Extract service name, binary path, service type, and account
3. Flag services with suspicious binary paths (temp dirs, encoded commands)
4. Detect PowerShell-based service creation patterns
5. Identify services running as LocalSystem with unusual paths
6. Cross-reference with known legitimate service baselines
7. Generate threat hunting report with MITRE ATT&CK T1543.003 mapping

## Expected Output

- JSON report listing all new service installations with risk scores, suspicious indicators, and remediation recommendations
- Timeline of service installation events with binary path analysis
