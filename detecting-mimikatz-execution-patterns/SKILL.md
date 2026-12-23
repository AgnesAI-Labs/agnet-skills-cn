---
name: "detecting-mimikatz-execution-patterns"
name_ar: "كشف أنماط تنفيذ Mimikatz"
description: >-
  Detect Mimikatz credential-dumping activity via command-line pattern matching, LSASS access signatures, binary/hash indicators, and in-memory detection of known Mimikatz modules. Use when threat hunting for T1003 credential access, triaging EDR/SIEM alerts on LSASS access, scoping compromise during incident response, or validating detection coverage in a purple team exercise.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - mimikatz
  - execution
  - patterns
examples:
  - Use detecting mimikatz execution patterns for this task
  - Help me apply detecting mimikatz execution patterns to my current project
name_zh: "Mimikatz 执行模式检测"
description_ar: "اكتشف نشاط تفريغ بيانات الاعتماد عبر Mimikatz بمطابقة أنماط سطر الأوامر، وتوقيعات الوصول إلى LSASS، ومؤشرات الملفات الثنائية/التجزئات، والكشف في الذاكرة لوحدات Mimikatz المعروفة. استخدمها عند صيد التهديدات لوصول بيانات الاعتماد T1003، أو فرز تنبيهات EDR/SIEM حول الوصول إلى LSASS، أو تحديد نطاق الاختراق أثناء الاستجابة للحوادث، أو التحقق من تغطية الكشف في تمرين الفريق الأرجواني."
description_zh: "通过命令行特征匹配、LSASS 访问签名、二进制与哈希指标以及已知 Mimikatz 模块的内存特征，检测凭据转储活动，适用于 T1003 威胁狩猎、EDR/SIEM 告警分诊和紫队检测覆盖验证。"
examples_zh:
  - "检查 EDR 告警和命令行日志里有没有 Mimikatz 的典型参数"
  - "验证我们的检测规则能否覆盖 Mimikatz 各模块的执行特征"
examples_ar:
  - "استخدم كشف أنماط تنفيذ Mimikatz لهذه المهمة"
  - "ساعدني في تطبيق كشف أنماط تنفيذ Mimikatz على مشروعي الحالي"
---

# Detecting Mimikatz Execution Patterns

## When to Use

- When proactively hunting for indicators of detecting mimikatz execution patterns in the environment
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
| T1003.001 | LSASS Memory |
| T1003.006 | DCSync |
| T1558.003 | Kerberoasting |
| T1558.001 | Golden Ticket |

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

1. **Scenario 1**: Standard sekurlsa::logonpasswords credential dump
2. **Scenario 2**: PowerShell Invoke-Mimikatz reflective loading
3. **Scenario 3**: DCSync from non-DC host
4. **Scenario 4**: Golden ticket creation for persistence

## Output Format

```
Hunt ID: TH-DETECT-[DATE]-[SEQ]
Technique: T1003.001
Host: [Hostname]
User: [Account context]
Evidence: [Log entries, process trees, network data]
Risk Level: [Critical/High/Medium/Low]
Confidence: [High/Medium/Low]
Recommended Action: [Containment, investigation, monitoring]
```
