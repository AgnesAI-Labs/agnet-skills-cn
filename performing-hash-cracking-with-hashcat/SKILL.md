---
name: "performing-hash-cracking-with-hashcat"
name_ar: "تخمين التجزئات بـ Hashcat"
description: >-
  Cracks password hashes with Hashcat, covering hash-type identification, dictionary/brute-force/rule-based attack modes, custom rule creation, GPU benchmarking, and password-strength/compliance reporting. Use for authorized penetration testing or security audits that need to evaluate password strength or crack captured hashes.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - hash
  - cracking
  - hashcat
examples:
  - Use performing hash cracking with hashcat for this task
  - Help me apply performing hash cracking with hashcat to my current project
name_zh: "Hashcat 哈希破解"
description_ar: "يخمّن تجزئات كلمات المرور باستخدام Hashcat، ويغطي تحديد نوع التجزئة، وأنماط الهجوم القائمة على القواميس/القوة الغاشمة/القواعد، وإنشاء قواعد مخصصة، وقياس GPU، والتقارير عن قوة كلمات المرور/الامتثال. استخدمه لاختبار الاختراق المصرّح به أو التدقيق الأمني الذي يحتاج إلى تقييم قوة كلمات المرور أو تخمين التجزئات الملتقطة."
description_zh: "使用 Hashcat 进行密码哈希识别与破解，涵盖字典、暴力、规则攻击模式、自定义规则编写、GPU 基准测试以及密码强度与合规报告，适用于授权渗透测试和密码策略审计。"
examples_zh:
  - "这批 NTLM 哈希用 hashcat 跑字典加规则破解，顺便告诉我哪个密码强度最弱"
  - "做一次 GPU 基准测试，评估我们的密码策略演练需要多久才能跑完"
examples_ar:
  - "استخدم تخمين التجزئات بـ Hashcat لهذه المهمة"
  - "ساعدني في تطبيق تخمين التجزئات بـ Hashcat على مشروعي الحالي"
---
# Performing Hash Cracking with Hashcat

## Overview

Hash cracking is an essential skill for penetration testers and security auditors to evaluate password strength. Hashcat is the world's fastest password recovery tool, supporting over 300 hash types with GPU acceleration. This skill covers using hashcat for authorized password auditing, understanding attack modes, creating effective rule sets, and generating hash analysis reports. This is strictly for authorized penetration testing and password policy assessment.


## When to Use

- When conducting security assessments that involve performing hash cracking with hashcat
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Familiarity with cryptography concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Objectives

- Identify hash types from captured hashes
- Execute dictionary, brute-force, and rule-based attacks
- Create custom hashcat rules for targeted cracking
- Analyze password strength from cracking results
- Generate compliance reports on password policy effectiveness
- Benchmark GPU performance for hash cracking

## Key Concepts

### Hashcat Attack Modes

| Mode | Flag | Description | Use Case |
|------|------|-------------|----------|
| Dictionary | -a 0 | Wordlist attack | Known password patterns |
| Combination | -a 1 | Combine two wordlists | Compound passwords |
| Brute-force | -a 3 | Mask-based enumeration | Short passwords |
| Rule-based | -a 0 -r | Dictionary + transformation rules | Complex variations |
| Hybrid | -a 6/7 | Wordlist + mask | Passwords with appended numbers |

### Common Hash Types

| Hash Mode | Type | Example Use |
|-----------|------|-------------|
| 0 | MD5 | Legacy web apps |
| 100 | SHA-1 | Legacy systems |
| 1000 | NTLM | Windows credentials |
| 1800 | sha512crypt | Linux /etc/shadow |
| 3200 | bcrypt | Modern web apps |
| 13100 | Kerberos TGS-REP | Active Directory |

## Security Considerations

- Only perform hash cracking with explicit written authorization
- Secure all captured hash data in transit and at rest
- Report all cracked passwords immediately to asset owners
- Use results to improve password policies, not exploit users
- Destroy cracked password data after engagement concludes
- Follow rules of engagement for penetration test scope

## Validation Criteria

- [ ] Hash type identification is correct
- [ ] Dictionary attack cracks weak passwords
- [ ] Rule-based attack cracks policy-compliant passwords
- [ ] Mask attack cracks short passwords
- [ ] Results report shows password strength distribution
- [ ] All operations performed within authorized scope
