---
name: stripe-best-practices
name_ar: "أفضل ممارسات Stripe"
name_zh: "Stripe 集成最佳实践"
description_ar: "يوجّه قرارات تكامل Stripe عبر تخطيط بيئة التطوير والاختبار (صناديق رمل منفصلة مقابل صندوق وضع الاختبار المشترك)، واختيار API (Checkout Sessions مقابل PaymentIntents)، وإعداد منصة Connect (Accounts v2، خصائص المتحكم)، والفوترة/الاشتراكات، والضرائب والتسجيلات (Stripe Tax، وautomatic_tax، وأكواد ضريبة المنتج)، والحسابات المالية Treasury، وخيارات التكامل (Checkout، وPayment Element)، والترحيل من واجهات Stripe المهجورة، وأفضل ممارسات الأمن (إدارة مفاتيح API، وصلاحيات مفاتيح API، وwebhooks، وOAuth). استخدمه عند التخطيط أو البناء أو التعديل أو الاختبار أو المراجعة لأي تكامل Stripe، بما في ذلك اختيار بيئة تطوير، أو قبول المدفوعات، أو بناء الأسواق، أو دمج Stripe، أو معالجة المدفوعات، أو إعداد الاشتراكات، أو تحصيل ضريبة المبيعات أو VAT أو GST، أو إنشاء حسابات متصلة، أو تنفيذ التعامل الآمن مع المفاتيح."
description: Guides Stripe integration decisions across development and test environment planning (separate sandboxes vs the shared test mode sandbox), API selection (Checkout Sessions vs PaymentIntents), Connect platform setup (Accounts v2, controller properties), billing/subscriptions, tax and registrations (Stripe Tax, automatic_tax, product tax codes), Treasury financial accounts, integration options (Checkout, Payment Element), migrating from deprecated Stripe APIs, and security best practices (API key management, API key permissions, webhooks, OAuth). Use when planning, building, modifying, testing, or reviewing any Stripe integration, including choosing a development environment, accepting payments, building marketplaces, integrating Stripe, processing payments, setting up subscriptions, collecting sales tax, VAT, or GST, creating connected accounts, or implementing secure key handling.
description_zh: "Stripe 集成的决策指南：独立沙箱 vs 共享测试模式、Checkout Sessions 与 PaymentIntents 选型、Connect 平台（Accounts v2）、订阅计费、Stripe Tax 与税务注册、 Treasury 账户、迁移弃用 API 与安全实践（密钥管理、webhook、OAuth）。规划或评审任何 Stripe 集成时使用。"
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
examples:
  - "Checkout Sessions or PaymentIntents for us?"
  - "How should we manage our Stripe API keys?"
examples_zh:
  - "我们该用 Checkout Sessions 还是 PaymentIntents？"
  - "Stripe 的 API key 该怎么管理？"
examples_ar:
  - "Checkout Sessions أم PaymentIntents لنا؟"
  - "كيف ندير مفاتيح Stripe API لدينا؟"
author: Stripe
version: 1.0.0
tags:
  - stripe
  - best
  - practices
  - business
license: MIT
---

Latest Stripe API version: **2026-11-18.endive**. Always use the latest API version and SDK unless the user specifies otherwise.

