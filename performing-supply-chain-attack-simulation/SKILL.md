---
name: "performing-supply-chain-attack-simulation"
name_ar: "محاكاة هجوم سلسلة التوريد"
description: >-
  Simulates and detects software supply chain attacks: typosquatting detection via Levenshtein distance against popular PyPI package names, dependency confusion testing against private registries, SHA-256 package hash verification, and known-CVE scanning with pip-audit. Use when auditing a project's dependencies for malicious or confused packages, or when assessing package-registry supply-chain risk.
author: "mahipal"
version: "1.0"
license: Apache-2.0
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - supply
  - chain
  - attack
  - simulation
examples:
  - Use performing supply chain attack simulation for this task
  - Help me apply performing supply chain attack simulation to my current project
name_zh: "软件供应链攻击模拟检测"
description_ar: "يحاكي ويكتشف هجمات سلسلة توريد البرمجيات: كشف typosquatting بمسافة Levenshtein مقابل أسماء حزم PyPI الشائعة، واختبار التباس التبعيات ضد السجلات الخاصة، والتحقق من تجزئة الحزم بـ SHA-256، وفحص CVEs المعروفة بـ pip-audit. استخدمه عند تدقيق تبعيات مشروع بحثًا عن حزم خبيثة أو ملتبسة، أو تقييم مخاطر سلسلة التوريد لسجل الحزم."
description_zh: "模拟并检测软件供应链攻击：用 Levenshtein 距离识别仿冒 PyPI 包的抢注包，测试私有源依赖混淆，做 SHA-256 完整性校验并用 pip-audit 扫描已知 CVE，适用于审计项目依赖的供应链风险。"
examples_zh:
  - "帮我检查项目依赖里有没有和常用 PyPI 包名字很像的仿冒包"
  - "用 pip-audit 扫一下这个 requirements.txt 并验证包哈希有没有被篡改"
examples_ar:
  - "استخدم محاكاة هجوم سلسلة التوريد لهذه المهمة"
  - "ساعدني في تطبيق محاكاة هجوم سلسلة التوريد على مشروعي الحالي"
---

# Performing Supply Chain Attack Simulation

## Overview

Software supply chain attacks exploit trust in package registries through typosquatting (registering names similar to popular packages), dependency confusion (publishing higher-version public packages matching private names), and compromised package distribution. This skill detects these attack vectors by computing Levenshtein distance between package names and popular PyPI packages, verifying package integrity via SHA-256 hash comparison, scanning for known CVEs with pip-audit, and testing dependency resolution order for confusion vulnerabilities.


## When to Use

- When conducting security assessments that involve performing supply chain attack simulation
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Python 3.9+ with `pip-audit`, `Levenshtein`, `requests`
- Access to PyPI JSON API (https://pypi.org/pypi/{package}/json)
- Network access for package metadata retrieval


> **Legal Notice:** This skill is for authorized security testing and educational purposes only. Unauthorized use against systems you do not own or have written permission to test is illegal and may violate computer fraud laws.

## Key Detection Areas

1. **Typosquatting** — compare package names against top PyPI packages using edit distance thresholds
2. **Dependency confusion** — check if internal package names exist on public PyPI with higher version numbers
3. **Hash verification** — download packages and verify SHA-256 digests match published hashes
4. **Vulnerability scanning** — audit installed packages against OSV and PyPA advisory databases
5. **Metadata anomalies** — flag packages with suspicious author emails, missing homepages, or very recent first upload dates

## Output

JSON report with risk scores per package, detected attack vectors, hash verification results, and CVE findings.
