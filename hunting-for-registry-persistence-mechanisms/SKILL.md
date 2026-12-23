---
name: "hunting-for-registry-persistence-mechanisms"
name_ar: "صيد آليات ثبات السجل"
description: >-
  Hunts for registry-based persistence mechanisms (MITRE T1547) in Windows environments, including Run/RunOnce keys, Winlogon Shell/Userinit modifications, Image File Execution Options (IFEO) debugger injection, and COM hijacking via CLSID overrides. Use when auditing the registry for persistence artifacts or building detections for registry-based malware autostart techniques.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - registry
  - persistence
  - mechanisms
examples:
  - Use hunting for registry persistence mechanisms for this task
  - Help me apply hunting for registry persistence mechanisms to my current project
name_zh: "注册表持久化机制狩猎"
description_ar: "يصطاد آليات الثبات القائمة على السجل (MITRE T1547) في بيئات Windows، بما فيها مفاتيح Run/RunOnce وتعديلات Winlogon Shell/Userinit وحقن مصحح Image File Execution Options (IFEO) واختطاف COM عبر تجاوزات CLSID. استخدمه عند تدقيق السجل بحثًا عن آثار الثبات أو بناء كشوفات لتقنيات تشغيل البرامج الخبيثة تلقائيًا عبر السجل."
description_zh: "在 Windows 环境中狩猎基于注册表的持久化机制（MITRE T1547），包括 Run/RunOnce 键、Winlogon Shell/Userinit 篡改、Image File Execution Options（IFEO）调试器注入以及通过 CLSID 覆盖的 COM 劫持。"
examples_zh:
  - "检查 Winlogon 的 Shell 和 Userinit 值以及 IFEO Debugger 键有没有被改过"
  - "用 Sysmon 13 事件排查 HKCU 下 Run 键和 CLSID 劫持的持久化痕迹"
examples_ar:
  - "استخدم صيد آليات ثبات السجل لهذه المهمة"
  - "ساعدني في تطبيق صيد آليات ثبات السجل على مشروعي الحالي"
---

# Hunting For Registry Persistence Mechanisms

## When to Use

- When proactively hunting for indicators of hunting for registry persistence mechanisms in the environment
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
| T1547.001 | Registry Run Keys |
| T1547.004 | Winlogon Helper DLL |
| T1546.012 | IFEO Injection |
| T1546.015 | COM Hijacking |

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

1. **Scenario 1**: Malware adding HKCU Run key for user-level persistence
2. **Scenario 2**: Adversary modifying Winlogon Shell for system-level persistence
3. **Scenario 3**: IFEO debugger injection for accessibility feature backdoor
4. **Scenario 4**: COM object InprocServer32 hijack for DLL loading

## Output Format

```
Hunt ID: TH-HUNTIN-[DATE]-[SEQ]
Technique: T1547.001
Host: [Hostname]
User: [Account context]
Evidence: [Log entries, process trees, network data]
Risk Level: [Critical/High/Medium/Low]
Confidence: [High/Medium/Low]
Recommended Action: [Containment, investigation, monitoring]
```
