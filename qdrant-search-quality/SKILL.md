---
name: qdrant-search-quality
name_zh: "Qdrant 检索质量"
description: "Diagnoses and improves Qdrant search relevance. Use when someone reports 'search results are bad', 'wrong results', 'low precision', 'low recall', 'irrelevant matches', 'missing expected results', or asks 'how to improve search quality?', 'which embedding model?', 'should I use hybrid search?', 'should I use reranking?'. Also use when search quality degrades after quantization, model change, or data growth."
description_zh: "诊断并改进 Qdrant 检索相关性：先分清问题在模型、配置还是查询策略（多数来自模型或数据），覆盖切块方式、混合检索与重排序的选择。结果不准或量化后变差时使用。"
category: business
category_name: Business Operations
category_name_zh: 商业运营
examples:
  - "Search results are missing relevant hits"
  - "Should we add reranking?"
examples_zh:
  - "检索结果老是漏掉相关的"
  - "要不要加重排序？"
author: GitHub
version: 1.0.0
tags:
  - qdrant
  - search
  - quality
  - business
  - github
source_url: "https://github.com/github/awesome-copilot/tree/248b8a4c2574212218cf6b219c9d8c6eca1eefca/skills/qdrant-search-quality"
license: MIT
---

# Qdrant Search Quality

First determine whether the problem is the embedding model, Qdrant configuration, or the query strategy. Most quality issues come from the model or data, not from Qdrant itself. If search quality is low, inspect how chunks are being passed to Qdrant before tuning any parameters. Splitting mid-sentence can drop quality 30-40%.

- Start by testing with exact search to isolate the problem [Search API](https://search.qdrant.tech/md/documentation/search/search/?s=search-api)


## Diagnosis and Tuning

Isolate the source of quality issues, tune HNSW parameters, and choose the right embedding model. [Diagnosis and Tuning](diagnosis/SKILL.md)


## Search Strategies

Hybrid search, reranking, relevance feedback, and exploration APIs for improving result quality. [Search Strategies](search-strategies/SKILL.md)
