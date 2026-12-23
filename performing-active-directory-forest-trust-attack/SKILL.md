---
name: "performing-active-directory-forest-trust-attack"
name_ar: "هجوم علاقات ثقة غابات AD"
description: >-
  Enumerate and audit Active Directory forest trust relationships using Impacket for SID filtering analysis, trust key extraction, cross-forest SID history abuse detection, and inter-realm Kerberos ticket assessment. Use when red-teaming multi-forest AD environments or auditing forest trusts for cross-forest privilege escalation and trust ticket forgery exposure.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - active
  - directory
  - forest
  - trust
  - attack
examples:
  - Use performing active directory forest trust attack for this task
  - Help me apply performing active directory forest trust attack to my current project
name_zh: "Active Directory 林信任安全审计"
description_ar: "عدّد علاقات ثقة غابات Active Directory ودقّقها باستخدام Impacket لتحليل تصفية SID، واستخراج مفاتيح الثقة، واكتشاف إساءة استخدام سجل SID عبر الغابات، وتقييم تذاكر Kerberos بين النطاقات. استخدمه عند الاختبار الأحمر لبيئات AD متعددة الغابات أو تدقيق ثقات الغابات لتصعيد الصلاحيات عبر الغابات وتعرّض تزوير تذاكر الثقة."
description_zh: "用 Impacket 和 ldap3 枚举并审计 Active Directory 林信任关系，分析 SID 过滤配置、提取信任密钥、检测跨林 SID 历史滥用，并评估域间 Kerberos 信任票据伪造风险，用于多林环境的红队评估。"
examples_zh:
  - "审计我们两个 AD 林之间的信任关系，检查 SID 过滤是否配置正确"
  - "用 Impacket 枚举林信任提取信任密钥并评估跨林权限提升风险"
examples_ar:
  - "استخدم هجوم علاقات ثقة غابات AD لهذه المهمة"
  - "ساعدني في تطبيق هجوم علاقات ثقة غابات AD على مشروعي الحالي"
---

# Performing Active Directory Forest Trust Attack

## Overview

Active Directory forest trusts enable authentication across organizational boundaries but introduce attack surface if misconfigured. This skill uses impacket to enumerate trust relationships, analyze SID filtering configuration, detect SID history abuse vectors, perform cross-forest SID lookups via LSA/LSAT RPC calls, and assess inter-realm Kerberos ticket configurations for trust ticket forgery risks.


## When to Use

- When conducting security assessments that involve performing active directory forest trust attack
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Python 3.9+ with `impacket`, `ldap3`
- Domain credentials with read access to AD trust objects
- Network access to Domain Controllers (ports 389, 445, 88)
- Authorized penetration testing engagement or lab environment


> **Legal Notice:** This skill is for authorized security testing and educational purposes only. Unauthorized use against systems you do not own or have written permission to test is illegal and may violate computer fraud laws.

## Steps

1. Enumerate forest trust relationships via LDAP trusted domain objects
2. Query trust attributes and SID filtering status for each trust
3. Perform SID lookups across trust boundaries using LsarLookupNames3
4. Enumerate foreign security principals in trusted domains
5. Check for SID history on cross-forest accounts
6. Assess trust direction and transitivity for lateral movement paths
7. Generate trust security audit report with risk findings

## Expected Output

- JSON report listing all trust relationships, SID filtering status, foreign principals, trust direction/transitivity, and risk assessment
- Cross-forest attack path analysis with remediation recommendations
