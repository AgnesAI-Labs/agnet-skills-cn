---
name: "performing-osint-with-spiderfoot"
name_ar: "OSINT بـ SpiderFoot"
description: >-
  Automate OSINT collection with the SpiderFoot REST API and CLI (sf.py/spiderfoot-cli) across 200+ modules, selecting scan modes (footprint, investigate, passive) and parsing results for domains, IPs, emails, leaked credentials, and DNS records into a target intelligence profile. Use when mapping an organization's attack surface or profiling a target for threat intelligence.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - osint
  - spiderfoot
examples:
  - Use performing osint with spiderfoot for this task
  - Help me apply performing osint with spiderfoot to my current project
name_zh: "SpiderFoot 开源情报自动化"
description_ar: "أتمت جمع OSINT باستخدام SpiderFoot REST API وCLI (sf.py/spiderfoot-cli) عبر أكثر من 200 وحدة، باختيار أنماط الفحص (footprint، investigate، passive) وتحليل النتائج للنطاقات وعناوين IP والبريد وبيانات الاعتماد المسربة وسجلات DNS في ملف استخباراتي للهدف. استخدمه عند رسم سطح هجوم مؤسسة أو توصيف هدف لاستخبارات التهديد."
description_zh: "使用 SpiderFoot 的 REST API 与 CLI（sf.py/spiderfoot-cli）调用 200 多个模块，选择 footprint、investigate、passive 等扫描模式，解析域名、IP、邮箱、泄露凭据和 DNS 记录形成目标情报画像。"
examples_zh:
  - "用 SpiderFoot 对这个域名跑一次 footprint 扫描，整理出子域、邮箱和泄露凭据"
  - "通过 SpiderFoot API 批量创建被动扫描并汇总目标资产画像"
examples_ar:
  - "استخدم OSINT بـ SpiderFoot لهذه المهمة"
  - "ساعدني في تطبيق OSINT بـ SpiderFoot على مشروعي الحالي"
---

# Performing OSINT with SpiderFoot

## Overview

SpiderFoot is an open-source OSINT automation tool with 200+ modules that integrates with data sources for threat intelligence and attack surface mapping. This skill uses the SpiderFoot REST API and CLI (sf.py/spiderfoot-cli) to create and manage scans, select modules by use case (footprint, investigate, passive), parse structured results for domains, IPs, email addresses, leaked credentials, and DNS records, and generate target intelligence profiles.


## When to Use

- When conducting security assessments that involve performing osint with spiderfoot
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- SpiderFoot 4.0+ installed or SpiderFoot HX cloud account
- Python 3.8+ with requests library
- SpiderFoot server running on default port 5001
- Optional: API keys for VirusTotal, Shodan, HaveIBeenPwned modules

## Steps

1. Connect to SpiderFoot REST API or use CLI interface
2. Create a new scan with target specification (domain, IP, email, name)
3. Select scan modules by use case (all, footprint, investigate, passive)
4. Monitor scan progress via API polling
5. Retrieve and parse scan results by data element type
6. Extract key findings: subdomains, IPs, emails, leaked credentials
7. Generate structured OSINT intelligence report

## Expected Output

JSON report containing OSINT findings organized by data type (domains, IPs, emails, credentials, DNS records), module source attribution, and target profile summary with risk indicators.
