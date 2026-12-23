---
name: "performing-ssl-tls-security-assessment"
name_ar: "تقييم أمان SSL/TLS"
description: >-
  Assess SSL/TLS server configurations using the sslyze Python scanning library to evaluate supported protocol versions, cipher suite strength, certificate chain validation, HSTS enforcement, OCSP stapling, and known vulnerabilities such as Heartbleed and ROBOT. Use when conducting a security assessment of a server's TLS configuration or verifying remediation of cipher/certificate weaknesses.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - ssl
  - tls
  - security
  - assessment
examples:
  - Use performing ssl tls security assessment for this task
  - Help me apply performing ssl tls security assessment to my current project
name_zh: "sslyze TLS 配置安全评估"
description_ar: "قيّم إعدادات خادم SSL/TLS باستخدام مكتبة المسح sslyze في Python لتقييم إصدارات البروتوكول المدعومة وقوة مجموعات التشفير والتحقق من سلسلة الشهادات وفرض HSTS وOCSP stapling والثغرات المعروفة مثل Heartbleed وROBOT. استخدمه عند إجراء تقييم أمني لإعداد TLS للخادم أو التحقق من معالجة ضعف التشفير/الشهادات."
description_zh: "用 Python 的 sslyze 库扫描服务器 SSL/TLS 配置，检查支持的协议版本、密码套件强度、证书链、HSTS 与 OCSP stapling，并探测 Heartbleed、ROBOT 等已知漏洞，适用于安全评估和加密弱点修复验证。"
examples_zh:
  - "用 sslyze 扫一下这个域名的 TLS 配置，列出它支持的协议版本和弱密码套件"
  - "帮我验证上次修复的 Heartbleed 和 ROBOT 问题是否真的解决了"
examples_ar:
  - "استخدم تقييم أمان SSL/TLS لهذه المهمة"
  - "ساعدني في تطبيق تقييم أمان SSL/TLS على مشروعي الحالي"
---
# Performing SSL/TLS Security Assessment

## Overview

Assess SSL/TLS server configurations using sslyze, a fast Python-based scanning library. This skill covers evaluating supported protocol versions (SSLv2/3, TLS 1.0-1.3), cipher suite strength, certificate chain validation, HSTS enforcement, OCSP stapling, and scanning for known vulnerabilities including Heartbleed, ROBOT, and session renegotiation weaknesses.


## When to Use

- When conducting security assessments that involve performing ssl tls security assessment
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Python 3.9+ with `sslyze` library (pip install sslyze)
- Network access to target HTTPS servers on port 443
- Understanding of TLS protocol versions and cipher suite classifications

## Steps

### Step 1: Configure Server Scan
Create ServerScanRequest with ServerNetworkLocation specifying target hostname and port.

### Step 2: Execute TLS Scan
Use sslyze Scanner to queue and execute scans for all TLS check commands concurrently.

### Step 3: Analyze Results
Evaluate accepted cipher suites, certificate validity, protocol versions, and vulnerability scan results.

### Step 4: Generate Security Report
Produce a JSON report with compliance findings and remediation recommendations.

## Expected Output

JSON report with supported protocols, accepted cipher suites, certificate details, vulnerability results (Heartbleed, ROBOT), and HSTS status.
