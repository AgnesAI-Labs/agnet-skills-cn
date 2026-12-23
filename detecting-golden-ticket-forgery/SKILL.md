---
name: "detecting-golden-ticket-forgery"
name_ar: "كشف تزوير التذكرة الذهبية"
description: >-
  Detect Kerberos Golden Ticket forgery (e.g. Mimikatz-forged tickets) by analyzing Windows Event ID 4769 for RC4 encryption downgrades (0x17), abnormal ticket lifetimes, and krbtgt account anomalies using Splunk and Elastic SIEM queries. Use when investigating suspected forged Kerberos tickets or krbtgt credential theft in Active Directory.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - golden
  - ticket
  - forgery
examples:
  - Use detecting golden ticket forgery for this task
  - Help me apply detecting golden ticket forgery to my current project
name_zh: "黄金票据伪造检测"
description_ar: "اكتشف تزوير تذكرة Kerberos الذهبية (مثل تذاكر Mimikatz المزوّرة) بتحليل Windows Event ID 4769 بحثًا عن تخفيض تشفير RC4 (0x17)، وأعمار التذاكر غير الطبيعية، وشذوذ حساب krbtgt باستخدام استعلامات Splunk وElastic SIEM. استخدمها عند التحقيق في تذاكر Kerberos مزوّرة مشتبه بها أو سرقة بيانات اعتماد krbtgt في Active Directory."
description_zh: "分析 Windows 事件 ID 4769，用 Splunk 和 Elastic SIEM 查询检测 RC4 加密降级（0x17）、异常票据有效期以及 krbtgt 账户异常，识别 Mimikatz 等工具伪造的 Kerberos 黄金票据。"
examples_zh:
  - "在 Elastic 里查 4769 事件中 RC4 0x17 加密降级的可疑票据请求"
  - "检查域控日志有没有伪造黄金票据留下的 krbtgt 异常"
examples_ar:
  - "استخدم كشف تزوير التذكرة الذهبية لهذه المهمة"
  - "ساعدني في تطبيق كشف تزوير التذكرة الذهبية على مشروعي الحالي"
---

# Detecting Golden Ticket Forgery

## Overview

A Golden Ticket attack (MITRE ATT&CK T1558.001) involves forging a Kerberos Ticket Granting Ticket (TGT) using the krbtgt account NTLM hash, granting unrestricted access to any service in the Active Directory domain. This skill detects Golden Ticket usage by analyzing Event ID 4769 for RC4 encryption type (0x17) in environments enforcing AES, identifying tickets with abnormal lifetimes exceeding domain policy, correlating TGS requests with missing corresponding TGT requests (Event ID 4768), and detecting krbtgt password age anomalies.


## When to Use

- When investigating security incidents that require detecting golden ticket forgery
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Windows Domain Controller with Kerberos audit logging enabled
- Splunk or Elastic SIEM ingesting Windows Security event logs
- Python 3.8+ for offline event log analysis
- Knowledge of domain Kerberos encryption policy (AES vs RC4)

## Steps

1. Audit domain Kerberos encryption policy to establish AES-only baseline
2. Forward Event IDs 4768 and 4769 to SIEM platform
3. Detect RC4 (0x17) encryption in TGS requests where AES is enforced
4. Identify TGS requests without corresponding TGT requests (forged ticket indicator)
5. Alert on ticket lifetimes exceeding MaxTicketAge domain policy
6. Monitor krbtgt account password age and last reset date
7. Correlate findings with host/user context for risk scoring

## Expected Output

JSON report with Golden Ticket indicators including RC4 downgrades, orphaned TGS requests, abnormal ticket lifetimes, and risk-scored alerts with MITRE ATT&CK technique mapping.
