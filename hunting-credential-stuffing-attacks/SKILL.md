---
name: "hunting-credential-stuffing-attacks"
name_ar: "صيد هجمات حشو بيانات الاعتماد"
description: >-
  'Detects credential stuffing attacks by analyzing authentication logs for login velocity anomalies, ASN diversity, password spray patterns, and geographic distribution of failed logins. Uses statistical analysis on Splunk or raw log data. Use when investigating account takeover campaigns or building detection rules for auth abuse. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - credential
  - stuffing
  - attacks
examples:
  - Use hunting credential stuffing attacks for this task
  - Help me apply hunting credential stuffing attacks to my current project
name_zh: "撞库攻击狩猎检测"
description_ar: "يكتشف هجمات حشو بيانات الاعتماد بتحليل سجلات المصادقة بحثًا عن شذوذ سرعة الدخول وتنوع ASN وأنماط رشّ كلمات المرور والتوزيع الجغرافي لعمليات الدخول الفاشلة. يستخدم التحليل الإحصائي على Splunk أو بيانات سجلات خام. استخدمه عند التحقيق في حملات الاستيلاء على الحسابات أو بناء قواعد كشف لإساءة استخدام المصادقة."
description_zh: "通过分析认证日志中的登录速率异常、ASN 多样性、密码喷洒模式与失败登录地理分布，统计识别撞库攻击（credential stuffing），用于账号接管调查或在 Splunk 等日志平台构建检测规则。"
examples_zh:
  - "分析这批登录日志里的登录频率和 ASN 分布，判断是不是撞库"
  - "给我写一个 Splunk 查询，检测同一 IP 段对多个账号的密码喷洒行为"
examples_ar:
  - "استخدم صيد هجمات حشو بيانات الاعتماد لهذه المهمة"
  - "ساعدني في تطبيق صيد هجمات حشو بيانات الاعتماد على مشروعي الحالي"
---

# Hunting Credential Stuffing Attacks


## When to Use

- When investigating security incidents that require hunting credential stuffing attacks
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Analyze authentication logs to detect credential stuffing by identifying patterns
of distributed login failures, high IP diversity, and suspicious ASN distribution.

```python
import pandas as pd
from collections import Counter

# Load auth logs
df = pd.read_csv("auth_logs.csv", parse_dates=["timestamp"])

# Credential stuffing indicator: many IPs trying few accounts
ip_per_account = df[df["status"] == "failed"].groupby("username")["source_ip"].nunique()
accounts_under_attack = ip_per_account[ip_per_account > 50]
```

Key detection indicators:
1. High unique source IPs per failed username
2. Low success rate across many accounts (< 1%)
3. ASN concentration from cloud/proxy providers
4. Geographic impossibility (same account, distant locations)
5. User-agent uniformity across distributed IPs

## Examples

```python
# Password spray: one password tried across many accounts
spray = df[df["status"] == "failed"].groupby(["source_ip", "password_hash"]).agg(
    accounts=("username", "nunique")).reset_index()
sprays = spray[spray["accounts"] > 10]
```
