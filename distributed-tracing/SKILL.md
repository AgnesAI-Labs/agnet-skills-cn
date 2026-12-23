---
name: distributed-tracing
name_ar: "التتبع الموزع"
description: >-
  Implement distributed tracing with Jaeger and Tempo to track requests across
  microservices and identify performance bottlenecks. Use when debugging
  microservices, analyzing request flows, or implementing observability for
  distributed systems.
author: wshobson
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - distributed
  - tracing
examples:
  - Use distributed tracing for this task
  - Help me apply distributed tracing to my current project
name_zh: "分布式链路追踪"
description_ar: "نفّذ التتبع الموزع باستخدام Jaeger وTempo لتتبع الطلبات عبر الخدمات المصغرة وتحديد عنق الزجاجة في الأداء. استخدمها عند تنقيح الخدمات المصغرة، أو تحليل تدفقات الطلبات، أو تنفيذ المراقبة للأنظمة الموزعة."
description_zh: >-
  使用 Jaeger 和 Tempo 实现分布式链路追踪，跨微服务跟踪请求流转、分析延迟和依赖关系、定位性能瓶颈和错误传播路径，并给出采样和上下文传播等最佳实践。
examples_zh:
  - "帮我给微服务接入 Jaeger，追踪订单接口跨服务的延迟瓶颈。"
  - "我们想把链路追踪数据接到 Tempo，并让日志和 trace ID 关联起来。"
examples_ar:
  - "استخدم التتبع الموزع لهذه المهمة"
  - "ساعدني في تطبيق التتبع الموزع على مشروعي الحالي"
---

# Distributed Tracing

Implement distributed tracing with Jaeger and Tempo for request flow visibility across microservices.

## Purpose

Track requests across distributed systems to understand latency, dependencies, and failure points.

## When to Use

- Debug latency issues
- Understand service dependencies
- Identify bottlenecks
- Trace error propagation
- Analyze request paths

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

1. **Sample appropriately** (1-10% in production)
2. **Add meaningful tags** (user_id, request_id)
3. **Propagate context** across all service boundaries
4. **Log exceptions** in spans
5. **Use consistent naming** for operations
6. **Monitor tracing overhead** (<1% CPU impact)
7. **Set up alerts** for trace errors
8. **Implement distributed context** (baggage)
9. **Use span events** for important milestones
10. **Document instrumentation** standards

## Integration with Logging

### Correlated Logs

```python
import logging
from opentelemetry import trace

logger = logging.getLogger(__name__)

def process_request():
    span = trace.get_current_span()
    trace_id = span.get_span_context().trace_id

    logger.info(
        "Processing request",
        extra={"trace_id": format(trace_id, '032x')}
    )
```

## Troubleshooting

**No traces appearing:**

- Check collector endpoint
- Verify network connectivity
- Check sampling configuration
- Review application logs

**High latency overhead:**

- Reduce sampling rate
- Use batch span processor
- Check exporter configuration


## Related Skills

- `prometheus-configuration` - For metrics
- `grafana-dashboards` - For visualization
- `slo-implementation` - For latency SLOs
