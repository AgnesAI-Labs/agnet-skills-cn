---
name: "hunting-for-ntlm-relay-attacks"
name_ar: "صيد هجمات NTLM Relay"
description: >-
  Detects NTLM relay attacks (MITRE T1557.001) by analyzing Windows Event ID 4624 logon type 3 with NTLMSSP authentication, flagging IP-to-hostname mismatches, Responder/LLMNR poisoning signatures, SMB signing status, and anomalous cross-domain authentication patterns. Use when investigating credential-relay activity in Active Directory or building detections for NTLM relay and coercion-based attacks.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - ntlm
  - relay
  - attacks
examples:
  - Use hunting for ntlm relay attacks for this task
  - Help me apply hunting for ntlm relay attacks to my current project
name_zh: "NTLM 中继攻击检测"
description_ar: "يكتشف هجمات NTLM relay (MITRE T1557.001) بتحليل Windows Event ID 4624 لنوع الدخول 3 بمصادقة NTLMSSP، والإشارة إلى عدم تطابق IP مع اسم المضيف وتوقيعات تسميم Responder/LLMNR وحالة توقيع SMB وأنماط المصادقة الشاذة عبر النطاقات. استخدمه عند التحقيق في نشاط ترحيل بيانات الاعتماد في Active Directory أو بناء كشوفات لهجمات NTLM relay وهجمات الإكراه."
description_zh: "分析 Windows 事件 ID 4624 的 type 3 网络登录与 NTLMSSP 认证，识别 WorkstationName 与源 IP 不匹配、Responder/LLMNR 投毒特征、SMB 签名缺失及异常跨域认证模式，以检测 NTLM 中继与强制认证攻击（MITRE T1557.001）。"
examples_zh:
  - "在 4624 type 3 日志里找 WorkstationName 和来源 IP 不一致的 NTLM 登录，判断有没有中继"
  - "审计域内主机的 SMB 签名配置，并排查针对 Responder 和 ntlmrelayx 的中继迹象"
examples_ar:
  - "استخدم صيد هجمات NTLM Relay لهذه المهمة"
  - "ساعدني في تطبيق صيد هجمات NTLM Relay على مشروعي الحالي"
---

# Hunting for NTLM Relay Attacks

## Overview

NTLM relay attacks intercept and forward NTLM authentication messages to gain unauthorized access to network resources. Attackers use tools like Responder for LLMNR/NBT-NS poisoning and ntlmrelayx for credential relay. This skill detects relay activity by querying Windows Security Event 4624 (successful logon) for type 3 network logons with NTLMSSP authentication, identifying mismatches between WorkstationName and source IpAddress, detecting rapid multi-host authentication from single accounts, and auditing SMB signing configuration across domain hosts.


## When to Use

- When investigating security incidents that require hunting for ntlm relay attacks
- When building detection rules or threat hunting queries for this domain
- When SOC analysts need structured procedures for this analysis type
- When validating security monitoring coverage for related attack techniques

## Prerequisites

- Python 3.9+ with Windows Event Log access or exported logs
- Windows Security audit logging enabled (Event ID 4624, 4625, 5145)
- Network access for SMB signing status checks

## Key Detection Areas

1. **IP-hostname mismatch** — WorkstationName in Event 4624 does not resolve to the source IpAddress
2. **NTLMSSP authentication** — logon events using NTLM instead of Kerberos from domain-joined hosts
3. **Machine account relay** — computer accounts (ending in $) authenticating from unexpected IPs
4. **Rapid authentication** — single account authenticating to multiple hosts within seconds
5. **Named pipe access** — Event 5145 showing access to Spoolss, lsarpc, netlogon, samr pipes
6. **SMB signing disabled** — hosts not enforcing SMB signing, enabling relay attacks

## Output

JSON report with suspected relay events, IP-hostname correlation anomalies, SMB signing audit results, and MITRE ATT&CK mapping to T1557.001.
