---
name: "detecting-sql-injection-via-waf-logs"
name_ar: "كشف حقن SQL عبر سجلات WAF"
description: >-
  Analyze WAF (ModSecurity/AWS WAF/Cloudflare) logs to detect SQL injection attack campaigns. Parses ModSecurity audit logs and JSON WAF event logs to identify SQLi patterns (UNION SELECT, OR 1=1, SLEEP(), BENCHMARK()), tracks attack sources, correlates multi-stage injection attempts, and generates incident reports with OWASP classification.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - sql
  - injection
  - waf
  - logs
examples:
  - Use detecting sql injection via waf logs for this task
  - Help me apply detecting sql injection via waf logs to my current project
name_zh: "WAF 日志 SQL 注入检测"
description_ar: "حلّل سجلات WAF (ModSecurity/AWS WAF/Cloudflare) لكشف حملات حقن SQL. يحلّل سجلات تدقيق ModSecurity وسجلات أحداث WAF بصيغة JSON لتحديد أنماط SQLi (UNION SELECT، OR 1=1، SLEEP()، BENCHMARK())، ويتتبّع مصادر الهجوم، ويربط محاولات الحقن متعددة المراحل، ويولّد تقارير حوادث مع تصنيف OWASP."
description_zh: "解析 ModSecurity 审计日志以及 AWS WAF、Cloudflare 的 JSON 事件日志，识别 UNION SELECT、OR 1=1、SLEEP()、BENCHMARK() 等 SQL 注入模式，追踪攻击来源，关联多阶段注入尝试并生成带 OWASP 分类的事件报告。"
examples_zh:
  - "分析这批 ModSecurity 审计日志，找出 SQL 注入攻击活动和来源 IP"
  - "关联 Cloudflare WAF 日志里的多阶段注入尝试并生成事件报告"
examples_ar:
  - "استخدم كشف حقن SQL عبر سجلات WAF لهذه المهمة"
  - "ساعدني في تطبيق كشف حقن SQL عبر سجلات WAF على مشروعي الحالي"
---


# Detecting SQL Injection via WAF Logs


## When to Use

- When investigating security incidents that require detecting sql injection via waf logs
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

1. Install dependencies: `pip install requests`
2. Collect WAF logs (ModSecurity audit log, AWS WAF JSON logs, or Cloudflare firewall events).
3. Run the agent to parse and analyze:
   - Detect SQLi payloads via 15+ regex patterns
   - Classify attacks by OWASP injection type (classic, blind, time-based, UNION-based)
   - Identify persistent attackers by IP clustering
   - Correlate multi-request injection campaigns
   - Calculate attack success probability based on response codes

```bash
python scripts/agent.py --log-file /var/log/modsec_audit.log --format modsecurity --output sqli_report.json
```

## Examples

### ModSecurity SQLi Detection
```
Rule 942100 triggered: SQL Injection Attack Detected via libinjection
URI: /api/users?id=1' UNION SELECT username,password FROM users--
Source IP: 203.0.113.42 (47 requests in 5 minutes)
Classification: UNION-based SQLi campaign
```
