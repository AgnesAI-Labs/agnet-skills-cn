---
name: "implementing-honeytokens-for-breach-detection"
name_ar: "تنفيذ honeytokens لكشف الاختراق"
description: >-
  'Deploys canary tokens and honeytokens (fake AWS credentials, DNS canaries, document beacons, database records) that trigger alerts when accessed by attackers. Uses the Canarytokens API and custom webhook integrations for breach detection. Use when building deception-based early warning systems for intrusion detection. '
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - honeytokens
  - breach
  - detection
examples:
  - Use implementing honeytokens for breach detection for this task
  - Help me apply implementing honeytokens for breach detection to my current project
name_zh: "蜜标入侵检测"
description_ar: "ينشر رموز canary وhoneytokens (بيانات اعتماد AWS مزيفة وcanaries DNS ومنارات المستندات وسجلات قواعد البيانات) التي تطلق تنبيهات عند وصول المهاجمين إليها. يستخدم Canarytokens API وتكاملات webhook مخصصة لكشف الاختراق. استخدمه عند بناء أنظمة إنذار مبكر قائمة على الخداع لكشف الاختراق."
description_zh: "部署虚假的 AWS 凭证、DNS 金丝雀、文档信标、数据库记录等蜜标，借助 Canarytokens API 和自定义 Webhook，一旦被攻击者触碰即触发告警，用于入侵行为的早期发现。"
examples_zh:
  - "用 Canarytokens API 生成假 AWS 凭证和文档信标，放到核心代码仓库和共享盘"
  - "怎么搭建蜜标告警的 Webhook，让触发事件自动进入我们的工单系统？"
examples_ar:
  - "استخدم تنفيذ honeytokens لكشف الاختراق لهذه المهمة"
  - "ساعدني في تطبيق تنفيذ honeytokens لكشف الاختراق على مشروعي الحالي"
---

# Implementing Honeytokens for Breach Detection


## When to Use

- When deploying or configuring implementing honeytokens for breach detection capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

Deploy honeytokens across critical systems to detect unauthorized access. Each token
type alerts via webhook when triggered by an attacker.

```python
import requests

# Create a DNS canary token via Canarytokens
resp = requests.post("https://canarytokens.org/generate", data={
    "type": "dns",
    "email": "soc@company.com",
    "memo": "Production DB server honeytoken",
})
token = resp.json()
print(f"DNS token: {token['hostname']}")
```

Token types to deploy:
1. AWS credential files (~/.aws/credentials) with canary keys
2. DNS tokens embedded in configuration files
3. Document beacons (Word/PDF) in sensitive file shares
4. Database honeytoken records in user tables
5. Web bugs in internal wiki/documentation pages

## Examples

```python
# Generate a fake AWS credentials file with canary token
aws_creds = f"[default]\naws_access_key_id = {canary_key_id}\naws_secret_access_key = {canary_secret}\n"
with open("/opt/backup/.aws/credentials", "w") as f:
    f.write(aws_creds)
```
