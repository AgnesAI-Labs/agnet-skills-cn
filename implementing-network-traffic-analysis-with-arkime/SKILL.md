---
name: "implementing-network-traffic-analysis-with-arkime"
name_ar: "تحليل حركة الشبكة باستخدام Arkime"
description: >-
  Queries Arkime (formerly Moloch) full packet capture via its API to search sessions, download PCAPs, detect C2 beaconing through connection interval/jitter stats, spot DNS tunneling via query-length analysis, and flag known-bad TLS certificate issuers, using the bundled scripts/agent.py. Use when investigating suspicious network flows or doing full-packet-capture forensics against an Arkime deployment.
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
  - arkime
examples:
  - Use implementing network traffic analysis with arkime for this task
  - Help me apply implementing network traffic analysis with arkime to my current project
name_zh: "Arkime 流量分析"
description_ar: "يستعلم عن التقاط الحزم الكامل في Arkime (سابقًا Moloch) عبر API الخاص به للبحث عن الجلسات، وتنزيل ملفات PCAP، وكشف إشارات C2 عبر إحصاءات فواصل الاتصال/التذبذب، ورصد أنفاق DNS عبر تحليل طول الاستعلام، وتمييز جهات إصدار شهادات TLS المعروفة بأنها سيئة، باستخدام scripts/agent.py المرفق. يُستخدم عند التحقيق في تدفقات شبكة مشبوهة أو إجراء تحقيق جنائي بالتقاط حزم كامل على نشر Arkime."
description_zh: "通过 Arkime（原 Moloch）API 查询全流量抓包数据，检索会话、下载 PCAP，用连接间隔和抖动统计识别 C2 心跳，通过查询长度分析发现 DNS 隧道，并标记已知恶意的 TLS 证书签发者。"
examples_zh:
  - "用 Arkime API 查过去 24 小时到可疑域名的会话，并下载对应的 PCAP"
  - "帮我分析 Arkime 里这批会话的连接间隔和抖动，看有没有 C2 心跳特征"
examples_ar:
  - "استخدم تحليل حركة الشبكة باستخدام Arkime لهذه المهمة"
  - "ساعدني في تطبيق تحليل حركة الشبكة باستخدام Arkime على مشروعي الحالي"
---


# Implementing Network Traffic Analysis with Arkime


## When to Use

- When deploying or configuring implementing network traffic analysis with arkime capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Familiarity with network security concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

1. Install dependencies: `pip install requests`
2. Configure Arkime viewer URL and credentials.
3. Run the agent to query Arkime sessions and analyze traffic:
   - Search sessions by IP, port, protocol, or expression
   - Download PCAP data for forensic analysis
   - Detect C2 beaconing via connection interval analysis
   - Identify DNS tunneling through query length statistics
   - Flag connections to known-bad TLS certificate issuers

```bash
python scripts/agent.py --arkime-url https://arkime.local:8005 --user admin --password secret --output arkime_report.json
```

## Examples

### Beaconing Detection
```
Source: 10.1.2.50 -> 185.220.101.34:443
Sessions: 288 over 24 hours
Avg interval: 300s, Jitter: 4.2%
Verdict: HIGH confidence C2 beaconing (jitter < 5%)
```
