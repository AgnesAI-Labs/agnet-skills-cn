---
name: "analyzing-api-gateway-access-logs"
name_ar: "تحليل سجلات وصول بوابة API"
description: >-
  'Parses API Gateway access logs (AWS API Gateway, Kong, Nginx) to detect BOLA/IDOR attacks, rate limit bypass, credential scanning, and injection attempts. Uses pandas for statistical analysis of request patterns and anomaly detection. Use when investigating API abuse or building API-specific threat detection rules. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - api
  - gateway
  - access
  - logs
examples:
  - Use analyzing api gateway access logs for this task
  - Help me apply analyzing api gateway access logs to my current project
name_zh: "API 网关访问日志分析"
description_ar: "يحلل سجلات وصول API Gateway (AWS API Gateway، Kong، Nginx) لكشف هجمات BOLA/IDOR، وتجاوز حد المعدل، وفحص بيانات الاعتماد، ومحاولات الحقن. يستخدم pandas للتحليل الإحصائي لأنماط الطلبات وكشف الشذوذ. يُستخدم عند التحقيق في إساءة استخدام API أو بناء قواعد كشف تهديدات خاصة بـ API."
description_zh: "解析 AWS API Gateway、Kong 或 Nginx 的访问日志，用 pandas 统计请求模式并结合异常检测，发现 BOLA/IDOR 越权访问、限流绕过、凭据扫描和注入尝试；用于调查 API 滥用行为或编写 API 专用检测规则。"
examples_zh:
  - "分析这批 API 网关访问日志，找出同一用户越权遍历对象 ID 的请求"
  - "从 Kong 日志里检测有没有针对接口的凭据扫描和限流绕过"
examples_ar:
  - "استخدم تحليل سجلات وصول بوابة API لهذه المهمة"
  - "ساعدني في تطبيق تحليل سجلات وصول بوابة API على مشروعي الحالي"
---

# Analyzing API Gateway Access Logs


## When to Use

- When investigating security incidents that require analyzing api gateway access logs
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Parse API gateway access logs to identify attack patterns including broken object
level authorization (BOLA), excessive data exposure, and injection attempts.

```python
import pandas as pd

df = pd.read_json("api_gateway_logs.json", lines=True)
# Detect BOLA: same user accessing many different resource IDs
bola = df.groupby(["user_id", "endpoint"]).agg(
    unique_ids=("resource_id", "nunique")).reset_index()
suspicious = bola[bola["unique_ids"] > 50]
```

Key detection patterns:
1. BOLA/IDOR: sequential resource ID enumeration
2. Rate limit bypass via header manipulation
3. Credential scanning (401 surges from single source)
4. SQL/NoSQL injection in query parameters
5. Unusual HTTP methods (DELETE, PATCH) on read-only endpoints

## Examples

```python
# Detect 401 surges indicating credential scanning
auth_failures = df[df["status_code"] == 401]
scanner_ips = auth_failures.groupby("source_ip").size()
scanners = scanner_ips[scanner_ips > 100]
```
