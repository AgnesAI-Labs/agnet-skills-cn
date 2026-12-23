---
name: "analyzing-network-packets-with-scapy"
name_ar: "تحليل حزم الشبكة بـ Scapy"
description: >-
  Use Scapy to craft, send, sniff, and dissect TCP/UDP/ICMP/DNS packets, analyze pcap files, implement SYN scans, and detect anomalous traffic such as fragmented or malformed packets. Use when performing authorized network reconnaissance, protocol-level forensic analysis, or building traffic anomaly detection during security testing.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - network
  - packets
  - scapy
examples:
  - Use analyzing network packets with scapy for this task
  - Help me apply analyzing network packets with scapy to my current project
name_zh: "Scapy 数据包分析与构造"
description_ar: "يستخدم Scapy لإنشاء حزم TCP/UDP/ICMP/DNS وإرسالها والتقاطها وتحليلها، وتحليل ملفات pcap، وتنفيذ فحوصات SYN، واكتشاف الحركة الشاذة مثل الحزم المجزأة أو المشوهة. يُستخدم عند إجراء استطلاع شبكي مصرح به، أو تحليل جنائي على مستوى البروتوكول، أو بناء كشف شذوذ الحركة أثناء اختبار الأمن."
description_zh: "用 Scapy 构造、发送、嗅探和解析 TCP/UDP/ICMP/DNS 数据包，分析 pcap 文件、实现 SYN 扫描，并检测异常分片或畸形报文等异常流量；适用于授权的网络侦察、协议级取证或流量异常检测。"
examples_zh:
  - "用 Scapy 读这个 pcap，提取所有 DNS 查询和异常的畸形 TCP 包"
  - "帮我写段 Scapy 脚本做 SYN 扫描并抓回响应判断开放端口"
examples_ar:
  - "استخدم تحليل حزم الشبكة بـ Scapy لهذه المهمة"
  - "ساعدني في تطبيق تحليل حزم الشبكة بـ Scapy على مشروعي الحالي"
---

# Analyzing Network Packets with Scapy

## Overview

Scapy is a Python packet manipulation library that enables crafting, sending, sniffing, and dissecting network packets at granular protocol layers. This skill covers using Scapy for security-relevant tasks including TCP/UDP/ICMP packet crafting, pcap file analysis, protocol field extraction, SYN scan implementation, DNS query analysis, and detecting anomalous traffic patterns such as unusually fragmented packets or malformed headers.


## When to Use

- When investigating security incidents that require analyzing network packets with scapy
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Python 3.8+ with `scapy` library installed (`pip install scapy`)
- Root/administrator privileges for raw socket operations (sniffing, sending)
- Npcap (Windows) or libpcap (Linux) for packet capture
- Authorization to perform packet operations on target network

## Steps

1. Read and parse pcap/pcapng files with `rdpcap()` for offline analysis
2. Extract protocol layers (IP, TCP, UDP, DNS, HTTP) and field values
3. Compute traffic statistics: top talkers, protocol distribution, port frequency
4. Detect SYN flood patterns by analyzing TCP flag ratios
5. Identify DNS exfiltration indicators via query length and entropy analysis
6. Craft custom probe packets for authorized network testing
7. Export findings as structured JSON report

## Expected Output

JSON report containing packet statistics, protocol distribution, top source/destination IPs, detected anomalies (SYN floods, DNS tunneling indicators, fragmentation attacks), and per-flow summaries.
