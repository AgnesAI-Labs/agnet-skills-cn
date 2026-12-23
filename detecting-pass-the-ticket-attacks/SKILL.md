---
name: "detecting-pass-the-ticket-attacks"
name_ar: "كشف هجمات Pass-the-Ticket"
description: >-
  Detect Kerberos Pass-the-Ticket (PtT) attacks by analyzing Windows Event IDs 4768, 4769, and 4771 for anomalous ticket usage patterns, with detection queries for Splunk and Elastic SIEM. Use when investigating incidents involving stolen or replayed Kerberos tickets, building detection rules or threat hunting queries for ticket abuse, or validating SOC monitoring coverage for credential-theft attack techniques.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - pass
  - ticket
  - attacks
examples:
  - Use detecting pass the ticket attacks for this task
  - Help me apply detecting pass the ticket attacks to my current project
name_zh: "Pass-the-Ticket 攻击检测"
description_ar: "اكتشف هجمات Kerberos Pass-the-Ticket (PtT) بتحليل Windows Event IDs 4768 و4769 و4771 بحثًا عن أنماط استخدام تذاكر شاذة، باستعلامات كشف لـ Splunk وElastic SIEM. استخدمها عند التحقيق في حوادث تتضمن تذاكر Kerberos مسروقة أو معاد تشغيلها، أو بناء قواعد كشف أو استعلامات صيد تهديدات لإساءة استخدام التذاكر، أو التحقق من تغطية مراقبة SOC لتقنيات سرقة بيانات الاعتماد."
description_zh: "分析 Windows 事件 ID 4768、4769 和 4771 中的异常票据使用模式，提供 Splunk 和 Elastic SIEM 检测查询，识别被盗或重放的 Kerberos 票据滥用（Pass-the-Ticket）。"
examples_zh:
  - "用 Splunk 查 4768 和 4769 事件里可疑的票据使用模式"
  - "在 Elastic 里写检测规则，找出 Kerberos 票据被重放使用的情况"
examples_ar:
  - "استخدم كشف هجمات Pass-the-Ticket لهذه المهمة"
  - "ساعدني في تطبيق كشف هجمات Pass-the-Ticket على مشروعي الحالي"
---

# Detecting Pass-the-Ticket Attacks

## Overview

Pass-the-Ticket (PtT) is a credential theft technique (MITRE ATT&CK T1550.003) where adversaries steal Kerberos tickets (TGT or TGS) from one system and replay them on another to authenticate without knowing the user's password. This skill teaches detection of PtT attacks by correlating Windows Security Event IDs 4768 (TGT request), 4769 (TGS request), and 4771 (pre-authentication failure) for anomalies such as ticket reuse across different hosts, RC4 encryption downgrades, and unusual service ticket request volumes.


## When to Use

- When investigating security incidents that require detecting pass the ticket attacks
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Windows Domain Controller with advanced audit policy enabled (Audit Kerberos Authentication Service, Audit Kerberos Service Ticket Operations)
- Splunk or Elastic SIEM ingesting Windows Security event logs
- Sysmon deployed on endpoints for supplementary process telemetry
- Python 3.8+ with `requests` library

## Steps

1. Enable Kerberos audit logging on Domain Controllers via Group Policy
2. Forward Event IDs 4768, 4769, and 4771 to SIEM platform
3. Deploy detection rules for RC4 encryption downgrade (TicketEncryptionType 0x17)
4. Create correlation rule for ticket reuse across multiple source IPs
5. Build baseline of normal TGS request volume per user/host
6. Alert on standard deviation anomalies in ticket request patterns
7. Investigate flagged events with enrichment from Active Directory

## Expected Output

JSON report containing detected PtT indicators including anomalous ticket requests, RC4 downgrades, cross-host ticket reuse events, and risk-scored users with MITRE ATT&CK technique mapping.
