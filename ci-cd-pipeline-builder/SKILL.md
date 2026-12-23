---
name: ci-cd-pipeline-builder
name_ar: "باني خطوط CI/CD"
description: >-
  Generate a CI/CD workflow for a repo from its detected stack: lint, test,
  build, deploy. Load whenever the user says the repo has no CI, wants tests run
  on push, or needs a pipeline YAML.
author: alirezarezvani
version: 1.0.0
license: MIT
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
tags:
  - ci
  - cd
  - pipeline
  - builder
examples:
  - Use ci cd pipeline builder for this task
  - Help me apply ci cd pipeline builder to my current project
name_zh: "CI/CD 流水线生成"
description_ar: "توليد سير عمل CI/CD لمستودع من حزمته المكتشفة: lint، اختبار، بناء، نشر. حمّله كلما قال المستخدم إن المستودع بلا CI، أو يريد تشغيل الاختبارات عند الدفع، أو يحتاج YAML لخط أنابيب."
description_zh: >-
  根据仓库检测到的技术栈自动生成包含 lint、测试、构建和部署的 CI/CD 工作流，支持 GitHub Actions 和 GitLab CI。
examples_zh:
  - "这个仓库还没有 CI，帮我按项目技术栈生成一条测试加部署的 GitHub Actions 流水线"
  - "给现有仓库生成一份带缓存和矩阵测试的 GitLab CI 配置"
examples_ar:
  - "استخدم باني خطوط CI/CD لهذه المهمة"
  - "ساعدني في تطبيق باني خطوط CI/CD على مشروعي الحالي"
---

# CI/CD Pipeline Builder

**Tier:** POWERFUL  
**Category:** Engineering  
**Domain:** DevOps / Automation

## Overview

Use this skill to generate pragmatic CI/CD pipelines from detected project stack signals, not guesswork. It focuses on fast baseline generation, repeatable checks, and environment-aware deployment stages.

## Core Capabilities

- Detect language/runtime/tooling from repository files
- Recommend CI stages (`lint`, `test`, `build`, `deploy`)
- Generate GitHub Actions or GitLab CI starter pipelines
- Include caching and matrix strategy based on detected stack
- Emit machine-readable detection output for automation
- Keep pipeline logic aligned with project lockfiles and build commands

## When to Use

- Bootstrapping CI for a new repository
- Replacing brittle copied pipeline files
- Migrating between GitHub Actions and GitLab CI
- Auditing whether pipeline steps match actual stack
- Creating a reproducible baseline before custom hardening

## Key Workflows

### 1. Detect Stack

```bash
python3 scripts/stack_detector.py --repo . --format text
python3 scripts/stack_detector.py --repo . --format json > detected-stack.json
```

Supports input via stdin or `--input` file for offline analysis payloads.

### 2. Generate Pipeline From Detection

```bash
python3 scripts/pipeline_generator.py \
  --input detected-stack.json \
  --platform github \
  --output .github/workflows/ci.yml \
  --format text
```

Or end-to-end from repo directly:

```bash
python3 scripts/pipeline_generator.py --repo . --platform gitlab --output .gitlab-ci.yml
```

### 3. Validate Before Merge

1. Confirm commands exist in project (`test`, `lint`, `build`).
2. Run generated pipeline locally where possible.
3. Ensure required secrets/env vars are documented.
4. Keep deploy jobs gated by protected branches/environments.

### 4. Add Deployment Stages Safely

- Start with CI-only (`lint/test/build`).
- Add staging deploy with explicit environment context.
- Add production deploy with manual gate/approval.
- Keep rollout/rollback commands explicit and auditable.

## Script Interfaces

- `python3 scripts/stack_detector.py --help`
  - Detects stack signals from repository files
  - Reads optional JSON input from stdin/`--input`
- `python3 scripts/pipeline_generator.py --help`
  - Generates GitHub/GitLab YAML from detection payload
  - Writes to stdout or `--output`

## References

- [references/pipeline-design-notes.md](references/pipeline-design-notes.md) — common pitfalls, best practices, detection heuristics, generation strategy, platform decision notes, pre-merge validation checklist, and scaling guidance
- [references/github-actions-templates.md](references/github-actions-templates.md)
- [references/gitlab-ci-templates.md](references/gitlab-ci-templates.md)
- [references/deployment-gates.md](references/deployment-gates.md)
- [README.md](README.md)
