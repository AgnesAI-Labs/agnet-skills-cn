---
name: similarity-search-patterns
name_ar: "أنماط البحث عن التشابه"
description: >-
  Implement efficient similarity search with vector databases. Use when building
  semantic search, implementing nearest neighbor queries, or optimizing
  retrieval performance.
author: wshobson
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - similarity
  - search
  - patterns
examples:
  - Use similarity search patterns for this task
  - Help me apply similarity search patterns to my current project
name_zh: "向量相似搜索模式"
description_ar: "تنفيذ بحث فعال عن التشابه باستخدام قواعد البيانات المتجهة. يُستخدم عند بناء البحث الدلالي، أو تنفيذ استعلامات أقرب الجيران، أو تحسين أداء الاسترجاع."
description_zh: >-
  介绍在生产系统中实现高效向量相似搜索的模式，涵盖距离度量、HNSW 等索引类型、混合检索、召回率评估，适用于语义搜索、RAG 检索和推荐系统。
examples_zh:
  - "为 RAG 系统设计一个基于 HNSW 的向量检索索引"
  - "语义搜索延迟太高，帮我分析索引参数并平衡召回率和速度"
examples_ar:
  - "استخدم أنماط البحث عن التشابه لهذه المهمة"
  - "ساعدني في تطبيق أنماط البحث عن التشابه على مشروعي الحالي"
---

# Similarity Search Patterns

Patterns for implementing efficient similarity search in production systems.

## When to Use This Skill

- Building semantic search systems
- Implementing RAG retrieval
- Creating recommendation engines
- Optimizing search latency
- Scaling to millions of vectors
- Combining semantic and keyword search

## Core Concepts

### 1. Distance Metrics

| Metric             | Formula            | Best For              |
| ------------------ | ------------------ | --------------------- | --- | -------------- |
| **Cosine**         | 1 - (A·B)/(‖A‖‖B‖) | Normalized embeddings |
| **Euclidean (L2)** | √Σ(a-b)²           | Raw embeddings        |
| **Dot Product**    | A·B                | Magnitude matters     |
| **Manhattan (L1)** | Σ                  | a-b                   |     | Sparse vectors |

### 2. Index Types

```
┌─────────────────────────────────────────────────┐
│                 Index Types                      │
├─────────────┬───────────────┬───────────────────┤
│    Flat     │     HNSW      │    IVF+PQ         │
│ (Exact)     │ (Graph-based) │ (Quantized)       │
├─────────────┼───────────────┼───────────────────┤
│ O(n) search │ O(log n)      │ O(√n)             │
│ 100% recall │ ~95-99%       │ ~90-95%           │
│ Small data  │ Medium-Large  │ Very Large        │
└─────────────┴───────────────┴───────────────────┘
```

## Templates and detailed worked examples

Full template library and detailed worked examples live in `references/details.md`. Read that file when you need the concrete templates.

## Best Practices

### Do's

- **Use appropriate index** - HNSW for most cases
- **Tune parameters** - ef_search, nprobe for recall/speed
- **Implement hybrid search** - Combine with keyword search
- **Monitor recall** - Measure search quality
- **Pre-filter when possible** - Reduce search space

### Don'ts

- **Don't skip evaluation** - Measure before optimizing
- **Don't over-index** - Start with flat, scale up
- **Don't ignore latency** - P99 matters for UX
- **Don't forget costs** - Vector storage adds up
