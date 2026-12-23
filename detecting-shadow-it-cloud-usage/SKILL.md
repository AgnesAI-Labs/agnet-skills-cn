---
name: "detecting-shadow-it-cloud-usage"
name_ar: "كشف استخدام Shadow IT السحابي"
description: >-
  Detect unauthorized SaaS and cloud service usage (shadow IT) by parsing proxy access logs, DNS query logs, and firewall/netflow data with Python pandas to aggregate traffic by domain, classify domains against known SaaS categories, and score risk by data volume and user count. Use when auditing an organization for unsanctioned cloud/SaaS usage or generating a shadow IT discovery report with remediation recommendations.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - shadow
  - it
  - cloud
  - usage
examples:
  - Use detecting shadow it cloud usage for this task
  - Help me apply detecting shadow it cloud usage to my current project
name_zh: "影子 IT 云服务检测"
description_ar: "اكتشف استخدام SaaS والخدمات السحابية غير المصرح به (shadow IT) بتحليل سجلات وصول البروكسي، وسجلات استعلام DNS، وبيانات الجدار الناري/netflow بـ Python pandas لتجميع الحركة حسب النطاق، وتصنيف النطاقات مقابل فئات SaaS المعروفة، وتقييم المخاطر بحسب حجم البيانات وعدد المستخدمين. استخدمها عند تدقيق مؤسسة بحثًا عن استخدام سحابي/SaaS غير مصرح به أو إنتاج تقرير اكتشاف shadow IT مع توصيات معالجة."
description_zh: "用 Python pandas 解析代理访问日志、DNS 查询日志和防火墙/NetFlow 数据，按域名聚合流量并对照已知 SaaS 类别分类，按数据量和用户数评分，发现未授权的 SaaS 与云服务使用。"
examples_zh:
  - "分析代理和 DNS 日志，找出员工私自使用的未授权 SaaS 服务"
  - "按域名聚合流量并给高风险影子 IT 应用生成清理建议报告"
examples_ar:
  - "استخدم كشف استخدام Shadow IT السحابي لهذه المهمة"
  - "ساعدني في تطبيق كشف استخدام Shadow IT السحابي على مشروعي الحالي"
---

# Detecting Shadow IT Cloud Usage

## Overview

Shadow IT refers to unauthorized SaaS applications and cloud services used without IT approval. This skill analyzes proxy logs, DNS query logs, and firewall/netflow data to identify unauthorized cloud service usage, classify discovered domains against known SaaS categories, measure data transfer volumes, and flag high-risk services based on security posture and compliance requirements.


## When to Use

- When investigating security incidents that require detecting shadow it cloud usage
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Python 3.9+ with `pandas`, `tldextract`
- Proxy logs (Squid, Zscaler, or Palo Alto format) or DNS query logs
- SaaS application catalog/blocklist for classification
- Network firewall logs with FQDN resolution (optional)

## Steps

1. Parse proxy access logs and extract destination domains with traffic volumes
2. Parse DNS query logs to identify resolved cloud service domains
3. Aggregate traffic by domain using pandas — total bytes, request counts, unique users
4. Classify domains against known SaaS categories (storage, email, dev tools, AI)
5. Flag unauthorized services not on the approved application list
6. Calculate risk scores based on data volume, user count, and service category
7. Generate shadow IT discovery report with remediation recommendations

## Expected Output

- JSON report listing discovered cloud services with traffic volumes, user counts, risk scores, and approval status
- Top unauthorized services ranked by data exfiltration risk
