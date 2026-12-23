---
name: "hunting-for-dcsync-attacks"
name_ar: "صيد هجمات DCSync"
description: >-
  Detect DCSync attacks (MITRE ATT&CK T1003.006) by analyzing Windows Event ID 4662 (AccessMask 0x100) for DS-Replication-Get-Changes and DS-Replication-Get-Changes-All requests issued by non-domain-controller accounts. Use when hunting for DCSync credential theft, after detecting Mimikatz-class tooling, or during incident response and purple-team exercises involving Active Directory replication abuse.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - dcsync
  - attacks
examples:
  - Use hunting for dcsync attacks for this task
  - Help me apply hunting for dcsync attacks to my current project
name_zh: "DCSync 攻击狩猎"
description_ar: "اكشف هجمات DCSync (MITRE ATT&CK T1003.006) بتحليل سجل أحداث Windows 4662 (AccessMask 0x100) بحثًا عن طلبات DS-Replication-Get-Changes وDS-Replication-Get-Changes-All الصادرة من حسابات ليست متحكمات نطاق. استخدمه عند صيد سرقة بيانات الاعتماد بـ DCSync، أو بعد اكتشاف أدوات من فئة Mimikatz، أو أثناء الاستجابة للحوادث وتمارين الفريق البنفسجي المتعلقة بإساءة استخدام تكرار Active Directory."
description_zh: "分析 Windows 安全事件 ID 4662（AccessMask 0x100），筛选由非域控账户发起的 DS-Replication-Get-Changes 与 DS-Replication-Get-Changes-All 目录复制权限请求，用于检测 DCSync 凭据窃取攻击（MITRE ATT&CK T1003.006），适合应急响应与紫队演练。"
examples_zh:
  - "在安全日志里筛出 4662 且访问掩码是 0x100、发起者不是域控的账户"
  - "怀疑域内有人用 Mimikatz 做 DCSync，帮我写检测规则查看复制权限请求"
examples_ar:
  - "استخدم صيد هجمات DCSync لهذه المهمة"
  - "ساعدني في تطبيق صيد هجمات DCSync على مشروعي الحالي"
---

# Hunting for DCSync Attacks

## When to Use

- When hunting for DCSync credential theft (MITRE ATT&CK T1003.006)
- After detecting Mimikatz or similar tools in the environment
- During incident response involving Active Directory compromise
- When monitoring for unauthorized domain replication requests
- During purple team exercises testing AD attack detection

## Prerequisites

- Windows Security Event Log forwarding enabled (Event ID 4662)
- Audit Directory Service Access enabled via Group Policy
- Domain Computers SACL configured on Domain Object for machine account detection
- SIEM with Windows event data ingested (Splunk, Elastic, Sentinel)
- Knowledge of legitimate domain controller accounts and replication partners

## Workflow

1. **Enable Auditing**: Ensure Audit Directory Service Access is enabled on domain controllers.
2. **Collect Events**: Gather Windows Event ID 4662 with AccessMask 0x100 (Control Access).
3. **Filter Replication GUIDs**: Search for DS-Replication-Get-Changes and DS-Replication-Get-Changes-All.
4. **Identify Non-DC Sources**: Flag events where SubjectUserName is not a domain controller machine account.
5. **Correlate with Network**: Cross-reference source IPs against known DC addresses.
6. **Validate Findings**: Exclude legitimate replication tools (Azure AD Connect, SCCM).
7. **Respond**: Disable compromised accounts, reset krbtgt, investigate lateral movement.

## Key Concepts

| Concept | Description |
|---------|-------------|
| DCSync | Technique abusing AD replication protocol to extract password hashes |
| Event ID 4662 | Directory Service Access audit event |
| DS-Replication-Get-Changes | GUID 1131f6aa-9c07-11d1-f79f-00c04fc2dcd2 |
| DS-Replication-Get-Changes-All | GUID 1131f6ad-9c07-11d1-f79f-00c04fc2dcd2 |
| AccessMask 0x100 | Control Access right indicating extended rights verification |
| T1003.006 | OS Credential Dumping: DCSync |

## Tools & Systems

| Tool | Purpose |
|------|---------|
| Windows Event Viewer | Direct event log analysis |
| Splunk | SIEM correlation of Event 4662 |
| Elastic Security | Detection rules for DCSync patterns |
| Mimikatz lsadump::dcsync | Attack tool used to perform DCSync |
| Impacket secretsdump.py | Python-based DCSync implementation |
| BloodHound | Identify accounts with replication rights |

## Output Format

```
Hunt ID: TH-DCSYNC-[DATE]-[SEQ]
Technique: T1003.006
Domain Controller: [DC hostname]
Subject Account: [Account performing replication]
Source IP: [Non-DC IP address]
GUID Accessed: [Replication GUID]
Risk Level: [Critical/High/Medium/Low]
Recommended Action: [Disable account, reset krbtgt, investigate]
```
