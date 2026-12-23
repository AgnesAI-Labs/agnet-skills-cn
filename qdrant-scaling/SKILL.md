---
name: qdrant-scaling
name_ar: "توسيع Qdrant"
name_zh: "Qdrant 扩容"
description_ar: "يرشد قرارات توسيع Qdrant. استخدمها عندما يسأل أحد «كم عقدة أحتاج» أو «البيانات لا تتسع لعقدة واحدة» أو «أحتاج إنتاجية أكبر» أو «العنقود بطيء» أو «المستأجرون كثيرون» أو «رأسي أم أفقي» أو «كيف أُجزّئ» أو «أحتاج إضافة سعة»."
description: "Guides Qdrant scaling decisions. Use when someone asks 'how many nodes do I need', 'data doesn't fit on one node', 'need more throughput', 'cluster is slow', 'too many tenants', 'vertical or horizontal', 'how to shard', or 'need to add capacity'."
description_zh: "Qdrant 扩容决策指南：先确定扩的是数据量、查询吞吐还是延迟，再选纵向或横向、分片与加节点。单机装不下或集群变慢时使用。"
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
examples:
  - "Our data doesn't fit on one node"
  - "How do we shard this collection?"
examples_zh:
  - "数据单机装不下了"
  - "这个集合该怎么分片？"
examples_ar:
  - "بياناتنا لا تتسع لعقدة واحدة"
  - "كيف نُجزّئ هذه المجموعة؟"
author: GitHub
version: 1.0.0
tags:
  - qdrant
  - scaling
  - data
  - github
license: MIT
---

# Qdrant Scaling

First determine what you're scaling for:

- data volume
- query throughput (QPS)
- query latency
- query volume

After determining the scaling goal, we can choose scaling strategy based on tradeoffs and assumptions.
Each pulls toward different strategies. Scaling for throughput and latency are opposite tuning directions.


## Scaling Data Volume

This becomes relevant when volume of the dataset exceeds the capacity of a single node.
Read more about scaling for data volume in [Scaling Data Volume](scaling-data-volume/SKILL.md)


## Scaling for Query Throughput

If your system needs to handle more parallel queries than a single node can handle,
 then you need to scale for query throughput.

Read more about scaling for query throughput in [Scaling for Query Throughput](scaling-qps/SKILL.md)

## Scaling for Query Latency

Latency of a single query is determined by the slowest component in the query execution path.
It is in sometimes correlated with throughput, but not always. It might require different strategies for scaling.

Read more about scaling for query latency in [Scaling for Query Latency](minimize-latency/SKILL.md)


## Scaling for Query Volume

By query volume we understand the amount of results that a single query returns. 
If the query volume is too high, it can cause performance issues and increase latency.

Tuning for query volume is opposite might require special strategies. 

Read more about scaling for query volume in [Scaling for Query Volume](scaling-query-volume/SKILL.md)
