---
name: cost-estimation
name_ar: "تقدير التكاليف"
name_zh: "Azure 成本预估"
description_ar: "توقّع إنفاق Azure وسعّر الموارد أو أحمال العمل المخططة. متى: «توقع إنفاق Azure»، «توقع تكلفة الشهر القادم»، «قارن التوقع بهدف التخطيط»، «كم سيكلف Azure»، «قدّر تكلفة VM»، «قارن مستويات التخزين»، «قارن مناطق Azure»، «سعر التجزئة»، «بطاقة أسعار EA»، «قائمة الأسعار المتفاوض عليها». لا تستخدمه من أجل: صحة الميزانية المضبوطة أو التنبيهات، أو تحليل الفواتير، أو ارتفاعات التكلفة، أو ضبط الحجم، أو الالتزامات."
description: "Forecast Azure spend and price planned resources or workloads. WHEN: \"forecast Azure spending\", \"project next month cost\", \"compare forecast to my planning target\", \"how much will Azure cost\", \"estimate VM cost\", \"compare storage tiers\", \"compare Azure regions\", \"retail price\", \"EA rate card\", \"negotiated pricesheet\". DO NOT USE FOR: configured budget health or alerts, bill analysis, cost spikes, rightsizing, or commitments."
description_zh: "预测 Azure 支出并为计划中的资源或工作负载定价：支出预测、下月成本推演、VM 估价、存储层与区域对比、零售价与协议价。做预估时使用；预算告警与账单分析不在此列。"
category: professional
category_name: Professional Domains
category_name_zh: 专业领域
category_name_ar: "المجالات المهنية"
examples:
  - "Forecast our Azure spending next month"
  - "How much will this VM cost per month?"
examples_zh:
  - "预测一下我们下个月的 Azure 支出"
  - "这台虚拟机每月要花多少钱？"
examples_ar:
  - "توقّع إنفاقنا على Azure الشهر القادم"
  - "كم ستكلف هذه الـ VM شهرياً؟"
author: Microsoft
version: 1.1.1
tags:
  - cost
  - estimation
  - professional
  - microsoft
license: MIT
---

# Azure Cost Estimation

## Quick Reference

| Intent | Workflow | Primary tools |
|--------|----------|---------------|
| Forecast existing spend | [Cost forecast](references/cost-forecast/workflow.md) | `forecast_costs` |
| Price planned resources | [Pricing estimate](references/pricing-estimate.md) | Pricing tools |

## When to Use This Skill

Use for forecasts, pricing, and planning targets.

## MCP Tools

| Tool | Use |
|------|-----|
| `forecast_costs` | Forecast a scope. |
| `get_retail_prices` | Get public prices. |
| `start_pricesheet_download`, `get_pricesheet_status` | Get Enterprise Agreement (EA) or Microsoft Customer Agreement (MCA) prices. |

Fallback: [API mappings](references/tool-fallback.md).

## Workflow

1. Distinguish forecasts from hypothetical pricing.
2. Confirm scope, assumptions, period, region, OS, and currency.
3. Load the matching workflow and label every value type.
4. Never transform MCP results in a shell or interpreter; request tool-side
   filtering or bounded follow-up queries.

## Error Handling

| Error | Action |
|-------|--------|
| Ambiguous meter | Ask for OS, term, tier, or usage. |
| Forecast unavailable | Explain the history requirement. |
| Pricesheet pending | Honor the returned polling interval. |
| Multiple currencies | Never combine currencies. |
| Server error | Retry once; then report the trace ID. |