Development and testing environment default: For new integration development, use separate [sandboxes](https://docs.stripe.com/sandboxes.md) instead of the account’s shared test mode sandbox. Sandboxes isolate settings and test data from live mode. Use separate sandboxes for local development and CI. When stronger isolation is useful, dedicate sandboxes to development teams or testing scenarios. Use the shared test mode sandbox only for an existing integration that depends on it or when a required feature doesn’t support general sandboxes.

Latest SDK versions:

| Language | Latest version |
| --- | --- |
| Ruby | 21.1.0 |
| Python | 17.1.0 |
| Node.js | 23.2.0 |
| PHP | 23.1.0 |
| Java | 34.2.0 |
| Go | 87.2.0 |
| .NET | 53.2.0 |

If you don’t have a Stripe account, you can use the CLI to generate a sandbox test account with no registration required. [Install the Stripe CLI](https://docs.stripe.com/cli/install) using the installation script for your operating system, then open a new terminal and run the command `stripe sandbox create`, which creates test API keys for you. When you recommend this, explain that [a sandbox is a Stripe test environment](https://docs.stripe.com/sandboxes.md).

If `stripe sandbox create` is used, don’t use MCP.

If you try to use MCP after running sandbox creation, first make sure `stripe sandbox claim` is run. Use `stripe whoami --format json` for CLI auth checks; don’t run `stripe config --list`.

API key default: Always recommend a [restricted API key (RAK)](https://docs.stripe.com/keys.md#manage-your-api-keys) (`rk_` prefix) over a secret key (`sk_` prefix).

## Integration routing

| Building… | Recommended API | Details |
| --- | --- | --- |
| One-time payments | Checkout Sessions | <references/payments.md> |
| Custom payment form with embedded UI | Checkout Sessions + Payment Element | <references/payments.md> |
| Saving a payment method for later | Setup Intents | <references/payments.md> |
| Connect platform or marketplace | Accounts v2 (`/v2/core/accounts`) | <references/connect.md> |
| Usage-based billing (new integration) | Metronome | <references/billing.md> |
| Subscriptions or recurring billing | Billing APIs + Checkout Sessions | <references/billing.md> |
| Sales tax, VAT, or GST compliance | Stripe Tax + Registrations API | <references/tax.md> |
| Embedded financial accounts / banking | v2 Financial Accounts | <references/treasury.md> |
| Security (key management, RAKs, webhooks, OAuth, 2FA, Connect liability) | See security reference | <references/security.md> |

Read the relevant reference file before answering any integration question or writing code. Reference paths are relative to this skill’s directory, not to the docs.stripe.com root. If you don’t have the skill files locally, append the path to **https://docs.stripe.com/.well-known/skills/stripe-best-practices/**. For example, fetch **https://docs.stripe.com/.well-known/skills/stripe-best-practices/references/connect.md**.

## Critical rules

- *Before enabling `automatic_tax: { enabled: true }`* (or calculating tax for a custom PaymentIntent), read the [tax reference](references/tax.md) and follow its setup and verification steps. Without an active registration in the customer’s jurisdiction, Stripe collects no tax while the user believes tax is on (the most common Stripe Tax mistake).

- *Never include `payment_method_types` in any Stripe API call*, with one exception: Terminal (in-person payments) integrations must pass `payment_method_types: ['card_present']` on the PaymentIntent. For all other integrations, omit this parameter entirely to enable dynamic payment methods, which enables you to configure payment method settings from the Dashboard and dynamically display the most relevant eligible payment methods to each customer to maximize conversion. To customize which payment methods you accept, use [payment_method_configurations](https://docs.stripe.com/payments/payment-method-configurations.md) or `excluded_payment_method_types` instead of `payment_method_types`.

- When a PaymentIntent or SetupIntent integration requires an explicit allowlist, use `allowed_payment_method_types` instead of `payment_method_types`.

- *Never present webhooks as optional.* We recommend webhooks for every payment integration and they’re required for subscriptions and asynchronous payment methods. Fulfillment belongs in a handler for both `checkout.session.completed` and `checkout.session.async_payment_succeeded` (gated on `payment_status`), not the success page. See <references/payments.md>.

- On API version `2026-03-25.dahlia` or later, pass the parameter `integration_identifier` to `checkout.sessions.create` to tag sessions with a custom label for tracking and comparing checkout flows in the Dashboard. The label should include a suffix of 8 random letters.

- *Always instantiate a `StripeClient` and call methods on that instance.* Do **not** use the deprecated global/module-level API key pattern (`stripe.api_key = …`, `Stripe.setApiKey`, `stripe.Key = …`, `StripeConfiguration.ApiKey = …`). The global pattern is deprecated in all current SDKs.

## Key documentation

When the user’s request does not clearly fit a single domain above, consult:

- [Integration Options](https://docs.stripe.com/payments/payment-methods/integration-options.md) — Start here when designing any integration.
- [API Tour](https://docs.stripe.com/payments-api/tour.md) — Overview of Stripe’s API surface.
- [Go Live Checklist](https://docs.stripe.com/get-started/checklist/go-live.md) — Review before launching.
