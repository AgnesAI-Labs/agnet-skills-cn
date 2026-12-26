---
name: "cluster-corpus-by-theme"
name_zh: "语料主题聚类"
description: "Clusters published posts into candidate sections or evergreen claims into candidate structure notes. Reads full bodies, groups themes, and uses note-link evidence in evergreen mode. Use for Curator section reviews or biostat-emergence scans; preserves each caller's readiness gates and output contract."
description_zh: "把已发布文章聚为候选栏目，或把常青断言聚为候选结构笔记。读取全文，按主题分组，并在常青模式下使用笔记链接证据。适用于 Curator 栏目复盘或 biostat 涌现扫描；保留各调用方的就绪门禁与输出契约。"
author: "lyndonkl"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "cluster"
  - "corpus"
  - "by"
  - "theme"
  - "development"
examples:
  - "Use cluster corpus by theme for this task"
  - "Help me apply cluster corpus by theme to my current project"
examples_zh:
  - "使用语料主题聚类处理此任务"
  - "帮助我将语料主题聚类应用到当前项目中"
---

# Cluster Corpus by Theme

## Select the corpus and contract

Require the caller's resolved corpus root and mode: `publication` for Curator or
`evergreen` for biostat-emergence. Use the caller's workspace/path mappings; do
not discover an unrelated publication directory when given a learning vault.
If the mode, corpus, or required note/link conventions are missing, return the
missing input and blocked work. An unread or inaccessible corpus is not empty.
Report inspected and unread items; incomplete coverage cannot support a complete
cluster/readiness verdict. This method returns candidates and never writes notes
or changes section assignments.

Both modes use familiarization, initial coding, grouping, review, definition, and
naming. Apply the mode-specific membership and readiness rules below.

## Workflow

```
Publication mode (Curator):
- [ ] Step 1: Read every post in corpus/published/** end-to-end (not just titles)
- [ ] Step 2: Extract 3-5 codes per post (concepts, methods, domains)
- [ ] Step 3: Group codes across posts by semantic similarity (axial)
- [ ] Step 4: Validate clusters — split or merge where needed
- [ ] Step 5: Report candidate clusters with membership, cohesion, outliers
```

## Publication output

```yaml
cluster_1:
  candidate_handle: "kalshi-log"
  posts: [list of slugs]
  cohesion: high | medium | low
  centroid_codes: [top 5 codes]
  outlier_posts: [weakly-attached members]
rejected_clusters: [clusters with <3 posts]
```

## Heuristics

- Cohesion `high`: ≥5 posts, shared centroid, clear register.
- Cohesion `medium`: 3-4 posts or mixed register.
- Cohesion `low`: cluster exists but coherence is weak.
- Reject any cluster with <3 posts (below the 3-post floor for real sections).

## Evergreen mode

1. Read the supplied evergreen notes in full, including titles, tags, phase and
   labeled links, plus existing structure notes to identify existing homes.
2. Code the actual claims, then map directed links and relationship labels.
   Group by both thematic coherence and supported graph relationships; shared
   keywords alone do not establish a community. Report missing link targets.
3. Return each candidate's through-line, member paths and claim titles,
   relationship evidence, outliers, and existing structure-note match, if any.
4. Apply biostat-emergence's gates: fewer than four related notes is a `seed`;
   four through twelve is `ready`; more than twelve is `split_required`. Report
   proposed child membership and assess each child separately, so a split does
   not automatically make an under-four-note child ready.
5. Return gaps as questions or missing claims for the learner to develop. Never
   invent notes or links to satisfy a gate. The caller owns inline drafting and
   writer approval before saving a structure note.

Return `mode: evergreen`, coverage, and candidate records with `through_line`,
`members`, `member_count`, `relationship_evidence`, `outliers`,
`existing_structure`, `readiness`, and any `proposed_children` or `gaps`.
Publication-specific three-post rejection and register heuristics do not apply
to this mode; seed clusters remain visible to the emergence caller.

## Guardrails

1. Read full post bodies. Titles are marketing; bodies are the beat.
2. Do not force every post into a cluster. Outliers are legitimate.
3. In publication mode, if >30% of corpus doesn't cluster coherently (all cohesion low), emit "corpus too heterogeneous" → Curator abandons section proposals this run. Do not apply this publication stop rule to evergreen graph scans.
4. Include rejected publication clusters in output — they feed `recommend-prune` and "watch" candidates. Evergreen seed/split candidates use their own readiness labels.
5. Single-threaded. Don't race on the corpus.
