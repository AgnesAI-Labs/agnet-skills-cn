---
name: ordercli
name_ar: "OrderCLI"
name_zh: "外卖订单查询"
description_ar: "CLI مخصص لـ Foodora لفحص الطلبات السابقة وحالة الطلب النشط (Deliveroo قيد العمل)."
description: Foodora-only CLI for checking past orders and active order status (Deliveroo WIP).
description_zh: "ordercli CLI 查询外卖历史订单与进行中订单状态（目前仅 Foodora，Deliveroo 开发中）。想查外卖订单时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Check my past Foodora orders"
  - "Where is my active order?"
examples_zh:
  - "看看我过去的外卖订单"
  - "我这单外卖到哪了？"
examples_ar:
  - "تحقّق من طلبات Foodora السابقة"
  - "أين طلبي النشط؟"
author: OpenClaw
version: 1.0.0
tags:
  - ordercli
  - development
  - openclaw
license: MIT
---

# ordercli

Use `ordercli` to check past orders and track active order status (Foodora only right now).

Quick start (Foodora)

- `ordercli foodora countries`
- `ordercli foodora config set --country AT`
- `ordercli foodora login --email you@example.com --password-stdin`
- `ordercli foodora orders`
- `ordercli foodora history --limit 20`
- `ordercli foodora history show <orderCode>`

Orders

- Active list (arrival/status): `ordercli foodora orders`
- Watch: `ordercli foodora orders --watch`
- Active order detail: `ordercli foodora order <orderCode>`
- History detail JSON: `ordercli foodora history show <orderCode> --json`

Reorder (adds to cart; use `--confirm` only when the user requests the cart change, not for history or status)

- Preview: `ordercli foodora reorder <orderCode>`
- Confirm: `ordercli foodora reorder <orderCode> --confirm`
- Address: `ordercli foodora reorder <orderCode> --confirm --address-id <id>`

Cloudflare / bot protection

- Browser login: `ordercli foodora login --email you@example.com --password-stdin --browser`
- Reuse profile: `--browser-profile "$HOME/Library/Application Support/ordercli/browser-profile"`
- Import Chrome cookies: `ordercli foodora cookies chrome --profile "Default"`

Session import (no password)

- `ordercli foodora session chrome --url https://www.foodora.at/ --profile "Default"`
- `ordercli foodora session refresh --client-id android`

Deliveroo (WIP, not working yet)

- Requires `DELIVEROO_BEARER_TOKEN` (optional `DELIVEROO_COOKIE`).
- `ordercli deliveroo config set --market uk`
- `ordercli deliveroo history`

Notes

- Use `--config /tmp/ordercli.json` for testing.
