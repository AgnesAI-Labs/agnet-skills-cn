---
name: foundry-iq
name_ar: "Foundry IQ — البحث في المستندات"
name_zh: "Foundry IQ 检索"
description_ar: "استخدمه من أجل Azure AI Search، وFoundry IQ، والوكلاء المرتكزين على المستندات والرسوم البيانية المبنية فوق المستندات. متى: البحث، والفهارس، والاستعلامات، وفشل الوصول/الاتصال، وفشل الإدخال/حداثة البيانات، وجودة الاسترجاع، والتأريض، والإرشادات أو حمولات REST؛ ورسوم المعرفة البيانية للكيانات (الكيانات، والعلاقات، والأسئلة متعددة القفزات)، ورسوم المواضيع (المواضيع عبر المجموعة)، ومقاطع التأريض المدعومة برسوم بيانية، والأنطولوجيات (مسودات OWL، والإصدارات، والتحقق، والتصدير)، أو عرض توضيحي لرسم Foundry IQ البياني. استدعِه قبل الإجابة أو إجراء الاتصالات، حتى دون وصول إلى Azure. يغطي البحث المتجهي/الدلالي/BM25. ليس لمنتجات Azure الأخرى، أو Microsoft Graph API، أو التقييم المستمر."
description: "Use for Azure AI Search, Foundry IQ, document-grounded agents and graphs built over documents. WHEN: search, indexes, queries, access/connectivity failures, ingestion/freshness failures, retrieval quality, grounding, guidance or REST payloads; entity knowledge graphs (entities, relationships, multi-hop questions), topic graphs (corpus-wide themes), graph-backed grounding passages, ontologies (OWL drafts, versions, validation, export), or a Foundry IQ graph demo. Invoke before answering or making calls, even without Azure access. Covers vector/semantic/BM25 search. Not for other Azure products, Microsoft Graph API, or continuous evaluation."
description_zh: "Azure AI Search 与 Foundry IQ：文档接地智能体与图结构——索引、查询、接入故障、摄取新鲜度、检索质量、实体/主题知识图谱、本体与图接地段落，覆盖向量/语义/BM25 检索。回答或调用之前先加载本技能。"
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
examples:
  - "Diagnose why our index ingestion failed"
  - "Build an entity knowledge graph over docs"
examples_zh:
  - "查一下索引摄取为什么失败"
  - "基于文档建一张实体知识图谱"
examples_ar:
  - "شخّص سبب فشل إدخال الفهرس لدينا"
  - "ابنِ رسمًا بيانيًا لمعرفة الكيانات فوق المستندات"
author: Microsoft
version: 0.3.1
tags:
  - foundry
  - iq
  - data
  - microsoft
license: MIT
---

## Intent routing

Failures first; one route. Ask if unclear.
Diagnose before setup or quality; relevance needs proven freshness.

| Intent | Load |
|---|---|
| Graphs or ontologies | `workflows/graph/graph.md` |
| Other Search requests | [Azure AI Search documentation](https://learn.microsoft.com/en-us/azure/search/), using [context](references/context-resolution.md) and the shared rules below |

Use official documentation and shared guidance for Search requests.
Cleanup follows [shared safety](references/safety-and-idempotency.md#scenario-cleanup).

## Shared rules

Read [HTTP](references/http-contract.md), [versions](references/api-version-policy.md), [safety](references/safety-and-idempotency.md); return [handoff](references/output-contract.md). Resolve/reuse `managementApiVersion`/`dataApiVersion` before requests.
For errors, provisioning/429, or private access/DNS/connectivity, use [errors](references/error-taxonomy.md), [limits](references/limits-and-capacity.md) and [networking](references/networking.md).

For protected content, source access, or permission changes, load the matching
[source security section](references/source-security.md).
Keep caller, Search outbound identity, and end-user authorization distinct.
Entra/least privilege/reuse; approve billable/permission/network/production/destructive/credential/data-movement. No data/secrets.
