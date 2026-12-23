---
name: service-mesh-observability
name_ar: "مراقبة شبكة الخدمات"
description: >-
  Implement comprehensive observability for service meshes including distributed
  tracing, metrics, and visualization. Use when setting up mesh monitoring,
  debugging latency issues, or implementing SLOs for service communication.
author: wshobson
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - service
  - mesh
  - observability
examples:
  - Use service mesh observability for this task
  - Help me apply service mesh observability to my current project
name_zh: "服务网格可观测性"
description_ar: "تنفيذ مراقبة شاملة لشبكات الخدمات تشمل التتبع الموزع والمقاييس والتصوّر. استخدمه عند إعداد مراقبة الشبكة أو تصحيح مشكلات زمن الاستجابة أو تطبيق أهداف مستوى الخدمة (SLO) لاتصالات الخدمات."
description_zh: >-
  为 Istio、Linkerd 等服务网格落地可观测性，包括分布式追踪、指标与仪表盘、延迟和错误排查、服务依赖可视化以及服务间通信的 SLO 定义。
examples_zh:
  - "给 Istio 服务网格搭建分布式追踪和延迟监控面板"
  - "服务间调用延迟波动很大，帮我排查并定义通信 SLO"
examples_ar:
  - "استخدم مراقبة شبكة الخدمات لهذه المهمة"
  - "ساعدني في تطبيق مراقبة شبكة الخدمات على مشروعي الحالي"
---

# Service Mesh Observability

Complete guide to observability patterns for Istio, Linkerd, and service mesh deployments.

## When to Use This Skill

- Setting up distributed tracing across services
- Implementing service mesh metrics and dashboards
- Debugging latency and error issues
- Defining SLOs for service communication
- Visualizing service dependencies
- Troubleshooting mesh connectivity

## Core Concepts

### 1. Three Pillars of Observability

```
┌─────────────────────────────────────────────────────┐
│                  Observability                       │
├─────────────────┬─────────────────┬─────────────────┤
│     Metrics     │     Traces      │      Logs       │
│                 │                 │                 │
│ • Request rate  │ • Span context  │ • Access logs   │
│ • Error rate    │ • Latency       │ • Error details │
│ • Latency P50   │ • Dependencies  │ • Debug info    │
│ • Saturation    │ • Bottlenecks   │ • Audit trail   │
└─────────────────┴─────────────────┴─────────────────┘
```

### 2. Golden Signals for Mesh

| Signal         | Description               | Alert Threshold   |
| -------------- | ------------------------- | ----------------- |
| **Latency**    | Request duration P50, P99 | P99 > 500ms       |
| **Traffic**    | Requests per second       | Anomaly detection |
| **Errors**     | 5xx error rate            | > 1%              |
| **Saturation** | Resource utilization      | > 80%             |

## Templates and detailed worked examples

Full template library and detailed worked examples live in `references/details.md`. Read that file when you need the concrete templates.

## Best Practices

### Do's

- **Sample appropriately** - 100% in dev, 1-10% in prod
- **Use trace context** - Propagate headers consistently
- **Set up alerts** - For golden signals
- **Correlate metrics/traces** - Use exemplars
- **Retain strategically** - Hot/cold storage tiers

### Don'ts

- **Don't over-sample** - Storage costs add up
- **Don't ignore cardinality** - Limit label values
- **Don't skip dashboards** - Visualize dependencies
- **Don't forget costs** - Monitor observability costs
