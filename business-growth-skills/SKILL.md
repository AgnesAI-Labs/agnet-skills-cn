---
name: business-growth-skills
name_ar: "مهارات نمو الأعمال"
description: >-
  Use when a growth request needs routing between customer-success-manager,
  sales-engineer, revenue-operations, contract-and-proposal-writer and
  support-ops.
author: Alireza Rezvani
version: 2.9.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - business
  - customer-success
  - sales
  - revenue-operations
  - growth
examples:
  - Use business growth skills for this task
  - Help me apply business growth skills to my current project
name_zh: "业务增长技能路由"
description_ar: "تُستخدم عندما يحتاج طلب نمو إلى توجيه بين customer-success-manager وsales-engineer وrevenue-operations وcontract-and-proposal-writer وsupport-ops."
description_zh: >-
  增长类需求的路由入口，根据请求分发到客户成功经理、销售工程师、营收运营、合同与方案撰写、支持运营五个子技能，并说明各自适用场景与调用规则。
examples_zh:
  - "我们续约率在下降，应该用哪个技能来诊断客户成功问题"
  - "有客户要报价合同，帮我路由到合同与方案撰写相关的技能"
examples_ar:
  - "استخدم مهارات نمو الأعمال لهذه المهمة"
  - "ساعدني في تطبيق مهارات نمو الأعمال على مشروعي الحالي"
---

# Business & Growth Skills — Router

This plugin bundles **5 skills** (this router is the 6th folder under `business-growth/skills/`). Each skill is self-contained.

## Routing table

Match the request, then load `business-growth/skills/<skill>/SKILL.md`. If multiple rows match, ask one clarifying question first.

| Request signals | Skill | Path |
|---|---|---|
| Customer health scores, churn risk, expansion plays | customer-success-manager | `skills/customer-success-manager/` |
| RFP/RFI coverage, competitive positioning, PoC plans | sales-engineer | `skills/sales-engineer/` |
| Pipeline coverage, forecast accuracy (MAPE), GTM efficiency | revenue-operations | `skills/revenue-operations/` |
| Proposals, contracts, statements of work, DPAs | contract-and-proposal-writer | `skills/contract-and-proposal-writer/` |
| Support SLAs, agent staffing (Erlang C), ticket deflection | support-ops | `skills/support-ops/` |

## Quick start

```bash
# Example: route an account-health request
cat business-growth/skills/customer-success-manager/SKILL.md
python3 business-growth/skills/customer-success-manager/scripts/health_score_calculator.py --help
```

## Rules

- Route to exactly one skill, then follow that skill's workflow. This router ships no tools of its own.
- Use the skills' Python scorers for metrics, not manual estimates; deal/contract outputs are drafts for human legal/commercial review.
