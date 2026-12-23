---
name: "detecting-business-email-compromise"
name_ar: "كشف اختراق البريد الإلكتروني للأعمال"
description: >-
  Detect Business Email Compromise (BEC) fraud, where attackers impersonate executives or vendors to trick employees into wire transfers or data disclosure without malicious links, using email gateway rules, behavioral analytics, and financial process controls. Use when investigating a suspected executive/vendor impersonation email or building detection rules for social-engineering fund-transfer fraud.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - business
  - email
  - compromise
examples:
  - Use detecting business email compromise for this task
  - Help me apply detecting business email compromise to my current project
name_zh: "商务邮件欺诈检测"
description_ar: "اكتشف احتيال اختراق البريد الإلكتروني للأعمال (BEC)، حيث ينتحل المهاجمون صفة مسؤولين تنفيذيين أو موردين لخدع الموظفين في تحويلات سلكية أو كشف بيانات دون روابط خبيثة، باستخدام قواعد بوابة البريد والتحليلات السلوكية وضوابط العمليات المالية. استخدمها عند التحقيق في بريد انتحال مشتبه به لمسؤول/مورد أو بناء قواعد كشف لاحتيال التحويلات المالية بالهندسة الاجتماعية."
description_zh: "针对冒充高管或供应商、诱导员工转账或泄露数据的商务邮件欺诈（BEC），结合邮件网关规则、行为分析和财务流程控制进行检测和防范，适用于调查可疑冒充邮件或搭建转账欺诈检测规则。"
examples_zh:
  - "分析这封冒充供应商催款的邮件是不是 BEC 欺诈"
  - "给邮件网关配置规则，识别冒充高管要求汇款的邮件"
examples_ar:
  - "استخدم كشف اختراق البريد الإلكتروني للأعمال لهذه المهمة"
  - "ساعدني في تطبيق كشف اختراق البريد الإلكتروني للأعمال على مشروعي الحالي"
---
# Detecting Business Email Compromise

## Overview
Business Email Compromise (BEC) is a sophisticated fraud scheme where attackers impersonate executives, vendors, or trusted partners to trick employees into transferring funds, sharing sensitive data, or changing payment details. Unlike traditional phishing, BEC often contains no malicious links or attachments, relying purely on social engineering. This skill covers detection techniques using email gateway rules, behavioral analytics, and financial process controls.


## When to Use

- When investigating security incidents that require detecting business email compromise
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites
- Email security gateway with BEC detection capabilities
- Understanding of organizational financial processes and approval chains
- Access to email logs and SIEM platform
- Knowledge of social engineering tactics

## Key Concepts

### BEC Attack Types (FBI IC3 Classification)
1. **CEO Fraud**: Attacker impersonates CEO, requests urgent wire transfer
2. **Account Compromise**: Employee email compromised, used to request payments from vendors
3. **False Invoice Scheme**: Fake invoices from "vendor" with changed bank details
4. **Attorney Impersonation**: Impersonates legal counsel for urgent confidential transfers
5. **Data Theft**: Requests W-2, tax forms, or PII from HR

### Detection Indicators
- Urgency and secrecy language ("confidential", "do not discuss with others")
- New or changed payment instructions
- Executive communication outside normal patterns
- Display name matches executive but email domain differs
- Reply-to address differs from From address
- First-time communication pattern between sender and recipient
- Request for gift cards or cryptocurrency

## Workflow

### Step 1: Configure BEC-Specific Email Rules
- Flag emails with VIP display names from external domains
- Detect financial keywords combined with urgency language
- Alert on first-time sender to finance/accounting staff
- Check for Reply-To domain mismatch

### Step 2: Deploy Behavioral Analytics
- Baseline normal communication patterns per user
- Detect anomalous requests (unusual recipient, unusual time, unusual request type)
- Monitor for email forwarding rule changes (T1114.003)

### Step 3: Implement Financial Controls
- Dual-authorization for wire transfers above threshold
- Out-of-band verification for payment detail changes (phone callback)
- Vendor payment change verification process
- Finance team training on BEC red flags

### Step 4: Monitor for Account Compromise
- Detect impossible travel in email login locations
- Alert on email forwarding rule creation
- Monitor for mailbox delegation changes
- Check for inbox rules hiding BEC-related emails

## Tools & Resources
- **Microsoft Defender for O365 Anti-BEC**: Built-in BEC detection
- **Proofpoint Email Fraud Defense**: BEC-specific solution
- **Abnormal Security**: AI-driven BEC detection
- **FBI IC3 BEC Advisory**: https://www.ic3.gov/
- **FinCEN BEC Advisory**: Financial institution guidance

## Validation
- BEC detection rules trigger on test scenarios
- Financial controls prevent unauthorized transfers in drills
- Account compromise detection catches simulated attacks
- Reduced BEC susceptibility in awareness assessments
