---
name: "analyzing-network-flow-data-with-netflow"
name_ar: "تحليل بيانات NetFlow"
description: >-
  Parse NetFlow v9 and IPFIX records to detect volumetric anomalies, port scanning, data exfiltration, and C2 beaconing patterns. Uses the Python netflow library to decode flow records, builds traffic baselines, and applies statistical analysis to identify flows with abnormal byte counts, connection durations, and periodic timing patterns.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - network
  - flow
  - data
  - netflow
examples:
  - Use analyzing network flow data with netflow for this task
  - Help me apply analyzing network flow data with netflow to my current project
name_zh: "NetFlow 流量数据分析"
description_ar: "يحلل سجلات NetFlow v9 وIPFIX لاكتشاف الشذوذات الحجمية ومسح المنافذ وتسريب البيانات وأنماط نبضات C2. يستخدم مكتبة Python netflow لفك سجلات التدفق، ويبني خطوط أساس للحركة، ويطبق تحليلًا إحصائيًا لتحديد التدفقات ذات أحجام البايتات غير الطبيعية ومدد الاتصال وأنماط التوقيت الدورية."
description_zh: "解析 NetFlow v9 和 IPFIX 流记录，用 Python netflow 库解码并建立流量基线，通过统计分析识别异常字节数、连接时长和周期性时间模式，检测端口扫描、数据外泄和 C2 beacon 回连。"
examples_zh:
  - "分析这批 NetFlow 记录，找出周期性回连的 C2 beaconing 和端口扫描"
  - "用净流量数据建个基线，找出字节数和连接时长异常的流"
examples_ar:
  - "استخدم تحليل بيانات NetFlow لهذه المهمة"
  - "ساعدني في تطبيق تحليل بيانات NetFlow على مشروعي الحالي"
---


# Analyzing Network Flow Data with Netflow


## When to Use

- When investigating security incidents that require analyzing network flow data with netflow
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with network security concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

1. Install dependencies: `pip install netflow`
2. Collect NetFlow/IPFIX data from routers or use the built-in collector: `python -m netflow.collector -p 9995`
3. Parse captured flow data using `netflow.parse_packet()`.
4. Analyze flows for:
   - Port scanning: single source to many destinations on same port
   - Data exfiltration: high byte-count outbound flows to unusual destinations
   - C2 beaconing: periodic connections with consistent intervals
   - Volumetric anomalies: traffic spikes beyond baseline thresholds
5. Generate a prioritized findings report.

```bash
python scripts/agent.py --flow-file captured_flows.json --output netflow_report.json
```

## Examples

### Parse NetFlow v9 Packet
```python
import netflow
data, _ = netflow.parse_packet(raw_bytes, templates={})
for flow in data.flows:
    print(flow.IPV4_SRC_ADDR, flow.IPV4_DST_ADDR, flow.IN_BYTES)
```
