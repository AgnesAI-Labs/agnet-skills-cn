---
name: "hunting-for-startup-folder-persistence"
name_ar: "صيد ثبات مجلد بدء التشغيل"
description: >-
  Detects T1547.001 startup folder persistence by monitoring Windows startup directories for suspicious file creation, cross-referencing Autoruns entries, and running a Python watchdog script for real-time filesystem monitoring. Use when hunting for malware or implants that survive reboot via startup-folder placement, or when validating autoruns/EDR findings against known-good startup baselines.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - startup
  - folder
  - persistence
examples:
  - Use hunting for startup folder persistence for this task
  - Help me apply hunting for startup folder persistence to my current project
name_zh: "启动文件夹持久化检测"
description_ar: "يكتشف ثبات مجلد بدء التشغيل T1547.001 بمراقبة أدلة بدء التشغيل في Windows بحثًا عن إنشاء ملفات مشبوهة، والربط المرجعي مع إدخالات Autoruns، وتشغيل نص مراقب watchdog بـ Python لمراقبة نظام الملفات في الوقت الفعلي. استخدمه عند صيد البرامج الخبيثة أو الغراس التي تصمد بعد إعادة التشغيل عبر وضعها في مجلد بدء التشغيل، أو عند التحقق من نتائج autoruns/EDR مقابل خطوط أساس معروفة الجودة لبدء التشغيل."
description_zh: "针对 T1547.001 启动文件夹持久化，监控 Windows 启动目录中的可疑文件创建，交叉比对 Autoruns 条目，并用 Python watchdog 脚本做实时的文件系统监控。"
examples_zh:
  - "扫描 %APPDATA% 和 ProgramData 下的 Startup 文件夹，找出新出现的 exe、lnk 和脚本"
  - "用 Python watchdog 监控启动文件夹的实时变化，并与 Autoruns 基线比对"
examples_ar:
  - "استخدم صيد ثبات مجلد بدء التشغيل لهذه المهمة"
  - "ساعدني في تطبيق صيد ثبات مجلد بدء التشغيل على مشروعي الحالي"
---

# Hunting for Startup Folder Persistence

## Overview

Attackers use Windows startup folders for persistence (MITRE ATT&CK T1547.001 — Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder). Files placed in `%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup` or `C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Startup` execute automatically at user logon. This skill scans startup directories for suspicious files, monitors for real-time changes using Python watchdog, and analyzes file metadata to detect persistence implants.


## When to Use

- When investigating security incidents that require hunting for startup folder persistence
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Python 3.9+ with `watchdog`, `pefile` (optional for PE analysis)
- Access to Windows startup folders (user and all-users)
- Windows Event Logs for Event ID 4663 correlation (optional)

## Steps

1. Enumerate all files in user and system startup directories
2. Analyze file types, creation timestamps, and digital signatures
3. Flag suspicious file extensions (.bat, .vbs, .ps1, .lnk, .exe)
4. Check for recently created files (< 7 days) as potential implants
5. Monitor startup folders in real-time using watchdog FileSystemEventHandler
6. Correlate with known legitimate startup entries
7. Generate threat hunting report with T1547.001 MITRE mapping

## Expected Output

- JSON report listing all startup folder contents with risk scores, file metadata, and suspicious indicators
- Real-time monitoring alerts for new file creation in startup directories
