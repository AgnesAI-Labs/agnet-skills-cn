---
name: aks-cost-optimization
name_ar: "تحسين تكلفة AKS"
name_zh: "AKS 成本优化"
description_ar: "يحلل كفاءة تكلفة AKS المتقدمة. متى تُستخدم: «AKS NAP readiness» أو «AKS bin packing» أو «AKS node scaling bottleneck» أو «AKS blocked scale-down» أو «AKS storage cost». لا تُستخدم كمدخل مباشر لـ: تقييمات تكلفة AKS العامة أو rightsizing/VPA/CAS/Spot (azure-kubernetes)؛ الإنفاق/الشذوذات/الالتزامات (cost-analysis/cost-optimization)؛ الحوادث (aks-troubleshooting)."
description: "Analyze advanced AKS cost efficiency. WHEN: \"AKS NAP readiness\", \"AKS bin packing\", \"AKS node scaling bottleneck\", \"AKS blocked scale-down\", \"AKS storage cost\". DO NOT USE AS DIRECT ENTRY FOR: overall AKS cost assessments or rightsizing/VPA/CAS/Spot (azure-kubernetes); spend/anomalies/commitments (cost-analysis/cost-optimization); incidents (aks-troubleshooting)."
description_zh: "对已有 AKS 集群做进阶成本效率分析：NAP 就绪度、装箱策略、节点扩缩瓶颈、缩容受阻和存储成本。做整体成本评估请走 azure-kubernetes，本技能聚焦调度与放置层面的优化。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Why is scale-down blocked on our AKS nodes?"
  - "Assess bin packing efficiency in our AKS cluster"
examples_zh:
  - "我们的 AKS 节点为什么缩不下去？"
  - "评估一下 AKS 集群的装箱效率"
examples_ar:
  - "لماذا التخفيض (scale-down) محجوب على عقد AKS لدينا؟"
  - "قيّم كفاءة bin packing في عنقود AKS لدينا"
author: Microsoft
version: 1.0.10
tags:
  - aks
  - cost
  - optimization
  - development
  - microsoft
license: MIT
---

# AKS Cost Optimization

## When to Use This Skill

Use for advanced existing-cluster analysis requiring scheduling, placement, or
verified storage mapping. Route overall AKS cost assessments to
`azure-kubernetes`, spend/anomalies to `cost-analysis`, commitments to
`cost-optimization`, and incidents to `aks-troubleshooting` when those skills are available. When called from an overall assessment, return findings for its ranked report.

## MCP Tools

Prefer fitting Azure MCP reads. Never invent tools or use `az`/`kubectl`
without approved shell access and a target-bound context.

## Workflow/Steps

1. Bind the subscription, cluster, resource group, and kube context.
2. Route to [NAP readiness](references/aks-nap.md),
   [bin-packing](references/aks-bin-packing.md),
   [node-scaling bottlenecks](references/node-scaling-bottlenecks.md), or
   [storage optimization](references/aks-storage-optimization.md).
3. When invoked for AKS commitment context, use the
   [commitment-demand handoff](references/aks-savings-plans-reservations.md)
   and return demand evidence without benefit analysis or a transaction.
4. Keep reads non-mutating; require approval for every change.

## Error Handling

- Missing capability: analyze supplied evidence or provide a collection plan;
  mark dependent cost or commitment results unavailable.
- Evidence conflict: mark the conclusion unconfirmed.
