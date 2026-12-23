---
name: ra-qm-skills
name_ar: "توجيه مهارات الجودة والامتثال التنظيمي"
description: >-
  Router for regulatory and quality skills: ISO 13485, MDR, FDA, ISO 14971,
  CAPA, ISO 27001, ISO 42001, EU AI Act, GDPR, SOC 2. Use whenever a compliance
  request fits no single one.
author: Alireza Rezvani
version: 2.9.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - regulatory
  - quality-management
  - iso-13485
  - mdr
  - fda
  - iso-27001
examples:
  - Use ra qm skills for this task
  - Help me apply ra qm skills to my current project
name_zh: "法规质量技能路由"
description_ar: "موجّه لمهارات الامتثال والجودة: ISO 13485، وMDR، وFDA، وISO 14971، وCAPA، وISO 27001، وISO 42001، وقانون الذكاء الاصطناعي الأوروبي، وGDPR، وSOC 2. استخدمه كلما لم يناسب طلب امتثال أي مهارة واحدة."
description_zh: >-
  医疗科技与健康科技组织的合规技能路由，根据请求分发到 ISO 13485、MDR、FDA、ISO 14971、CAPA、ISO 27001、EU AI Act、GDPR、SOC 2 等 15 个合规技能之一。
examples_zh:
  - "我们要把 AI 医疗器械卖到欧盟，应该先看哪些合规要求"
  - "这个请求同时涉及 GDPR 和 ISO 27001，帮我判断该用哪个合规技能"
examples_ar:
  - "استخدم توجيه مهارات الجودة والامتثال التنظيمي لهذه المهمة"
  - "ساعدني في تطبيق توجيه مهارات الجودة والامتثال التنظيمي على مشروعي الحالي"
---

# Regulatory Affairs & Quality Management Skills — Router

This plugin bundles **15 compliance skills** for HealthTech/MedTech organizations (this router is the 16th folder under `ra-qm-team/skills/`). Each skill is self-contained.

## Routing table

Match the request, then load `ra-qm-team/skills/<skill>/SKILL.md`. If multiple rows match, ask one clarifying question first.

| Request signals | Skill | Path |
|---|---|---|
| Regulatory strategy, pathway selection, submissions planning | regulatory-affairs-head | `skills/regulatory-affairs-head/` |
| Management review, quality KPIs, QMR governance | quality-manager-qmr | `skills/quality-manager-qmr/` |
| ISO 13485 QMS implementation, process control | quality-manager-qms-iso13485 | `skills/quality-manager-qms-iso13485/` |
| ISO 14971 risk analysis, FMEA, risk files | risk-management-specialist | `skills/risk-management-specialist/` |
| Root cause analysis, corrective/preventive actions | capa-officer | `skills/capa-officer/` |
| Document control, 21 CFR Part 11, DHF/DMR/DHR | quality-documentation-manager | `skills/quality-documentation-manager/` |
| ISO 13485 internal audits, NC classification | qms-audit-expert | `skills/qms-audit-expert/` |
| ISO 27001 audit planning and execution | isms-audit-expert | `skills/isms-audit-expert/` |
| ISMS design, security risk assessment | information-security-manager-iso27001 | `skills/information-security-manager-iso27001/` |
| EU MDR classification, technical files, PSUR | mdr-745-specialist | `skills/mdr-745-specialist/` |
| FDA 510(k)/PMA/De Novo, QMSR | fda-consultant-specialist | `skills/fda-consultant-specialist/` |
| GDPR/DSGVO, DPIA, data subject rights | gdpr-dsgvo-expert | `skills/gdpr-dsgvo-expert/` |
| EU AI Act risk classification, obligations | eu-ai-act-specialist | `skills/eu-ai-act-specialist/` |
| ISO/IEC 42001 AI management system | iso42001-specialist | `skills/iso42001-specialist/` |
| SOC 2 Type I/II readiness, trust criteria | soc2-compliance | `skills/soc2-compliance/` |

## Quick start

```bash
# Example: route a risk-analysis request
cat ra-qm-team/skills/risk-management-specialist/SKILL.md
python3 ra-qm-team/skills/risk-management-specialist/scripts/risk_matrix_calculator.py --help
```

## Rules

- Route to exactly one skill, then follow that skill's workflow. This router ships no tools of its own.
- All outputs are decision support: final compliance determinations route to the named human owner (QMR, DPO, regulatory counsel) — never auto-decide.
- Verify regulatory citations against the current text (e.g., FDA QMSR effective 2026-02-02 replaced the legacy QSR subsections).
