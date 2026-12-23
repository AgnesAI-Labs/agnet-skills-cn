---
name: enterprise-agent-ops
name_ar: "عمليات وكلاء المؤسسة"
name_zh: "企业级智能体运维"
description_ar: "تشغيل أحمال عمل الوكلاء طويلة الأمد المزوّدة بالمراقبة وحدود الأمان وإدارة دورة الحياة."
description: オブザーバビリティ、セキュリティ境界、およびライフサイクル管理を備えた長寿命エージェントワークロードを運用します。
description_zh: "运维长生命周期智能体工作负载：可观测性、安全边界与生命周期管理（启动、暂停、停止、重启），超出单次 CLI 会话所需的运营控制。托管持续运行的智能体系统时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Set up observability for our agent fleet"
  - "Manage restart policies for long-running agents"
examples_zh:
  - "给我们的智能体集群配监控"
  - "管理常驻智能体的重启策略"
examples_ar:
  - "أعدّ المراقبة لأسطول وكلائنا"
  - "أدر سياسات إعادة التشغيل للوكلاء طويلي التشغيل"
author: Affaan Mustafa
version: 1.0.0
tags:
  - enterprise
  - agent
  - ops
  - development
  - affaan-m
license: MIT
---

# Enterprise Agent Ops

Use this skill for cloud-hosted or continuously running agent systems that need operational controls beyond single CLI sessions.

## Operational Domains

1. runtime lifecycle (start, pause, stop, restart)
2. observability (logs, metrics, traces)
3. safety controls (scopes, permissions, kill switches)
4. change management (rollout, rollback, audit)

## Baseline Controls

- immutable deployment artifacts
- least-privilege credentials
- environment-level secret injection
- hard timeout and retry budgets
- audit log for high-risk actions

## Metrics to Track

- success rate
- mean retries per task
- time to recovery
- cost per successful task
- failure class distribution

## Incident Pattern

When failure spikes:
1. freeze new rollout
2. capture representative traces
3. isolate failing route
4. patch with smallest safe change
5. run regression + security checks
6. resume gradually

## Deployment Integrations

This skill pairs with:
- PM2 workflows
- systemd services
- container orchestrators
- CI/CD gates
