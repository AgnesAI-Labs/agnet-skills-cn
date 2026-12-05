---
name: qdrant-monitoring
name_zh: "Qdrant 监控"
description: "Guides Qdrant monitoring and observability setup. Use when someone asks 'how to monitor Qdrant', 'what metrics to track', 'is Qdrant healthy', 'optimizer stuck', 'why is memory growing', 'requests are slow', or needs to set up Prometheus, Grafana, or health checks. Also use when debugging production issues that require metric analysis."
description_zh: "Qdrant 监控与可观测性配置：可用指标、Prometheus/Grafana 接入、健康检查，以及 optimizer 卡住、内存增长、请求变慢等问题的诊断。要监控 Qdrant 或查生产问题时使用。"
category: data
category_name: Data Analysis
category_name_zh: 数据分析
examples:
  - "Set up Grafana dashboards for Qdrant"
  - "Why is Qdrant memory growing?"
examples_zh:
  - "给 Qdrant 配一个 Grafana 看板"
  - "Qdrant 内存怎么一直涨？"
author: GitHub
version: 1.0.0
tags:
  - qdrant
  - monitoring
  - data
  - github
source_url: "https://github.com/github/awesome-copilot/tree/248b8a4c2574212218cf6b219c9d8c6eca1eefca/skills/qdrant-monitoring"
license: MIT
---

# Qdrant Monitoring

Qdrant monitoring allows tracking performance and health of your deployment, and identifying issues before they become outages. First determine whether you need to set up monitoring or diagnose an active issue.

- Understand available metrics [Monitoring docs](https://search.qdrant.tech/md/documentation/operations/monitoring/)


## Monitoring Setup

Prometheus scraping, health probes, Hybrid Cloud specifics, alerting, and log centralization. [Monitoring Setup](setup/SKILL.md)


## Debugging with Metrics

Optimizer stuck, memory growth, slow requests. Using metrics to diagnose active production issues. [Debugging with Metrics](debugging/SKILL.md)
