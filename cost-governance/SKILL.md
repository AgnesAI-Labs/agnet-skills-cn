---
name: cost-governance
name_ar: "حكم التكاليف"
name_zh: "Azure 成本治理"
description_ar: "احكم تكاليف Azure بالميزانيات والتنبيهات والتسميات وقيود السياسة. متى: «صحة ميزانية Azure»، «تجاوز ميزانية مضبوطة»، «اعرض ميزانيات Azure»، «أنشئ ميزانية Azure»، «تنبيهات الميزانية»، «تغطية الميزانية»، «تسميات CostCenter المفقودة»، «SKUs الـ VM المسموحة»، «مناطق Azure المسموحة»، «هل سيُرفض هذا الـ SKU»، «حواجز التكلفة». لا تستخدمه من أجل: توقعات أهداف التخطيط، أو تحقيقات الفواتير، أو التسعير، أو ضبط الحجم، أو الالتزامات."
description: "Govern Azure costs with budgets, alerts, tags, and policy restrictions. WHEN: \"Azure budget health\", \"configured budget overrun\", \"list Azure budgets\", \"create Azure budget\", \"budget alerts\", \"budget coverage\", \"missing CostCenter tags\", \"allowed VM SKUs\", \"allowed Azure regions\", \"would this SKU be denied\", \"cost guardrails\". DO NOT USE FOR: planning-target forecasts, bill investigations, pricing, rightsizing, or commitments."
description_zh: "用预算、告警、标签与策略限制治理 Azure 成本：预算健康度、超支告警、CostCenter 标签缺失、允许的 VM SKU 与区域、成本护栏。管预算和护栏时使用；账单调查与预估不在此列。"
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
examples:
  - "Check the health of our Azure budgets"
  - "Which resources are missing CostCenter tags?"
examples_zh:
  - "看看我们 Azure 预算的健康状况"
  - "哪些资源缺 CostCenter 标签？"
examples_ar:
  - "افحص صحة ميزانيات Azure لدينا"
  - "أي الموارد تفتقد تسميات CostCenter؟"
author: Microsoft
version: 1.0.1
tags:
  - cost
  - governance
  - business
  - microsoft
license: MIT
---

# Cost Governance

## Quick Reference

| Intent | Workflow | Primary tools |
|--------|----------|---------------|
| Check budget status | [Budget health](references/budget-health.md) | `list_budgets`, `forecast_costs`, `query_costs`, `list_alerts` |
| Configure a budget | [Budget setup](references/budget-setup.md) | Cost tools, `create_budget` |
| Review guardrails | [Guardrails](references/guardrails.md) | Resource Graph, `list_budgets` |

## When to Use This Skill

Use for budgets, alerts, tags, and policy.

## MCP Tools

Use cost tools for budgets; Resource Graph for guardrails. Writes need
confirmed scope, amount, thresholds, and recipients. Fallback:
[API mappings](references/tool-fallback.md).

## Workflow

1. Confirm scope and load the matching workflow.
2. Never transform MCP results in a shell or interpreter; request tool-side
   filtering or bounded follow-up queries.
3. Distinguish access failures from empty results.
4. Report gaps without implying budgets cap spend.

## Error Handling

| Error | Action |
|-------|--------|
| Access denied | Name missing permission. |
| No budget or forecast | Report unavailable data, not zero. |
| Multiple currencies | Never sum or compare across currencies. |
| Write conflict | Preserve the budget. |
| Server error | Retry once; then stop with the trace ID. |
