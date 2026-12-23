---
name: cloud-finops
name_ar: "Cloud FinOps"
description: >-
  Use for any cloud cost question on AWS, Azure or Google Cloud - a bill that
  jumped or one service that spiked (NAT gateway, egress, storage), cost anomaly
  alert thresholds, untagged or unallocated spend and tag cleanup for showback
  or chargeback, Savings Plans, Reserved Instances or committed use discounts
  (utilization, coverage, unused commitment, effective savings rate, whether to
  buy more), or whether cost per order or per customer got worse. Reads a FOCUS
  billing export with stdlib scripts.
author: alirezarezvani
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - cloud
  - finops
examples:
  - Use cloud finops for this task
  - Help me apply cloud finops to my current project
name_zh: "云 FinOps 成本分析"
description_ar: "تُستخدم لأي سؤال حول تكاليف السحابة على AWS أو Azure أو Google Cloud — فاتورة قفزت أو خدمة ارتفعت (NAT gateway، egress، تخزين)، أو حدود تنبيه شذوذ التكلفة، أو الإنفاق غير الموسوم أو غير المخصص وتنظيف الوسوم للعرض أو إعادة المحاسبة، أو Savings Plans أو Reserved Instances أو خصومات الاستخدام الملتزم (الاستغلال، التغطية، الالتزام غير المستخدم، معدل التوفير الفعلي، هل تشتري المزيد)، أو ما إذا كانت التكلفة لكل طلب أو لكل عميل قد تدهورت. يقرأ تصدير فوترة FOCUS بسكربتات stdlib."
description_zh: >-
  基于 FOCUS 标准账单导出，用本地脚本分析 AWS、Azure、GCP 云成本问题，包括费用突增、异常告警阈值、未打标签支出、预留实例与节省计划利用率以及单位成本恶化。
examples_zh:
  - "这个月 AWS 账单突然涨了，帮我分析是哪个服务引起的"
  - "分析我们的 Savings Plans 覆盖率和使用率，判断该不该追加购买"
examples_ar:
  - "استخدم Cloud FinOps لهذه المهمة"
  - "ساعدني في تطبيق Cloud FinOps على مشروعي الحالي"
---

# Cloud FinOps

> **Portability:** 3 stdlib Python scripts plus a shared loader. Input is a CSV you export; no cloud credentials, no API calls.
> **Definitions verified 2026-11-17** against FOCUS v1.4 and the FinOps Foundation.

A cloud bill answers "how much"; it rarely answers "whose", "was the discount
worth it" or "is this spike real". FOCUS, the open billing schema that AWS,
Azure and Google Cloud all export, makes the three questions computable the
same way on every provider. This skill computes them and refuses the common
shortcuts: allocating by BilledCost, measuring coverage in discounted dollars,
buying commitments while existing ones sit idle, and alerting on percentages
alone.

## Workflow

```bash
# 0 - Export FOCUS: AWS Data Exports (FOCUS 1.x), Azure Cost Management export (FOCUS), GCP BigQuery FOCUS view
# 1 - Who owns the spend?
python scripts/allocation_check.py --input focus.csv --required-tags team,env,cost-center
# 2 - Are the commitments earning their keep? Should we buy more?
python scripts/commitment_check.py --input focus.csv --eligible Compute
# 3 - What changed, and is it the business or the bill?
python scripts/cost_anomaly.py --input focus.csv --units orders.csv
```

**Step 1** reports the share of EffectiveCost carrying every required tag,
the largest unallocated resources, and tag values that split one owner
(`Prod`/`prod`). Cost with no ResourceId (shared charges, unused commitment)
needs a split rule, not a tag.

**Step 2** computes utilization, coverage in on-demand equivalent (ListCost),
and the effective savings rate with unused commitment counted as negative
savings. It names under-used commitments, says "fix utilization first" when
coverage is low and commitments are idle, and gives the lowest daily uncovered
spend as the size a new commitment would keep fully used.

**Step 3** flags a group-day only when it beats a robust z-score (median and
MAD), a relative floor and a money floor together, and compares cost per
business unit between the two halves of the period. Under 14 days it refuses.

## Hard rules

- **EffectiveCost for ownership and trends; BilledCost only for the invoice.** Purchases are spread by EffectiveCost.
- **Never recommend a commitment purchase while utilization is under target.** Move workloads onto what is paid for first.
- **Size new commitments to the floor, not the average.** Above the floor is a growth bet; say it is one.
- **Thresholds and targets are policy.** State every default you used (`--target`, `--min-coverage`, `-k`, `--min-abs`).
- **A total that rises with the business is not an anomaly.** Check unit cost before calling a spike waste.
- **Read-only.** Never change tags, buy or exchange commitments, or delete resources; produce the recommendation and its numbers.

## Scripts

| Script | Role | Exit codes |
|---|---|---|
| `scripts/allocation_check.py` | Allocation coverage, spend by category and account, unallocated resources, tag hygiene | 0 at target · 2 findings · 3 bad input |
| `scripts/commitment_check.py` | Utilization, coverage, ESR, per-commitment waste, sizing floor | 0 healthy · 2 findings · 3 bad input |
| `scripts/cost_anomaly.py` | Robust daily anomalies by service or account, unit-cost drift | 0 none · 2 findings · 3 bad input |

All support `--help`, `--sample` and `--output json`. `scripts/focus_common.py` is the shared loader.

## References and assets

- [`references/focus_and_allocation.md`](references/focus_and_allocation.md): FOCUS columns, EffectiveCost vs BilledCost, allocation and shared costs (7 sources)
- [`references/commitments_and_esr.md`](references/commitments_and_esr.md): coverage, utilization, ESR formulas and the decisions they drive (6 sources)
- [`references/anomalies_and_unit_economics.md`](references/anomalies_and_unit_economics.md): the detector, its defaults, unit cost (7 sources)
- [`assets/focus_export.example.csv`](assets/focus_export.example.csv): 14-day FOCUS sample
- [`assets/finops_review_template.md`](assets/finops_review_template.md): monthly review write-up
