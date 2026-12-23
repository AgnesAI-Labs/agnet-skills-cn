---
name: cost-analysis
name_ar: "تحليل التكاليف"
name_zh: "Azure 账单分析"
description_ar: "حلّل إنفاق Azure الفعلي وتغييرات الفاتورة وتكاليف AKS أو AI. متى: «تفصيل تكلفة Azure»، «أغلى الموارد»، «لماذا زادت فاتورتي»، «ارتفاع التكلفة»، «رسم غير متوقع»، «رسوم Cosmos DB»، «تكاليف نماذج Foundry»، «تكلفة عنقود AKS»، «تكلفة مساحة الاسم»، «تمكين تحليل تكلفة AKS»، «سعة AKS الخاملة». لا تستخدمه من أجل: التوقعات، أو تقديرات التسعير، أو ضبط الحجم، أو الالتزامات، أو الميزانيات."
description: "Analyze actual Azure spend, bill changes, and AKS or AI costs. WHEN: \"Azure cost breakdown\", \"most expensive resources\", \"why did my bill increase\", \"cost spike\", \"unexpected charge\", \"Cosmos DB charges\", \"Foundry model costs\", \"AKS cluster cost\", \"namespace cost\", \"enable AKS cost analysis\", \"idle AKS capacity\". DO NOT USE FOR: forecasts, pricing estimates, rightsizing, commitments, or budgets."
description_zh: "分析 Azure 实际支出、账单变化与 AKS/AI 成本：成本分解、最贵资源、账单上涨归因、成本尖峰与意外扣费。分析已发生的花费时使用；预测、定价、缩容与承诺折扣不在此列。"
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
examples:
  - "Why did my Azure bill increase?"
  - "Show the most expensive resources this month"
examples_zh:
  - "我的 Azure 账单为什么涨了？"
  - "看看这个月最贵的资源"
examples_ar:
  - "لماذا زادت فاتورة Azure الخاصة بي؟"
  - "أظهر أغلى الموارد هذا الشهر"
author: Microsoft
version: 1.1.2
tags:
  - cost
  - analysis
  - business
  - microsoft
license: MIT
---

# Azure Cost Analysis

## Quick Reference

| Intent | Workflow | Primary tools |
|--------|----------|---------------|
| Query historical spend | [Cost query](references/cost-query/workflow.md) | `query_costs` |
| Explain a spike | [Cost investigation](references/cost-investigation.md) | `query_costs`, Resource Graph |
| Analyze AKS spend | [AKS cost analysis](references/aks-cost-analysis.md) | `query_aks_costs`, Resource Graph |
| Analyze AI service spend | [AI cost analysis](references/ai-cost-analysis.md) | `query_costs` |

## When to Use This Skill

Use for spend, anomalies, and AKS or AI allocation.

## MCP Tools

Use cost tools and Resource Graph first. If an operation is unavailable, follow
[fallback and safety](references/tools-and-safety.md).

## Workflow

1. Confirm scope, period, currency, and breakdown.
2. Load only the matching workflow above.
3. Never transform MCP results in a shell or interpreter; request tool-side
   totals, grouping, sorting, or bounded follow-up queries.
4. Respect row limits and label incomplete data.
5. Separate measured cost from inferred causes and recommendations.

## Error Handling

| Error | Action |
|-------|--------|
| Access denied | Name the required scope and role. |
| Empty result | Distinguish no data from unavailable data. |
| Multiple currencies | Report each currency separately. |
| Server error | Retry once; then stop with the trace ID. |
