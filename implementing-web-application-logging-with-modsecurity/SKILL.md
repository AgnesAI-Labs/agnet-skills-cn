---
name: "implementing-web-application-logging-with-modsecurity"
name_ar: "تسجيل تطبيقات الويب باستخدام ModSecurity"
description: >-
  Configure ModSecurity WAF with the OWASP Core Rule Set (CRS) for web application audit logging, tuning SecRuleEngine, SecAuditEngine, and CRS paranoia levels to reduce false positives, and writing custom SecRules for application-specific threats. Use when deploying or tuning a ModSecurity WAF, analyzing audit logs for attack detection, or reducing CRS false positives.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - web
  - application
  - logging
  - modsecurity
examples:
  - Use implementing web application logging with modsecurity for this task
  - Help me apply implementing web application logging with modsecurity to my current project
name_zh: "ModSecurity WAF 审计日志配置"
description_ar: "يهيّئ جدار حماية الويب ModSecurity WAF مع OWASP Core Rule Set (CRS) لتسجيل تدقيق تطبيقات الويب، وضبط SecRuleEngine وSecAuditEngine ومستويات الحذر في CRS لتقليل الإنذارات الكاذبة، وكتابة قواعد SecRules مخصصة للتهديدات الخاصة بالتطبيق. يُستخدم عند نشر أو ضبط ModSecurity WAF، أو تحليل سجلات التدقيق لكشف الهجمات، أو تقليل الإنذارات الكاذبة في CRS."
description_zh: "配置 ModSecurity WAF 与 OWASP Core Rule Set，调整 SecRuleEngine、SecAuditEngine 和 CRS 偏执级别以记录 Web 请求审计日志、降低误报，并编写自定义 SecRule 检测应用特有攻击。"
examples_zh:
  - "给 Nginx 配置 ModSecurity 加 OWASP CRS，先用检测模式看审计日志"
  - "调低 CRS 的误报并写一条自定义 SecRule 拦截业务接口的特定攻击"
examples_ar:
  - "استخدم تسجيل تطبيقات الويب باستخدام ModSecurity لهذه المهمة"
  - "ساعدني في تطبيق تسجيل تطبيقات الويب باستخدام ModSecurity على مشروعي الحالي"
---
# Implementing Web Application Logging with ModSecurity

## Overview

ModSecurity is an open-source WAF engine that works with Apache, Nginx, and IIS. The OWASP
Core Rule Set (CRS) provides generic attack detection rules covering SQL injection, XSS,
RCE, LFI, and other OWASP Top 10 attacks. ModSecurity logs full request/response data in
audit logs for forensic analysis and generates alerts that feed into SIEM platforms.


## When to Use

- When deploying or configuring implementing web application logging with modsecurity capabilities in your environment
- When establishing security controls aligned to compliance requirements
- When building or improving security architecture for this domain
- When conducting security assessments that require this implementation

## Prerequisites

- Web server (Apache 2.4+ or Nginx) with ModSecurity v3 module
- OWASP CRS v4.x installed
- Log aggregation infrastructure (ELK, Splunk, or Wazuh)

## Steps

1. Install ModSecurity and configure SecRuleEngine in DetectionOnly mode
2. Deploy OWASP CRS v4 and set paranoia level (PL1-PL4)
3. Configure SecAuditEngine for relevant-only logging
4. Tune false positives with SecRuleRemoveById and rule exclusions
5. Switch to blocking mode (SecRuleEngine On) after tuning period
6. Forward audit logs to SIEM for correlation and alerting

## Expected Output

```
ModSecurity: Warning. Pattern match "(?:union\s+select)" [file "/etc/modsecurity/crs/rules/REQUEST-942-APPLICATION-ATTACK-SQLI.conf"] [line "45"] [id "942100"] [msg "SQL Injection Attack Detected via libinjection"] [severity "CRITICAL"]
```
