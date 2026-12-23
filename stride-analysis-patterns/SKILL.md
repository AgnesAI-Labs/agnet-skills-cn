---
name: stride-analysis-patterns
name_ar: "أنماط تحليل STRIDE"
description: >-
  Apply STRIDE methodology to systematically identify threats. Use when
  analyzing system security, conducting threat modeling sessions, or creating
  security documentation.
author: wshobson
version: 1.0.0
license: MIT
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
tags:
  - stride
  - analysis
  - patterns
examples:
  - Use stride analysis patterns for this task
  - Help me apply stride analysis patterns to my current project
name_zh: "STRIDE 威胁分析"
description_ar: "طبّق منهجية STRIDE لتحديد التهديدات بشكل منهجي. استخدمه عند تحليل أمن النظام، أو إجراء جلسات نمذجة التهديدات، أو إنشاء وثائق الأمن."
description_zh: >-
  应用 STRIDE 方法论系统识别安全威胁，覆盖六类威胁分类和威胁分析矩阵，适用于系统架构安全评审、威胁建模会议、安全设计决策以及合规审计文档准备。
examples_zh:
  - "帮我用 STRIDE 对这套支付系统的架构做一次威胁建模"
  - "给我们的微服务设计写一份 STRIDE 威胁分析文档"
examples_ar:
  - "استخدم أنماط تحليل STRIDE لهذه المهمة"
  - "ساعدني في تطبيق أنماط تحليل STRIDE على مشروعي الحالي"
---

# STRIDE Analysis Patterns

Systematic threat identification using the STRIDE methodology.

## When to Use This Skill

- Starting new threat modeling sessions
- Analyzing existing system architecture
- Reviewing security design decisions
- Creating threat documentation
- Training teams on threat identification
- Compliance and audit preparation

## Core Concepts

### 1. STRIDE Categories

```
S - Spoofing       → Authentication threats
T - Tampering      → Integrity threats
R - Repudiation    → Non-repudiation threats
I - Information    → Confidentiality threats
    Disclosure
D - Denial of      → Availability threats
    Service
E - Elevation of   → Authorization threats
    Privilege
```

### 2. Threat Analysis Matrix

| Category            | Question                                  | Control Family |
| ------------------- | ----------------------------------------- | -------------- |
| **Spoofing**        | Can attacker pretend to be someone else?  | Authentication |
| **Tampering**       | Can attacker modify data in transit/rest? | Integrity      |
| **Repudiation**     | Can attacker deny actions?                | Logging/Audit  |
| **Info Disclosure** | Can attacker access unauthorized data?    | Encryption     |
| **DoS**             | Can attacker disrupt availability?        | Rate limiting  |
| **Elevation**       | Can attacker gain higher privileges?      | Authorization  |

## Templates and detailed worked examples

Full template library lives in `references/details.md`. Read that file when you need concrete templates for this skill.

## Best Practices

### Do's

- **Involve stakeholders** - Security, dev, and ops perspectives
- **Be systematic** - Cover all STRIDE categories
- **Prioritize realistically** - Focus on high-impact threats
- **Update regularly** - Threat models are living documents
- **Use visual aids** - DFDs help communication

### Don'ts

- **Don't skip categories** - Each reveals different threats
- **Don't assume security** - Question every component
- **Don't work in isolation** - Collaborative modeling is better
- **Don't ignore low-probability** - High-impact threats matter
- **Don't stop at identification** - Follow through with mitigations
