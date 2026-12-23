---
name: scaffolding-oracle-to-postgres-migration-test-project
name_ar: "هيكل مشروع اختبار ترحيل Oracle إلى PostgreSQL"
name_zh: "迁移测试项目脚手架"
description_ar: "يهيّئ مشروع اختبار تكامل xUnit لاستهداف Oracle في حلول .NET. ينشئ مشروع الاختبار، وصنف أساس التراجع عن المعاملة، ومدير بيانات البذور. يُستخدم فقط خلال المرحلة 3، قبل كتابة اختبارات التكامل الأساسية لـ Oracle. لا تستدعِه خلال المرحلة 6 — إذ يُنتج مشروع اختبار PostgreSQL بترحيل هذا المشروع، لا بتشغيل هذه المهارة مرة أخرى."
description: Scaffolds an xUnit integration test project targeting Oracle in .NET solutions. Creates the test project, transaction-rollback base class, and seed data manager. Use only during Phase 3, before writing Oracle baseline integration tests. Do not invoke during Phase 6 — the PostgreSQL test project is produced by migrating this project, not by running this skill again.
description_zh: "在 .NET 解决方案中脚手架化面向 Oracle 的 xUnit 集成测试项目：建测试项目、事务回滚基类与种子数据管理器，仅限阶段 3（写基线测试前）使用；PG 侧测试项目由迁移此项目产生，不重复运行本技能。"
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
examples:
  - "Scaffold the Oracle baseline test project"
  - "Set up the transaction-rollback base class"
examples_zh:
  - "搭一下 Oracle 基线测试项目"
  - "配好事务回滚基类"
examples_ar:
  - "هيّئ مشروع الاختبار الأساسي لـ Oracle"
  - "أعدّ صنف أساس التراجع عن المعاملة"
author: GitHub
version: 1.0.0
tags:
  - scaffolding
  - oracle
  - to
  - postgres
  - migration
license: MIT
---

# Scaffolding an Integration Test Project for Oracle-to-PostgreSQL Migration

Creates a compilable, empty xUnit test project with transaction management and seed data infrastructure for a single target project. Run once per project before writing tests.

## Workflow

```
Progress:
- [ ] Step 1: Inspect the target project
- [ ] Step 2: Create the xUnit test project
- [ ] Step 3: Implement transaction-rollback base class
- [ ] Step 4: Implement seed data manager
- [ ] Step 5: Verify the project compiles
```

**Step 1: Inspect the target project**

Read the target project's `.csproj` to determine the .NET version and existing package references. Match these versions exactly — do not upgrade.

**Step 2: Create the xUnit test project**

- Target the same .NET version as the application under test.
- Add NuGet packages for Oracle database connectivity (`Oracle.ManagedDataAccess.Core`) and xUnit.
- Add a project reference to the target project only — no other application projects.
- Add an `appsettings.json` configured for Oracle database connectivity.

**Step 3: Implement transaction-rollback base class**

- Create a base test class that opens a transaction before each test and rolls it back after.
- Catch and handle all exceptions to guarantee rollback.
- Make the pattern inheritable by all downstream test classes.

**Step 4: Implement seed data manager**

- Create a global seed manager for loading test data within the transaction scope.
- Do not commit seed data — transactions roll back after each test.
- Do not use `TRUNCATE TABLE` — preserve existing database data.
- Establish a naming convention for seed file location that downstream test creation will follow.

**Step 5: Verify the project compiles**

Build the test project and confirm it compiles with zero errors before finishing.

## Key Constraints

- **Phase 3 only** — this skill scaffolds the Oracle-targeting test project. The PostgreSQL test project (Phase 6) is created by copying and migrating this project; do not run this skill again at that point.
- Oracle is the golden behavior source — scaffold for Oracle only, not PostgreSQL.
- Keep to existing .NET and C# versions; do not introduce newer language or runtime features.
- Output is an empty test project with infrastructure only — no test cases.
