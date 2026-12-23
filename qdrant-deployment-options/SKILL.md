---
name: qdrant-deployment-options
name_ar: "خيارات نشر Qdrant"
name_zh: "Qdrant 部署选型"
description_ar: "يرشد اختيار عملية نشر Qdrant. استخدمها عندما يسأل أحد «كيف أنشر Qdrant» أو «Docker مقابل Cloud» أو «الوضع المحلي» أو «Qdrant المدمج» أو «Qdrant EDGE» أو «أي خيار نشر» أو «استضافة ذاتية مقابل سحابي» أو «أحتاج نشراً بأقل زمن استجابة». تُستخدم أيضاً عند الاختيار بين أنواع النشر لمشروع جديد."
description: "Guides Qdrant deployment selection. Use when someone asks 'how to deploy Qdrant', 'Docker vs Cloud', 'local mode', 'embedded Qdrant', 'Qdrant EDGE', 'which deployment option', 'self-hosted vs cloud', or 'need lowest latency deployment'. Also use when choosing between deployment types for a new project."
description_zh: "Qdrant 部署方式选型指南：本地模式、内嵌、Docker 自托管与云端托管（含 EDGE）的取舍，按生产/原型、延迟与运维掌控力来选。问怎么部署 Qdrant 时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Should we self-host Qdrant or use cloud?"
  - "Which deployment for prototyping?"
examples_zh:
  - "Qdrant 自托管还是用云的？"
  - "做原型该选哪种部署？"
examples_ar:
  - "هل نستضيف Qdrant ذاتياً أم نستخدم السحابة؟"
  - "أي نشر للنمذجة الأولية؟"
author: GitHub
version: 1.0.0
tags:
  - qdrant
  - deployment
  - options
  - development
  - github
license: MIT
---

# Which Qdrant Deployment Do I Need?

Start with what you need: managed ops or full control? Network latency acceptable or not? Production or prototyping? The answer narrows to one of four options.


## Getting Started or Prototyping

Use when: building a prototype, running tests, CI/CD pipelines, or learning Qdrant.

- Use local mode (Python only): zero-dependency, in-memory or disk-persisted, no server needed [Local mode](https://search.qdrant.tech/md/documentation/quickstart/)
- Local mode data format is NOT compatible with server. Do not use for production or benchmarking.
- For a real server locally, use Docker [Quick start](https://search.qdrant.tech/md/documentation/quickstart/?s=download-and-run)


## Going to Production (Self-Hosted)

Use when: you need full control over infrastructure, data residency, or custom configuration.

- Docker is the default deployment. Full Qdrant Open Source feature set, minimal setup. [Quick start](https://search.qdrant.tech/md/documentation/quickstart/?s=download-and-run)
- You own operations: upgrades, backups, scaling, monitoring
- Must set up distributed mode manually for multi-node clusters [Distributed deployment](https://search.qdrant.tech/md/documentation/operations/distributed_deployment/)
- Consider Hybrid Cloud if you want Qdrant Cloud management on your infrastructure [Hybrid Cloud](https://search.qdrant.tech/md/documentation/hybrid-cloud/)


## Going to Production (Zero-Ops)

Use when: you want managed infrastructure with zero-downtime updates, automatic backups, and resharding without operating clusters yourself.

- Qdrant Cloud handles upgrades, scaling, backups, and monitoring [Qdrant Cloud](https://search.qdrant.tech/md/documentation/cloud-quickstart/)
- Supports multi-version upgrades automatically
- Provides features not available in self-hosted: `/sys_metrics`, managed resharding, pre-configured alerts


## Need Lowest Possible Latency

Use when: network round-trip to a server is unacceptable. Edge devices, in-process search, or latency-critical applications.

- Qdrant EDGE: in-process bindings to Qdrant shard-level functions, no network overhead [Qdrant EDGE](https://search.qdrant.tech/md/documentation/edge/edge-quickstart/)
- Same data format as server. Can sync with server via shard snapshots.
- Single-node feature set only. No distributed mode.


## What NOT to Do

- Use local mode for production or benchmarking (not optimized, incompatible data format)
- Self-host without monitoring and backup strategy (you will lose data or miss outages)
- Choose EDGE when you need distributed search (single-node only)
- Pick Hybrid Cloud unless you have data residency requirements (unnecessary Kubernetes complexity when Qdrant Cloud works)
