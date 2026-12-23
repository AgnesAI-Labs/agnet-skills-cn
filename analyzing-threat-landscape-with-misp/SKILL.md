---
name: "analyzing-threat-landscape-with-misp"
name_ar: "تحليل مشهد التهديدات بـ MISP"
description: >-
  Query a MISP (Malware Information Sharing Platform) instance via PyMISP to compute event statistics, IOC type breakdowns, threat actor galaxy clusters, and tag trends, and generate threat landscape reports with temporal trends. Use when asked to analyze threat intelligence data, summarize top threat actors or malware families, or produce a CTI landscape report from MISP events.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - threat
  - landscape
  - misp
examples:
  - Use analyzing threat landscape with misp for this task
  - Help me apply analyzing threat landscape with misp to my current project
name_zh: "MISP 威胁态势分析"
description_ar: "يستعلم عن مثيل MISP (Malware Information Sharing Platform) عبر PyMISP لحساب إحصاءات الأحداث وتوزيعات أنواع IOC وعناقيد مجرات جهات التهديد واتجاهات الوسوم، ويولّد تقارير مشهد التهديدات مع اتجاهات زمنية. يُستخدم عند طلب تحليل بيانات استخبارات التهديد أو تلخيص أبرز جهات التهديد أو عائلات البرمجيات الخبيثة أو إنتاج تقرير مشهد CTI من أحداث MISP."
description_zh: "通过 PyMISP 查询 MISP 实例，统计事件数量、IOC 类型分布、威胁组织 galaxy 聚类和标签趋势，并生成带时间趋势的威胁态势报告，适合总结主要威胁组织或恶意家族。"
examples_zh:
  - "用 PyMISP 拉一下最近三个月的事件，统计主要威胁组织和恶意家族排名"
  - "基于 MISP 数据生成一份带时间趋势的威胁态势报告"
examples_ar:
  - "استخدم تحليل مشهد التهديدات بـ MISP لهذه المهمة"
  - "ساعدني في تطبيق تحليل مشهد التهديدات بـ MISP على مشروعي الحالي"
---


# Analyzing Threat Landscape with MISP


## When to Use

- When investigating security incidents that require analyzing threat landscape with misp
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with threat intelligence concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

1. Install dependencies: `pip install pymisp`
2. Configure MISP URL and API key.
3. Run the agent to generate threat landscape analysis:
   - Pull event statistics by threat level and date range
   - Analyze attribute type distributions (IP, domain, hash, URL)
   - Identify top MITRE ATT&CK techniques from event tags
   - Track threat actor activity via galaxy clusters
   - Generate temporal trend analysis of IOC submissions

```bash
python scripts/agent.py --misp-url https://misp.local --api-key YOUR_KEY --days 90 --output landscape_report.json
```

## Examples

### Threat Landscape Summary
```
Period: Last 90 days
Events analyzed: 1,247
Top threat level: High (43%)
Top attribute type: ip-dst (31%), domain (22%), sha256 (18%)
Top MITRE technique: T1566 Phishing (89 events)
Top threat actor: APT28 (34 events)
```
