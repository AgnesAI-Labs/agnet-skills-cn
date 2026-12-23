---
name: "detecting-email-forwarding-rules-attack"
name_ar: "كشف هجوم قواعد تحويل البريد"
description: >-
  Detect malicious inbox/mail-flow forwarding rules that adversaries create to maintain persistent access to email communications for intelligence collection and business email compromise. Use when hunting for suspicious auto-forwarding, hidden mailbox rules, or T1114-style email collection persistence after a compromised account or BEC incident.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - email
  - forwarding
  - rules
  - attack
examples:
  - Use detecting email forwarding rules attack for this task
  - Help me apply detecting email forwarding rules attack to my current project
name_zh: "邮箱转发规则后门检测"
description_ar: "اكتشف قواعد تحويل صندوق الوارد/مسار البريد الخبيثة التي ينشئها الخصوم للحفاظ على وصول دائم إلى مراسلات البريد لجمع المعلومات والاحتيال في البريد الإلكتروني للأعمال. استخدمها عند البحث عن تحويل تلقائي مشبوه، أو قواعد بريد مخفية، أو استمرار جمع البريد من نوع T1114 بعد اختراق حساب أو حادث BEC."
description_zh: "检测攻击者为长期窃取邮件通信而创建的恶意收件箱或邮件流转发规则，覆盖可疑自动转发、隐藏邮箱规则以及账户失陷或 BEC 事件后的 T1114 式邮件收集持久化。"
examples_zh:
  - "排查所有邮箱里是否存在规则会自动转发到外部陌生地址"
  - "账号疑似被黑后，帮我检查 Exchange 里有没有隐藏的邮件转发后门"
examples_ar:
  - "استخدم كشف هجوم قواعد تحويل البريد لهذه المهمة"
  - "ساعدني في تطبيق كشف هجوم قواعد تحويل البريد على مشروعي الحالي"
---

# Detecting Email Forwarding Rules Attack

## When to Use

- When proactively hunting for indicators of detecting email forwarding rules attack in the environment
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
| T1114.003 | Email Forwarding Rule |
| T1114.002 | Remote Email Collection |
| T1098.002 | Additional Email Delegate Permissions |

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

1. **Scenario 1**: BEC actor creating forwarding rule to external email
2. **Scenario 2**: Compromised account with rule deleting security alerts
3. **Scenario 3**: Inbox rule forwarding CEO emails to attacker mailbox
4. **Scenario 4**: OAuth app abuse creating transport rules for data collection

## Output Format

```
Hunt ID: TH-DETECT-[DATE]-[SEQ]
Technique: T1114.003
Host: [Hostname]
User: [Account context]
Evidence: [Log entries, process trees, network data]
Risk Level: [Critical/High/Medium/Low]
Confidence: [High/Medium/Low]
Recommended Action: [Containment, investigation, monitoring]
```
