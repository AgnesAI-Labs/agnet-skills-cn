---
name: finance-skills
description: >-
  Pick the right finance skill: ratios, DCF, forecasts (financial-analyst), ARR,
  churn, CAC, LTV (saas-metrics-coach), month-end-close. Use whenever a finance
  ask is vague.
author: Alireza Rezvani
version: 2.9.0
license: MIT
source_url: >-
  https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/finance/skills/finance-skills
category: business
category_name: Business Operations
category_name_zh: 商业运营
tags:
  - finance
  - financial-analysis
  - dcf
  - valuation
  - budgeting
examples:
  - Use finance skills for this task
  - Help me apply finance skills to my current project
name_zh: 财务技能路由
description_zh: 当财务需求尚不明确时，快速路由至财务比率与 DCF、SaaS 指标或月末结账等对应专项技能。
examples_zh:
  - 使用财务技能路由处理此任务
  - 帮我将财务技能路由应用到当前项目中
---

# Finance Skills — Router

This plugin bundles the finance skills below plus this router. Each skill is self-contained.

## Routing table

| Request signals | Skill | Path |
|---|---|---|
| Ratio analysis, DCF valuation, budget variance, driver-based forecasts | financial-analyst | `skills/financial-analyst/` |
| ARR/MRR, churn, CAC/LTV, NRR, quick ratio, SaaS benchmarks | saas-metrics-coach | `skills/saas-metrics-coach/` |
| Month-end close, close calendar, bank or sub-ledger reconciliation, flux / variance explanations | month-end-close | `skills/month-end-close/` |

If both match (e.g., "value my SaaS company"), ask whether the user wants statement-level analysis (financial-analyst) or SaaS operating metrics (saas-metrics-coach).

## Quick start

```bash
# Example: route a statement-analysis request
cat finance/skills/financial-analyst/SKILL.md
python3 finance/skills/financial-analyst/scripts/ratio_calculator.py --help

# Or a SaaS metrics request
python3 finance/skills/saas-metrics-coach/scripts/metrics_calculator.py --help
```

## Related (packaged separately, not in this bundle)

- `finance/business-investment-advisor/` — investment thesis evaluation, ROI modeling (prompt-only skill, separate nested plugin)
- Root commands `/financial-health` and `/saas-health` wrap these skills' scripts.

## Rules

- Route to exactly one skill, then follow that skill's workflow. This router ships no tools of its own.
- Always validate financial outputs against the user's source data; outputs are analysis support, not investment advice.
