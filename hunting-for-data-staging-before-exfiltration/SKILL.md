---
name: "hunting-for-data-staging-before-exfiltration"
name_ar: "صيد تجهيز البيانات قبل التسريب"
description: >-
  Detect data-staging activity (MITRE ATT&CK T1074) by analyzing EDR/Sysmon process-creation and file-system telemetry (Event ID 4688, Sysmon 1/11) for 7-Zip/RAR/tar archive creation, unusual temp or hidden folder access, and anomalous consolidation of files from multiple directories. Use when hunting for pre-exfiltration staging behavior, building detection rules for archiver abuse, or validating monitoring coverage for T1074.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - data
  - staging
  - before
  - exfiltration
examples:
  - Use hunting for data staging before exfiltration for this task
  - Help me apply hunting for data staging before exfiltration to my current project
name_zh: "外传前数据暂存狩猎"
description_ar: "اكشف نشاط تجهيز البيانات (MITRE ATT&CK T1074) بتحليل تتبع EDR/Sysmon لإنشاء العمليات ونظام الملفات (معرّف الحدث 4688، Sysmon 1/11) بحثًا عن إنشاء أرشيفات 7-Zip/RAR/tar، والوصول غير المعتاد لمجلدات مؤقتة أو مخفية، والتجمع الشاذ لملفات من أدلة متعددة. استخدمه عند صيد سلوك التجهيز قبل التسريب، أو بناء قواعد كشف لإساءة استخدام الأدوات المؤرشفة، أو التحقق من تغطية المراقبة لـ T1074."
description_zh: "基于 EDR/Sysmon 进程创建与文件系统遥测（事件 ID 4688、Sysmon 1/11），检测 7-Zip、RAR、tar 打包压缩、异常访问临时或隐藏目录以及跨目录批量汇聚文件等外传前暂存行为（MITRE ATT&CK T1074）。"
examples_zh:
  - "从 Sysmon 1/11 日志里找同一条命令行连续压缩多个目录的异常打包行为"
  - "排查有没有主机把多个共享目录的文件汇聚到 %TEMP% 再压缩成 rar"
examples_ar:
  - "استخدم صيد تجهيز البيانات قبل التسريب لهذه المهمة"
  - "ساعدني في تطبيق صيد تجهيز البيانات قبل التسريب على مشروعي الحالي"
---

# Hunting for Data Staging Before Exfiltration

## Overview

Before exfiltrating data, adversaries typically stage collected files in a central location (MITRE ATT&CK T1074). This involves creating archives with tools like 7-Zip, RAR, or tar, consolidating files from multiple directories, and using temporary or hidden staging directories. This skill detects staging behavior by analyzing process creation logs for archiver activity, monitoring file system events in common staging paths, and identifying anomalous file consolidation patterns.


## When to Use

- When investigating security incidents that require hunting for data staging before exfiltration
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- EDR or Sysmon telemetry with process creation and file system events
- Windows Event Logs (Event ID 4688) or Sysmon Event ID 1, 11
- Python 3.8+ with standard library
- Access to process creation logs in JSON/CSV format

## Steps

1. **Detect Archive Tool Execution** — Monitor for 7z.exe, rar.exe, tar, zip, and WinRAR process creation with compression arguments
2. **Identify Staging Directories** — Flag file writes to common staging locations (Recycle Bin, %TEMP%, ProgramData, hidden directories)
3. **Detect Large File Consolidation** — Identify patterns of multiple file reads followed by writes to a single directory
4. **Monitor Sensitive Path Access** — Track bulk reads from document directories, database paths, and network shares
5. **Analyze Archive Metadata** — Extract and analyze archive file sizes, creation times, and source paths
6. **Score Staging Risk** — Apply heuristic scoring based on archive size, source diversity, staging path suspicion, and timing
7. **Generate Hunt Report** — Produce a structured report with staging event timeline and MITRE ATT&CK mapping

## Expected Output

- JSON report of detected staging events with risk scores
- Archive creation timeline with source file analysis
- MITRE ATT&CK mapping (T1074.001, T1074.002, T1560)
- Staging directory heat map showing suspicious write activity
