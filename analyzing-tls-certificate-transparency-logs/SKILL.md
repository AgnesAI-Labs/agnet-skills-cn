---
name: "analyzing-tls-certificate-transparency-logs"
name_ar: "تحليل سجلات شفافية شهادات TLS"
description: >-
  'Queries Certificate Transparency logs via crt.sh and pycrtsh to detect phishing domains, unauthorized certificate issuance, and shadow IT. Monitors newly issued certificates for typosquatting and brand impersonation using Levenshtein distance. Use for proactive phishing domain detection and certificate monitoring. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - tls
  - certificate
  - transparency
  - logs
examples:
  - Use analyzing tls certificate transparency logs for this task
  - Help me apply analyzing tls certificate transparency logs to my current project
name_zh: "CT 日志仿冒域名查询"
description_ar: "يستعلم عن سجلات Certificate Transparency عبر crt.sh وpycrtsh لاكتشاف نطاقات التصيد وإصدار الشهادات غير المصرح به والظل الرقمي (shadow IT). يراقب الشهادات الصادرة حديثًا بحثًا عن typosquatting وانتحال العلامة التجارية باستخدام مسافة Levenshtein. يُستخدم للكشف الاستباقي عن نطاقات التصيد ومراقبة الشهادات."
description_zh: "通过 crt.sh 和 pycrtsh 查询证书透明度日志，结合 Levenshtein 编辑距离识别抢注域名和品牌仿冒，监测新签发证书中的钓鱼基础设施，用于主动发现钓鱼域名和证书监控。"
examples_zh:
  - "查 crt.sh 上最近签发的证书里有没有和我们的域名只差一两个字符的"
  - "用 pycrtsh 监控品牌仿冒证书，发现新签发就告诉我"
examples_ar:
  - "استخدم تحليل سجلات شفافية شهادات TLS لهذه المهمة"
  - "ساعدني في تطبيق تحليل سجلات شفافية شهادات TLS على مشروعي الحالي"
---

# Analyzing TLS Certificate Transparency Logs


## When to Use

- When investigating security incidents that require analyzing tls certificate transparency logs
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Query crt.sh Certificate Transparency database to find certificates issued for
domains similar to your organization's brand, detecting phishing infrastructure.

```python
from pycrtsh import Crtsh

c = Crtsh()
# Search for certificates matching a domain
certs = c.search("example.com")
for cert in certs:
    print(cert["id"], cert["name_value"])

# Get full certificate details
details = c.get(certs[0]["id"], type="id")
```

Key analysis steps:
1. Query crt.sh for all certificates matching your domain pattern
2. Identify certificates with typosquatting variations (Levenshtein distance)
3. Flag certificates from unexpected CAs
4. Monitor for wildcard certificates on suspicious subdomains
5. Cross-reference with known phishing infrastructure

## Examples

```python
from pycrtsh import Crtsh
c = Crtsh()
certs = c.search("%.example.com")
for cert in certs:
    print(f"Issuer: {cert.get('issuer_name')}, Domain: {cert.get('name_value')}")
```
