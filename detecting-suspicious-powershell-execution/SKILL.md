---
name: "detecting-suspicious-powershell-execution"
name_ar: "كشف تنفيذ PowerShell المشبوه"
description: >-
  Hunt for suspicious PowerShell execution (T1059.001) such as encoded commands, download cradles, AMSI bypass, and constrained language mode evasion using EDR telemetry (CrowdStrike, Microsoft Defender for Endpoint), Sysmon, and SIEM queries (Splunk, Elastic). Use when proactively threat hunting, triaging EDR/SIEM alerts, or scoping an incident involving malicious PowerShell activity.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - suspicious
  - powershell
  - execution
examples:
  - Use detecting suspicious powershell execution for this task
  - Help me apply detecting suspicious powershell execution to my current project
name_zh: "可疑 PowerShell 执行检测"
description_ar: "اصطد تنفيذ PowerShell المشبوه (T1059.001) مثل الأوامر المُرمّزة، وdownloader cradles، وتجاوز AMSI، والتهرب من وضع اللغة المقيّد باستخدام بيانات EDR (CrowdStrike، Microsoft Defender for Endpoint)، وSysmon، واستعلامات SIEM (Splunk، Elastic). استخدمها عند صيد التهديدات استباقيًا، أو فرز تنبيهات EDR/SIEM، أو تحديد نطاق حادث يتضمن نشاط PowerShell خبيثًا."
description_zh: "借助 CrowdStrike、Microsoft Defender for Endpoint 等 EDR 遥测、Sysmon 和 Splunk/Elastic SIEM 查询，狩猎编码命令、下载执行、AMSI 绕过和受限语言模式规避等可疑 PowerShell 执行（T1059.001）。"
examples_zh:
  - "用 Sysmon 和 Splunk 查有没有人用编码命令和下载器执行 PowerShell"
  - "排查 EDR 告警里的 PowerShell 活动是否涉及 AMSI 绕过"
examples_ar:
  - "استخدم كشف تنفيذ PowerShell المشبوه لهذه المهمة"
  - "ساعدني في تطبيق كشف تنفيذ PowerShell المشبوه على مشروعي الحالي"
---

# Detecting Suspicious Powershell Execution

## When to Use

- When proactively hunting for indicators of detecting suspicious powershell execution in the environment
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
| T1059.001 | PowerShell |
| T1059.003 | Windows Command Shell |
| T1562.001 | Disable or Modify Tools |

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

1. **Scenario 1**: Base64 encoded PowerShell command launched by macro document
2. **Scenario 2**: IEX download cradle fetching payload from C2 server
3. **Scenario 3**: AMSI bypass via reflection patching before payload execution
4. **Scenario 4**: PowerShell Empire agent communicating with C2

## Output Format

```
Hunt ID: TH-DETECT-[DATE]-[SEQ]
Technique: T1059.001
Host: [Hostname]
User: [Account context]
Evidence: [Log entries, process trees, network data]
Risk Level: [Critical/High/Medium/Low]
Confidence: [High/Medium/Low]
Recommended Action: [Containment, investigation, monitoring]
```
