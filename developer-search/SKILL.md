---
name: "developer-search"
name_zh: "技术搜索机会梳理"
description: "Use when mapping technical search opportunities by exact query, intent, and source evidence. Not for inventing search volume, rankings, or time-to-result promises."
description_zh: "适用于按精确查询、意图和来源证据梳理技术搜索机会。不适用于编造搜索量、排名或见效时间承诺。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "developer"
  - "search"
  - "development"
examples:
  - "Use developer search for this task"
  - "Help me apply developer search to my current project"
examples_zh:
  - "使用技术搜索机会梳理处理此任务"
  - "帮助我将技术搜索机会梳理应用到当前项目中"
---

# Developer search

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Map which technical queries are worth targeting and what page each one needs. This is read only. Work from public search evidence and any console or rank data the user supplies, which stays optional throughout. Rank trackers and consoles are evidence sources only, never the work itself. This skill does not deploy SEO, build pages, run vendor-automated campaigns, or promise ranks.

## What you need before you start

- `queries` (required): candidate exact queries, or a topic the user authorizes for query discovery from public sources.
- `evidence` (optional): Search Console exports, rank-tracker data, or docs analytics the user supplies. When absent, proceed on public evidence and mark rows accordingly.

## Reading each query

1. Record each exact query verbatim and give it one intent class: error-message, how-to, implementation, comparison, or reference. Intents stay distinct because each needs a different page type.
2. Attach source evidence to each query: observed discussions, docs gaps, competing answers, or supplied console data with dates. A query with no evidence stays on the map as a candidate with its gap named, or is dropped at the user's choice.
3. Recommend one page type per query (error reference, tutorial, comparison brief, API reference section) and name the competing answer it must beat fairly.

## Freshness and success signals

Give every row a freshness trigger (release cadence, API change, new error text) and a measurable success signal (indexed page, docs click-through on a real path, resolved-question rate). A row without both is unfinished.

## Numbers you may not invent

Volumes, rankings, traffic forecasts, and timelines appear only with an authoritative source and date. Anything else is marked `UNVERIFIED` or left out. Read the finished map once for unsourced numbers before handing it over.

## What you hand over

A search opportunity map in chat: exact queries, intent classes, evidence, page types, named competing answers, freshness triggers, success signals, and a verification note covering every number. Nothing else changes.
