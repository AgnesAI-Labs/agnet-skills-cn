---
name: reviewing-oracle-to-postgres-migration
name_ar: "مراجعة الترحيل من Oracle إلى PostgreSQL"
name_zh: "Oracle 迁移风险评审"
description_ar: "تحديد مخاطر الترحيل من Oracle إلى PostgreSQL عبر مقارنة الشيفرة بالاختلافات السلوكية المعروفة (السلاسل الفارغة، وrefcursors، وتحويل الأنواع، والفرز/الترتيب، ومخاطر مخطط UNION ALL، ومتطلبات تحديث العرض المادي، والطوابع الزمنية، والمعاملات المتزامنة، وغيرها). استخدمه عند التخطيط لترحيل قاعدة البيانات، أو مراجعة مخرجات الترحيل، أو التحقق من أن اختبارات التكامل تغطي الفروق بين Oracle وPostgreSQL."
description: Identifies Oracle-to-PostgreSQL migration risks by cross-referencing code against known behavioral differences (empty strings, refcursors, type coercion, sorting/collations, UNION ALL planner risks, materialized-view refresh requirements, timestamps, concurrent transactions, etc.). Use when planning a database migration, reviewing migration artifacts, or validating that integration tests cover Oracle/PostgreSQL differences.
description_zh: "通过对照已知的 Oracle/PostgreSQL 行为差异（空字符串、refcursor、类型强转、排序规则、UNION ALL 计划风险、物化视图刷新、时间戳与并发事务等）识别迁移风险，并验证集成测试覆盖了这些差异。规划或复核迁移时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Review our migration for behavioral risks"
  - "Do the tests cover the Oracle differences?"
examples_zh:
  - "评审一下这次迁移的行为差异风险"
  - "测试覆盖到 Oracle 的差异了吗？"
examples_ar:
  - "راجع ترحيلنا بحثًا عن مخاطر سلوكية"
  - "هل تغطي الاختبارات الفروق المتعلقة بـ Oracle؟"
author: GitHub
version: 1.0.0
tags:
  - reviewing
  - oracle
  - to
  - postgres
  - migration
license: MIT
---

# Oracle-to-PostgreSQL Database Migration

Surfaces migration risks and validates migration work against known Oracle/PostgreSQL behavioral differences documented in the `references/` folder.

## When to use

1. **Planning** — Before starting migration work on a procedure, trigger, query, or refcursor client. Identify which reference insights apply so risks are addressed up front.
2. **Validating** — After migration work is done, confirm every applicable insight was addressed and integration tests cover the new PostgreSQL semantics.

## Workflow

Determine the task type:

**Planning a migration?** Follow the risk assessment workflow.
**Validating completed work?** Follow the validation workflow.

### Risk assessment workflow (planning)

```
Risk Assessment:
- [ ] Step 1: Identify the migration scope
- [ ] Step 2: Screen each insight for applicability
- [ ] Step 3: Document risks and recommended actions
```

**Step 1: Identify the migration scope**

List the affected database objects (procedures, triggers, queries, views) and the application code that calls them.

**Step 2: Screen each insight for applicability**

Review the reference index in [references/REFERENCE.md](references/REFERENCE.md). For each entry, determine whether the migration scope contains patterns affected by that insight. Read the full reference file only when the insight is potentially relevant.

**Step 3: Document risks and recommended actions**

For each applicable insight, note the specific risk and the recommended fix pattern from the reference file. Flag any insight that requires a design decision (e.g., whether to preserve Oracle empty-string-as-NULL semantics or adopt PostgreSQL behavior).

### Validation workflow (post-migration)

```
Validation:
- [ ] Step 1: Map the migration artifact
- [ ] Step 2: Cross-check applicable insights
- [ ] Step 3: Verify integration test coverage
- [ ] Step 4: Gate the result
```

**Step 1: Map the migration artifact**

Identify the migrated object and summarize the change set.

**Step 2: Cross-check applicable insights**

For each reference in [references/REFERENCE.md](references/REFERENCE.md), confirm the behavior or test requirement is acknowledged and addressed in the migration work.

**Step 3: Verify integration test coverage**

Confirm tests exercise both the happy path and the failure scenarios highlighted in applicable insights (exceptions, sorting, `UNION ALL` behavior/performance risks, refcursor consumption, concurrent transactions, timestamps, materialized-view freshness, etc.).

**Step 4: Gate the result**

Return a checklist asserting each applicable insight was addressed, migration scripts run, and integration tests pass.
