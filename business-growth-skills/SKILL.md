---
name: business-growth-skills
description: >-
  Use when a growth request needs routing between customer-success-manager,
  sales-engineer, revenue-operations, contract-and-proposal-writer and
  support-ops.
author: Alireza Rezvani
version: 2.9.0
license: MIT
source_url: >-
  https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/business-growth/skills/business-growth-skills
category: business
category_name: Business Operations
category_name_zh: 商业运营
tags:
  - business
  - customer-success
  - sales
  - revenue-operations
  - growth
examples:
  - Use business growth skills for this task
  - Help me apply business growth skills to my current project
name_zh: 业务增长技能路由
description_zh: 将业务增长需求路由至客户成功、售前工程、营收运营、合同撰写或客服运营等专属技能。
examples_zh:
  - 使用业务增长技能路由完成此任务
  - 帮我将当前项目的增长需求分配给合适的技能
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
