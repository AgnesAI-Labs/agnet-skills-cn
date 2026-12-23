---
name: "analyzing-powershell-empire-artifacts"
name_ar: "تحليل آثار PowerShell Empire"
description: >-
  Detect PowerShell Empire post-exploitation framework artifacts in Windows Script Block Logging (Event ID 4104) and Module Logging (Event ID 4103), including the default launcher string, Base64-encoded WebClient/FromBase64String payloads, known module invocations (Invoke-Mimikatz, Invoke-Kerberoast), and staging URL patterns. Use when hunting for or confirming Empire C2 activity in Windows event logs.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - powershell
  - empire
  - artifacts
examples:
  - Use analyzing powershell empire artifacts for this task
  - Help me apply analyzing powershell empire artifacts to my current project
name_zh: "PowerShell Empire 痕迹检测"
description_ar: "يكتشف آثار إطار الاستغلال اللاحق PowerShell Empire في Windows Script Block Logging (معرّف الحدث 4104) وModule Logging (معرّف الحدث 4103)، بما في ذلك سلسلة المشغّل الافتراضية وحمولات WebClient/FromBase64String المشفرة بـ Base64 واستدعاءات الوحدات المعروفة (Invoke-Mimikatz، Invoke-Kerberoast) وأنماط عناوين URL للتجهيز. يُستخدم عند البحث عن نشاط C2 الخاص بـ Empire أو تأكيده في سجلات أحداث Windows."
description_zh: "在 Windows 脚本块日志（事件 ID 4104）和模块日志（4103）中检测 PowerShell Empire 后渗透框架痕迹，包括默认启动命令、Base64 编码的 WebClient/FromBase64String 载荷、Invoke-Mimikatz 等模块调用和暂存 URL 模式。"
examples_zh:
  - "在 Windows 事件日志里排查 PowerShell Empire 的默认启动器和 Base64 载荷痕迹"
  - "帮我确认这批 4104 日志里有没有 Empire 的 Invoke-Kerberoast 调用"
examples_ar:
  - "استخدم تحليل آثار PowerShell Empire لهذه المهمة"
  - "ساعدني في تطبيق تحليل آثار PowerShell Empire على مشروعي الحالي"
---

# Analyzing PowerShell Empire Artifacts

## Overview

PowerShell Empire is a post-exploitation framework consisting of listeners, stagers, and agents. Its artifacts leave detectable traces in Windows event logs, particularly PowerShell Script Block Logging (Event ID 4104) and Module Logging (Event ID 4103). This skill analyzes event logs for Empire's default launcher string (`powershell -noP -sta -w 1 -enc`), Base64 encoded payloads containing `System.Net.WebClient` and `FromBase64String`, known module invocations (Invoke-Mimikatz, Invoke-Kerberoast, Invoke-TokenManipulation), and staging URL patterns.


## When to Use

- When investigating security incidents that require analyzing powershell empire artifacts
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Python 3.9+ with access to Windows Event Log or exported EVTX files
- PowerShell Script Block Logging (Event ID 4104) enabled via Group Policy
- Module Logging (Event ID 4103) enabled for comprehensive coverage

## Key Detection Patterns

1. **Default launcher** — `powershell -noP -sta -w 1 -enc` followed by Base64 blob
2. **Stager indicators** — `System.Net.WebClient`, `DownloadData`, `DownloadString`, `FromBase64String`
3. **Module signatures** — Invoke-Mimikatz, Invoke-Kerberoast, Invoke-TokenManipulation, Invoke-PSInject, Invoke-DCOM
4. **User agent strings** — default Empire user agents in HTTP listener configuration
5. **Staging URLs** — `/login/process.php`, `/admin/get.php` and similar default URI patterns

## Output

JSON report with matched IOCs, decoded Base64 payloads, timeline of suspicious events, MITRE ATT&CK technique mappings, and severity scores.
