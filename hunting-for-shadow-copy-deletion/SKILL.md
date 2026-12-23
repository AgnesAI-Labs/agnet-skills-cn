---
name: "hunting-for-shadow-copy-deletion"
name_ar: "صيد حذف نسخ الظل"
description: >-
  Runs a hypothesis-driven threat hunt for Volume Shadow Copy deletion (T1490) by querying SIEM/EDR telemetry for vssadmin, wmic shadowcopy, and PowerShell shadow-copy-deletion commands. Use when hunting for ransomware preparation or anti-forensics activity, after threat intel flags active campaigns, or when alerts trigger on shadow-copy deletion commands.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - shadow
  - copy
  - deletion
examples:
  - Use hunting for shadow copy deletion for this task
  - Help me apply hunting for shadow copy deletion to my current project
name_zh: "卷影副本删除行为狩猎"
description_ar: "يجري صيدًا مدفوعًا بالفرضيات لحذف Volume Shadow Copy (T1490) باستعلام تتبع SIEM/EDR عن أوامر vssadmin وwmic shadowcopy وأوامر حذف نسخ الظل في PowerShell. استخدمه عند صيد تجهيز الفدية أو نشاط مكافحة الطب الشرعي، أو بعد أن تشير استخبارات التهديدات إلى حملات نشطة، أو عندما تُطلق التنبيهات على أوامر حذف نسخ الظل."
description_zh: "针对卷影副本删除（T1490）的假设驱动狩猎，通过查询 SIEM/EDR 遥测中的 vssadmin、wmic shadowcopy 与 PowerShell 删除卷影命令，识别勒索软件准备或反取证活动。"
examples_zh:
  - "在 EDR 日志里查找 vssadmin delete shadows、wmic shadowcopy delete 等命令的执行记录"
  - "排查域内主机有没有无故删除卷影副本，判断是否是勒索软件在作准备"
examples_ar:
  - "استخدم صيد حذف نسخ الظل لهذه المهمة"
  - "ساعدني في تطبيق صيد حذف نسخ الظل على مشروعي الحالي"
---

# Hunting For Shadow Copy Deletion

## When to Use

- When proactively hunting for indicators of hunting for shadow copy deletion in the environment
- After threat intelligence indicates active campaigns using these techniques
- During incident response to scope compromise related to these techniques
- When EDR or SIEM alerts trigger on related indicators
- During periodic security assessments and purple team exercises

## Prerequisites

- EDR platform with process and network telemetry (CrowdStrike, MDE, SentinelOne)
- SIEM with relevant log data ingested (Splunk, Elastic, Sentinel)
- Sysmon deployed with comprehensive configuration
- Windows Security Event Log forwarding enabled
- Threat intelligence feeds for IOC correlation

## Workflow

1. **Formulate Hypothesis**: Define a testable hypothesis based on threat intelligence or ATT&CK gap analysis.
2. **Identify Data Sources**: Determine which logs and telemetry are needed to validate or refute the hypothesis.
3. **Execute Queries**: Run detection queries against SIEM and EDR platforms to collect relevant events.
4. **Analyze Results**: Examine query results for anomalies, correlating across multiple data sources.
5. **Validate Findings**: Distinguish true positives from false positives through contextual analysis.
6. **Correlate Activity**: Link findings to broader attack chains and threat actor TTPs.
7. **Document and Report**: Record findings, update detection rules, and recommend response actions.

## Key Concepts

| Concept | Description |
|---------|-------------|
| T1490 | Inhibit System Recovery |
| T1486 | Data Encrypted for Impact |
| T1485 | Data Destruction |

## Tools & Systems

| Tool | Purpose |
|------|---------|
| CrowdStrike Falcon | EDR telemetry and threat detection |
| Microsoft Defender for Endpoint | Advanced hunting with KQL |
| Splunk Enterprise | SIEM log analysis with SPL queries |
| Elastic Security | Detection rules and investigation timeline |
| Sysmon | Detailed Windows event monitoring |
| Velociraptor | Endpoint artifact collection and hunting |
| Sigma Rules | Cross-platform detection rule format |

## Common Scenarios

1. **Scenario 1**: Ransomware deleting shadow copies before encryption
2. **Scenario 2**: vssadmin delete shadows /all /quiet pre-encryption
3. **Scenario 3**: WMIC shadowcopy delete via PowerShell
4. **Scenario 4**: bcdedit disabling recovery mode before impact

## Output Format

```
Hunt ID: TH-HUNTIN-[DATE]-[SEQ]
Technique: T1490
Host: [Hostname]
User: [Account context]
Evidence: [Log entries, process trees, network data]
Risk Level: [Critical/High/Medium/Low]
Confidence: [High/Medium/Low]
Recommended Action: [Containment, investigation, monitoring]
```
