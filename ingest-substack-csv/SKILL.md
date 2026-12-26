---
name: "ingest-substack-csv"
name_zh: "《Substack》CSV 导入"
description: "Loads and validates a weekly Substack CSV stats export for the substacker Growth Analyst. Reconciles header against expected-columns schema, parses post rows + subscriber aggregates, archives a verified copy in corpus/stats/ on success, emits schema-warning stub on header drift. Never reads subscriber emails row-by-row — aggregates only. FALLBACK path when fetch-substack-stats (Chrome automation) is unavailable. Use when a CSV appears in inbox/substack-stats/, when Chrome is not logged in, or when the writer prefers manual export. Trigger keywords — CSV, Substack export, stats export, schema validation, subscriber data, manual export, CSV fallback."
description_zh: "加载并校验 Substack Growth Analyst 的每周 Substack CSV 统计导出：对照 expected-columns schema 核对表头，解析文章行与订阅聚合，成功后归档验证副本至 corpus/stats/，表头漂移时输出 schema 警告占位。绝不逐行读取订阅者邮箱——只处理聚合。适用于 fetch-substack-stats（Chrome 自动化）不可用时的兜底路径：CSV 出现在 inbox/substack-stats/、Chrome 未登录，或作者更愿意手动导出。触发关键词：CSV、Substack export、stats export、schema validation、subscriber data、manual export、CSV fallback。"
author: "lyndonkl"
version: "1.0.0"
license: MIT
category: data
category_name: "Data Analysis"
category_name_zh: "数据分析"
tags:
  - "ingest"
  - "substack"
  - "csv"
  - "data"
examples:
  - "Use ingest substack csv for this task"
  - "Help me apply ingest substack csv to my current project"
examples_zh:
  - "使用《Substack》CSV 导入处理此任务"
  - "帮助我将《Substack》CSV 导入应用到当前项目中"
---

# Ingest Substack CSV

## Workflow

```
Per weekly CSV:
- [ ] Step 1: Read header row; diff against .schema-expected.json
- [ ] Step 2: If load-bearing column missing, halt + emit schema-warning stub
- [ ] Step 3: Parse post rows (load-bearing: views, opens, open_rate, clicks, sent, post_date)
- [ ] Step 4: Parse subscribers aggregate (total, free/paid distribution, activity tiers) — NEVER row-by-row emails
- [ ] Step 5: Emit typed WeekExport object
- [ ] Step 6: On success, save and verify an archival copy in corpus/stats/YYYY-WW.csv; preserve the source unless the caller explicitly requested a move
```

## Expected schema

Posts CSV columns (load-bearing in bold):
**id, slug, title, post_date, views, opens, open_rate, clicks, click_through_rate, sent**, delivered, signups_within_1_day, subscriptions_within_1_day, unsubscribes_within_1_day, signups, subscribes, shares, estimated_value, engagement_rate, reaction_count, comment_count

Subscribers CSV (handled separately, never ingested row-by-row): email, created_at, subscription_type, activity_tier, email_opens_last_30_days, email_opens_last_7_days.

## Schema drift

If a load-bearing column is missing:
- Write `ops/growth-analyst/YYYY-WW-schema-warning.md` with the header diff.
- Halt the pipeline.
- Prompt the writer: "Substack may have changed its export format. Review the diff; update `.schema-expected.json` if confirmed."

New columns (additions) are accepted silently. Removals of non-load-bearing columns produce a soft note but don't halt.

## Output: WeekExport

```python
{
  "subscribers_end": int,
  "delta_subscribers": int,
  "posts": [ {slug, title, post_date, views, opens, open_rate, clicks, sent, ...} ],
  "sends_this_week": int,
  "free_subs": int,
  "paid_subs": int,
  "activity_tier_distribution": {active, at-risk, churned}
}
```

## Guardrails

1. Never read subscriber-CSV row-by-row. Aggregate reductions only.
2. Halt on load-bearing column loss; stub the warning.
3. New columns → accept silently; note in data-caveats later.
4. Do not delete source exports on an assumed retention schedule. A retention deletion needs the caller's explicit policy/action; this skill installs no cleanup job. Default to a verified archive copy. If a move was explicitly requested, verify the destination before removing the source and report the actual operation.
5. Tolerate naming variants (underscore vs hyphen vs missing date) — warn, don't hard-fail.
