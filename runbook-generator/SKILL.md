---
name: runbook-generator
name_ar: "مولّد أدلة التشغيل"
description: >-
  Use when a service needs runbooks for deploy, incident response, maintenance
  or rollback, before launch. Generates them per environment with
  runbook_generator.py.
author: alirezarezvani
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - runbook
  - generator
examples:
  - Use runbook generator for this task
  - Help me apply runbook generator to my current project
name_zh: "运维手册生成"
description_ar: "يُستخدم عندما تحتاج خدمة إلى أدلة تشغيل للنشر أو الاستجابة للحوادث أو الصيانة أو التراجع، قبل الإطلاق. يولّدها لكل بيئة باستخدام runbook_generator.py."
description_zh: >-
  根据服务名称快速生成部署、事件响应、维护和回滚场景的运维手册，包含启停、健康检查、升级路径等标准章节，并支持按环境定制。
examples_zh:
  - "给支付服务生成一套包含部署和回滚步骤的运维手册"
  - "帮我写一份数据库故障的事件响应 runbook"
examples_ar:
  - "استخدم مولّد أدلة التشغيل لهذه المهمة"
  - "ساعدني في تطبيق مولّد أدلة التشغيل على مشروعي الحالي"
---

# Runbook Generator

**Tier:** POWERFUL  
**Category:** Engineering  
**Domain:** DevOps / Site Reliability Engineering

---

## Overview

Generate operational runbooks quickly from a service name, then customize for deployment, incident response, maintenance, and rollback workflows.

## Core Capabilities

- Runbook skeleton generation from a CLI
- Standard sections for start/stop/health/rollback
- Structured escalation and incident handling placeholders
- Reference templates for deployment and incident playbooks

---

## When to Use

- A service has no runbook and needs a baseline immediately
- Existing runbooks are inconsistent across teams
- On-call onboarding requires standardized operations docs
- You need repeatable runbook scaffolding for new services

---

## Quick Start

```bash
# Print runbook to stdout
python3 scripts/runbook_generator.py payments-api

# Write runbook file
python3 scripts/runbook_generator.py payments-api --owner platform --output docs/runbooks/payments-api.md
```

---

## Recommended Workflow

1. Generate the initial skeleton with `scripts/runbook_generator.py`.
2. Fill in service-specific commands and URLs.
3. Add verification checks and rollback triggers.
4. Dry-run in staging.
5. Store runbook in version control near service code.

---

## Reference Docs

- `references/runbook-templates.md`

---

## Common Pitfalls

- Missing rollback triggers or rollback commands
- Steps without expected output checks
- Stale ownership/escalation contacts
- Runbooks never tested outside of incidents

## Best Practices

1. Keep every command copy-pasteable.
2. Include health checks after every critical step.
3. Validate runbooks on a fixed review cadence.
4. Update runbook content after incidents and postmortems.
