---
name: "implementing-endpoint-detection-with-wazuh"
name_ar: "تنفيذ كشف الأجهزة الطرفية باستخدام Wazuh"
description: >-
  Deploys and configures Wazuh SIEM/XDR for endpoint detection, covering agent authentication and management, custom decoder and rule XML creation, alert querying via the Wazuh REST API, rule testing with wazuh-logtest, and automated active-response actions. Use when setting up endpoint detection and response, writing or testing custom Wazuh rules, or querying and triaging Wazuh alerts.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - endpoint
  - detection
  - wazuh
examples:
  - Use implementing endpoint detection with wazuh for this task
  - Help me apply implementing endpoint detection with wazuh to my current project
name_zh: "Wazuh 终端检测"
description_ar: "ينشر ويهيئ Wazuh SIEM/XDR لكشف الأجهزة الطرفية، بما يشمل مصادقة الوكيل وإدارته وإنشاء XML لمفككات الترميز والقواعد المخصصة والاستعلام عن التنبيهات عبر Wazuh REST API واختبار القواعد بـ wazuh-logtest وإجراءات الاستجابة النشطة الآلية. استخدمه عند إعداد كشف واستجابة الأجهزة الطرفية أو كتابة قواعد Wazuh المخصصة أو اختبارها أو الاستعلام عن تنبيهات Wazuh وفرزها."
description_zh: "用 Wazuh SIEM/XDR 做终端检测与响应：管理 agent 注册认证，用 XML 编写自定义解码器和规则并以 wazuh-logtest 测试，通过 REST API 查询和分诊告警，还能触发自动化的主动响应动作。"
examples_zh:
  - "为我们的 Nginx 日志写一个 Wazuh 自定义解码器和规则，并检测多次登录失败"
  - "用 Wazuh REST API 拉取最近一小时的告警并按 agent 分诊"
examples_ar:
  - "استخدم تنفيذ كشف الأجهزة الطرفية باستخدام Wazuh لهذه المهمة"
  - "ساعدني في تطبيق تنفيذ كشف الأجهزة الطرفية باستخدام Wazuh على مشروعي الحالي"
---
# Implementing Endpoint Detection with Wazuh

## Overview

Wazuh is an open-source SIEM and XDR platform for endpoint monitoring, threat detection, and compliance. This skill covers managing agents via the Wazuh REST API, creating custom decoders and rules in XML for organization-specific detections, querying alerts, and testing rule logic using the logtest endpoint.


## When to Use

- When deploying or configuring implementing endpoint detection with wazuh capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Wazuh Manager 4.x deployed with API enabled
- Python 3.9+ with `requests` library
- API credentials (username/password for JWT authentication)
- Understanding of Wazuh decoder and rule XML syntax

## Steps

### Step 1: Authenticate to Wazuh API
Obtain JWT token via POST to /security/user/authenticate.

### Step 2: List and Monitor Agents
Query agent status, versions, and last keep-alive via /agents endpoint.

### Step 3: Query Security Alerts
Search alerts by rule ID, severity, agent, or time range.

### Step 4: Test Custom Rules with Logtest
Use the /logtest endpoint to validate decoder and rule logic against sample log lines.

## Expected Output

JSON report with agent inventory, alert statistics, rule coverage, and logtest validation results.
