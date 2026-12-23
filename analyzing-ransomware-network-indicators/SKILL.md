---
name: "analyzing-ransomware-network-indicators"
name_ar: "مؤشرات شبكة برامج الفدية"
description: >-
  Identify ransomware-related network indicators, including C2 beaconing patterns, TOR exit node connections, data exfiltration flows, and encryption key exchange, by analyzing Zeek conn.log and NetFlow data. Use when threat hunting for active ransomware network activity or investigating suspected pre-encryption exfiltration during incident response.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - ransomware
  - network
  - indicators
examples:
  - Use analyzing ransomware network indicators for this task
  - Help me apply analyzing ransomware network indicators to my current project
name_zh: "勒索软件网络指标分析"
description_ar: "يحدد مؤشرات الشبكة المرتبطة ببرامج الفدية، بما في ذلك أنماط نبضات C2 واتصالات عقد خروج TOR وتدفقات تسريب البيانات وتبادل مفاتيح التشفير، عبر تحليل Zeek conn.log وبيانات NetFlow. يُستخدم عند البحث عن نشاط شبكي نشط لبرامج الفدية أو التحقيق في اشتباه تسريب قبل التشفير أثناء الاستجابة للحوادث."
description_zh: "分析 Zeek conn.log 与 NetFlow 数据，识别勒索软件相关的网络指标，包括 C2 回连 beacon、TOR 出口节点连接、大规模外泄流量和加密密钥交换；适用于威胁狩猎或事件响应中排查加密前的数据外传。"
examples_zh:
  - "用 Zeek conn.log 找加密开始前有没有大流量外传到可疑地址"
  - "分析这批 NetFlow 里有没有连接 TOR 出口节点和周期性 C2 回连"
examples_ar:
  - "استخدم مؤشرات شبكة برامج الفدية لهذه المهمة"
  - "ساعدني في تطبيق مؤشرات شبكة برامج الفدية على مشروعي الحالي"
---

# Analyzing Ransomware Network Indicators

## Overview

Before and during ransomware execution, adversaries establish C2 channels, exfiltrate data, and download encryption keys. This skill analyzes Zeek conn.log and NetFlow data to detect beaconing patterns (regular-interval callbacks), connections to known TOR exit nodes, large outbound data transfers, and suspicious DNS activity associated with ransomware families.


## When to Use

- When investigating security incidents that require analyzing ransomware network indicators
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Zeek conn.log files or NetFlow CSV/JSON exports
- Python 3.8+ with standard library
- TOR exit node list (fetched from Tor Project or threat intel feeds)
- Optional: Known ransomware C2 IOC list

## Steps

1. **Parse Connection Logs** — Ingest Zeek conn.log (TSV) or NetFlow records into structured format
2. **Detect Beaconing Patterns** — Calculate connection interval statistics (mean, stddev, coefficient of variation) to identify periodic callbacks
3. **Check TOR Exit Node Connections** — Cross-reference destination IPs against current TOR exit node list
4. **Identify Data Exfiltration** — Flag connections with unusually high outbound byte ratios to external IPs
5. **Analyze DNS Patterns** — Detect DGA-like domain queries and high-entropy subdomains
6. **Score and Correlate** — Apply composite risk scoring across all indicator types
7. **Generate Report** — Produce structured report with timeline and MITRE ATT&CK mapping

## Expected Output

- JSON report with beaconing detections and interval statistics
- TOR exit node connection alerts
- Data exfiltration flow analysis
- Composite ransomware risk score with MITRE mapping (T1071, T1573, T1041)
