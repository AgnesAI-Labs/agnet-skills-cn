---
name: qdrant-performance-optimization
name_ar: "تحسين أداء Qdrant"
name_zh: "Qdrant 性能优化"
description_ar: "تقنيات مختلفة لتحسين أداء Qdrant، بما في ذلك استراتيجيات الفهرسة وتحسين الاستعلامات واعتبارات العتاد. استخدمها عندما تريد تحسين سرعة وكفاءة نشر Qdrant."
description: Different techniques to optimize the performance of Qdrant, including indexing strategies, query optimization, and hardware considerations. Use when you want to improve the speed and efficiency of your Qdrant deployment.
description_zh: "Qdrant 性能优化的各路技巧：索引策略、查询优化与硬件考量，用于提升检索速度与资源效率。部署跑不快时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Speed up our vector search queries"
  - "Tune indexing for faster recall"
examples_zh:
  - "把我们的向量检索提速"
  - "调一下索引让召回更快"
examples_ar:
  - "سرّع استعلامات البحث المتجهي لدينا"
  - "اضبط الفهرسة لاستدعاء أسرع"
author: GitHub
version: 1.0.0
tags:
  - qdrant
  - performance
  - optimization
  - development
  - github
license: MIT
---


# Qdrant Performance Optimization

There are different aspects of Qdrant performance, this document serves as a navigation hub for different aspects of performance optimization in Qdrant.


## Search Speed Optimization

There are two different criteria for search speed: latency and throughput. 
Latency is the time it takes to get a response for a single query, while throughput is the number of queries that can be processed in a given time frame.
Depending on your use case, you may want to optimize for one or both of these metrics.

More on search speed optimization can be found in the [Search Speed Optimization](search-speed-optimization/SKILL.md) skill.


## Indexing Performance Optimization

Qdrant needs to build a vector index to perform efficient similarity search. The time it takes to build the index can vary depending on the size of your dataset, hardware, and configuration.

More on indexing performance optimization can be found in the [Indexing Performance Optimization](indexing-performance-optimization/SKILL.md) skill.


## Memory Usage Optimization

Vector search can be memory intensive, especially when dealing with large datasets.
Qdrant has a flexible memory management system, which allows you to precisely control which parts of storage are kept in memory and which are stored on disk. This can help you optimize memory usage without sacrificing performance.

More on memory usage optimization can be found in the [Memory Usage Optimization](memory-usage-optimization/SKILL.md) skill.