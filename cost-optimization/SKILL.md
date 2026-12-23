---
name: cost-optimization
name_ar: "تحسين التكاليف"
name_zh: "Azure 成本瘦身"
description_ar: "حسّن موارد Azure القائمة وحلّل Reservations أو Savings Plans. متى: «حسّن تكاليف Azure»، «خفّض الإنفاق السحابي»، «اضبط حجم الموارد»، «اعثر على موارد خاملة»، «قرص يتيم»، «VM محذوفة لا تزال محتسبة»، «IP عام لا يزال محتسباً»، «استخدام الحجز»، «تغطية Savings Plan»، «توصية الالتزام»، «لماذا لا يزال pay-as-you-go محتسباً». لا تستخدمه من أجل: ارتفاعات التكلفة، أو التوقعات، أو تقديرات التسعير، أو الميزانيات، أو الحكم."
description: "Optimize existing Azure resources and analyze Reservations or Savings Plans. WHEN: \"optimize Azure costs\", \"reduce cloud spending\", \"rightsize resources\", \"find idle resources\", \"orphaned disk\", \"deleted VM still charged\", \"public IP still charging\", \"reservation utilization\", \"Savings Plan coverage\", \"commitment recommendation\", \"why is pay-as-you-go still charged\". DO NOT USE FOR: cost spikes, forecasts, pricing estimates, budgets, or governance."
description_zh: "优化存量 Azure 资源并分析预留实例与节省计划：缩容 rightsize、闲置资源、孤儿磁盘、已删 VM 仍计费、预留利用率与承诺折扣建议。想降低云支出时使用；成本尖峰与预算治理不在此列。"
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
examples:
  - "Rightsize our oversized Azure VMs"
  - "Why is a deleted VM still charging us?"
examples_zh:
  - "把我们超配的 Azure 虚拟机缩一缩"
  - "删掉的 VM 为什么还在计费？"
examples_ar:
  - "اضبط حجم VMs الـ Azure كبيرة الحجم لدينا"
  - "لماذا لا تزال VM محذوفة تحتسب علينا؟"
author: Microsoft
version: 1.0.2
tags:
  - cost
  - optimization
  - business
  - microsoft
license: MIT
---

# Azure Cost Optimization

## Quick Reference

| Intent | Workflow | Primary tools |
|--------|----------|---------------|
| Reduce waste or rightsize | [Optimization](references/optimization.md) | Cost and Resource Graph tools |
| Review commitments | [Commitments](references/commitments.md) | `list_benefit_utilization`, `list_reservation_transactions`, `get_benefit_recommendations` |

## When to Use This Skill

Use for waste, rightsizing, and commitments.

## MCP Tools

Use cost and Resource Graph tools for optimization and benefit tools for
commitments. Validate queries. Fallback: [API mappings](references/tool-fallback.md).

## Workflow

1. Confirm scope, period, currency, and commitment intent.
2. Load only the matching workflow above.
3. Never transform MCP results in a shell or interpreter; request validated
   server-side projection, aggregation, or bounded follow-up queries.
4. Separate measured cost, reported savings, and qualitative opportunities.
5. Recommend changes only; do not delete, resize, purchase, or deploy resources.

## Error Handling

| Error | Action |
|-------|--------|
| Access denied | Name the scope and permission. |
| Multiple currencies | Group and report each currency separately. |
| Missing evidence | State the gap; do not invent values. |
| Server error | Retry once; then report the trace ID. |
