---
name: "detecting-pass-the-hash-attacks"
name_ar: "كشف هجمات Pass-the-Hash"
description: >-
  Detect Pass-the-Hash (T1550.002) attacks by analyzing NTLM authentication patterns, flagging Type 3 logons using NTLM where Kerberos would be expected, and correlating with credential-dumping indicators. Use when threat hunting for lateral movement via stolen NTLM hashes, triaging EDR/SIEM alerts on suspicious NTLM logons, scoping compromise during incident response, or validating detection coverage in a purple team exercise.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - pass
  - hash
  - attacks
examples:
  - Use detecting pass the hash attacks for this task
  - Help me apply detecting pass the hash attacks to my current project
name_zh: "Pass-the-Hash 攻击检测"
description_ar: "اكتشف هجمات Pass-the-Hash (T1550.002) بتحليل أنماط مصادقة NTLM، والإشارة إلى عمليات تسجيل الدخول من النوع 3 باستخدام NTLM حيث كان Kerberos متوقعًا، وربطها بمؤشرات تفريغ بيانات الاعتماد. استخدمها عند صيد التهديدات للحركة الجانبية عبر تجزئات NTLM المسروقة، أو فرز تنبيهات EDR/SIEM حول عمليات دخول NTLM مشبوهة، أو تحديد نطاق الاختراق أثناء الاستجابة للحوادث، أو التحقق من تغطية الكشف في تمرين الفريق الأرجواني."
description_zh: "分析 NTLM 认证模式，标记本应用 Kerberos 却出现 NTLM 的 Type 3 登录，并结合凭据转储指标检测利用窃取哈希进行横向移动的 Pass-the-Hash 攻击（T1550.002）。"
examples_zh:
  - "找出本该用 Kerberos 认证却出现 NTLM Type 3 登录的可疑主机"
  - "用 NTLM 登录事件和凭据转储迹象关联，判断是否存在 Pass-the-Hash 横向移动"
examples_ar:
  - "استخدم كشف هجمات Pass-the-Hash لهذه المهمة"
  - "ساعدني في تطبيق كشف هجمات Pass-the-Hash على مشروعي الحالي"
---

# Detecting Pass The Hash Attacks

## When to Use

- When proactively hunting for indicators of detecting pass the hash attacks in the environment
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
| T1550.002 | Pass the Hash |
| T1550.003 | Pass the Ticket |
| T1078 | Valid Accounts |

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

1. **Scenario 1**: Mimikatz sekurlsa::pth with stolen NTLM hash
2. **Scenario 2**: Impacket psexec.py remote execution with hash
3. **Scenario 3**: CrackMapExec hash spraying across hosts
4. **Scenario 4**: WMI lateral movement via pass-the-hash

## Output Format

```
Hunt ID: TH-DETECT-[DATE]-[SEQ]
Technique: T1550.002
Host: [Hostname]
User: [Account context]
Evidence: [Log entries, process trees, network data]
Risk Level: [Critical/High/Medium/Low]
Confidence: [High/Medium/Low]
Recommended Action: [Containment, investigation, monitoring]
```
