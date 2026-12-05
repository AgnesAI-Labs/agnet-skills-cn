---
name: slacrawl
name_zh: "Slack 档案检索"
description: "Slack archive: search, sync freshness, threads/DMs, SQL counts, and Slacrawl repo work."
description_zh: "本地 Slack 档案的搜索、同步新鲜度、线程/私信与 SQL 统计：先查本地，近期问题先跑 doctor 确认新鲜度。查 Slack 历史时使用。"
category: data
category_name: Data Analysis
category_name_zh: 数据分析
examples:
  - "Search the Slack archive for that decision"
  - "Is my Slack archive fresh?"
examples_zh:
  - "在 Slack 档案里搜一下那个决定"
  - "我存的 Slack 数据是最新的吗？"
author: OpenClaw
version: 1.0.0
tags:
  - slacrawl
  - data
  - openclaw
source_url: "https://github.com/openclaw/openclaw/tree/1ffe80364b43173ea063d06a6c01a797251c15f9/.agents/skills/slacrawl"
license: MIT
---

# Slacrawl

Use local Slack archive data first. Check freshness for recent/current questions:

```bash
slacrawl doctor
slacrawl status --json
```

Refresh only when stale or asked:

```bash
slacrawl sync --source wiretap
slacrawl sync --source bot --latest-only
```

`wiretap` reads Slack Desktop cache; `bot` uses API tokens. The `desktop`/`api`
aliases remain valid. A configured connector can use `--source mcp`; select the
workspace explicitly when needed. Use `--full` only for deliberate backfills.

Query with bounded slices:

```bash
slacrawl search --limit 20 "query"
slacrawl messages --limit 50
slacrawl sql "select count(*) from messages;"
```

Report workspace/channel names, absolute date spans, counts, and token/source limits. Use read-only SQL for exact counts/rankings. API sync and full thread/DM hydration require Slack tokens; do not assume they exist.
