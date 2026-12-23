---
name: "performing-red-team-phishing-with-gophish"
name_ar: "تصيّد الفريق الأحمر بـ GoPhish"
description: >-
  Automates GoPhish phishing simulation campaigns using the Python gophish library, creating email templates with tracking pixels, configuring SMTP sending profiles, building target groups from CSV, launching campaigns, and analyzing results such as open rates, click rates, and credential submission statistics. Use when running an authorized phishing simulation or security awareness assessment via GoPhish.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - red
  - team
  - phishing
  - gophish
examples:
  - Use performing red team phishing with gophish for this task
  - Help me apply performing red team phishing with gophish to my current project
name_zh: "GoPhish 红队钓鱼自动化"
description_ar: "يؤتمت حملات محاكاة التصيّد في GoPhish باستخدام مكتبة Python gophish، بإنشاء قوالب بريد ببكسل تتبع، وضبط ملفات إرسال SMTP، وبناء مجموعات مستهدفة من CSV، وإطلاق الحملات، وتحليل النتائج مثل معدلات الفتح والنقر وإحصاءات إرسال بيانات الاعتماد. استخدمه عند تشغيل محاكاة تصيّد مصرّح بها أو تقييم توعية أمنية عبر GoPhish."
description_zh: "使用 Python gophish 库自动化 GoPhish 钓鱼模拟活动，包括带跟踪像素的邮件模板、SMTP 发信配置、从 CSV 构建目标组、启动活动并统计打开率、点击率和凭据提交情况。"
examples_zh:
  - "用 Python gophish 库批量创建活动，从 CSV 导入目标并统计点击率"
  - "自动生成带跟踪像素的邮件模板并在 GoPhish 里启动一轮模拟活动"
examples_ar:
  - "استخدم تصيّد الفريق الأحمر بـ GoPhish لهذه المهمة"
  - "ساعدني في تطبيق تصيّد الفريق الأحمر بـ GoPhish على مشروعي الحالي"
---


## When to Use

- When conducting security assessments that involve performing red team phishing with gophish
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Familiarity with security operations concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Instructions

1. Install dependencies: `pip install gophish requests`
2. Deploy GoPhish server and obtain an API key from Settings.
3. Use the Python gophish library to automate campaign setup:
   - Create email templates with HTML body and tracking
   - Configure SMTP sending profiles
   - Import target groups from CSV
   - Create landing pages for credential capture
   - Launch and monitor campaigns
4. Analyze campaign results: opens, clicks, submitted data, reported.

```bash
# For authorized penetration testing and lab environments only
python scripts/agent.py --gophish-url https://localhost:3333 --api-key <key> --campaign-name "Q1 Awareness" --output phishing_report.json
```

## Examples

### Create Campaign via API
```python
from gophish import Gophish
from gophish.models import Campaign, Template, Group, SMTP, Page
api = Gophish("api_key", host="https://localhost:3333", verify=False)  # Self-signed cert on localhost lab
campaign = Campaign(name="Q1 Test", groups=[Group(name="Sales Team")],
    template=Template(name="IT Password Reset"), smtp=SMTP(name="Internal SMTP"),
    page=Page(name="Credential Page"))
api.campaigns.post(campaign)
```
