---
name: full-codebase-migrator
name_ar: "ترحيل قاعدة الشيفرة بالكامل"
description: >-
  Uses 1M context window to ingest an entire codebase and output a file-by-file
  migration plan. Supports JS to TS, React class to hooks, framework migrations,
  and more. Generates migration-plan.md with file inventory, dependency graph,
  migration order, file-by-file changes, estimated effort, and risk assessment.
author: OneWave-AI
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - full
  - codebase
  - migrator
examples:
  - Use full codebase migrator for this task
  - Help me apply full codebase migrator to my current project
name_zh: "全代码库迁移规划"
description_ar: "يستخدم نافذة سياق بحجم 1M لاستيعاب قاعدة شيفرة كاملة وإخراج خطة ترحيل ملفًا بملف. يدعم JS إلى TS، وفئات React إلى hooks، وترحيل الأطر، وغير ذلك. يولّد migration-plan.md مع جرد الملفات، ومخطط الاعتماديات، وترتيب الترحيل، والتغييرات لكل ملف، والجهد المقدّر، وتقييم المخاطر."
description_zh: >-
  利用大上下文窗口通读整个代码库，生成逐文件的迁移计划，涵盖文件清单、依赖图、迁移顺序、具体改动、工作量估算和风险评估。
examples_zh:
  - "把这个 JavaScript 项目迁移到 TypeScript，先出一份逐文件迁移计划"
  - "我们要从旧框架迁到新框架，帮我梳理依赖顺序和风险点写成 migration-plan.md"
examples_ar:
  - "استخدم ترحيل قاعدة الشيفرة بالكامل لهذه المهمة"
  - "ساعدني في تطبيق ترحيل قاعدة الشيفرة بالكامل على مشروعي الحالي"
---

# Full Codebase Migrator

Leverage the full 1M token context window to ingest an entire codebase, understand its architecture end-to-end, and produce a comprehensive, file-by-file migration plan that a team can execute sequentially without conflicts.

## Contents

- `references/migration-types.md` -- supported migration types; when to use and when not to use this skill.
- `references/ingestion.md` -- architecture, glob patterns, metadata collection, read order, context budgeting, and dependency graph construction (Steps 0-2).
- `references/workflow-detail.md` -- per-file assessment, migration order, risk scoring, and effort estimation templates (Steps 3-6).
- `references/output-template.md` -- migration-plan.md and migration-plan.json templates, edge cases, and the final quality checklist (Steps 7-8).

## Workflow

1. Identify scope. Determine migration type, scope (full repo or directory), output location for migration-plan.md, and any exclusions or constraints. Infer from the user's prompt when already specified. See `references/migration-types.md` for supported types and fit.
2. Ingest the codebase. Glob all source files, collect metadata with Bash (line counts, package manifest, configs, git history, directory tree), then Read every source file. For 500+ file codebases, dispatch Agent sub-agents to read directory subtrees in parallel. See `references/ingestion.md`.
3. Build the dependency graph. Extract every import, build an adjacency list, classify each file into layers, detect circular dependencies, and classify external dependencies. See `references/ingestion.md`.
4. Assess each file. Produce a per-file migration assessment covering layer, complexity, patterns found, required changes, prerequisite dependencies, risk factors, and testing impact. See `references/workflow-detail.md`.
5. Calculate migration order. Run a topological sort by layer, apply practical adjustments (quick wins, high-risk-early, break cycles first), and group files into buildable, PR-sized phases. See `references/workflow-detail.md`.
6. Assess risk. Score each file 1-5 on complexity, centrality, volatility, test coverage, and external coupling. Build the migration-level risk matrix and rollback strategy. See `references/workflow-detail.md`.
7. Estimate effort. Derive per-file, per-phase, and total estimates with overhead and a 20% buffer, then translate into calendar time by team size. See `references/workflow-detail.md` and the effort calibration table in `references/migration-types.md`.
8. Generate the deliverable. Write migration-plan.md to the output location, and migration-plan.json when machine-readability helps. Verify against the quality checklist before delivering. See `references/output-template.md`.

## Edge Cases

Codebases too large for context, monorepos, partially migrated codebases, and codebases without tests each need adjusted handling. See `references/output-template.md`.
