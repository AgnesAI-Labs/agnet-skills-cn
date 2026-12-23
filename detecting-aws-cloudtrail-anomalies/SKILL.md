---
name: "detecting-aws-cloudtrail-anomalies"
name_ar: "كشف شذوذ AWS CloudTrail"
description: >-
  Detect unusual API call patterns in AWS CloudTrail logs using boto3, statistical baselining, and behavioral analysis to identify credential compromise, privilege escalation, and unauthorized resource access.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - aws
  - cloudtrail
  - anomalies
examples:
  - Use detecting aws cloudtrail anomalies for this task
  - Help me apply detecting aws cloudtrail anomalies to my current project
name_zh: "AWS CloudTrail 异常检测"
description_ar: "اكتشف أنماط استدعاء API غير المعتادة في سجلات AWS CloudTrail باستخدام boto3 وخطوط الأساس الإحصائية والتحليل السلوكي لتحديد اختراق بيانات الاعتماد وتصعيد الامتيازات والوصول غير المصرح به إلى الموارد."
description_zh: "使用 boto3 查询 AWS CloudTrail 日志，通过统计基线和行为分析识别异常 API 调用模式，发现凭证泄露、权限提升和未授权资源访问。"
examples_zh:
  - "用 boto3 拉取最近的 CloudTrail 事件，建立调用基线并找出异常的 API 调用"
  - "帮我查 CloudTrail 里有没有新出现的 event source 或异常地域的 API 调用"
examples_ar:
  - "استخدم كشف شذوذ AWS CloudTrail لهذه المهمة"
  - "ساعدني في تطبيق كشف شذوذ AWS CloudTrail على مشروعي الحالي"
---
# Detecting AWS CloudTrail Anomalies

## Overview

AWS CloudTrail records API calls across AWS services. This skill covers querying CloudTrail events with boto3's `lookup_events` API, building statistical baselines of normal API activity, detecting anomalies such as unusual event sources, geographic anomalies, high-frequency API calls, and first-time API usage patterns that indicate compromised credentials or insider threats.


## When to Use

- When investigating security incidents that require detecting aws cloudtrail anomalies
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Python 3.9+ with `boto3` library
- AWS credentials with CloudTrail read permissions (cloudtrail:LookupEvents)
- Understanding of AWS IAM and common API patterns
- CloudTrail enabled in target AWS account (management events at minimum)

## Steps

### Step 1: Query CloudTrail Events
Use boto3 CloudTrail client's lookup_events to retrieve recent API activity with pagination.

### Step 2: Build Activity Baseline
Aggregate events by user, source IP, event source, and event name to establish normal behavior patterns.

### Step 3: Detect Anomalies
Flag unusual patterns: new event sources per user, first-time API calls, geographic IP changes, high error rates, and sensitive API usage (IAM, KMS, S3 policy changes).

### Step 4: Generate Detection Report
Produce a JSON report with anomaly scores, top suspicious users, and recommended investigation actions.

## Expected Output

JSON report with event statistics, baseline deviations, anomalous users/IPs, sensitive API calls, and error rate analysis.
