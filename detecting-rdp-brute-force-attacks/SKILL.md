---
name: "detecting-rdp-brute-force-attacks"
name_ar: "كشف هجمات القوة الغاشمة على RDP"
description: >-
  Detect RDP brute force attacks by parsing Windows Security Event Logs (EVTX files, via python-evtx) for failed logon patterns (Event ID 4625, Logon Type 10/3), correlating with successful logons (Event ID 4624), and analyzing NLA failures and source IP frequency. Use when investigating exposed RDP endpoints, building SIEM detection rules for credential guessing, or confirming whether a compromised account followed a brute-force pattern.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - rdp
  - brute
  - force
  - attacks
examples:
  - Use detecting rdp brute force attacks for this task
  - Help me apply detecting rdp brute force attacks to my current project
name_zh: "RDP 暴力破解检测"
description_ar: "اكتشف هجمات القوة الغاشمة على RDP بتحليل سجلات أمان Windows (ملفات EVTX عبر python-evtx) بحثًا عن أنماط فشل تسجيل الدخول (Event ID 4625، Logon Type 10/3)، وربطها بتسجيلات الدخول الناجحة (Event ID 4624)، وتحليل فشل NLA وتكرار عنوان IP المصدر. استخدمها عند التحقيق في نقاط نهاية RDP مكشوفة، أو بناء قواعد كشف SIEM لتخمين بيانات الاعتماد، أو التأكد مما إذا كان حساب مخترق قد تبع نمط قوة غاشمة."
description_zh: "用 python-evtx 解析 Windows 安全事件日志（EVTX）中的失败登录模式（事件 ID 4625、登录类型 10/3），关联成功登录（4624），分析 NLA 失败和来源 IP 频率，发现 RDP 暴力破解。"
examples_zh:
  - "解析这批 EVTX 日志，找出针对 RDP 的大量失败登录和随后成功的账号"
  - "分析 4625 事件里来源 IP 的高频尝试，确认是否存在 RDP 密码爆破"
examples_ar:
  - "استخدم كشف هجمات القوة الغاشمة على RDP لهذه المهمة"
  - "ساعدني في تطبيق كشف هجمات القوة الغاشمة على RDP على مشروعي الحالي"
---
# Detecting RDP Brute Force Attacks

## Overview

RDP brute force attacks target Windows Remote Desktop Protocol services by attempting rapid credential guessing against exposed RDP endpoints. Detection relies on analyzing Windows Security Event Logs for Event ID 4625 (failed logon with Logon Type 10 or 3) and correlating with Event ID 4624 (successful logon) to identify compromised accounts. This skill covers parsing EVTX files with python-evtx, identifying attack patterns through source IP frequency analysis, detecting NLA bypass attempts, and generating actionable detection reports.


## When to Use

- When investigating security incidents that require detecting rdp brute force attacks
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Python 3.9+ with `python-evtx`, `lxml` libraries
- Windows Security EVTX log files (exported from Event Viewer or collected via WEF)
- Understanding of Windows authentication Event IDs (4624, 4625, 4776)
- Familiarity with RDP Logon Types (Type 3 for NLA, Type 10 for RemoteInteractive)

## Steps

### Step 1: Export Security Event Logs
Export Windows Security logs to EVTX format using Event Viewer or wevtutil:
```
wevtutil epl Security C:\logs\security.evtx
```

### Step 2: Parse Failed Logon Events
Use python-evtx to parse Event ID 4625 entries, extracting source IP, target username, failure reason (Sub Status), and Logon Type fields.

### Step 3: Analyze Attack Patterns
Identify brute force patterns by:
- Counting failed logons per source IP within time windows
- Detecting username spray attacks (many usernames from one IP)
- Correlating 4625 failures with subsequent 4624 success from same IP

### Step 4: Generate Detection Report
Produce a JSON report with top attacking IPs, targeted accounts, time-based analysis, and compromise indicators.

## Expected Output

JSON report containing:
- Total failed logon events and unique source IPs
- Top attacking IPs ranked by failure count
- Targeted usernames and failure sub-status codes
- Successful logons following brute force attempts (potential compromises)
- Time-series analysis of attack intensity
