---
name: "hunting-for-cobalt-strike-beacons"
name_ar: "صيد إشارات Cobalt Strike"
description: >-
  Detect Cobalt Strike beacon command-and-control traffic using default TLS certificate signatures (serial 8BB00EE), JA3/JA3S/JARM fingerprints, HTTP malleable C2 profile pattern matching, and beacon jitter/interval analysis, built with Zeek network logs, Suricata IDS rules, and Python PCAP analysis. Use when hunting for Cobalt Strike beacon callbacks in network traffic or building detection rules for this C2 framework.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - cobalt
  - strike
  - beacons
examples:
  - Use hunting for cobalt strike beacons for this task
  - Help me apply hunting for cobalt strike beacons to my current project
name_zh: "Cobalt Strike Beacon 流量狩猎"
description_ar: "اكشف حركة القيادة والتحكم لإشارات Cobalt Strike باستخدام توقيعات شهادات TLS الافتراضية (التسلسل 8BB00EE) وبصمات JA3/JA3S/JARM ومطابقة أنماط ملف HTTP malleable C2 وتحليل اهتزاز/فاصل الإشارة، مبنيًا على سجلات شبكة Zeek وقواعد Suricata IDS وتحليل PCAP بـ Python. استخدمه عند صيد اتصالات إشارات Cobalt Strike في حركة الشبكة أو بناء قواعد كشف لإطار C2 هذا."
description_zh: "通过默认 TLS 证书序列号 8BB00EE、JA3/JA3S/JARM 指纹、HTTP 可塑 C2 配置特征匹配与心跳抖动间隔分析检测 Cobalt Strike Beacon，结合 Zeek 日志、Suricata 规则和 Python PCAP 分析构建检测。"
examples_zh:
  - "分析这份 PCAP，用 JA3/JA3S 和默认证书序列号找 Cobalt Strike beacon 回连"
  - "用 Zeek 日志加 Suricata 规则搭一套 Cobalt Strike 检测，覆盖 malleable C2 配置特征"
examples_ar:
  - "استخدم صيد إشارات Cobalt Strike لهذه المهمة"
  - "ساعدني في تطبيق صيد إشارات Cobalt Strike على مشروعي الحالي"
---

# Hunting for Cobalt Strike Beacons

## Overview

Cobalt Strike is the most prevalent command-and-control framework used by both red teams and threat actors. Beacon, its primary payload, communicates with team servers using configurable HTTP/HTTPS/DNS profiles that can mimic legitimate traffic. However, default configurations and behavioral patterns remain detectable through TLS certificate analysis (default serial 8BB00EE), JA3/JA3S fingerprinting, beacon interval jitter analysis, and HTTP malleable profile pattern matching. This skill covers building detection capabilities using Zeek network logs, Suricata IDS rules, and Python-based PCAP analysis to identify beacon callbacks in network traffic.


## When to Use

- When investigating security incidents that require hunting for cobalt strike beacons
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Zeek 6.0+ with JA3 and HASSH packages installed
- Suricata 7.0+ with Emerging Threats ruleset
- Python 3.9+ with scapy and dpkt libraries
- Network traffic captures (PCAP) or live Zeek logs
- RITA (Real Intelligence Threat Analytics) for beacon scoring
- Threat intelligence feeds with known Cobalt Strike IOCs

## Steps

### Step 1: TLS Certificate Analysis
Detect default Cobalt Strike certificates using JA3S fingerprints, certificate serial numbers, and JARM fingerprints in Zeek ssl.log.

### Step 2: Beacon Interval Analysis
Analyze connection timing patterns to identify regular callback intervals with configurable jitter, characteristic of beacon behavior.

### Step 3: HTTP Profile Detection
Match HTTP request patterns (URI paths, headers, user-agents) against known malleable C2 profiles.

### Step 4: Correlate and Score
Combine multiple indicators (TLS + timing + HTTP profile) into a composite beacon confidence score.

## Expected Output

JSON report containing detected beacon candidates with confidence scores, TLS fingerprints, timing analysis, HTTP profile matches, and recommended response actions.
