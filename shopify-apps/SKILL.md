---
name: "shopify-apps"
name_zh: "《Shopify》应用开发"
description: "Expert patterns for Shopify app development including Remix/React Router apps, embedded apps with App Bridge, webhook handling, GraphQL Admin API, Polaris components, billing, and app extensions. Use when: shopify app, shopify, embedded app, polaris, app bridge."
description_zh: "Shopify 应用开发的专家模式，涵盖 Remix/React Router 应用、基于 App Bridge 的嵌入式应用、webhook 处理、GraphQL Admin API、Polaris 组件、计费和扩展。适用于：shopify app、shopify、embedded app、polaris、app bridge。"
author: "davila7"
version: "1.0.0"
license: MIT
category: business
category_name: "Business Operations"
category_name_zh: "商业运营"
tags:
  - "shopify"
  - "apps"
  - "business"
examples:
  - "Use shopify apps for this task"
  - "Help me apply shopify apps to my current project"
examples_zh:
  - "使用Shopify 应用处理此任务"
  - "帮助我将Shopify 应用应用到当前项目中"
---

# Shopify Apps

## Patterns

### React Router App Setup

Modern Shopify app template with React Router

### Embedded App with App Bridge

Render app embedded in Shopify Admin

### Webhook Handling

Secure webhook processing with HMAC verification

## Anti-Patterns

### ❌ REST API for New Apps

### ❌ Webhook Processing Before Response

### ❌ Polling Instead of Webhooks

## ⚠️ Sharp Edges

| Issue | Severity | Solution |
|-------|----------|----------|
| Issue | high | ## Respond immediately, process asynchronously |
| Issue | high | ## Check rate limit headers |
| Issue | high | ## Request protected customer data access |
| Issue | medium | ## Use TOML only (recommended) |
| Issue | medium | ## Handle both URL formats |
| Issue | high | ## Use GraphQL for all new code |
| Issue | high | ## Use latest App Bridge via script tag |
| Issue | high | ## Implement all GDPR handlers |
