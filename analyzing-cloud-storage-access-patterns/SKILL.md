---
name: "analyzing-cloud-storage-access-patterns"
name_ar: "تحليل أنماط وصول التخزين السحابي"
description: >-
  Detect abnormal access in AWS S3, GCS, and Azure Blob Storage by analyzing CloudTrail Data Events, GCS audit logs, and Azure Storage Analytics for after-hours bulk downloads, new-IP access, and API-call spikes (e.g. GetObject) via statistical baselines and time-series anomaly detection. Use when investigating suspected cloud data exfiltration or building related detection rules.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - cloud
  - storage
  - access
  - patterns
examples:
  - Use analyzing cloud storage access patterns for this task
  - Help me apply analyzing cloud storage access patterns to my current project
name_zh: "云存储异常访问分析"
description_ar: "يكتشف الوصول غير الطبيعي في AWS S3 وGCS وAzure Blob Storage بتحليل أحداث CloudTrail Data Events، وسجلات تدقيق GCS، وAzure Storage Analytics للتنزيلات الجماعية بعد ساعات العمل، والوصول من IP جديد، وارتفاعات استدعاءات API (مثل GetObject) عبر خطوط أساس إحصائية وكشف شذوذ في السلاسل الزمنية. يُستخدم عند التحقيق في اشتباه بتسريب بيانات سحابية أو بناء قواعد كشف ذات صلة."
description_zh: "分析 CloudTrail Data Events、GCS 审计日志和 Azure Storage Analytics，对 S3、GCS、Azure Blob 的访问建立统计基线与时间序列异常检测，识别非工作时段批量下载、新 IP 访问和 GetObject 调用激增；适合调查云数据外泄或编写检测规则。"
examples_zh:
  - "怀疑 S3 数据被拖走，帮我基于 CloudTrail 找非工作时段的批量 GetObject"
  - "分析 GCS 存储访问日志，检测有没有新 IP 的大量下载异常"
examples_ar:
  - "استخدم تحليل أنماط وصول التخزين السحابي لهذه المهمة"
  - "ساعدني في تطبيق تحليل أنماط وصول التخزين السحابي على مشروعي الحالي"
---


# Analyzing Cloud Storage Access Patterns


## When to Use

- When investigating security incidents that require analyzing cloud storage access patterns
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with cloud security concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

1. Install dependencies: `pip install boto3 requests`
2. Query CloudTrail for S3 Data Events using AWS CLI or boto3.
3. Build access baselines: hourly request volume, per-user object counts, source IP history.
4. Detect anomalies:
   - After-hours access (outside 8am-6pm local time)
   - Bulk downloads: >100 GetObject calls from single principal in 1 hour
   - New source IPs not seen in the prior 30 days
   - ListBucket enumeration spikes (reconnaissance indicator)
5. Generate prioritized findings report.

```bash
python scripts/agent.py --bucket my-sensitive-data --hours-back 24 --output s3_access_report.json
```

## Examples

### CloudTrail S3 Data Event
```json
{"eventName": "GetObject", "requestParameters": {"bucketName": "sensitive-data", "key": "financials/q4.xlsx"},
 "sourceIPAddress": "203.0.113.50", "userIdentity": {"arn": "arn:aws:iam::123456789012:user/analyst"}}
```
