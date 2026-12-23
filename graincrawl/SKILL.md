---
name: graincrawl
name_ar: "Graincrawl"
name_zh: "Granola 档案检索"
description_ar: "أرشيف Granola: البحث وحداثة المزامنة والملاحظات والنصوص ولوحات المعلومات وعدّ SQL وأعمال مستودع Graincrawl."
description: "Granola archive: search, sync freshness, notes, transcripts, panels, SQL counts, and Graincrawl repo work."
description_zh: "本地 Granola 档案的搜索、同步新鲜度检查、笔记、转写、面板与 SQL 统计：先查本地，近期问题先跑 doctor 确认数据新鲜。查 Granola 会议记录时使用。"
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
examples:
  - "Search Granola notes for that decision"
  - "Is my Granola archive fresh?"
examples_zh:
  - "在 Granola 笔记里搜一下那个决定"
  - "我的 Granola 档案是最新的吗？"
examples_ar:
  - "ابحث في ملاحظات Granola عن ذلك القرار"
  - "هل أرشيف Granola لديّ حديث؟"
author: OpenClaw
version: 1.0.0
tags:
  - graincrawl
  - data
  - openclaw
license: MIT
---

# Graincrawl

Use local Granola archive data first. Check freshness for recent/current questions:

```bash
graincrawl doctor --json
graincrawl status --json
```

Refresh only when stale or asked:

```bash
graincrawl sync --source private-api
graincrawl sync --source desktop-cache
```

Query with bounded reads:

```bash
graincrawl search "query"
graincrawl notes --json
graincrawl note get <id>
graincrawl transcripts get <id>
graincrawl panels get <id>
graincrawl --json sql "select count(*) as notes from notes;"
```

Report absolute date spans, note titles, source gaps, and transcript/panel availability. Use read-only SQL for exact counts/rankings. Ordinary reads must not surprise-prompt Keychain. Before encrypted source debugging, inspect `graincrawl secrets --json`; use `graincrawl unlock --json` before enabling encrypted sources. Resolve the database from status/config rather than assuming a machine-specific path.
