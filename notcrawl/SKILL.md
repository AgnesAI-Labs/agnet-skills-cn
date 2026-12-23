---
name: notcrawl
name_ar: "Notcrawl"
name_zh: "Notion 档案检索"
description_ar: "أرشيف Notion: البحث، ونضارة المزامنة، والصفحات/قواعد البيانات، وتصدير Markdown، وعدّ SQL، وعمل مستودع Notcrawl."
description: "Notion archive: search, sync freshness, pages/databases, Markdown exports, SQL counts, and Notcrawl repo work."
description_zh: "本地 Notion 档案的搜索、同步新鲜度、页面/数据库、Markdown 导出与 SQL 统计：先查本地档案，近期问题先跑 doctor 确认新鲜度，再考虑实时 API。查 Notion 内容时使用。"
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
examples:
  - "Search our Notion archive for that doc"
  - "Is my Notion data up to date?"
examples_zh:
  - "在 Notion 档案里搜一下那份文档"
  - "我存的 Notion 数据是最新的吗？"
examples_ar:
  - "ابحث في أرشيف Notion لدينا عن ذلك المستند"
  - "هل بيانات Notion لدي محدّثة؟"
author: OpenClaw
version: 1.0.0
tags:
  - notcrawl
  - content
  - openclaw
license: MIT
---

# Notcrawl

Use local Notion archive data before browsing or live Notion API calls. Check freshness for recent/current questions:

```bash
notcrawl doctor
notcrawl status --json
```

Refresh only when stale or asked:

```bash
notcrawl sync --source desktop
notcrawl sync --source api
```

Query with bounded reads:

```bash
notcrawl search --limit 20 "query"
notcrawl databases
notcrawl report
notcrawl export-md  # only when Markdown files need refreshing
notcrawl sql "select count(*) from pages;"
```

Report workspace/teamspace, page/database titles, absolute date spans, counts, and known gaps. Use SQL for read-only queries; use the sync command above to refresh archive data. API mode requires `NOTION_TOKEN`; do not assume token availability.
