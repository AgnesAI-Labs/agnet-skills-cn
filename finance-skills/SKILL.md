---
name: finance-skills
name_ar: "توجيه مهارات التمويل"
description: >-
  Pick the right finance skill: ratios, DCF, forecasts (financial-analyst), ARR,
  churn, CAC, LTV (saas-metrics-coach), month-end-close. Use whenever a finance
  ask is vague.
author: Alireza Rezvani
version: 2.9.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - finance
  - financial-analysis
  - dcf
  - valuation
  - budgeting
examples:
  - Use finance skills for this task
  - Help me apply finance skills to my current project
name_zh: "财务技能路由"
description_ar: "اختر مهارة التمويل المناسبة: النسب، DCF، التوقعات (financial-analyst)، ARR، التسرّب، CAC، LTV (saas-metrics-coach)، إقفال الشهر. استخدمها كلما كان طلب التمويل غامضًا."
description_zh: >-
  财务类请求不明确时，把问题路由到合适的财务技能：比率分析和 DCF 估值、滚动预测交给 financial-analyst，ARR、流失率、CAC、LTV 交给 saas-metrics-coach，也可导向月末结账等流程。
examples_zh:
  - "帮我看下公司财务情况怎么样，但我也说不清具体该分析什么"
  - "我这个 SaaS 业务该做财报分析还是看运营指标，帮我判断一下"
examples_ar:
  - "استخدم توجيه مهارات التمويل لهذه المهمة"
  - "ساعدني في تطبيق توجيه مهارات التمويل على مشروعي الحالي"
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
