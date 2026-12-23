---
name: "implementing-network-traffic-baselining"
name_ar: "وضع خط أساس لحركة الشبكة"
description: >-
  Builds network traffic baselines from NetFlow/IPFIX CSV or JSON exports using Python pandas, computing hourly/daily volume distributions, per-host and protocol/port statistics, and top-talker profiles, then flags outliers via z-score and IQR anomaly detection. Use when a SOC analyst needs to establish normal traffic patterns and surface deviations such as data exfiltration spikes, beaconing, or unusual port usage from historical flow data.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - network
  - traffic
  - baselining
examples:
  - Use implementing network traffic baselining for this task
  - Help me apply implementing network traffic baselining to my current project
name_zh: "网络流量基线分析"
description_ar: "يبني خطوط أساس لحركة الشبكة من تصديرات NetFlow/IPFIX بصيغة CSV أو JSON باستخدام Python pandas، ويحسب توزيعات الحجم الساعية/اليومية، وإحصاءات كل مضيف والبروتوكول/المنفذ، وملفات أكثر المتحدثين، ثم يشير إلى القيم الشاذة عبر كشف z-score وIQR. يُستخدم عندما يحتاج محلل SOC إلى إنشاء أنماط حركة طبيعية وإظهار الانحرافات مثل ارتفاعات تسريب البيانات أو الإشارات الدورية أو استخدام المنافذ غير المعتاد من بيانات التدفق التاريخية."
description_zh: "用 Python pandas 从 NetFlow/IPFIX 的 CSV 或 JSON 导出数据构建流量基线，计算小时与日级流量分布、按主机和协议端口统计、识别 top talker，并用 z-score 和 IQR 标记异常，发现数据外泄尖峰、心跳或异常端口。"
examples_zh:
  - "拿这三个月的 NetFlow 数据建立基线，并用 z-score 找出流量异常的主机"
  - "分析导出的 IPFIX JSON，按协议和端口统计并找出异常的端口访问"
examples_ar:
  - "استخدم وضع خط أساس لحركة الشبكة لهذه المهمة"
  - "ساعدني في تطبيق وضع خط أساس لحركة الشبكة على مشروعي الحالي"
---

# Implementing Network Traffic Baselining

## Overview

Network traffic baselining establishes normal communication patterns by analyzing historical NetFlow/IPFIX data to create statistical profiles of expected behavior. This skill uses Python pandas to compute hourly and daily traffic distributions, per-host byte/packet counts, protocol ratios, and top-N talker profiles. Anomalies are detected using z-score thresholds and IQR (interquartile range) outlier methods, enabling SOC analysts to identify deviations such as data exfiltration spikes, beaconing patterns, and unusual port usage.


## When to Use

- When deploying or configuring implementing network traffic baselining capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- NetFlow v5/v9 or IPFIX flow data exported as CSV or JSON
- Python 3.8+ with pandas and numpy libraries
- Historical flow data (minimum 7 days recommended for baseline)

## Steps

1. Ingest NetFlow/IPFIX records from CSV or JSON exports
2. Compute hourly and daily traffic volume distributions (bytes, packets, flows)
3. Build per-source-IP baseline profiles with mean, median, standard deviation
4. Calculate protocol and port distribution baselines
5. Apply z-score anomaly detection to identify statistical outliers
6. Flag flows exceeding IQR-based thresholds as potential anomalies
7. Generate baseline report with anomaly alerts

## Expected Output

JSON report containing traffic baselines (hourly/daily profiles), per-host statistics, detected anomalies with z-scores, and top talker rankings with deviation indicators.
