---
name: "hunting-for-living-off-the-cloud-techniques"
name_ar: "صيد تقنيات Living off the Cloud"
description: >-
  Hunts for adversary abuse of legitimate cloud services (Azure, AWS, GCP, and SaaS platforms) for command-and-control, data staging, and exfiltration, i.e. "living off the cloud" tradecraft that blends in with normal cloud API and service activity. Use when threat hunting for cloud-native C2 channels, abnormal use of storage/SaaS services for data staging, or exfiltration hidden in legitimate cloud traffic.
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
  - cloud
  - techniques
examples:
  - Use hunting for living off the cloud techniques for this task
  - Help me apply hunting for living off the cloud techniques to my current project
name_zh: "云端原生攻击手法狩猎"
description_ar: "يصطاد إساءة استخدام الخصم للخدمات السحابية الشرعية (Azure وAWS وGCP ومنصات SaaS) للقيادة والتحكم وتجهيز البيانات والتسريب، أي أساليب «العيش على السحابة» التي تندمج مع نشاط واجهات وخدمات السحابة الطبيعي. استخدمه عند صيد قنوات C2 السحابية الأصلية، أو الاستخدام غير الطبيعي لخدمات التخزين/SaaS لتجهيز البيانات، أو التسريب المخفي في حركة السحابة الشرعية."
description_zh: "狩猎攻击者滥用 Azure、AWS、GCP 及 SaaS 合法云服务进行 C2、数据暂存与外传的“寄生云”手法，在正常云 API 与服务活动中识别可疑的云原生 C2 通道、存储/SaaS 滥用和藏在合法云流量中的外传。"
examples_zh:
  - "审计 Azure 和 AWS 的 API 日志，找攻击者用合法存储服务做数据暂存外传的痕迹"
  - "排查云环境中通过 Teams、Dropbox 等 SaaS 应用做 C2 通信的异常活动"
examples_ar:
  - "استخدم صيد تقنيات Living off the Cloud لهذه المهمة"
  - "ساعدني في تطبيق صيد تقنيات Living off the Cloud على مشروعي الحالي"
---

# Hunting For Living Off The Cloud Techniques

## When to Use

- When proactively hunting for indicators of hunting for living off the cloud techniques in the environment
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
| T1102 | Web Service |
| T1567 | Exfiltration Over Web Service |
| T1537 | Transfer Data to Cloud Account |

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

1. **Scenario 1**: C2 over Discord webhooks for command delivery
2. **Scenario 2**: Data exfiltration to Telegram bot API
3. **Scenario 3**: Malware using Azure Functions for dynamic C2
4. **Scenario 4**: Staging stolen data on Google Docs or Notion pages

## Output Format

```
Hunt ID: TH-HUNTIN-[DATE]-[SEQ]
Technique: T1102
Host: [Hostname]
User: [Account context]
Evidence: [Log entries, process trees, network data]
Risk Level: [Critical/High/Medium/Low]
Confidence: [High/Medium/Low]
Recommended Action: [Containment, investigation, monitoring]
```
