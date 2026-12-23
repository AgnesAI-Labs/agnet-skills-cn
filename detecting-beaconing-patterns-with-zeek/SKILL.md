---
name: "detecting-beaconing-patterns-with-zeek"
name_ar: "كشف أنماط المنارة بـ Zeek"
description: >-
  'Performs statistical analysis of Zeek conn.log connection intervals to detect C2 beaconing patterns. Uses the ZAT library to load Zeek logs into Pandas DataFrames, calculates inter-arrival time standard deviation, and flags periodic connections with low jitter. Use when hunting for command-and-control callbacks in network data. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - beaconing
  - patterns
  - zeek
examples:
  - Use detecting beaconing patterns with zeek for this task
  - Help me apply detecting beaconing patterns with zeek to my current project
name_zh: "Zeek 信标通信检测"
description_ar: "يجري تحليلًا إحصائيًا لفترات اتصال Zeek conn.log لكشف أنماط منارة C2. يستخدم مكتبة ZAT لتحميل سجلات Zeek في DataFrames في Pandas، ويحسب الانحراف المعياري لزمن الوصول البيني، ويشير إلى الاتصالات الدورية ذات التذبذب المنخفض. استخدمها عند البحث عن نداءات استجابة C2 في بيانات الشبكة."
description_zh: "用 ZAT 把 Zeek conn.log 加载到 Pandas，统计连接间隔并计算到达时间标准差，标记低抖动、周期性的外连，从而发现 C2 信标回连模式。"
examples_zh:
  - "用 Zeek conn.log 找出内网主机周期性回连 C2 的信标通信"
  - "分析这份网络连接日志里抖动很低的定时外连"
examples_ar:
  - "استخدم كشف أنماط المنارة بـ Zeek لهذه المهمة"
  - "ساعدني في تطبيق كشف أنماط المنارة بـ Zeek على مشروعي الحالي"
---

# Detecting Beaconing Patterns with Zeek


## When to Use

- When investigating security incidents that require detecting beaconing patterns with zeek
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Load Zeek conn.log data using ZAT (Zeek Analysis Tools), group connections by
source/destination pairs, and compute timing statistics to identify beaconing.

```python
from zat.log_to_dataframe import LogToDataFrame
import numpy as np

log_to_df = LogToDataFrame()
conn_df = log_to_df.create_dataframe('/path/to/conn.log')

# Group by src/dst pair and calculate inter-arrival time
for (src, dst), group in conn_df.groupby(['id.orig_h', 'id.resp_h']):
    times = group['ts'].sort_values()
    intervals = times.diff().dt.total_seconds().dropna()
    if len(intervals) > 10:
        std_dev = np.std(intervals)
        mean_interval = np.mean(intervals)
        # Low std_dev relative to mean = likely beaconing
```

Key analysis steps:
1. Parse Zeek conn.log into DataFrame with ZAT LogToDataFrame
2. Group connections by source IP and destination IP pairs
3. Calculate inter-arrival time intervals between consecutive connections
4. Compute standard deviation and coefficient of variation
5. Flag pairs with low coefficient of variation as potential beacons

## Examples

```python
from zat.log_to_dataframe import LogToDataFrame
log_to_df = LogToDataFrame()
df = log_to_df.create_dataframe('conn.log')
print(df[['id.orig_h', 'id.resp_h', 'ts', 'duration']].head())
```
