---
name: "hunting-for-process-injection-techniques"
name_ar: "صيد تقنيات حقن العمليات"
description: >-
  Detects process injection techniques (MITRE T1055) — including CreateRemoteThread injection, process hollowing, and DLL injection — by analyzing Sysmon Event IDs 8 (CreateRemoteThread) and 10 (ProcessAccess) alongside EDR process telemetry. Use when hunting for in-memory code injection or defense evasion via legitimate process abuse on Windows endpoints.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - process
  - injection
  - techniques
examples:
  - Use hunting for process injection techniques for this task
  - Help me apply hunting for process injection techniques to my current project
name_zh: "Sysmon 进程注入狩猎"
description_ar: "يكتشف تقنيات حقن العمليات (MITRE T1055) — بما فيها حقن CreateRemoteThread وتفريغ العمليات (process hollowing) وحقن DLL — بتحليل Sysmon Event IDs 8 (CreateRemoteThread) و10 (ProcessAccess) إلى جانب تتبع عمليات EDR. استخدمه عند صيد حقن الكود في الذاكرة أو التهرب الدفاعي عبر إساءة استخدام العمليات الشرعية على نقاط نهاية Windows."
description_zh: "通过分析 Sysmon 事件 ID 8（CreateRemoteThread）与 ID 10（ProcessAccess）以及 EDR 进程遥测，检测 CreateRemoteThread 注入、进程镂空和 DLL 注入等进程注入技术（MITRE T1055），识别利用合法进程实施的内存代码注入。"
examples_zh:
  - "分析 Sysmon 8/10 日志，找带 PROCESS_ALL_ACCESS 或 VM_WRITE 权限访问其他进程的源目标组合"
  - "在终端遥测里检测进程镂空和 DLL 注入，并区分正常注入和恶意行为"
examples_ar:
  - "استخدم صيد تقنيات حقن العمليات لهذه المهمة"
  - "ساعدني في تطبيق صيد تقنيات حقن العمليات على مشروعي الحالي"
---

# Hunting for Process Injection Techniques

## Overview

Process injection (MITRE ATT&CK T1055) allows adversaries to execute code in the address space of another process, enabling defense evasion and privilege escalation. This skill detects injection techniques via Sysmon Event ID 8 (CreateRemoteThread), Event ID 10 (ProcessAccess with suspicious access rights), and analysis of source-target process relationships to distinguish legitimate from malicious injection.


## When to Use

- When investigating security incidents that require hunting for process injection techniques
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Sysmon installed with Event IDs 8 and 10 enabled
- Process creation logs (Sysmon Event ID 1 or Windows 4688)
- Python 3.8+ with standard library
- JSON-formatted Sysmon event logs

## Steps

1. **Parse Sysmon Events** — Ingest Event IDs 1, 8, and 10 from JSON log files
2. **Detect CreateRemoteThread** — Flag Event ID 8 with suspicious source-target process pairs
3. **Analyze ProcessAccess Rights** — Identify Event ID 10 with dangerous access masks (PROCESS_VM_WRITE, PROCESS_CREATE_THREAD)
4. **Build Process Relationship Graph** — Map source-to-target injection relationships
5. **Filter Known Legitimate Pairs** — Exclude known benign injection patterns (AV, debuggers, system processes)
6. **Score Injection Severity** — Apply risk scoring based on source process, target process, and access rights
7. **Generate Hunt Report** — Produce structured report with MITRE sub-technique mapping

## Expected Output

- JSON report of detected injection events with severity scores
- Process injection relationship graph
- MITRE ATT&CK sub-technique mapping (T1055.001-T1055.012)
- False positive exclusion recommendations
