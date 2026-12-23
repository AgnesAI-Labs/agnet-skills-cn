---
name: performance-profiler
name_ar: "محلّل الأداء"
description: >-
  Use for a slow endpoint, memory leak, CPU spike, large bundle or performance
  budget in Node.js, Python or Go, before optimizing. Measures before and after
  with performance_profiler.py, flamegraphs and k6 load tests.
author: alirezarezvani
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - performance
  - profiler
examples:
  - Use performance profiler for this task
  - Help me apply performance profiler to my current project
name_zh: "性能剖析调优"
description_ar: "استخدمه لنقطة نهاية بطيئة، أو تسرب ذاكرة، أو ارتفاع CPU، أو حزمة كبيرة، أو ميزانية أداء في Node.js أو Python أو Go، قبل التحسين. يقيس قبل وبعد باستخدام performance_profiler.py ومخططات اللهب واختبارات حمل k6."
description_zh: >-
  对 Node.js、Python 和 Go 应用做系统性能剖析，定位 CPU、内存和 I/O 瓶颈，生成火焰图、分析包体积、优化数据库查询并用 k6 做负载测试。强调先测量再优化，对比优化前后数据。
examples_zh:
  - "这个 Node.js 接口响应很慢，帮我做 CPU 火焰图分析"
  - "排查 Python 服务的内存泄漏并用 k6 压测验证"
examples_ar:
  - "استخدم محلّل الأداء لهذه المهمة"
  - "ساعدني في تطبيق محلّل الأداء على مشروعي الحالي"
---

# Performance Profiler

**Tier:** POWERFUL  
**Category:** Engineering  
**Domain:** Performance Engineering  

---

## Overview

Systematic performance profiling for Node.js, Python, and Go applications. Identifies CPU, memory, and I/O bottlenecks; generates flamegraphs; analyzes bundle sizes; optimizes database queries; detects memory leaks; and runs load tests with k6 and Artillery. Always measures before and after.

## Core Capabilities

- **CPU profiling** — flamegraphs for Node.js, py-spy for Python, pprof for Go
- **Memory profiling** — heap snapshots, leak detection, GC pressure
- **Bundle analysis** — webpack-bundle-analyzer, Next.js bundle analyzer
- **Database optimization** — EXPLAIN ANALYZE, slow query log, N+1 detection
- **Load testing** — k6 scripts, Artillery scenarios, ramp-up patterns
- **Before/after measurement** — establish baseline, profile, optimize, verify

---

## When to Use

- App is slow and you don't know where the bottleneck is
- P99 latency exceeds SLA before a release
- Memory usage grows over time (suspected leak)
- Bundle size increased after adding dependencies
- Preparing for a traffic spike (load test before launch)
- Database queries taking >100ms

---

## Quick Start

```bash
# Analyze a project for performance risk indicators
python3 scripts/performance_profiler.py /path/to/project

# JSON output for CI integration
python3 scripts/performance_profiler.py /path/to/project --json

# Custom large-file threshold
python3 scripts/performance_profiler.py /path/to/project --large-file-threshold-kb 256
```

---

## Golden Rule: Measure First

```bash
# Establish baseline BEFORE any optimization
# Record: P50, P95, P99 latency | RPS | error rate | memory usage

# Wrong: "I think the N+1 query is slow, let me fix it"
# Right: Profile → confirm bottleneck → fix → measure again → verify improvement
```

---

## Node.js Profiling
→ See references/profiling-recipes.md for details

## References

- [references/profiling-recipes.md](references/profiling-recipes.md) — Node.js/Python/Go profiling commands, flamegraph generation, heap snapshots
- [references/optimization-playbook.md](references/optimization-playbook.md) — before/after measurement template, quick-win optimization checklist (DB/Node/bundle/API), common pitfalls, best practices

