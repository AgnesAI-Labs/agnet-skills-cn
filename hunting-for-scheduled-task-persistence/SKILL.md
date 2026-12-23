---
name: "hunting-for-scheduled-task-persistence"
name_ar: "صيد ثبات المهام المجدولة"
description: >-
  Runs a hypothesis-driven threat hunt for Windows Scheduled Task persistence (T1053), guiding SIEM/EDR queries against task creation events (e.g. Event ID 4698), suspicious task actions, and unusual scheduling patterns. Use when hunting for scheduled-task persistence, after threat intel flags related campaigns, during incident response, or when alerts fire on schtasks/at.exe activity.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - scheduled
  - task
  - persistence
examples:
  - Use hunting for scheduled task persistence for this task
  - Help me apply hunting for scheduled task persistence to my current project
name_zh: "计划任务持久化狩猎"
description_ar: "يجري صيدًا مدفوعًا بالفرضيات لثبات المهام المجدولة في Windows (T1053)، ويرشد استعلامات SIEM/EDR حول أحداث إنشاء المهام (مثل Event ID 4698) وإجراءات المهام المشبوهة وأنماط الجدولة غير المعتادة. استخدمه عند صيد ثبات المهام المجدولة، أو بعد أن تشير استخبارات التهديدات إلى حملات ذات صلة، أو أثناء الاستجابة للحوادث، أو عندما تُطلق التنبيهات على نشاط schtasks/at.exe."
description_zh: "面向 Windows 计划任务持久化（T1053）的假设驱动威胁狩猎，指导对事件 ID 4698 等任务创建事件、可疑任务动作与异常调度模式的 SIEM/EDR 查询。"
examples_zh:
  - "按假设写几条 Splunk 查询，从 4698 事件里找执行 powershell 或指向临时目录的计划任务"
  - "排查 schtasks.exe 和 at.exe 创建的计划任务，重点看非工作时间触发和伪装成系统任务名的条目"
examples_ar:
  - "استخدم صيد ثبات المهام المجدولة لهذه المهمة"
  - "ساعدني في تطبيق صيد ثبات المهام المجدولة على مشروعي الحالي"
---

# Hunting For Scheduled Task Persistence

## When to Use

- When proactively hunting for indicators of hunting for scheduled task persistence in the environment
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
| T1053.005 | Scheduled Task |
| T1053.003 | Cron |
| T1053.002 | At |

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

1. **Scenario 1**: Cobalt Strike persistence via schtasks creating periodic beacon
2. **Scenario 2**: Ransomware scheduled task for re-execution after reboot
3. **Scenario 3**: APT encoded PowerShell task running every 30 minutes
4. **Scenario 4**: Insider task to periodically copy sensitive files

## Output Format

```
Hunt ID: TH-HUNTIN-[DATE]-[SEQ]
Technique: T1053.005
Host: [Hostname]
User: [Account context]
Evidence: [Log entries, process trees, network data]
Risk Level: [Critical/High/Medium/Low]
Confidence: [High/Medium/Low]
Recommended Action: [Containment, investigation, monitoring]
```
