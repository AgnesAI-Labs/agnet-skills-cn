---
name: vector-index-tuning
name_ar: "ضبط أداء فهرس المتجهات"
description: >-
  Optimize vector index performance for latency, recall, and memory. Use when
  tuning HNSW parameters, selecting quantization strategies, or scaling vector
  search infrastructure.
author: wshobson
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - vector
  - index
  - tuning
examples:
  - Use vector index tuning for this task
  - Help me apply vector index tuning to my current project
name_zh: "向量索引调优"
description_ar: "حسّن أداء فهرس المتجهات من حيث الكمون والاستدعاء والذاكرة. يُستخدم عند ضبط معلمات HNSW، أو اختيار استراتيجيات التكميم، أو توسيع بنية البحث المتجهي."
description_zh: >-
  针对向量检索的延迟、召回率和内存占用优化索引，涵盖索引类型选择、HNSW 参数调优、量化策略选择以及扩展到十亿级向量时的最佳实践。
examples_zh:
  - "帮我调整 HNSW 的 M 和 ef_search 参数，在召回率和延迟之间找平衡"
  - "十亿级向量的向量库该选哪种量化方案来显著降低内存占用"
examples_ar:
  - "استخدم ضبط أداء فهرس المتجهات لهذه المهمة"
  - "ساعدني في تطبيق ضبط أداء فهرس المتجهات على مشروعي الحالي"
---

# Vector Index Tuning

Guide to optimizing vector indexes for production performance.

## When to Use This Skill

- Tuning HNSW parameters
- Implementing quantization
- Optimizing memory usage
- Reducing search latency
- Balancing recall vs speed
- Scaling to billions of vectors

## Core Concepts

### 1. Index Type Selection

```
Data Size           Recommended Index
────────────────────────────────────────
< 10K vectors  →    Flat (exact search)
10K - 1M       →    HNSW
1M - 100M      →    HNSW + Quantization
> 100M         →    IVF + PQ or DiskANN
```

### 2. HNSW Parameters

| Parameter          | Default | Effect                                               |
| ------------------ | ------- | ---------------------------------------------------- |
| **M**              | 16      | Connections per node, ↑ = better recall, more memory |
| **efConstruction** | 100     | Build quality, ↑ = better index, slower build        |
| **efSearch**       | 50      | Search quality, ↑ = better recall, slower search     |

### 3. Quantization Types

```
Full Precision (FP32): 4 bytes × dimensions
Half Precision (FP16): 2 bytes × dimensions
INT8 Scalar:           1 byte × dimensions
Product Quantization:  ~32-64 bytes total
Binary:                dimensions/8 bytes
```

## Templates and detailed worked examples

Full template library and detailed worked examples live in `references/details.md`. Read that file when you need the concrete templates.

## Best Practices

### Do's

- **Benchmark with real queries** - Synthetic may not represent production
- **Monitor recall continuously** - Can degrade with data drift
- **Start with defaults** - Tune only when needed
- **Use quantization** - Significant memory savings
- **Consider tiered storage** - Hot/cold data separation

### Don'ts

- **Don't over-optimize early** - Profile first
- **Don't ignore build time** - Index updates have cost
- **Don't forget reindexing** - Plan for maintenance
- **Don't skip warming** - Cold indexes are slow
