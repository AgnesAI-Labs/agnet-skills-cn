---
name: hybrid-search-implementation
name_ar: "البحث الهجين"
description: >-
  Combine vector and keyword search for improved retrieval. Use when
  implementing RAG systems, building search engines, or when neither approach
  alone provides sufficient recall.
author: wshobson
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - hybrid
  - search
  - implementation
examples:
  - Use hybrid search implementation for this task
  - Help me apply hybrid search implementation to my current project
name_zh: "混合检索实现"
description_ar: "اجمع البحث المتجهي والبحث بالكلمات المفتاحية لتحسين الاسترجاع. استخدمه عند تنفيذ أنظمة RAG، أو بناء محركات بحث، أو عندما لا يوفر أي من الأسلوبين وحده استدعاءً كافيًا."
description_zh: >-
  结合向量相似度与关键词检索提升召回，适合构建 RAG 系统和搜索引擎；涵盖混合检索架构、RRF 等融合方法、权重调优、重排序和效果评估等实现要点。
examples_zh:
  - "在 RAG 系统里实现向量加关键词的混合检索，并用 RRF 融合两路结果"
  - "纯向量检索总是漏掉产品型号这类精确词，怎么改成混合检索并加一层重排"
examples_ar:
  - "استخدم البحث الهجين لهذه المهمة"
  - "ساعدني في تطبيق البحث الهجين على مشروعي الحالي"
---

# Hybrid Search Implementation

Patterns for combining vector similarity and keyword-based search.

## When to Use This Skill

- Building RAG systems with improved recall
- Combining semantic understanding with exact matching
- Handling queries with specific terms (names, codes)
- Improving search for domain-specific vocabulary
- When pure vector search misses keyword matches

## Core Concepts

### 1. Hybrid Search Architecture

```
Query → ┬─► Vector Search ──► Candidates ─┐
        │                                  │
        └─► Keyword Search ─► Candidates ─┴─► Fusion ─► Results
```

### 2. Fusion Methods

| Method            | Description              | Best For        |
| ----------------- | ------------------------ | --------------- |
| **RRF**           | Reciprocal Rank Fusion   | General purpose |
| **Linear**        | Weighted sum of scores   | Tunable balance |
| **Cross-encoder** | Rerank with neural model | Highest quality |
| **Cascade**       | Filter then rerank       | Efficiency      |

## Templates and detailed worked examples

Full template library and detailed worked examples live in `references/details.md`. Read that file when you need the concrete templates.

## Best Practices

### Do's

- **Tune weights empirically** - Test on your data
- **Use RRF for simplicity** - Works well without tuning
- **Add reranking** - Significant quality improvement
- **Log both scores** - Helps with debugging
- **A/B test** - Measure real user impact

### Don'ts

- **Don't assume one size fits all** - Different queries need different weights
- **Don't skip keyword search** - Handles exact matches better
- **Don't over-fetch** - Balance recall vs latency
- **Don't ignore edge cases** - Empty results, single word queries
