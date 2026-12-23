---
name: "building-threat-hunt-hypothesis-framework"
name_ar: "إطار فرضيات صيد التهديدات"
description: >-
  Build a systematic threat-hunt workflow that turns threat intelligence and ATT&CK gap analysis into testable hypotheses, then executes and validates them via EDR/SIEM queries (CrowdStrike, Defender, Splunk, Elastic, Sysmon, Velociraptor, Sigma) and documents findings in a standardized hunt report. Use when planning or running a proactive threat hunt or scoping compromise from an intel- or anomaly-driven lead.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - threat
  - hunt
  - hypothesis
  - framework
examples:
  - Use building threat hunt hypothesis framework for this task
  - Help me apply building threat hunt hypothesis framework to my current project
name_zh: "威胁狩猎假设框架"
description_ar: "بناء سير عمل منهجي لصيد التهديدات يحوّل استخبارات التهديد وتحليل فجوات ATT&CK إلى فرضيات قابلة للاختبار، ثم ينفذها ويتحقق منها عبر استعلامات EDR/SIEM (CrowdStrike، Defender، Splunk، Elastic، Sysmon، Velociraptor، Sigma) ويوثق النتائج في تقرير صيد موحد. تُستخدم عند تخطيط أو تشغيل صيد تهديدات استباقي أو تحديد نطاق اختراق من دليل مدفوع بالاستخبارات أو الشذوذ."
description_zh: "建立系统化的威胁狩猎流程，把情报和 ATT&CK 缺口分析转化为可验证假设，用 CrowdStrike、Defender、Splunk、Elastic、Sysmon、Velociraptor、Sigma 等 EDR/SIEM 执行验证并输出标准化狩猎报告。"
examples_zh:
  - "帮我根据最新情报线索写几条可测试的威胁狩猎假设和对应的 Splunk 查询"
  - "用 ATT&CK 覆盖缺口列一份威胁狩猎计划，并在 EDR 里执行验证"
examples_ar:
  - "استخدم إطار فرضيات صيد التهديدات لهذه المهمة"
  - "ساعدني في تطبيق إطار فرضيات صيد التهديدات على مشروعي الحالي"
---

# Building Threat Hunt Hypothesis Framework

## When to Use

- When proactively hunting for indicators of building threat hunt hypothesis framework in the environment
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
| TA0001 | Initial Access |
| TA0003 | Persistence |
| TA0008 | Lateral Movement |
| TA0010 | Exfiltration |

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

1. **Scenario 1**: Intelligence-driven hunt based on APT campaign report
2. **Scenario 2**: ATT&CK coverage gap analysis driving hypothesis creation
3. **Scenario 3**: Anomaly-driven hypothesis from UEBA alert investigation
4. **Scenario 4**: Situational awareness hunt based on industry sector threats

## Output Format

```
Hunt ID: TH-BUILDI-[DATE]-[SEQ]
Technique: TA0001
Host: [Hostname]
User: [Account context]
Evidence: [Log entries, process trees, network data]
Risk Level: [Critical/High/Medium/Low]
Confidence: [High/Medium/Low]
Recommended Action: [Containment, investigation, monitoring]
```
