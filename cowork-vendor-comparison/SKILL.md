---
name: cowork-vendor-comparison
name_ar: "مقارنة الموردين"
description: >-
  Drop a folder of vendor quotes, proposals, and SOWs on Cowork -- normalizes
  them into one comparison matrix, computes true total cost of ownership,
  surfaces the terms each vendor buried, and arms you with negotiation leverage
  points and reference-check questions.
author: OneWave-AI
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - cowork
  - vendor
  - comparison
examples:
  - Use cowork vendor comparison for this task
  - Help me apply cowork vendor comparison to my current project
name_zh: "供应商报价对比"
description_ar: "ألقِ مجلداً من عروض الموردين ومقترحاتهم وعقود SOW على Cowork — يوحّدها في مصفوفة مقارنة واحدة، ويحسب التكلفة الإجمالية الحقيقية للملكية، ويكشف الشروط التي دفنها كل مورد، ويزودك بنقاط نفوذ للتفاوض وأسئلة فحص المراجع."
description_zh: >-
  把多份供应商报价、方案和 SOW 整理成统一对比矩阵，计算全周期总拥有成本，挖出各家藏在条款里的条件，并给出谈判筹码和客户背调问题。
examples_zh:
  - "帮我对比这三家供应商的报价，换算成三年总拥有成本并标出隐藏条款"
  - "整理这份供应商方案对比表，列出各家在 SLA 和退出条款上的差异和谈判要点"
examples_ar:
  - "استخدم مقارنة الموردين لهذه المهمة"
  - "ساعدني في تطبيق مقارنة الموردين على مشروعي الحالي"
---

# Cowork Vendor Comparison

Compare vendor proposals the way a procurement lead does: normalize everything to the same units before judging anything, price the full term not the first invoice, and read the terms the sales deck skipped. Input: a folder of quotes/proposals/SOWs (PDF, .docx, .xlsx) and, ideally, one sentence on what the purchase needs to accomplish.

## Workflow

1. **Extract per vendor:** pricing structure (license, usage, implementation, support tiers), contract term and renewal terms, SLAs and remedies, implementation timeline and dependencies, what is in scope vs. priced as add-on, exit terms (data export, termination fees), and every assumption the proposal states.
2. **Normalize.** Convert all pricing to a common basis -- same seat count, same usage volume, same term. Where a proposal is silent on something another proposal prices (training, integrations, overage rates), mark it `UNPRICED -- ask`, never zero. Unpriced is not free.
3. **Compute TCO** over the realistic term (default 3 years): year-one cost, steady-state annual cost, escalators applied, one-time costs amortized, and the exit cost. Show the math per vendor.
4. **Matrix.** Output `vendor-comparison.md`: side-by-side table of cost, capability fit against the stated need, SLA strength, implementation risk, and contract flexibility -- each cell citing the source document and page. Follow with a plain-English paragraph per vendor: the honest case for and against.
5. **Negotiation prep.** For the top 2 vendors: leverage points (their weaknesses vs. the rival's strengths, end-of-quarter timing, multi-year vs. flexibility trades), the specific asks worth making (cap the escalator, free implementation, opt-out at 12 months), and 5 reference-check questions targeting each vendor's specific risk areas.

## Rules

- Never judge from unnormalized numbers. A lower sticker with usage pricing can be the expensive option.
- Every cell in the matrix traces to a document and page. "Vendor B has better support" without a citation is vibes.
- Silence is a finding: what a proposal does not say (no uptime SLA, no data-export clause) goes in the matrix as prominently as what it says.
- Do not manufacture a winner. If the vendors genuinely split on cost vs. capability, present the trade and the decision criteria, and say which way the stated need leans.
- Flag lock-in explicitly: proprietary data formats, migration fees, auto-renewals with long notice windows.
- If proposals answer different scopes (one quoted 50 seats, one quoted 200), lead with that mismatch and request aligned quotes before deep comparison.

## Quick Commands

- "Compare [folder]" -- full workflow
- "TCO only" -- steps 1-3
- "What's unpriced?" -- the ask-list of gaps per vendor
- "Prep me to negotiate with [vendor]" -- step 5 for one vendor
