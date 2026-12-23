---
name: "detecting-insider-data-exfiltration-via-dlp"
name_ar: "كشف تسريب البيانات الداخلي عبر DLP"
description: >-
  'Detects insider data exfiltration by analyzing DLP policy violations, file access patterns, upload volume anomalies, and off-hours activity in endpoint and cloud logs. Uses pandas for behavioral analytics and statistical baselines. Use when investigating insider threats or building user behavior analytics for data loss prevention. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - insider
  - data
  - exfiltration
  - dlp
examples:
  - Use detecting insider data exfiltration via dlp for this task
  - Help me apply detecting insider data exfiltration via dlp to my current project
name_zh: "DLP 内部数据外泄检测"
description_ar: "يكشف تسريب البيانات الداخلي بتحليل انتهاكات سياسة DLP، وأنماط الوصول إلى الملفات، وشذوذ حجم الرفع، والنشاط خارج ساعات العمل في سجلات نقاط النهاية والسحابة. يستخدم pandas للتحليلات السلوكية وخطوط الأساس الإحصائية. استخدمها عند التحقيق في التهديدات الداخلية أو بناء تحليلات سلوك المستخدم لمنع فقدان البيانات."
description_zh: "结合终端和云日志中的 DLP 策略违规、文件访问模式、上传量异常和下班时段活动，使用 pandas 做行为分析与统计基线，识别内部人员的数据外泄行为。"
examples_zh:
  - "用 pandas 分析 DLP 告警，找出非工作时间大量上传文件的员工"
  - "建立部门文件访问基线，标记上传量异常偏高的账号"
examples_ar:
  - "استخدم كشف تسريب البيانات الداخلي عبر DLP لهذه المهمة"
  - "ساعدني في تطبيق كشف تسريب البيانات الداخلي عبر DLP على مشروعي الحالي"
---

# Detecting Insider Data Exfiltration via DLP


## When to Use

- When investigating security incidents that require detecting insider data exfiltration via dlp
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Analyze endpoint activity logs, cloud storage access, and email DLP events to detect
data exfiltration patterns using behavioral baselines and statistical anomaly detection.

```python
import pandas as pd

df = pd.read_csv("file_activity.csv", parse_dates=["timestamp"])
# Baseline: average daily upload volume per user
baseline = df.groupby(["user", df["timestamp"].dt.date])["bytes_transferred"].sum()
user_avg = baseline.groupby("user").mean()

# Alert on users exceeding 3x their baseline
today = df[df["timestamp"].dt.date == pd.Timestamp.today().date()]
today_totals = today.groupby("user")["bytes_transferred"].sum()
anomalies = today_totals[today_totals > user_avg * 3]
```

Key indicators:
1. Upload volume exceeding 3x daily baseline
2. Access to files outside normal scope
3. Bulk downloads before resignation
4. Off-hours file access patterns
5. USB/external device usage spikes

## Examples

```python
# Detect off-hours activity
df["hour"] = df["timestamp"].dt.hour
off_hours = df[(df["hour"] < 6) | (df["hour"] > 22)]
suspicious = off_hours.groupby("user").size().sort_values(ascending=False)
```
