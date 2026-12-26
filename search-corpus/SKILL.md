---
name: "search-corpus"
name_zh: "语料搜索"
description: "Searches the writer’s existing Substack notes, drafts and published posts. Use to find prior work by topic, keyword, analogy or author. Returns ranked matches without changing files."
description_zh: "搜索作者已有的 Substack 笔记、草稿与已发布文章，按主题、关键词、类比或作者查找先前工作，返回排序匹配且不修改文件。"
author: "lyndonkl"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "search"
  - "corpus"
  - "development"
examples:
  - "Use search corpus for this task"
  - "Help me apply search corpus to my current project"
examples_zh:
  - "使用语料搜索处理此任务"
  - "帮助我将语料搜索应用到当前项目中"
---

# Search Corpus

## Table of Contents

- [Workflow](#workflow)
- [Query forms](#query-forms)
- [Output format](#output-format)
- [Worked example](#worked-example)
- [Guardrails](#guardrails)

Use this read-only search when the writer asks “Have I written about this?” or a caller requests prior work for `intuition-builder` or `editor`. Search only the supplied corpus. Return the results to the caller without changing the files.

## Workflow

```
Search corpus for query:
- [ ] Step 1: Parse query → topic tag, keyword, analogy term, or author
- [ ] Step 2: Grep corpus/{seeds,drafts,published}/**/*.md
- [ ] Step 3: Rank matches by signal
- [ ] Step 4: Format top 10 as a ranked list with id, status, density, excerpt
```

## Query forms

The skill accepts three query shapes:

1. **Topic tag** (e.g., `dropout`): grep frontmatter `topics:` for the tag; fallback to body keyword.
2. **Freeform keyword** (e.g., `kv cache`): grep body + title for the phrase.
3. **Structured** (e.g., `{topics: [attention-mechanism], status: published}`): direct filter.

## Ranking

Rank by:
1. Exact tag match > freeform body match.
2. Density score descending.
3. Recency (created date descending).
4. Status priority: `published > draft > seed > dead`.

Exclude `corpus/dead/` always unless query includes `include_dead: true`.

## Output format

Return up to ten matches, one per line. Include the title after the ID when the record supplies one. The examples below use records with IDs only.

```
N. {id} | {status} | density={score} | "{first-sentence excerpt, ≤120 chars}"
```

If >10 results, show 10 and append: `... N more matches — narrow the query`.

If 0 results: `No matches. Candidate related searches: {suggest 2-3 alternate topic tags}`.

## Worked example

**Query**: `dropout`

**Matches**:
```
1. 2026-04-21-dropout-as-ensemble-thinned-networks | seed | density=7 | "had a thought while running — dropout is secretly an ensemble method."
2. 2026-02-08-bagging-in-deep-nets | draft | density=6 | "bagging is the thing dropout is trying to be."
3. 2025-11-14-noise-as-regularization | published | density=5 | "adding noise at training time prevents the model from memorizing."
```

**Query**: `KV cache` (freeform)

**Matches**:
```
No matches. Candidate related searches: attention-mechanism, inference, context-engineering
```

## Guardrails

1. Read-only. Never mutates seeds.
2. Never returns seeds from `corpus/dead/` unless query explicitly opts in.
3. Excerpt is verbatim from body — never a summary.
4. If >10 matches, truncate and tell the caller.
5. If 0 matches, suggest related searches; do not invent matches.
6. Respect `manual_edits: true` — do not reveal private-looking content beyond first-sentence excerpt without caller explicitly requesting full seed read.

## Quick reference

- Input: query string or structured filter.
- Output: top-10 ranked matches with id, status, density, excerpt.
- Read-only, no side effects.
