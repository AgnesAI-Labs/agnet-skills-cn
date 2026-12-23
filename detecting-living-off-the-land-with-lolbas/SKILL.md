---
name: "detecting-living-off-the-land-with-lolbas"
name_ar: "كشف LOLBins باستخدام LOLBAS"
description: >-
  Detect Living Off the Land Binaries (LOLBins/LOLBAS) abuse including certutil, regsvr32, mshta, and rundll32 via process telemetry, Sigma rules, and parent-child process analysis with Sysmon endpoint data. Use when hunting for adversaries abusing built-in Windows binaries to download, execute, or proxy malicious code while evading traditional executable-based detection.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - living
  - off
  - land
  - lolbas
examples:
  - Use detecting living off the land with lolbas for this task
  - Help me apply detecting living off the land with lolbas to my current project
name_zh: "LOLBAS 合法二进制滥用检测"
description_ar: "اكتشف إساءة استخدام ملفات Living Off the Land Binaries (LOLBins/LOLBAS) مثل certutil وregsvr32 وmshta وrundll32 عبر بيانات العمليات القياسية وقواعد Sigma وتحليل العمليات الأب-الابن ببيانات Sysmon لنقاط النهاية. استخدمها عند البحث عن خصوم يسوءون استخدام ملفات Windows المدمجة لتنزيل كود خبيث أو تنفيذه أو تمريره وسيطًا مع التهرب من الكشف التقليدي القائم على الملفات التنفيذية."
description_zh: "基于 Sysmon 终端数据、Sigma 规则和父子进程分析，检测攻击者对 certutil、regsvr32、mshta、rundll32 等内置 Windows 二进制（LOLBins/LOLBAS）的滥用，发现下载、执行或代理恶意代码的行为。"
examples_zh:
  - "写几条 Sigma 规则检测 regsvr32 和 mshta 的远程脚本执行"
  - "用 Sysmon 进程日志排查 rundll32 是否被用于加载恶意 DLL"
examples_ar:
  - "استخدم كشف LOLBins باستخدام LOLBAS لهذه المهمة"
  - "ساعدني في تطبيق كشف LOLBins باستخدام LOLBAS على مشروعي الحالي"
---

# Detecting Living Off the Land with LOLBAS

## Overview

Living Off the Land Binaries, Scripts, and Libraries (LOLBAS) are legitimate system utilities abused by attackers to execute malicious actions while evading detection. This skill covers detecting abuse of certutil.exe, regsvr32.exe, mshta.exe, rundll32.exe, msbuild.exe, and other LOLBins using process telemetry from Sysmon and Windows Event Logs, combined with Sigma rule-based detection.


## When to Use

- When investigating security incidents that require detecting living off the land with lolbas
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Sysmon or Windows Security Event Log (Event ID 4688) with command-line logging enabled
- Sigma rule conversion tool (sigmac or sigma-cli)
- SIEM platform (Splunk, Elastic, or similar) for log ingestion
- Python 3.8+ with pySigma library
- LOLBAS project reference database

## Steps

1. **Establish LOLBin Watchlist** — Build a prioritized list of monitored binaries (certutil, mshta, regsvr32, rundll32, msbuild, installutil, cmstp, wmic, bitsadmin)
2. **Collect Process Telemetry** — Ingest Sysmon Event ID 1 (Process Create) and Windows 4688 events with full command-line capture
3. **Build Sigma Detection Rules** — Create Sigma rules matching suspicious command-line arguments, network activity, and parent-child process anomalies for each LOLBin
4. **Analyze Parent-Child Relationships** — Flag unexpected parent processes spawning LOLBins (e.g., Excel spawning certutil, Word spawning mshta)
5. **Score and Prioritize Alerts** — Apply risk scoring based on argument anomaly, parent process, execution path, and network indicators
6. **Generate Detection Report** — Produce a structured report of all LOLBin abuse detections with MITRE ATT&CK mapping

## Expected Output

- JSON report listing detected LOLBin abuse events with severity scores
- MITRE ATT&CK technique mapping for each detection (T1218, T1105, T1140, T1127)
- Parent-child process anomaly analysis
- Sigma rule match details with raw event data
