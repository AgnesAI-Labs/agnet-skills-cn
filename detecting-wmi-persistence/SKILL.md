---
name: "detecting-wmi-persistence"
name_ar: "كشف استمرار WMI"
description: >-
  Detect WMI event subscription persistence (MITRE T1546.003) by analyzing Sysmon Event IDs 19, 20, and 21 for malicious EventFilter, EventConsumer, and FilterToConsumerBinding creation, cross-referenced against root\subscription namespace contents and Sysinternals Autoruns. Use when hunting WMI-based persistence, triaging a Sysmon alert on these event IDs, or during incident response and purple-team validation of WMI defenses.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - wmi
  - persistence
examples:
  - Use detecting wmi persistence for this task
  - Help me apply detecting wmi persistence to my current project
name_zh: "WMI 事件订阅持久化检测"
description_ar: "اكتشف استمرار اشتراك أحداث WMI (MITRE T1546.003) بتحليل Sysmon Event IDs 19 و20 و21 بحثًا عن إنشاء خبيث لـ EventFilter وEventConsumer وFilterToConsumerBinding، مع مقارنتها بمحتويات مساحة الاسم root\\subscription وSysinternals Autoruns. استخدمها عند صيد الاستمرار القائم على WMI، أو فرز تنبيه Sysmon على معرّفات الأحداث هذه، أو أثناء الاستجابة للحوادث والتحقق الأرجواني من دفاعات WMI."
description_zh: "分析 Sysmon 事件 ID 19、20、21 中恶意的 EventFilter、EventConsumer 与 FilterToConsumerBinding 创建，对照 root\\subscription 和 Autoruns，检测 WMI 事件订阅持久化（T1546.003）。"
examples_zh:
  - "分析 Sysmon 的 19/20/21 事件，找出可疑的 WMI 事件订阅持久化"
  - "用 Autoruns 和 root\\subscription 命名空间核对有没有恶意的 WMI FilterToConsumerBinding"
examples_ar:
  - "استخدم كشف استمرار WMI لهذه المهمة"
  - "ساعدني في تطبيق كشف استمرار WMI على مشروعي الحالي"
---

# Detecting WMI Persistence

## When to Use

- When hunting for WMI event subscription persistence (MITRE ATT&CK T1546.003)
- After detecting suspicious WMI activity in endpoint telemetry
- During incident response to identify attacker persistence mechanisms
- When Sysmon alerts trigger on Event IDs 19, 20, or 21
- During purple team exercises testing WMI-based persistence

## Prerequisites

- Sysmon v6.1+ deployed with WMI event logging enabled (Event IDs 19, 20, 21)
- Windows Security Event Log forwarding configured
- SIEM with Sysmon data ingested (Splunk, Elastic, Sentinel)
- PowerShell access for WMI enumeration on endpoints
- Sysinternals Autoruns for manual WMI subscription review

## Workflow

1. **Collect Telemetry**: Parse Sysmon Event IDs 19 (WmiEventFilter), 20 (WmiEventConsumer), 21 (WmiEventConsumerToFilter).
2. **Identify Suspicious Consumers**: Flag CommandLineEventConsumer and ActiveScriptEventConsumer types executing code.
3. **Analyze Event Filters**: Examine WQL queries in EventFilters for process start triggers or timer-based execution.
4. **Correlate Bindings**: Match FilterToConsumerBindings linking suspicious filters to consumers.
5. **Check Persistence Locations**: Query WMI namespaces root\subscription and root\default for active subscriptions.
6. **Validate Findings**: Cross-reference with known-good WMI subscriptions (SCCM, AV products).
7. **Document and Remediate**: Remove malicious subscriptions and update detection rules.

## Key Concepts

| Concept | Description |
|---------|-------------|
| Sysmon Event 19 | WmiEventFilter creation detected |
| Sysmon Event 20 | WmiEventConsumer creation detected |
| Sysmon Event 21 | WmiEventConsumerToFilter binding detected |
| T1546.003 | Event Triggered Execution: WMI Event Subscription |
| CommandLineEventConsumer | Executes system commands when filter triggers |
| ActiveScriptEventConsumer | Runs VBScript/JScript when filter triggers |

## Tools & Systems

| Tool | Purpose |
|------|---------|
| Sysmon | Windows event monitoring for WMI activity |
| WMI Explorer | GUI tool for browsing WMI namespaces |
| Autoruns | Sysinternals tool listing persistence mechanisms |
| PowerShell Get-WMIObject | Enumerate WMI event subscriptions |
| Splunk | SIEM analysis of Sysmon WMI events |
| Velociraptor | Endpoint WMI artifact collection |

## Output Format

```
Hunt ID: TH-WMI-[DATE]-[SEQ]
Technique: T1546.003
Host: [Hostname]
Event Type: [EventFilter|EventConsumer|Binding]
Consumer Type: [CommandLine|ActiveScript]
WQL Query: [Filter query text]
Command: [Executed command or script]
Risk Level: [Critical/High/Medium/Low]
Recommended Action: [Remove subscription, investigate lateral movement]
```
