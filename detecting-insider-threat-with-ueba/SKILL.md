---
name: "detecting-insider-threat-with-ueba"
name_ar: "كشف التهديد الداخلي بـ UEBA"
description: >-
  Implement User and Entity Behavior Analytics (UEBA) using Elasticsearch/OpenSearch to build behavioral baselines, calculate anomaly scores, perform peer group analysis, and alert on insider threat indicators such as data exfiltration, privilege abuse, and unauthorized access. Use when building or tuning a UEBA pipeline rather than a one-off manual hunt.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - insider
  - threat
  - ueba
examples:
  - Use detecting insider threat with ueba for this task
  - Help me apply detecting insider threat with ueba to my current project
name_zh: "基于 UEBA 的内部威胁检测"
description_ar: "نفّذ تحليلات سلوك المستخدم والكيانات (UEBA) باستخدام Elasticsearch/OpenSearch لبناء خطوط أساس سلوكية، وحساب درجات الشذوذ، وإجراء تحليل مجموعات الأقران، والتنبيه على مؤشرات التهديد الداخلي مثل تسريب البيانات وإساءة الامتيازات والوصول غير المصرح به. استخدمها عند بناء أو ضبط خط أنابيب UEBA بدل صيد يدوي لمرة واحدة."
description_zh: "使用 Elasticsearch/OpenSearch 搭建用户实体行为分析（UEBA）流水线，建立行为基线、计算异常分数、做同组人员对比，并对数据外泄、权限滥用和未授权访问等内部威胁指标告警。"
examples_zh:
  - "在 Elasticsearch 上搭一个 UEBA 流程，对异常访问行为自动打分告警"
  - "做同岗位人员的访问行为对比，找出偏离群体基线的账号"
examples_ar:
  - "استخدم كشف التهديد الداخلي بـ UEBA لهذه المهمة"
  - "ساعدني في تطبيق كشف التهديد الداخلي بـ UEBA على مشروعي الحالي"
---

# Detecting Insider Threat with UEBA

## Overview

User and Entity Behavior Analytics (UEBA) moves beyond static rule-based detection to model normal behavior for users, hosts, and applications, then flag statistically significant deviations that may indicate insider threats. Using Elasticsearch as the analytics backend, this skill covers building behavioral baselines from authentication logs, file access events, and network activity, computing risk scores using statistical deviation and peer group comparison, and correlating multiple low-confidence indicators into high-confidence insider threat alerts.


## When to Use

- When investigating security incidents that require detecting insider threat with ueba
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Elasticsearch 8.x or OpenSearch 2.x cluster with security audit data
- Log sources: Active Directory authentication, VPN, DLP, file server access, email
- Python 3.9+ with elasticsearch client library
- Baseline period of 30+ days of normal user activity data
- Defined peer groups based on department, role, or job function

## Steps

### Step 1: Ingest and Normalize Activity Logs
Configure log pipelines to ingest authentication, file access, email, and network logs into Elasticsearch with a unified user identity field.

### Step 2: Build Behavioral Baselines
Calculate per-user baselines for login times, data volume, application usage, and access patterns over a rolling 30-day window using Elasticsearch aggregations.

### Step 3: Calculate Anomaly Scores
Compare current activity against baselines using z-score deviation and peer group comparison to generate per-user risk scores.

### Step 4: Correlate and Alert
Combine multiple anomalous indicators (unusual hours + large downloads + new system access) into composite risk scores that trigger SOC investigation workflows.

## Expected Output

JSON report containing per-user risk scores, anomalous activity details, peer group deviations, and recommended investigation actions.
