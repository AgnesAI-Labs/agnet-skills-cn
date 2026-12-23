---
name: creating-oracle-to-postgres-migration-bug-report
name_ar: "تقرير أخطاء ترحيل Oracle إلى Postgres"
name_zh: "Oracle 迁移缺陷报告"
description_ar: "ينشئ تقارير أخطاء منظمة للعيوب المكتشفة أثناء الترحيل من Oracle إلى PostgreSQL. استخدمه عند توثيق فروق السلوك بين Oracle وPostgreSQL كتقارير أخطاء قابلة للتنفيذ مع الخطورة والسبب الجذري وخطوات المعالجة."
description: Creates structured bug reports for defects found during Oracle-to-PostgreSQL migration. Use when documenting behavioral differences between Oracle and PostgreSQL as actionable bug reports with severity, root cause, and remediation steps.
description_zh: "为 Oracle→PostgreSQL 迁移中发现的缺陷创建结构化 bug 报告：把 Oracle 与 PostgreSQL 的行为差异写成带严重度、根因与修复步骤的可行动报告。记录迁移差异缺陷时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Document this Oracle behavior difference as a bug"
  - "Write up the migration defect with root cause"
examples_zh:
  - "把这个 Oracle 行为差异记录成缺陷"
  - "给这个迁移缺陷写清根因和修复步骤"
examples_ar:
  - "وثّق فرق سلوك Oracle هذا كخطأ"
  - "اكتب عيب الترحيل مع السبب الجذري"
author: GitHub
version: 1.0.0
tags:
  - creating
  - oracle
  - to
  - postgres
  - migration
license: MIT
---

# Creating Bug Reports for Oracle-to-PostgreSQL Migration

## When to Use

- Documenting a defect caused by behavioral differences between Oracle and PostgreSQL
- Writing or reviewing a bug report for an Oracle-to-PostgreSQL migration project

## Bug Report Format

Use the template in [references/BUG-REPORT-TEMPLATE.md](references/BUG-REPORT-TEMPLATE.md). Each report must include:

- **Status**: ✅ RESOLVED, ⛔ UNRESOLVED, or ⏳ IN PROGRESS
- **Component**: Affected endpoint, repository, or stored procedure
- **Test**: Related automated test names
- **Severity**: Low / Medium / High / Critical — based on impact scope
- **Problem**: Expected Oracle behavior vs. observed PostgreSQL behavior
- **Scenario**: Ordered reproduction steps with seed data, operation, expected result, and actual result
- **Root Cause**: The specific Oracle/PostgreSQL behavioral difference causing the defect
- **Solution**: Changes made or required, with explicit file paths
- **Validation**: Steps to confirm the fix on both databases

## Oracle-to-PostgreSQL Guidance

- **Oracle is the source of truth** — frame expected behavior from the Oracle baseline
- Call out data layer nuances explicitly: empty string vs. NULL, type coercion strictness, collation, sequence values, time zones, padding, constraints
- Client code changes should be avoided unless required for correct behavior; when proposed, document and justify them clearly

## Writing Style

- Plain language, short sentences, clear next actions
- Present or past tense consistently
- Bullets and numbered lists for steps and validations
- Minimal SQL excerpts and logs as evidence; omit sensitive data and keep snippets reproducible
- Stick to existing runtime/language versions; avoid speculative fixes

## Filename Convention

Save bug reports to `.github/oracle-to-postgres-migration/Reports/{ProjectName}/BUG_REPORT_<DescriptiveSlug>.md` where:
- `{ProjectName}` is the project's assembly/folder name with spaces normalized to `-` (e.g. `MyApp.DataAccess`)
- `<DescriptiveSlug>` is a short PascalCase identifier describing the defect (e.g., `EmptyStringNullHandling`, `RefCursorUnwrapFailure`)
