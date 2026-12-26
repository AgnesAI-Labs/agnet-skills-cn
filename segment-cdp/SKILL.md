---
name: "segment-cdp"
name_zh: "《Segment》CDP 客户数据平台"
description: "Expert patterns for Segment Customer Data Platform including Analytics.js, server-side tracking, tracking plans with Protocols, identity resolution, destinations configuration, and data governance best practices. Use when: segment, analytics.js, customer data platform, cdp, tracking plan."
description_zh: "Segment 客户数据平台（CDP）的专家模式，涵盖 Analytics.js、服务端追踪、基于 Protocols 的 tracking plan、身份解析、destinations 配置和数据治理最佳实践。适用于：segment、analytics.js、customer data platform、cdp、tracking plan。"
author: "davila7"
version: "1.0.0"
license: MIT
category: data
category_name: "Data Analysis"
category_name_zh: "数据分析"
tags:
  - "segment"
  - "cdp"
  - "data"
examples:
  - "Use segment cdp for this task"
  - "Help me apply segment cdp to my current project"
examples_zh:
  - "使用段 CDP处理此任务"
  - "帮助我将段 CDP应用到当前项目中"
---

# Segment CDP

## Patterns

### Analytics.js Browser Integration

Client-side tracking with Analytics.js. Include track, identify, page,
and group calls. Anonymous ID persists until identify merges with user.


### Server-Side Tracking with Node.js

High-performance server-side tracking using @segment/analytics-node.
Non-blocking with internal batching. Essential for backend events,
webhooks, and sensitive data.


### Tracking Plan Design

Design event schemas using Object + Action naming convention.
Define required properties, types, and validation rules.
Connect to Protocols for enforcement.


## Anti-Patterns

### ❌ Dynamic Event Names

### ❌ Tracking Properties as Events

### ❌ Missing Identify Before Track

## ⚠️ Sharp Edges

| Issue | Severity | Solution |
|-------|----------|----------|
| Issue | medium | See docs |
| Issue | high | See docs |
| Issue | medium | See docs |
| Issue | high | See docs |
| Issue | low | See docs |
| Issue | medium | See docs |
| Issue | medium | See docs |
| Issue | high | See docs |
