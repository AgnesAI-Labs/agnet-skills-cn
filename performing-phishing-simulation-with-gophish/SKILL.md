---
name: "performing-phishing-simulation-with-gophish"
name_ar: "محاكاة التصيّد بـ GoPhish"
description: >-
  Deploy and run authorized phishing awareness campaigns with GoPhish, covering admin panel setup, SMTP sending profiles, email template and landing page creation, target user groups, and campaign reporting to measure click and credential-submission rates. Use when planning or executing a phishing simulation for employee security-awareness testing or measuring susceptibility to social engineering.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - phishing
  - simulation
  - gophish
examples:
  - Use performing phishing simulation with gophish for this task
  - Help me apply performing phishing simulation with gophish to my current project
name_zh: "GoPhish 钓鱼模拟演练"
description_ar: "انشر وشغّل حملات توعية بالتصيّد مصرّح بها باستخدام GoPhish، بما يغطي إعداد لوحة الإدارة، وملفات إرسال SMTP، وإنشاء قوالب البريد وصفحات الهبوط، ومجموعات المستخدمين المستهدفة، وتقارير الحملة لقياس معدلات النقر وإرسال بيانات الاعتماد. استخدمه عند تخطيط أو تنفيذ محاكاة تصيّد لاختبار توعية الموظفين الأمنية أو قياس الحساسية للهندسة الاجتماعية."
description_zh: "部署并运行 GoPhish 开展授权的钓鱼意识演练，涵盖管理面板配置、SMTP 发信配置、邮件模板与落地页制作、目标用户分组以及点击率和凭据提交率统计报告。"
examples_zh:
  - "帮我们用 GoPhish 策划一次员工安全意识钓鱼演练，统计点击和提交密码的比例"
  - "搭建 GoPhish 管理后台，创建发信配置、邮件模板和目标分组并启动活动"
examples_ar:
  - "استخدم محاكاة التصيّد بـ GoPhish لهذه المهمة"
  - "ساعدني في تطبيق محاكاة التصيّد بـ GoPhish على مشروعي الحالي"
---
# Performing Phishing Simulation with GoPhish

## Overview
GoPhish is an open-source phishing simulation framework used by security teams to conduct authorized phishing awareness campaigns. It provides campaign management, email template creation, landing page cloning, and comprehensive reporting. This skill covers deploying GoPhish, creating realistic phishing scenarios, and analyzing campaign results to measure and improve organizational resilience.


## When to Use

- When conducting security assessments that involve performing phishing simulation with gophish
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites
- GoPhish binary or Docker image (https://github.com/gophish/gophish)
- SMTP server or relay for sending test emails
- Written authorization from management for phishing simulation
- Target email list (HR-approved)
- SSL/TLS certificate for landing pages
- Python 3.8+ for automation scripts

## Key Concepts

### GoPhish Architecture
- **Admin Panel**: Web UI for campaign management (default port 3333)
- **Phishing Server**: Serves landing pages and tracks clicks (default port 80/443)
- **SMTP Configuration**: Outbound email sending profile
- **Campaign Engine**: Orchestrates email delivery, tracking, and reporting

### Campaign Components
1. **Sending Profile**: SMTP server configuration for outbound email
2. **Email Template**: The phishing email content with tracking
3. **Landing Page**: The fake page users are directed to
4. **User Group**: Target recipients for the campaign
5. **Campaign**: Combines all components with scheduling

## Workflow

### Step 1: Deploy GoPhish
```bash
# Docker deployment
docker pull gophish/gophish
docker run -d --name gophish -p 3333:3333 -p 8080:80 gophish/gophish

# Or binary deployment
wget https://github.com/gophish/gophish/releases/latest/download/gophish-v0.12.1-linux-64bit.zip
unzip gophish-v0.12.1-linux-64bit.zip
chmod +x gophish
./gophish
```

### Step 2: Configure Sending Profile
- Name: "Internal Mail Server"
- SMTP From: awareness-test@yourdomain.com
- Host: smtp.yourdomain.com:587
- Username/Password: Service account credentials
- Enable TLS

### Step 3: Create Email Template
- Use realistic scenarios: password reset, IT notification, HR update
- Include GoPhish tracking pixel: `{{.Tracker}}`
- Include phishing link: `{{.URL}}`
- Personalize with `{{.FirstName}}`, `{{.LastName}}`, `{{.Position}}`

### Step 4: Create Landing Page
- Clone legitimate login page using GoPhish's import feature
- Enable credential capture (for authorized testing only)
- Configure redirect to training page after submission
- Add SSL certificate for HTTPS

### Step 5: Import Users and Launch Campaign
- Import CSV with: First Name, Last Name, Email, Position
- Set campaign schedule (stagger sends to avoid detection)
- Launch and monitor in real-time

### Step 6: Analyze Results with process.py
Use the automation script to pull campaign data via GoPhish API and generate detailed analytics reports.

## Tools & Resources
- **GoPhish**: https://getgophish.com/
- **GoPhish API Docs**: https://docs.getgophish.com/api-documentation/
- **GoPhish GitHub**: https://github.com/gophish/gophish
- **Evilginx2** (for advanced AiTM testing): https://github.com/kgretzky/evilginx2
- **King Phisher**: https://github.com/rsmusllp/king-phisher

## Validation
- Successfully deploy GoPhish and access admin panel
- Create and send a test phishing email to a test mailbox
- Capture simulated credentials on landing page
- Generate campaign report with open/click/submit rates
- Redirect users to awareness training after interaction
