---
name: billing-automation
name_ar: "أتمتة الفوترة"
description: >-
  Build automated billing systems for recurring payments, invoicing,
  subscription lifecycle, and dunning management. Use when implementing
  subscription billing, automating invoicing, or managing recurring payment
  systems.
author: wshobson
version: 1.0.0
license: MIT
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
tags:
  - billing
  - automation
examples:
  - Use billing automation for this task
  - Help me apply billing automation to my current project
name_zh: "自动化计费系统"
description_ar: "بناء أنظمة فوترة آلية للمدفوعات المتكررة والفواتير ودورة حياة الاشتراكات وإدارة المطالبات (dunning). تُستخدم عند تنفيذ فوترة الاشتراكات أو أتمتة إصدار الفواتير أو إدارة أنظمة الدفع المتكرر."
description_zh: >-
  构建自动化计费系统，覆盖周期扣费、发票生成、订阅生命周期、催缴重试、按比例计费和税费计算，适用于 SaaS 订阅计费场景。
examples_zh:
  - "帮我设计一个 SaaS 订阅计费流程，包括升级套餐时的按比例计费"
  - "实现扣款失败后的催缴重试和宽限期通知逻辑"
examples_ar:
  - "استخدم أتمتة الفوترة لهذه المهمة"
  - "ساعدني في تطبيق أتمتة الفوترة على مشروعي الحالي"
---

# Billing Automation

Master automated billing systems including recurring billing, invoice generation, dunning management, proration, and tax calculation.

## When to Use This Skill

- Implementing SaaS subscription billing
- Automating invoice generation and delivery
- Managing failed payment recovery (dunning)
- Calculating prorated charges for plan changes
- Handling sales tax, VAT, and GST
- Processing usage-based billing
- Managing billing cycles and renewals

## Core Concepts

### 1. Billing Cycles

**Common Intervals:**

- Monthly (most common for SaaS)
- Annual (discounted long-term)
- Quarterly
- Weekly
- Custom (usage-based, per-seat)

### 2. Subscription States

```
trial → active → past_due → canceled
              → paused → resumed
```

### 3. Dunning Management

Automated process to recover failed payments through:

- Retry schedules
- Customer notifications
- Grace periods
- Account restrictions

### 4. Proration

Adjusting charges when:

- Upgrading/downgrading mid-cycle
- Adding/removing seats
- Changing billing frequency

## Quick Start

```python
from billing import BillingEngine, Subscription

# Initialize billing engine
billing = BillingEngine()

# Create subscription
subscription = billing.create_subscription(
    customer_id="cus_123",
    plan_id="plan_pro_monthly",
    billing_cycle_anchor=datetime.now(),
    trial_days=14
)

# Process billing cycle
billing.process_billing_cycle(subscription.id)
```

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

