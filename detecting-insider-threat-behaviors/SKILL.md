---
name: "detecting-insider-threat-behaviors"
name_ar: "كشف سلوكيات التهديد الداخلي"
description: >-
  Detect insider threat behavioral indicators including unusual data access, off-hours activity, mass file downloads, privilege abuse, and resignation-correlated data theft. Use when proactively threat-hunting for malicious or negligent insider activity, or when investigating a departing or disgruntled employee for potential data theft.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - insider
  - threat
  - behaviors
examples:
  - Use detecting insider threat behaviors for this task
  - Help me apply detecting insider threat behaviors to my current project
name_zh: "内部威胁行为检测"
description_ar: "اكتشف مؤشرات سلوك التهديد الداخلي، بما فيها الوصول غير المعتاد إلى البيانات، والنشاط خارج ساعات العمل، والتنزيلات الجماعية للملفات، وإساءة استخدام الامتيازات، وسرقة البيانات المرتبطة بالاستقالة. استخدمها عند صيد التهديدات استباقيًا لنشاط داخلي خبيث أو متهاون، أو عند التحقيق في موظف مغادر أو ساخط لاحتمال سرقة بيانات."
description_zh: "为主动狩猎或调查离职、不满员工的数据窃取行为，检测异常数据访问、非工作时间活动、批量下载文件、权限滥用以及与辞职相关的数据带走等内部威胁行为指标。"
examples_zh:
  - "调查一名即将离职的工程师是否在最近批量下载了客户资料"
  - "排查有没有账号在非工作时间访问大量无关文件"
examples_ar:
  - "استخدم كشف سلوكيات التهديد الداخلي لهذه المهمة"
  - "ساعدني في تطبيق كشف سلوكيات التهديد الداخلي على مشروعي الحالي"
---

# Detecting Insider Threat Behaviors

## When to Use

- When proactively hunting for indicators of detecting insider threat behaviors in the environment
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
| T1078 | Valid Accounts |
| T1530 | Data from Cloud Storage Object |
| T1567 | Exfiltration Over Web Service |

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

1. **Scenario 1**: Employee downloading bulk files before resignation
2. **Scenario 2**: IT admin accessing HR data outside job function
3. **Scenario 3**: Service account used for unauthorized data queries
4. **Scenario 4**: Contractor copying source code to personal cloud storage

## Output Format

```
Hunt ID: TH-DETECT-[DATE]-[SEQ]
Technique: T1078
Host: [Hostname]
User: [Account context]
Evidence: [Log entries, process trees, network data]
Risk Level: [Critical/High/Medium/Low]
Confidence: [High/Medium/Low]
Recommended Action: [Containment, investigation, monitoring]
```
