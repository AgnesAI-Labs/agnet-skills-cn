---
name: aks-gpu-inference
name_ar: "استدلال GPU في AKS"
name_zh: "AKS GPU 推理诊断"
description_ar: "يشخّص حوادث GPU وKAITO في اليوم الثاني من AKS باستخدام أدلة للقراءة فقط واعية بالملف التعريفي. متى تُستخدم: «Insufficient nvidia.com/gpu» أو Pod GPU في حالة Pending أو OOM عند تحميل النموذج أو DCGM/VRAM أو KAITO Workspace غير جاهز أو التوسع التلقائي لGPU. لا تُستخدم لـ: الإعداد (airunway-aks-setup)، أو حوادث غير GPU (aks-troubleshooting)، أو حصة VM المستقلة (azure-quotas)، أو التكلفة العامة (cost-analysis أو cost-optimization من إضافة azure-cost الاختيارية)."
description: "Diagnose Day-2 AKS GPU and KAITO incidents using profile-aware, read-only evidence. WHEN: 'Insufficient nvidia.com/gpu', GPU pod Pending, model-load OOM, DCGM/VRAM, KAITO Workspace not ready, or GPU autoscaling. DO NOT USE FOR: setup (airunway-aks-setup), non-GPU incidents (aks-troubleshooting), standalone VM quota (azure-quotas), or generic cost (cost-analysis or cost-optimization from the optional azure-cost plugin)."
description_zh: "基于配置感知的只读证据诊断 AKS 上 GPU 与 KAITO 的运维问题：GPU 分配不足、Pod Pending、模型加载 OOM、DCGM 显存、GPU 自动扩缩等。集群已建好后排查 GPU 故障时使用。"
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
examples:
  - "GPU pods are stuck Pending on AKS"
  - "Diagnose KAITO Workspace not ready"
examples_zh:
  - "AKS 上的 GPU Pod 一直 Pending，帮我排查"
  - "诊断一下 KAITO Workspace 未就绪的问题"
examples_ar:
  - "Pods GPU عالقة في Pending على AKS"
  - "شخّص KAITO Workspace غير الجاهز"
author: Microsoft
version: 1.1.1
tags:
  - aks
  - gpu
  - inference
  - data
  - microsoft
license: MIT
---

# AKS GPU Inference Day-2

## Quick Reference

| Property | Value |
|---|---|
| Best for | AKS GPU/KAITO failures |
| Evidence | Bound target, events/status, `gpuProfile`, DCGM |

## When to Use This Skill

Use for scheduling, VRAM/OOM, KAITO readiness, and workload scaling. Route
exclusions as described above.

## MCP Tools

Use a fitting host-advertised Azure read or the references' read-only queries.

## Host Capability Gate

Before executing any referenced pipeline, verify that the host authorizes
the required shell and `kubectl`/`az` commands against the bound target.
File-backed collection also requires approved artifact storage and access to
any bundled files it uses. A governed Azure CLI tool alone does not establish
these capabilities. Equivalent host reads may replace commands only where
their advertised schemas provide the required evidence.

If execution is unavailable or prohibited, say so and analyze supplied or
redacted events, status, logs, and metrics, or give the operator a scoped
collection plan. State which reads did not run and leave conclusions requiring
missing evidence unconfirmed. Never route `kubectl` through Azure MCP or
bypass host policy. The authorization requirements below still apply.

## Workflow

1. Bind subscription, cluster, kube context, pool, and affected resource.
2. Capture exact events/status and observed `gpuProfile`; state which reads ran.
3. Route to [scheduling](references/gpu-scheduling.md),
   [observability](references/gpu-observability.md),
   [KAITO](references/kaito-workspaces.md), or
   [scaling](references/gpu-cost-and-scaling.md).
4. Separate container/host OOM from device-allocation failures. For `OOMKilled`,
   correlate container memory limits/usage and node conditions. For
   Managed+Install device-memory evidence, use the exporter on port 19400 and
   incident-window `FB_USED`/`FB_FREE`; sizing tables do not establish a cause.
5. For KAITO not-ready, warn that Workspace deletion leaves its GPU pools;
   cleanup is separate and needs explicit authorization.
6. Report evidence, confidence, missing evidence, and owner handoff.

Require explicit authorization before scaling, cordon/drain, deletion,
add-on enablement, or monitoring mutation.

## Error Handling

| Condition | Response |
|---|---|
| Missing/contradictory evidence | Mark unconfirmed; request the owner/read |
| Unknown profile | Preserve evidence; do not prescribe stack repair |
| Mutation required | Propose separately and wait for authorization |
