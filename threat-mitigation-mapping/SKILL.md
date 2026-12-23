---
name: threat-mitigation-mapping
name_ar: "ربط التهديدات بإجراءات التخفيف"
description: >-
  Map identified threats to appropriate security controls and mitigations. Use
  when prioritizing security investments, creating remediation plans, or
  validating control effectiveness.
author: wshobson
version: 1.0.0
license: MIT
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
tags:
  - threat
  - mitigation
  - mapping
examples:
  - Use threat mitigation mapping for this task
  - Help me apply threat mitigation mapping to my current project
name_zh: "威胁缓解映射"
description_ar: "ربط التهديدات المحددة بضوابط الأمان وإجراءات التخفيف المناسبة. يُستخدم عند ترتيب أولويات الاستثمارات الأمنية، أو إنشاء خطط المعالجة، أو التحقق من فعالية الضوابط."
description_zh: >-
  将已识别的威胁映射到合适的安全控制和缓解措施，用于安全投资优先级排序、制定修复计划、验证控制覆盖度和设计纵深防御。
examples_zh:
  - "把这些已识别的风险映射到具体的安全控制，并给出修复路线图"
  - "帮我检查现有的安全措施能不能覆盖这些威胁，还缺哪些控制"
examples_ar:
  - "استخدم ربط التهديدات بإجراءات التخفيف لهذه المهمة"
  - "ساعدني في تطبيق ربط التهديدات بإجراءات التخفيف على مشروعي الحالي"
---

# Threat Mitigation Mapping

Connect threats to controls for effective security planning.

## When to Use This Skill

- Prioritizing security investments
- Creating remediation roadmaps
- Validating control coverage
- Designing defense-in-depth
- Security architecture review
- Risk treatment planning

## Core Concepts

### 1. Control Categories

```
Preventive ────► Stop attacks before they occur
   │              (Firewall, Input validation)
   │
Detective ─────► Identify attacks in progress
   │              (IDS, Log monitoring)
   │
Corrective ────► Respond and recover from attacks
                  (Incident response, Backup restore)
```

### 2. Control Layers

| Layer           | Examples                             |
| --------------- | ------------------------------------ |
| **Network**     | Firewall, WAF, DDoS protection       |
| **Application** | Input validation, authentication     |
| **Data**        | Encryption, access controls          |
| **Endpoint**    | EDR, patch management                |
| **Process**     | Security training, incident response |

### 3. Defense in Depth

```
                    ┌──────────────────────┐
                    │      Perimeter       │ ← Firewall, WAF
                    │   ┌──────────────┐   │
                    │   │   Network    │   │ ← Segmentation, IDS
                    │   │  ┌────────┐  │   │
                    │   │  │  Host  │  │   │ ← EDR, Hardening
                    │   │  │ ┌────┐ │  │   │
                    │   │  │ │App │ │  │   │ ← Auth, Validation
                    │   │  │ │Data│ │  │   │ ← Encryption
                    │   │  │ └────┘ │  │   │
                    │   │  └────────┘  │   │
                    │   └──────────────┘   │
                    └──────────────────────┘
```

## Templates and detailed worked examples

Full template library and detailed mitigation/control mappings live in `references/details.md`. Read that file when you need the concrete templates for: Mitigation Model, Defense in Depth scoring, Executive Summary scaffolding, Critical Gaps reporting, Recommendations, Implementation Roadmap, Results by Control.

## Best Practices

### Do's

- **Map all threats** - No threat should be unmapped
- **Layer controls** - Defense in depth is essential
- **Mix control types** - Preventive, detective, corrective
- **Track effectiveness** - Measure and improve
- **Review regularly** - Controls degrade over time

### Don'ts

- **Don't rely on single controls** - Single points of failure
- **Don't ignore cost** - ROI matters
- **Don't skip testing** - Untested controls may fail
- **Don't set and forget** - Continuous improvement
- **Don't ignore people/process** - Technology alone isn't enough
