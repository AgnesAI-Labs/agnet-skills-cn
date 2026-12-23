---
name: "analyzing-web-server-logs-for-intrusion"
name_ar: "تحليل سجلات خادم الويب للاختراق"
description: >-
  Parse Apache and Nginx access logs to detect SQL injection attempts, local file inclusion, directory traversal, web scanner fingerprints, and brute-force patterns. Uses regex-based pattern matching against OWASP attack signatures, GeoIP enrichment for source attribution, and statistical anomaly detection for request frequency and response size outliers.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - web
  - server
  - logs
  - intrusion
examples:
  - Use analyzing web server logs for intrusion for this task
  - Help me apply analyzing web server logs for intrusion to my current project
name_zh: "Web 服务器入侵日志分析"
description_ar: "يحلل سجلات وصول Apache وNginx لاكتشاف محاولات حقن SQL وتضمين الملفات المحلي واجتياز المجلدات وبصمات ماسحات الويب وأنماط القوة الغاشمة. يستخدم مطابقة الأنماط بالتعبيرات النمطية مقابل تواقيع هجمات OWASP، وإثراء GeoIP لإسناد المصدر، وكشف الشذوذ الإحصائي للقيم المتطرفة في تواتر الطلبات وحجم الاستجابة."
description_zh: "解析 Apache 与 Nginx 访问日志，用基于 OWASP 签名的正则匹配识别 SQL 注入、本地文件包含、目录遍历、Web 扫描器指纹和暴力破解，并结合 GeoIP 归属与请求频率、响应大小等统计异常分析。"
examples_zh:
  - "分析这批 Nginx 访问日志，找出 SQL 注入和目录遍历的尝试来源 IP"
  - "从 Apache 日志里识别扫描器特征和异常高的请求频率"
examples_ar:
  - "استخدم تحليل سجلات خادم الويب للاختراق لهذه المهمة"
  - "ساعدني في تطبيق تحليل سجلات خادم الويب للاختراق على مشروعي الحالي"
---


# Analyzing Web Server Logs for Intrusion


## When to Use

- When investigating security incidents that require analyzing web server logs for intrusion
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

1. Install dependencies: `pip install geoip2 user-agents`
2. Collect web server access logs in Combined Log Format (Apache) or Nginx default format.
3. Parse each log entry extracting: IP, timestamp, method, URI, status code, response size, user-agent, referer.
4. Apply detection rules:
   - SQL injection: `UNION SELECT`, `OR 1=1`, `' OR '`, hex encoding patterns
   - LFI/Path traversal: `../`, `/etc/passwd`, `/proc/self`, `php://filter`
   - XSS: `<script>`, `javascript:`, `onerror=`, `onload=`
   - Scanner signatures: nikto, sqlmap, dirbuster, gobuster, wfuzz user-agents
   - Brute force: >50 POST requests to login endpoints from same IP in 5 minutes
5. Enrich with GeoIP data and generate a prioritized findings report.

```bash
python scripts/agent.py --log-file /var/log/nginx/access.log --geoip-db GeoLite2-City.mmdb --output web_intrusion_report.json
```

## Examples

### Detect SQLi in URI
```
192.168.1.100 - - [15/Jan/2024:10:30:45 +0000] "GET /products?id=1' UNION SELECT username,password FROM users-- HTTP/1.1" 200 4532
```

### Scanner User-Agent Detection
```
Nikto/2.1.6, sqlmap/1.7, DirBuster-1.0-RC1, gobuster/3.1.0
```
