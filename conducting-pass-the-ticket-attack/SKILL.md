---
name: "conducting-pass-the-ticket-attack"
name_ar: "هجوم تذكرة المرور (Pass-the-Ticket)"
description: >-
  Perform Pass-the-Ticket (PtT) lateral movement by extracting Kerberos TGT/TGS tickets from LSASS memory on a compromised host and injecting them into another session to impersonate the ticket owner without knowing their password. Use during authorized post-exploitation to move laterally or escalate access via stolen Kerberos tickets, or to validate detections for Kerberos ticket theft and reuse.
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
  - attack
examples:
  - Use conducting pass the ticket attack for this task
  - Help me apply conducting pass the ticket attack to my current project
name_zh: "Kerberos 票据传递攻击"
description_ar: "نفّذ الحركة الجانبية بهجوم Pass-the-Ticket (PtT) عبر استخراج تذاكر Kerberos TGT/TGS من ذاكرة LSASS على مضيف مخترق وحقنها في جلسة أخرى لانتحال هوية مالك التذكرة دون معرفة كلمته السرية. استخدمه أثناء الاستغلال اللاحق المصرح به للتحرك جانبياً أو رفع الوصول عبر تذاكر Kerberos المسروقة، أو للتحقق من اكتشافات سرقة تذاكر Kerberos وإعادة استخدامها."
description_zh: "从失陷主机 LSASS 内存提取 Kerberos TGT/TGS 票据并注入其他会话，在不知道密码的情况下冒充票据持有者进行横向移动和权限提升，常用于授权后渗透及票据盗用检测验证。"
examples_zh:
  - "在授权后渗透阶段用 Rubeus 导出 LSASS 里的 Kerberos 票据，测试横向移动"
  - "验证我们的 SIEM 能不能检测到票据从一台主机被提取并在别处重放"
examples_ar:
  - "استخدم هجوم تذكرة المرور (Pass-the-Ticket) لهذه المهمة"
  - "ساعدني في تطبيق هجوم تذكرة المرور (Pass-the-Ticket) على مشروعي الحالي"
---
# Conducting Pass-the-Ticket Attack


> **Legal Notice:** This skill is for authorized security testing and educational purposes only. Unauthorized use against systems you do not own or have written permission to test is illegal and may violate computer fraud laws.

## Overview

Pass-the-Ticket (PtT) is a lateral movement technique that uses stolen Kerberos tickets (TGT or TGS) to authenticate to services without knowing the user's password. By extracting Kerberos tickets from memory (LSASS) on a compromised host, an attacker can inject those tickets into their own session to impersonate the ticket owner and access resources as that user.


## When to Use

- When conducting security assessments that involve conducting pass the ticket attack
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Familiarity with red teaming concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## MITRE ATT&CK Mapping

- **T1550.003** - Use Alternate Authentication Material: Pass the Ticket
- **T1003.001** - OS Credential Dumping: LSASS Memory
- **T1558** - Steal or Forge Kerberos Tickets
- **T1021.002** - Remote Services: SMB/Windows Admin Shares

## Workflow

### Phase 1: Ticket Extraction
1. Gain local admin access on target workstation
2. Dump Kerberos tickets from LSASS memory using Mimikatz or Rubeus
3. Export tickets in .kirbi format (Mimikatz) or base64 (Rubeus)
4. Identify high-value tickets (Domain Admin TGTs, service tickets to critical systems)

### Phase 2: Ticket Injection
1. Purge existing Kerberos tickets from attacker session
2. Import/inject stolen ticket into current session
3. Verify ticket is loaded and valid
4. Access target resources using injected ticket

### Phase 3: Lateral Movement
1. Access remote systems using the stolen ticket identity
2. Perform actions as the impersonated user
3. Collect additional credentials from accessed systems
4. Document evidence of successful lateral movement

## Tools and Resources

| Tool | Purpose | Command |
|------|---------|---------|
| Mimikatz | Ticket export/import | sekurlsa::tickets /export, kerberos::ptt |
| Rubeus | Ticket dumping and injection | dump, ptt, tgtdeleg |
| Impacket ticketConverter | Convert between formats | ticketConverter.py ticket.kirbi ticket.ccache |
| Impacket psexec/smbexec | Remote execution with ticket | KRB5CCNAME=ticket.ccache psexec.py |

## Detection Indicators

- Event ID 4768 with unusual client addresses
- Event ID 4769 service ticket requests from unexpected hosts
- TGT usage from different IP than the TGT was issued to
- Multiple authentications from same ticket across different workstations

## Validation Criteria

- [ ] Kerberos tickets extracted from compromised host
- [ ] Tickets injected into attacker session
- [ ] Lateral movement demonstrated using stolen tickets
- [ ] Evidence captured for reporting
