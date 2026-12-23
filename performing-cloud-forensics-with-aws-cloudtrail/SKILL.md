---
name: "performing-cloud-forensics-with-aws-cloudtrail"
name_ar: "الأدلة الجنائية بـ AWS CloudTrail"
description: >-
  Investigate AWS account compromise by querying CloudTrail with boto3's LookupEvents or AWS Athena SQL over S3-delivered logs, filtering on suspicious user agents, source IPs, and event names to reconstruct an attacker timeline. Use when tracing unauthorized API calls, S3 data exfiltration, IAM privilege escalation, or credential exposure, and building a forensic report of findings and remediation steps.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - cloud
  - forensics
  - aws
  - cloudtrail
examples:
  - Use performing cloud forensics with aws cloudtrail for this task
  - Help me apply performing cloud forensics with aws cloudtrail to my current project
name_zh: "AWS CloudTrail 取证分析"
description_ar: "حقّق في اختبار حساب AWS بالاستعلام عن CloudTrail عبر LookupEvents في boto3 أو AWS Athena SQL على سجلات مُسلّمة إلى S3، مع تصفية وكلاء المستخدم وعناوين IP المصدر وأسماء الأحداث المشبوهة لإعادة بناء الخط الزمني للمهاجم. استخدمه عند تتبع استدعاءات API غير المصرّح بها، أو تسريب بيانات S3، أو تصعيد صلاحيات IAM، أو تعرّض بيانات الاعتماد، وبناء تقرير جنائي بالنتائج وخطوات المعالجة."
description_zh: "用 boto3 的 LookupEvents 或基于 S3 日志的 Athena SQL 调查 AWS 账号失陷，按可疑 user agent、源 IP 和事件名称过滤 CloudTrail，还原攻击时间线，追踪未授权 API 调用、S3 数据外传、IAM 提权和凭据泄露。"
examples_zh:
  - "用 boto3 查询 CloudTrail 日志，按可疑 IP 过滤出这次 AWS 账号失陷的事件时间线"
  - "用 Athena 查询 S3 里的 CloudTrail 日志，排查 IAM 提权和 S3 数据外传"
examples_ar:
  - "استخدم الأدلة الجنائية بـ AWS CloudTrail لهذه المهمة"
  - "ساعدني في تطبيق الأدلة الجنائية بـ AWS CloudTrail على مشروعي الحالي"
---

# Performing Cloud Forensics with AWS CloudTrail

## When to Use

- When investigating suspected AWS account compromise
- After detecting unauthorized API calls or credential exposure
- During incident response involving cloud infrastructure
- When analyzing S3 data exfiltration or IAM privilege escalation
- For post-incident forensic timeline reconstruction

## Prerequisites

- AWS account with CloudTrail enabled (management and data events)
- IAM permissions for cloudtrail:LookupEvents, s3:GetObject, athena:StartQueryExecution
- boto3 Python SDK installed
- CloudTrail logs delivered to S3 with optional Athena table configured
- AWS CLI configured with appropriate credentials

## Workflow

1. **Scope Investigation**: Identify timeframe, affected accounts, and compromised credentials.
2. **Query CloudTrail**: Use boto3 lookup_events or Athena to retrieve relevant API events.
3. **Filter by Indicators**: Search for suspicious user agents, source IPs, and event names.
4. **Reconstruct Timeline**: Build chronological sequence of attacker actions from API calls.
5. **Analyze Access Patterns**: Identify data access, IAM changes, and resource modifications.
6. **Identify Persistence**: Check for new IAM users, access keys, roles, or Lambda functions.
7. **Generate Report**: Produce forensic timeline with findings and remediation steps.

## Key Concepts

| Concept | Description |
|---------|-------------|
| LookupEvents | CloudTrail API to query management events (last 90 days) |
| Athena Queries | SQL queries against CloudTrail logs in S3 for historical analysis |
| User Agent Analysis | Identify tool signatures (AWS CLI, SDK, console, custom) |
| AccessKeyId | Track activity by specific IAM access key |
| EventName | AWS API action name (e.g., GetObject, CreateUser, AssumeRole) |
| sourceIPAddress | Origin IP of API call for geolocation analysis |

## Tools & Systems

| Tool | Purpose |
|------|---------|
| boto3 CloudTrail client | Programmatic CloudTrail event lookup |
| AWS Athena | SQL-based analysis of CloudTrail S3 logs |
| AWS CLI | Command-line CloudTrail queries |
| jq | JSON processing for CloudTrail event parsing |
| CloudTrail Lake | Advanced event data store with SQL query support |

## Output Format

```
Forensic Report: AWS-IR-[DATE]-[SEQ]
Account: [AWS Account ID]
Timeframe: [Start] to [End]
Compromised Credentials: [Access Key IDs]
Suspicious Events: [Count]
Source IPs: [List of attacker IPs]
Actions Taken: [API calls by attacker]
Data Accessed: [S3 objects, secrets, etc.]
Persistence Mechanisms: [New users, keys, roles]
```
