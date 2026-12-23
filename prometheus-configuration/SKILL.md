---
name: prometheus-configuration
name_ar: "إعداد Prometheus"
description: >-
  Set up Prometheus for comprehensive metric collection, storage, and monitoring
  of infrastructure and applications. Use when implementing metrics collection,
  setting up monitoring infrastructure, or configuring alerting systems.
author: wshobson
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - prometheus
  - configuration
examples:
  - Use prometheus configuration for this task
  - Help me apply prometheus configuration to my current project
name_zh: "Prometheus 监控配置"
description_ar: "إعداد Prometheus لجمع المقاييس الشاملة وتخزينها ومراقبة البنية التحتية والتطبيقات. يُستخدم عند تنفيذ جمع المقاييس، أو إعداد بنية المراقبة، أو تكوين أنظمة التنبيه."
description_zh: >-
  搭建 Prometheus 实现基础设施和应用的指标采集、存储与监控，涵盖抓取配置、服务发现、recording rules 和告警规则设计等实践。
examples_zh:
  - "帮我写一份 prometheus.yml 抓取配置，监控新上的三台服务器"
  - "给 Prometheus 设计一组 recording rules 和告警规则，并检查命名规范"
examples_ar:
  - "استخدم إعداد Prometheus لهذه المهمة"
  - "ساعدني في تطبيق إعداد Prometheus على مشروعي الحالي"
---

# Prometheus Configuration

Complete guide to Prometheus setup, metric collection, scrape configuration, and recording rules.

## Purpose

Configure Prometheus for comprehensive metric collection, alerting, and monitoring of infrastructure and applications.

## When to Use

- Set up Prometheus monitoring
- Configure metric scraping
- Create recording rules
- Design alert rules
- Implement service discovery

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

1. **Use consistent naming** for metrics (prefix_name_unit)
2. **Set appropriate scrape intervals** (15-60s typical)
3. **Use recording rules** for expensive queries
4. **Implement high availability** (multiple Prometheus instances)
5. **Configure retention** based on storage capacity
6. **Use relabeling** for metric cleanup
7. **Monitor Prometheus itself**
8. **Implement federation** for large deployments
9. **Use Thanos/Cortex** for long-term storage
10. **Document custom metrics**

## Troubleshooting

**Check scrape targets:**

```bash
curl http://localhost:9090/api/v1/targets
```

**Check configuration:**

```bash
curl http://localhost:9090/api/v1/status/config
```

**Test query:**

```bash
curl 'http://localhost:9090/api/v1/query?query=up'
```


## Related Skills

- `grafana-dashboards` - For visualization
- `slo-implementation` - For SLO monitoring
- `distributed-tracing` - For request tracing
