---
name: gdpr-data-handling
name_ar: "معالجة البيانات وفق GDPR"
description: >-
  Implement GDPR-compliant data handling with consent management, data subject
  rights, and privacy by design. Use when building systems that process EU
  personal data, implementing privacy controls, or conducting GDPR compliance
  reviews.
author: wshobson
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - gdpr
  - data
  - handling
examples:
  - Use gdpr data handling for this task
  - Help me apply gdpr data handling to my current project
name_zh: "GDPR 数据处理实践"
description_ar: "تنفيذ معالجة بيانات متوافقة مع GDPR مع إدارة الموافقات وحقوق أصحاب البيانات والخصوصية بالتصميم. يُستخدم عند بناء أنظمة تعالج البيانات الشخصية للاتحاد الأوروبي، أو تنفيذ ضوابط خصوصية، أو إجراء مراجعات امتثال GDPR."
description_zh: >-
  提供符合 GDPR 的数据处理实现指南，涵盖个人数据分类、合法性基础、数据主体权利、同意管理和隐私优先架构设计。
examples_zh:
  - "帮我给用户数据表设计 GDPR 合规的保留期限和匿名化方案"
  - "这个系统要处理欧盟用户数据，帮我审查数据处理协议和同意流程"
examples_ar:
  - "استخدم معالجة البيانات وفق GDPR لهذه المهمة"
  - "ساعدني في تطبيق معالجة البيانات وفق GDPR على مشروعي الحالي"
---

# GDPR Data Handling

Practical implementation guide for GDPR-compliant data processing, consent management, and privacy controls.

## When to Use This Skill

- Building systems that process EU personal data
- Implementing consent management
- Handling data subject requests (DSRs)
- Conducting GDPR compliance reviews
- Designing privacy-first architectures
- Creating data processing agreements

## Core Concepts

### 1. Personal Data Categories

| Category               | Examples                    | Protection Level   |
| ---------------------- | --------------------------- | ------------------ |
| **Basic**              | Name, email, phone          | Standard           |
| **Sensitive (Art. 9)** | Health, religion, ethnicity | Explicit consent   |
| **Criminal (Art. 10)** | Convictions, offenses       | Official authority |
| **Children's**         | Under 16 data               | Parental consent   |

### 2. Legal Bases for Processing

```
Article 6 - Lawful Bases:
├── Consent: Freely given, specific, informed
├── Contract: Necessary for contract performance
├── Legal Obligation: Required by law
├── Vital Interests: Protecting someone's life
├── Public Interest: Official functions
└── Legitimate Interest: Balanced against rights
```

### 3. Data Subject Rights

```
Right to Access (Art. 15)      ─┐
Right to Rectification (Art. 16) │
Right to Erasure (Art. 17)       │ Must respond
Right to Restrict (Art. 18)      │ within 1 month
Right to Portability (Art. 20)   │
Right to Object (Art. 21)       ─┘
```

## Detailed worked examples and patterns

Detailed sections (starting with `## Implementation Patterns`) live in `references/details.md`. Read that file when the navigation summary above is insufficient.

## Best Practices

### Do's

- **Minimize data collection** - Only collect what's needed
- **Document everything** - Processing activities, legal bases
- **Encrypt PII** - At rest and in transit
- **Implement access controls** - Need-to-know basis
- **Regular audits** - Verify compliance continuously

### Don'ts

- **Don't pre-check consent boxes** - Must be opt-in
- **Don't bundle consent** - Separate purposes separately
- **Don't retain indefinitely** - Define and enforce retention
- **Don't ignore DSARs** - 30-day response required
- **Don't transfer without safeguards** - SCCs or adequacy decisions
