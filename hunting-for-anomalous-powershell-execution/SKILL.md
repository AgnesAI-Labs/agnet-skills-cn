---
name: "hunting-for-anomalous-powershell-execution"
name_ar: "صيد تنفيذ PowerShell الشاذ"
description: >-
  'Hunt for malicious PowerShell activity by analyzing Script Block Logging (Event 4104), Module Logging (Event 4103), and process creation events. The analyst parses Windows Event Log EVTX files to detect obfuscated commands, AMSI bypass attempts, encoded payloads, credential dumping keywords, and suspicious download cradles. Activates for requests involving PowerShell threat hunting, script block analysis, encoded command detection, or AMSI bypass identification. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - anomalous
  - powershell
  - execution
examples:
  - Use hunting for anomalous powershell execution for this task
  - Help me apply hunting for anomalous powershell execution to my current project
name_zh: "异常 PowerShell 执行狩猎"
description_ar: "اصطد نشاط PowerShell الخبيث بتحليل Script Block Logging (الحدث 4104) وModule Logging (الحدث 4103) وأحداث إنشاء العمليات. يحلل المحلل ملفات Windows Event Log EVTX لاكتشاف الأوامر المشوّهة ومحاولات تجاوز AMSI والحمولات المشفرة وكلمات حفر بيانات الاعتماد ومهدّات التنزيل المشبوهة. يُفعّل للطلبات المتعلقة بصيد تهديدات PowerShell أو تحليل كتل النصوص البرمجية أو كشف الأوامر المشفرة أو تحديد تجاوز AMSI."
description_zh: "解析 Windows 事件日志 EVTX，分析 Script Block Logging（4104）、Module Logging（4103）和进程创建事件，检测混淆命令、AMSI 绕过、编码载荷、凭据转储关键词与可疑下载 cradle 等恶意 PowerShell 行为。"
examples_zh:
  - "从 4104 脚本块日志里找包含 AMSI 绕过和 -enc 编码命令的 PowerShell 执行"
  - "分析这批 PowerShell 日志，筛出用 IEX 加 DownloadString 的下载 cradle"
examples_ar:
  - "استخدم صيد تنفيذ PowerShell الشاذ لهذه المهمة"
  - "ساعدني في تطبيق صيد تنفيذ PowerShell الشاذ على مشروعي الحالي"
---
# Hunting for Anomalous PowerShell Execution

## Overview

PowerShell Script Block Logging (Event ID 4104) records the full deobfuscated script text
executed on a Windows endpoint, making it the primary data source for hunting malicious
PowerShell. Combined with Module Logging (4103) and process creation events, analysts can
detect encoded commands, AMSI bypass patterns, download cradles, credential theft tools,
and fileless attack techniques even when the attacker uses obfuscation layers.


## When to Use

- When investigating security incidents that require hunting for anomalous powershell execution
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Windows Event Log exports (.evtx) from Microsoft-Windows-PowerShell/Operational
- Python 3.8+ with python-evtx and lxml libraries
- Script Block Logging enabled via Group Policy
- Understanding of common PowerShell attack techniques

## Steps

1. Parse EVTX files extracting Event 4104 script block text and metadata
2. Reassemble multi-part script blocks using ScriptBlock ID correlation
3. Scan script text for AMSI bypass indicators and obfuscation patterns
4. Detect encoded command execution and base64 payloads
5. Identify download cradles, credential dumping, and lateral movement commands
6. Score and prioritize findings by threat severity

## Expected Output

```json
{
  "total_events": 1247,
  "suspicious_events": 23,
  "amsi_bypass_attempts": 2,
  "encoded_commands": 8,
  "download_cradles": 5,
  "credential_access": 3
}
```
