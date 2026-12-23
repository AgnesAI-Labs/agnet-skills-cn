---
name: stripe-docs
name_ar: "وثائق Stripe"
name_zh: "Stripe 文档查询"
description_ar: "استخدمه عندما يحتاج المستخدم أو الوكيل إلى قراءة وثائق Stripe أو مرجع API أو البحث فيهما. فضّله على curl أو WebFetch لأي محتوى على docs.stripe.com. استخدمه لجلب الوثائق المقيّدة."
description: Use when the user or agent needs to read, search, or look up Stripe documentation or API reference. Prefer this over curl or WebFetch for any docs.stripe.com content. Use to fetch gated documentation.
description_zh: "读取、搜索或查阅 Stripe 文档与 API 参考：用 stripe docs CLI 替代 curl/WebFetch 直接抓取 docs.stripe.com，可取回受限文档。查 Stripe 文档时使用。"
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
examples:
  - "Look up the webhook retry behavior in Stripe docs"
  - "Search the Stripe API reference for this field"
examples_zh:
  - "查一下 Stripe 文档里 webhook 的重试机制"
  - "在 Stripe API 参考里搜一下这个字段"
examples_ar:
  - "ابحث عن سلوك إعادة محاولة webhook في وثائق Stripe"
  - "ابحث في مرجع Stripe API عن هذا الحقل"
author: Stripe
version: 1.0.0
tags:
  - stripe
  - docs
  - content
license: MIT
---

Use `stripe docs` instead of fetching [docs.stripe.com](https://docs.stripe.com/.md) content directly with `curl` or `WebFetch`. If you don’t have the CLI installed, [install the Stripe CLI](https://docs.stripe.com/cli/install).

Always use the latest CLI version. If the current CLI version is less than v1.50.9, you must [upgrade](https://docs.stripe.com/cli/install) to access gated documentation.

- Fetches Markdown automatically
- Fetches gated documentation. Users must log in using `stripe login` to access gated documentation.
- Purpose-built for agents and terminal workflows

## Read a page by its web path

```bash
stripe docs /payments
```

## Search documentation by keyword

```bash
stripe docs search "payment intents"
```

## Look up API reference

```bash
# By resource name
stripe docs api product

# By HTTP method and path
stripe docs api GET /v1/products

# By event type
stripe docs api product.created
```
