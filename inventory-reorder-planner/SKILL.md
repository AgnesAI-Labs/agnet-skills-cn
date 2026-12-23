---
name: inventory-reorder-planner
name_ar: "مخطط إعادة طلب المخزون"
description: >-
  Turn sales history and current stock counts into reorder points, order
  quantities, and a this-week purchase list -- so a product business stops
  stocking out of winners and stops burying cash in losers. Handles seasonality,
  supplier lead times, and the dead-stock cleanup.
author: OneWave-AI
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - inventory
  - reorder
  - planner
examples:
  - Use inventory reorder planner for this task
  - Help me apply inventory reorder planner to my current project
name_zh: "库存补货规划"
description_ar: "يحول سجل المبيعات وأعداد المخزون الحالية إلى نقاط إعادة طلب وكميات طلب وقائمة شراء لهذا الأسبوع — حتى تتوقف أعمال المنتجات عن نفاد المنتجات الرابحة وعن تجميد النقد في المنتجات الخاسرة. يتعامل مع الموسمية ومهل الموردين وتنظيف المخزون الراكد."
description_zh: >-
  根据销售历史和当前库存计算各 SKU 的补货点、订货量和本周采购清单，处理季节性、供应商交期和滞销库存清理。
examples_zh:
  - "根据上季度销售数据算出下周该补哪些货"
  - "帮我分析库存里哪些 SKU 积压需要清仓"
examples_ar:
  - "استخدم مخطط إعادة طلب المخزون لهذه المهمة"
  - "ساعدني في تطبيق مخطط إعادة طلب المخزون على مشروعي الحالي"
---

# Inventory Reorder Planner

Stockouts burn revenue on the products that sell; overstock buries cash in the ones that do not. Both come from ordering by gut. Input: sales history export (POS, Shopify, marketplace, or spreadsheet), current stock counts, and supplier lead times (asked per supplier if not provided). Output: reorder points per SKU and the purchase list for this week.

## Workflow

1. **Profile every SKU.** From sales history: average daily/weekly velocity, variability, trend (growing/flat/dying), and seasonality where the history is long enough to show it (holiday spikes, summer lulls) -- flagged per SKU, never assumed.
2. **Classify.** ABC by revenue contribution (A: the ~20% of SKUs driving ~80%), crossed with velocity: `WINNERS` (high velocity, healthy margin -- never stock out), `STEADY`, `SLOW`, `DEAD` (no sales in 90+ days with stock on hand).
3. **Compute reorder points.** Per SKU: lead-time demand (velocity x supplier lead time) plus safety stock scaled to demand variability and the SKU's class -- A items get generous buffers, C items get lean ones. Show the formula inputs per SKU so the owner can sanity-check against what they know ("velocity 4/wk, lead time 3 wks, safety 1.5 wks = reorder at 18").
4. **The purchase list.** `reorder-plan.csv`: every SKU at or below reorder point, recommended order quantity (covering the review cycle plus lead time, respecting supplier minimums and case packs when known), cost, and supplier -- grouped by supplier to build actual POs. Flag `URGENT` where projected stockout lands before the order can arrive.
5. **Free the cash.** The dead-stock report: units, cost tied up, days since last sale, and the exit per item -- bundle with a winner, discount, donate for the writeoff, or return to supplier. Cash sitting in dead stock is the cheapest funding most product businesses never tap.

## Rules

- Velocity from real sales only; no history means `NEW -- judgment order`, clearly separated from computed recommendations.
- Stockout periods bias velocity down -- when the data shows zero-stock stretches, compute velocity from in-stock days only and note it.
- Seasonality is applied only where the data shows it, and the applied multiplier is stated per SKU.
- Supplier constraints (minimums, case packs, price breaks) are asked for, and rounding to meet them is shown, not silent.
- A items err toward buffer, C items err toward lean -- one safety-stock policy for everything is the amateur tell.
- Re-run on a cadence (weekly or per supplier order cycle); each run compares last cycle's recommendation to what actually sold and tightens.

## Quick Commands

- "Plan from [sales export] and [stock counts]" -- full workflow
- "What do I order this week?" -- the purchase list only
- "What's about to stock out?" -- URGENT list
- "Where's my cash buried?" -- dead-stock report
