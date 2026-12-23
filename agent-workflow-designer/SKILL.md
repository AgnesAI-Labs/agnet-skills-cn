---
name: agent-workflow-designer
name_ar: "مصمّم سير عمل الوكلاء"
description: >-
  Use when architecting a multi-step LLM or agent pipeline, choosing single vs
  multi-agent, or fixing context bloat and broken handoffs. Scaffolds the
  pattern, handoff contracts and failure handling with workflow_scaffolder.py.
author: alirezarezvani
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - agent
  - workflow
  - designer
examples:
  - Use agent workflow designer for this task
  - Help me apply agent workflow designer to my current project
name_zh: "智能体工作流设计"
description_ar: "يُستخدم عند تصميم خط أنابيب متعدد الخطوات لنماذج LLM أو الوكلاء، أو الاختيار بين وكيل واحد ومتعدد، أو إصلاح تضخم السياق والتسليمات المعطلة. يبني هيكل النمط وعقود التسليم ومعالجة الفشل باستخدام workflow_scaffolder.py."
description_zh: >-
  架构多步骤 LLM 或智能体流水线，判断何时用单智能体或多智能体，生成工作流骨架、交接契约和失败处理策略，并解决上下文膨胀与交接中断问题。适合实现前先确定工作流结构。
examples_zh:
  - "帮我设计一个多步骤的文档处理工作流，明确各阶段交接和重试策略"
  - "这个长流程上下文越跑越满，帮我换成多智能体结构并生成配置骨架"
examples_ar:
  - "استخدم مصمّم سير عمل الوكلاء لهذه المهمة"
  - "ساعدني في تطبيق مصمّم سير عمل الوكلاء على مشروعي الحالي"
---

# Agent Workflow Designer

**Tier:** POWERFUL  
**Category:** Engineering  
**Domain:** Multi-Agent Systems / AI Orchestration

---

## Overview

Design production-grade multi-agent workflows with clear pattern choice, handoff contracts, failure handling, and cost/context controls.

## Core Capabilities

- Workflow pattern selection for multi-step agent systems
- Skeleton config generation for fast workflow bootstrapping
- Context and cost discipline across long-running flows
- Error recovery and retry strategy scaffolding
- Documentation pointers for operational pattern tradeoffs

---

## When to Use

- A single prompt is insufficient for task complexity
- You need specialist agents with explicit boundaries
- You want deterministic workflow structure before implementation
- You need validation loops for quality or safety gates

---

## Quick Start

```bash
# Generate a sequential workflow skeleton
python3 scripts/workflow_scaffolder.py sequential --name content-pipeline

# Generate an orchestrator workflow and save it
python3 scripts/workflow_scaffolder.py orchestrator --name incident-triage --output workflows/incident-triage.json
```

---

## Pattern Map

- `sequential`: strict step-by-step dependency chain
- `parallel`: fan-out/fan-in for independent subtasks
- `router`: dispatch by intent/type with fallback
- `orchestrator`: planner coordinates specialists with dependencies
- `evaluator`: generator + quality gate loop

Detailed templates: `references/workflow-patterns.md`

---

## Recommended Workflow

1. Select pattern based on dependency shape and risk profile.
2. Scaffold config via `scripts/workflow_scaffolder.py`.
3. Define handoff contract fields for every edge.
4. Add retry/timeouts and output validation gates.
5. Dry-run with small context budgets before scaling.

---

## Common Pitfalls

- Over-orchestrating tasks solvable by one well-structured prompt
- Missing timeout/retry policies for external-model calls
- Passing full upstream context instead of targeted artifacts
- Ignoring per-step cost accumulation

## Best Practices

1. Start with the smallest pattern that can satisfy requirements.
2. Keep handoff payloads explicit and bounded.
3. Validate intermediate outputs before fan-in synthesis.
4. Enforce budget and timeout limits in every step.
