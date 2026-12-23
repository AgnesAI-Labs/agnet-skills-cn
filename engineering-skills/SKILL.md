---
name: engineering-skills
name_ar: "المهارات الهندسية"
description: >-
  Find which engineering skill fits a task: architecture, frontend, backend, QA,
  DevOps, security, AI/ML, data, cloud. Use whenever the user is unsure which
  skill to use; load only that one.
author: Alireza Rezvani
version: 2.9.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - engineering
  - frontend
  - backend
  - devops
  - security
  - ai-ml
examples:
  - Use engineering skills for this task
  - Help me apply engineering skills to my current project
name_zh: "工程技能路由"
description_ar: "اعثر على مهارة الهندسة التي تناسب مهمة: المعمارية، والواجهة الأمامية، والخلفية، وضمان الجودة، وDevOps، والأمان، والذكاء الاصطناعي/ML، والبيانات، والسحابة. استخدمها كلما لم يكن المستخدم متأكدًا من المهارة التي يستخدمها؛ حمّل تلك فقط."
description_zh: >-
  根据任务类型找到合适的工程技能，覆盖架构、前端、后端、测试、DevOps、安全、AI/ML、数据和云，按需只加载匹配的一项。
examples_zh:
  - "我不确定该用哪个技能来审查前端性能，帮我推荐一个"
  - "有个后端 API 需要做安全审计，应该加载哪个工程技能"
examples_ar:
  - "استخدم المهارات الهندسية لهذه المهمة"
  - "ساعدني في تطبيق المهارات الهندسية على مشروعي الحالي"
---

# Engineering Team Skills

32 production-ready engineering skills organized into core engineering, security, AI/ML/Data, and specialized tools.

## Quick Start

### Claude Code
```
/read engineering-team/skills/senior-fullstack/SKILL.md
```

### Codex CLI
```bash
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team
```

## Skills Overview

### Core Engineering (13 skills)

| Skill | Folder | Focus |
|-------|--------|-------|
| Senior Architect | `senior-architect/` | System design, architecture patterns |
| Senior Frontend | `senior-frontend/` | React, Next.js, TypeScript, Tailwind |
| Senior Backend | `senior-backend/` | API design, database optimization |
| Senior Fullstack | `senior-fullstack/` | Project scaffolding, code quality |
| Senior QA | `senior-qa/` | Test generation, coverage analysis |
| Senior DevOps | `senior-devops/` | CI/CD, infrastructure, containers |
| Senior SecOps | `senior-secops/` | Security operations, vulnerability management |
| Code Reviewer | `code-reviewer/` | PR review, code quality analysis |
| Senior Security | `senior-security/` | Threat modeling, STRIDE, penetration testing |
| AWS Solution Architect | `aws-solution-architect/` | Serverless, CloudFormation, cost optimization |
| MS365 Tenant Manager | `ms365-tenant-manager/` | Microsoft 365 administration |
| TDD Guide | `tdd-guide/` | Test-driven development workflows |
| Tech Stack Evaluator | `tech-stack-evaluator/` | Technology comparison, TCO analysis |

### AI/ML/Data (5 skills)

| Skill | Folder | Focus |
|-------|--------|-------|
| Senior Data Scientist | `senior-data-scientist/` | Statistical modeling, experimentation |
| Senior Data Engineer | `senior-data-engineer/` | Pipelines, ETL, data quality |
| Senior ML Engineer | `senior-ml-engineer/` | Model deployment, MLOps, LLM integration |
| Senior Prompt Engineer | `senior-prompt-engineer/` | Prompt optimization, RAG, agents |
| Senior Computer Vision | `senior-computer-vision/` | Object detection, segmentation |

### Specialized Tools (5 skills)

| Skill | Folder | Focus |
|-------|--------|-------|
| Playwright Pro | `playwright-pro/` | E2E testing (9 sub-skills) |
| Self-Improving Agent | `self-improving-agent/` | Memory curation (5 sub-skills) |
| Stripe Integration | `stripe-integration-expert/` | Payment integration, webhooks |
| Incident Commander | `incident-commander/` | Incident response workflows |
| Email Template Builder | `email-template-builder/` | HTML email generation |

## Python Tools

30+ scripts, all stdlib-only. Run directly:

```bash
python3 <skill>/scripts/<tool>.py --help
```

No pip install needed. Scripts include embedded samples for demo mode.

## Rules

- Load only the specific skill SKILL.md you need — don't bulk-load all 32
- Use Python tools for analysis and scaffolding, not manual judgment
- Check CLAUDE.md for tool usage examples and workflows
