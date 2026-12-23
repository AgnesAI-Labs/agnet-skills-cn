---
name: "performing-dns-tunneling-detection"
name_ar: "كشف أنفاق DNS"
description: >-
  'Detects DNS tunneling by computing Shannon entropy of DNS query names, analyzing query length distributions, inspecting TXT record payloads, and identifying high subdomain cardinality. Uses scapy for packet capture analysis and statistical methods to distinguish legitimate DNS from covert channels. Use when hunting for data exfiltration. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - dns
  - tunneling
  - detection
examples:
  - Use performing dns tunneling detection for this task
  - Help me apply performing dns tunneling detection to my current project
name_zh: "DNS 隧道检测"
description_ar: "يكشف أنفاق DNS بحساب إنتروبيا Shannon لأسماء استعلامات DNS، وتحليل توزيعات طول الاستعلام، وفحص حمولات سجلات TXT، وتحديد كثافة النطاقات الفرعية العالية. يستخدم scapy لتحليل التقاط الحزم والأساليب الإحصائية لتمييز DNS الشرعي من القنوات السرية. استخدمه عند البحث عن تسريب البيانات."
description_zh: "通过计算 DNS 查询名的香农熵、分析查询长度分布、检查 TXT 记录载荷和子域基数，使用 scapy 做抓包分析与统计判定，从正常解析流量中识别隐蔽的 DNS 隧道外带通道。"
examples_zh:
  - "这段 DNS 抓包里子域名字符串很怪，帮我跑一遍熵值分析看看是不是隧道"
  - "用 scapy 写个检测脚本，从 PCAP 中识别 DNS 隧道外带行为的指标"
examples_ar:
  - "استخدم كشف أنفاق DNS لهذه المهمة"
  - "ساعدني في تطبيق كشف أنفاق DNS على مشروعي الحالي"
---

# Performing DNS Tunneling Detection


## When to Use

- When conducting security assessments that involve performing dns tunneling detection
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Analyze DNS traffic for indicators of DNS tunneling using entropy analysis and
statistical methods on query name characteristics.

```python
import math
from collections import Counter

def shannon_entropy(data):
    if not data:
        return 0
    counter = Counter(data)
    length = len(data)
    return -sum((c/length) * math.log2(c/length) for c in counter.values())

# Legitimate domain: low entropy (~3.0-3.5)
print(shannon_entropy("www.google.com"))
# DNS tunnel: high entropy (~4.0-5.0)
print(shannon_entropy("aGVsbG8gd29ybGQ.tunnel.example.com"))
```

Key detection indicators:
1. High Shannon entropy in query names (> 3.5 for subdomain labels)
2. Unusually long query names (> 50 characters)
3. High volume of TXT record requests to a single domain
4. High unique subdomain count per parent domain
5. Non-standard character distribution in labels

## Examples

```python
from scapy.all import rdpcap, DNS, DNSQR
packets = rdpcap("dns_traffic.pcap")
for pkt in packets:
    if pkt.haslayer(DNSQR):
        query = pkt[DNSQR].qname.decode()
        entropy = shannon_entropy(query)
        if entropy > 4.0:
            print(f"Suspicious: {query} (entropy={entropy:.2f})")
```
