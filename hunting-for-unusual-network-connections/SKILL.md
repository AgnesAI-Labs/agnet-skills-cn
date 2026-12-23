---
name: "hunting-for-unusual-network-connections"
name_ar: "صيد اتصالات الشبكة غير المعتادة"
description: >-
  Runs a hypothesis-driven threat hunt for command-and-control activity (T1071) by querying SIEM/EDR network telemetry for anomalous outbound traffic, rare destinations, non-standard ports, and unusual connection frequencies from endpoints. Use when hunting for beaconing/C2 traffic, after threat intel flags suspicious infrastructure, or when alerts fire on anomalous connections.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - unusual
  - network
  - connections
examples:
  - Use hunting for unusual network connections for this task
  - Help me apply hunting for unusual network connections to my current project
name_zh: "异常网络连接狩猎"
description_ar: "يجري صيدًا مدفوعًا بالفرضيات لنشاط القيادة والتحكم (T1071) باستعلام تتبع شبكة SIEM/EDR عن حركة صادرة شاذة ووجهات نادرة ومنافذ غير قياسية وترددات اتصال غير معتادة من نقاط النهاية. استخدمه عند صيد حركة الإشارات/C2، أو بعد أن تشير استخبارات التهديدات إلى بنية مشبوهة، أو عندما تُطلق التنبيهات على اتصالات شاذة."
description_zh: "针对 C2 通信（T1071）的假设驱动狩猎，查询 SIEM/EDR 网络遥测中的异常出站流量、罕见目的地址、非标准端口和异常连接频率，以发现失陷端点。"
examples_zh:
  - "在 EDR 网络日志里找出非标准端口（如 8443、53/TCP）的异常外联"
  - "统计各主机访问目的地的新鲜度，挑出首次出现且频率异常的外联连接"
examples_ar:
  - "استخدم صيد اتصالات الشبكة غير المعتادة لهذه المهمة"
  - "ساعدني في تطبيق صيد اتصالات الشبكة غير المعتادة على مشروعي الحالي"
---

# Hunting For Unusual Network Connections

## When to Use

- When proactively hunting for indicators of hunting for unusual network connections in the environment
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
| T1071 | Application Layer Protocol |
| T1095 | Non-Application Layer Protocol |
| T1571 | Non-Standard Port |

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

1. **Scenario 1**: Backdoor communicating to C2 on non-standard port
2. **Scenario 2**: Data exfiltration over DNS to attacker nameserver
3. **Scenario 3**: Compromised host scanning internal network
4. **Scenario 4**: Cryptominer connecting to mining pool

## Output Format

```
Hunt ID: TH-HUNTIN-[DATE]-[SEQ]
Technique: T1071
Host: [Hostname]
User: [Account context]
Evidence: [Log entries, process trees, network data]
Risk Level: [Critical/High/Medium/Low]
Confidence: [High/Medium/Low]
Recommended Action: [Containment, investigation, monitoring]
```
