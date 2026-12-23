---
name: "performing-network-traffic-analysis-with-tshark"
name_ar: "تحليل حركة الشبكة بـ tshark"
description: >-
  Automate network traffic analysis using tshark (Wireshark CLI) and pyshark to compute protocol distribution statistics, detect suspicious flows such as port scans and beaconing, extract IOCs (IPs, domains, URLs), and identify DNS tunneling patterns from PCAP files. Use when scripted or repeatable analysis of packet captures is needed rather than interactive inspection.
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
  - analysis
  - tshark
examples:
  - Use performing network traffic analysis with tshark for this task
  - Help me apply performing network traffic analysis with tshark to my current project
name_zh: "TShark 网络流量分析"
description_ar: "أتمت تحليل حركة الشبكة باستخدام tshark (Wireshark CLI) وpyshark لحساب إحصاءات توزيع البروتوكولات، واكتشاف التدفقات المشبوهة مثل فحوص المنافذ والمنارَات، واستخراج IOCs (عناوين IP والنطاقات وعناوين URL)، وتحديد أنماط أنفاق DNS من ملفات PCAP. استخدمه عندما يلزم تحليل مكتوب أو قابل للتكرار لالتقاطات الحزم بدلاً من الفحص التفاعلي."
description_zh: "用 tshark 和 pyshark 自动化分析 PCAP，统计协议分布，检测端口扫描、心跳等可疑流量，提取 IP、域名、URL 等 IOC，并识别 DNS 隧道模式，适合脚本化、可重复的抓包分析。"
examples_zh:
  - "写个 tshark 脚本统计这个 PCAP 的协议分布并标出端口扫描和 beaconing"
  - "用 pyshark 从抓包里批量提取 IP、域名和 URL 指标"
examples_ar:
  - "استخدم تحليل حركة الشبكة بـ tshark لهذه المهمة"
  - "ساعدني في تطبيق تحليل حركة الشبكة بـ tshark على مشروعي الحالي"
---

# Performing Network Traffic Analysis with TShark

## Overview

This skill automates packet capture analysis using tshark (Wireshark CLI) and pyshark (Python wrapper). It extracts protocol distribution statistics, identifies suspicious network flows (port scans, beaconing, data exfiltration), extracts IOCs (IPs, domains, URLs), and detects DNS tunneling patterns from PCAP files.


## When to Use

- When conducting security assessments that involve performing network traffic analysis with tshark
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- tshark (Wireshark CLI) installed and in PATH
- Python 3.8+ with pyshark library
- PCAP or PCAPNG capture file for analysis

## Steps

1. **Extract Protocol Statistics** — Generate protocol hierarchy and conversation statistics from the capture
2. **Identify Top Talkers** — Rank source/destination IPs by volume and connection count
3. **Detect Suspicious Flows** — Flag port scanning patterns, unusual port usage, and high-frequency connections
4. **Extract Network IOCs** — Pull unique IPs, domains from DNS queries, and URLs from HTTP traffic
5. **Analyze DNS Traffic** — Detect DNS tunneling via high-entropy subdomain queries and excessive TXT records
6. **Generate Analysis Report** — Produce structured report with flow summaries and threat indicators

## Expected Output

- JSON report with protocol statistics and top talkers
- Suspicious flow detections with severity ratings
- Extracted IOCs (IPs, domains, URLs)
- DNS anomaly analysis results
