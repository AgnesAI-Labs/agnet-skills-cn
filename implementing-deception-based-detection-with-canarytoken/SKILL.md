---
name: "implementing-deception-based-detection-with-canarytoken"
name_ar: "تنفيذ الكشف القائم على الخداع باستخدام CanaryToken"
description: >-
  Deploys and monitors Canary Tokens via the Thinkst Canary REST API for deception-based breach detection, programmatically creating web bug, DNS, MS Word document, and AWS API key tokens and generating deception coverage reports from triggered alerts. Use when standing up honeytoken tripwires for early breach detection or building a deception-technology coverage report.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - deception
  - based
  - detection
  - canarytoken
examples:
  - Use implementing deception based detection with canarytoken for this task
  - Help me apply implementing deception based detection with canarytoken to my current project
name_zh: "Canarytoken 诱饵检测"
description_ar: "ينشر ويراقب Canary Tokens عبر واجهة Thinkst Canary REST API لكشف الاختراق القائم على الخداع، مع إنشاء برمجياً لرموز web bug وDNS ومستندات MS Word ومفاتيح AWS API وتوليد تقارير تغطية الخداع من التنبيهات المدفوعة. استخدمه عند إنشاء أسلاك فخ honeytoken للكشف المبكر عن الاختراق أو بناء تقرير تغطية لتقنية الخداع."
description_zh: "通过 Thinkst Canary REST API 批量创建 web bug、DNS、Word 文档和 AWS API Key 令牌，部署到关键位置并监控触发告警，还能根据触发情况生成欺骗技术覆盖报告，用于尽早发现失陷。"
examples_zh:
  - "用 Thinkst Canary API 批量生成一批 DNS 和 Word 文档诱饵令牌，布到财务共享盘"
  - "根据过去一个月的令牌触发记录，生成一份欺骗检测覆盖报告"
examples_ar:
  - "استخدم تنفيذ الكشف القائم على الخداع باستخدام CanaryToken لهذه المهمة"
  - "ساعدني في تطبيق تنفيذ الكشف القائم على الخداع باستخدام CanaryToken على مشروعي الحالي"
---

# Implementing Deception-Based Detection with Canarytoken

## Overview

Canary Tokens are lightweight tripwire mechanisms that alert when an attacker accesses a resource. This skill uses the Thinkst Canary REST API to programmatically create tokens (web bugs, DNS tokens, MS Word documents, AWS API keys), deploy them to strategic locations, monitor for triggered alerts, and generate deception coverage reports.


## When to Use

- When deploying or configuring implementing deception based detection with canarytoken capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Thinkst Canary Console or canarytokens.org account
- API auth token from Canary Console
- Python 3.9+ with `requests`
- File system access for deploying document and file tokens

## Steps

1. Authenticate to the Canary Console API using auth_token
2. Create web bug (HTTP) tokens for embedding in documents and web pages
3. Create DNS tokens for monitoring DNS resolution attempts
4. Create MS Word document tokens for file share deployment
5. List all active tokens and their trigger history
6. Query recent alerts for triggered token events
7. Generate deception coverage report with deployment recommendations

## Expected Output

- JSON report listing all deployed Canary Tokens, trigger history, alert details, and coverage analysis
- Deployment map showing token types across network segments
