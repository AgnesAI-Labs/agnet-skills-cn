---
name: expansion-revenue-finder
description: >-
  Identifies upsell and cross-sell opportunities within existing customer
  accounts. Analyzes product usage, feature gaps, team growth, industry
  benchmarks, and competitive pressure to surface revenue expansion plays scored
  by potential, effort, and likelihood. Generates an expansion-playbook.md with
  account-by-account opportunities, recommended pitch, timing, and approach.
author: OneWave-AI
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/OneWave-AI/claude-skills/tree/57e9c62bc97c0e941c79811f2a460bcb109bfa72/expansion-revenue-finder
category: business
category_name: Business Operations
category_name_zh: 商业运营
tags:
  - expansion
  - revenue
  - finder
examples:
  - Use expansion revenue finder for this task
  - Help me apply expansion revenue finder to my current project
name_zh: 存量增购挖掘
description_zh: 分析客户产品用量、功能缺口与团队增长，识别高潜力增购与交叉销售机会并输出转化剧本。
examples_zh:
  - 使用存量增购挖掘完成此任务
  - 帮我将存量增购挖掘应用到当前项目
---

# Expansion Revenue Finder

Analyze a customer portfolio and identify every viable upsell, cross-sell, and expansion opportunity, then rank them by revenue potential, effort, and probability of success so the account team knows exactly where to focus. Optimize for total portfolio expansion revenue, not individual deal wins. Ground every recommendation in data signals, not wishful thinking.

## Contents

- `references/data-inputs.md` -- where to find account data, what to collect, and the product catalog
- `references/account-profile.md` -- per-account expansion profile and segment benchmarking
- `references/expansion-triggers.md` -- seven trigger categories and the opportunity record template
- `references/scoring.md` -- three-dimension scoring rubric, composite formula, and tier interpretation
- `references/playbook-template.md` -- the full `expansion-playbook.md` output structure
- `references/rules-and-edge-cases.md` -- behavioral rules and edge-case handling

## Workflow

1. **Collect data.** Locate customer data in the working directory and user-specified paths, then assemble the account fields and product catalog. See `references/data-inputs.md`. If no structured data exists, ask the user to describe their accounts and note reduced scoring confidence.

2. **Profile and benchmark each account.** Build an expansion profile per account and compare it against its peer segment to find under-penetration. See `references/account-profile.md`. Without external benchmarks, use the portfolio's top quartile as the benchmark.

3. **Scan for triggers.** Check every trigger category for each account. Record an opportunity only when a trigger fires AND a matching product/feature is available to sell. Capture each as a structured opportunity record. See `references/expansion-triggers.md`. Flag underutilization as a separate "activation opportunity," not an upsell.

4. **Score and tier.** Rate each opportunity on revenue potential, effort, and likelihood (1-10 each), compute the composite, and assign a tier. See `references/scoring.md`.

5. **Generate the playbook.** Write `expansion-playbook.md` to the working directory (or a user-specified path), sorted by tier and composite score, with pitch, timing, approach, and portfolio-wide insights. See `references/playbook-template.md`.

Apply the behavioral rules and edge-case handling throughout. See `references/rules-and-edge-cases.md`.
