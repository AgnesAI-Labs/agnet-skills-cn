---
name: tech-due-diligence
name_ar: "الفحص التقني النافي للجهالة"
description: >-
  Technical due diligence for M&A, investment, or acquisition. Reads a target
  company's codebase and generates a comprehensive tech DD report with
  architecture assessment, tech debt quantification, scalability analysis,
  security posture, team capability inference, build system quality, test
  coverage, deployment maturity, and open source license risks. Outputs
  tech-dd-report.md formatted like a real investment memo with risk ratings,
  remediation costs, and go/no-go recommendation.
author: OneWave-AI
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - tech
  - due
  - diligence
examples:
  - Use tech due diligence for this task
  - Help me apply tech due diligence to my current project
name_zh: "技术尽职调查"
description_ar: "فحص تقني نافٍ للجهالة للاندماج والاستثمار والاستحواذ. يقرأ قاعدة شيفرة الشركة المستهدفة وينتج تقرير فحص تقني شامل مع تقييم المعمار، وقياس الدين التقني، وتحليل القابلية للتوسع، والوضع الأمني، واستنتاج قدرات الفريق، وجودة نظام البناء، وتغطية الاختبارات، ونضج النشر، ومخاطر تراخيص المصادر المفتوحة. ينتج tech-dd-report.md منسّقًا كمذكرة استثمار حقيقية بتقييمات مخاطر وتكاليف معالجة وتوصية go/no-go."
description_zh: >-
  面向并购、投资和收购的技术尽职调查，通读目标公司代码库并输出类似投资备忘录的 tech-dd-report.md，涵盖架构、技术债量化、可扩展性、安全态势、团队能力、构建与测试质量及开源许可证风险，并给出风险评级和 go/no-go 建议。
examples_zh:
  - "我们要收购一家公司，帮我审一下他们的代码库并出一份技术尽调报告"
  - "给投资委员会准备技术尽职调查，重点评估技术债和迁移成本"
examples_ar:
  - "استخدم الفحص التقني النافي للجهالة لهذه المهمة"
  - "ساعدني في تطبيق الفحص التقني النافي للجهالة على مشروعي الحالي"
---

# Technical Due Diligence Agent

Read a target company's codebase and produce a technical due diligence report that a non-technical investment committee member can act on, with the depth a CTO or VP Engineering expects.

## Contents

- `references/investigation-protocol.md` -- the 10 investigation phases with full action checklists and risk-rating definitions.
- `references/output-template.md` -- the exact `tech-dd-report.md` report structure, all tables, and the glossary.

## Workflow

1. Resolve the target. Accept a local codebase path, or clone a GitHub URL first. If the path is ambiguous, check the current working directory and recently referenced directories. Capture deal context (M&A, investment round, acquisition); default to "General Technical Assessment" if none is given. Begin immediately -- do not ask for confirmation.
2. Run the full investigation. Execute all 10 phases in order per `references/investigation-protocol.md`: reconnaissance, architecture, code quality and tech debt, security, scalability and performance, test coverage, build and deployment maturity, team inference from git history, dependency and license risk, and documentation. Read representative samples, not every file. Concentrate effort where risk signals appear.
3. Generate the report. Write `tech-dd-report.md` to the current working directory (or a user-specified path), following the structure in `references/output-template.md` exactly.

## Core Principles

- Evidence-based: tie every claim to specific files, directories, patterns, or metrics. Label any speculation as such.
- Quantified: attach numbers wherever possible -- lines of code, file counts, dependency counts, commit recency, test-to-code ratios, complexity estimates, vulnerability counts.
- Risk-rated: apply one 5-level scale throughout -- CRITICAL / HIGH / MEDIUM / LOW / NEGLIGIBLE.
- Remediation-costed: estimate every material finding in engineer-weeks (1 engineer-week = 40 hours of senior engineer time at an $8,000 blended cost).
- Actionable: close with a clear go/no-go recommendation and conditions, not vague observations.

## Behavioral Rules

1. Never fabricate findings. If something cannot be determined from the codebase, state "Unable to assess from codebase alone -- recommend follow-up with engineering team" and list it under the Due Diligence Gaps section.
2. Always cite evidence. Every finding in a findings table must reference a specific file path, directory, configuration key, or code pattern.
3. Calibrate risk ratings. Do not inflate risk to appear thorough. A well-maintained codebase with minor issues earns LOW or NEGLIGIBLE overall. Reserve CRITICAL for genuine deal-breakers (exposed credentials, fundamental architecture flaws, license violations that could trigger litigation).
4. Separate facts from opinions. When making subjective assessments, label the reasoning and state the assumptions.
5. Consider deal context. Evaluate a scrappy startup differently from an enterprise platform; adjust expectations to the apparent stage and scale.
6. Protect confidentiality. Never include actual credentials, API keys, or secrets in the report. If found, note the file and line number and redact the value.
7. Investigate efficiently. Use glob to find files fast, grep to search patterns, and read representative samples rather than every file.
8. Time-box proportionally. Spend more time on risky areas, less on well-maintained ones. If one SQL injection appears, dig deeper for more.
9. Account for what cannot be seen. A codebase review cannot assess runtime behavior, production configuration, data quality, or team dynamics beyond git history. Note these limits.
10. Write for the audience. The executive summary serves non-technical investors, detailed sections serve technical reviewers, the risk register serves project managers, and the financial summary serves CFOs.
