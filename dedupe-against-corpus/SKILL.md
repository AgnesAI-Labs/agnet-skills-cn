---
name: "dedupe-against-corpus"
name_zh: "语料去重核对"
description: "Checks a normalized seed against the existing Substack corpus using body fingerprints and title/content similarity. Returns SKIPPED for an exact match or LINK/CREATE for a distinct seed; related-seed backlinks are applied only after its save is verified. Use during ingestion or duplicate review."
description_zh: "用正文指纹和标题/内容相似度，把规范化种子与现有 Substack 语料比对；精确匹配返回 SKIPPED，不同种子返回 LINK/CREATE，相关种子反向链接仅在保存核验后应用。适用于入库或重复审阅。"
author: "lyndonkl"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "dedupe"
  - "against"
  - "corpus"
  - "development"
examples:
  - "Use dedupe against corpus for this task"
  - "Help me apply dedupe against corpus to my current project"
examples_zh:
  - "使用语料去重核对处理此任务"
  - "帮助我将语料去重核对应用到当前项目中"
---

# Dedupe Against Corpus

## Table of Contents

- [Three tiers of match](#three-tiers-of-match)
- [Workflow](#workflow)
- [Worked example](#worked-example)
- [Guardrails](#guardrails)

**Related skills:** Called by `ingest-inbox-item` step 4. Queried ad-hoc by `search-corpus`. Backlinks into matched seeds (the one place this skill writes outside new seeds).

## Three tiers of match

1. **Tier 1 — Exact fingerprint**: sha256 of body matches an existing seed's fingerprint. → `SKIPPED`.
2. **Tier 2 — Title similarity**: normalized Jaccard on title tokens ≥ 0.7. → `LINK` candidate.
3. **Tier 3 — Content similarity**: for seeds sharing ≥2 topic tags, first-200-word Jaccard ≥ 0.5. → `LINK` candidate.

Tier 2 and 3 candidates are unioned (up to 3 total LINK targets).

## Workflow

```
Dedupe one candidate seed:
- [ ] Step 1: Grep all corpus/**/*.md frontmatter for fingerprint match
- [ ] Step 2: If exact match, return SKIPPED
- [ ] Step 3: Normalized title Jaccard against all existing seeds
- [ ] Step 4: For seeds sharing ≥2 topic tags, first-200-word Jaccard
- [ ] Step 5: Union tier-2 and tier-3 candidates, cap at 3
- [ ] Step 6: If any LINK candidates, return LINK with related_seeds list; else CREATE
- [ ] Step 7: Return backlink proposals; apply them only after the caller verifies the new seed was saved and authorizes the permitted seed metadata edits
```

### Step 7: Backlink safely

The matched seeds get their `links.related_seeds` field extended only after the
new seed exists and its content has been verified. Append only an absent ID and
only to existing `status: seed`, `manual_edits: false` files within the caller's
allowed seed directory. `manual_edits: true`, missing/ambiguous protection state,
drafts and published files remain untouched; return a backlink proposal instead.
Additive edits do not override a manual-edit protection or read-only caller.

Do not touch any other field on the matched seed.

## Worked example

**Candidate**: new seed about "dropout as ensemble" with topics `[regularization, ensembling, dropout]`, first 200 words describing thinned-network averaging.

**Existing corpus**:
- `2026-03-11-l2-as-gaussian-prior` — topics `[regularization, bayesian]`. Title Jaccard = 0.1 (different). Shared tags: 1. Skip content-similarity check.
- `2026-02-08-bagging-in-deep-nets` — topics `[regularization, ensembling]`. Shared tags: 2. First-200-word Jaccard: 0.51 → LINK candidate.

**Output**: `{action: LINK, related_seeds: [2026-02-08-bagging-in-deep-nets]}`.

After the caller verifies the new seed and the matched seed is unprotected, its
`links.related_seeds` receives the new ID once. A failed new-seed save leaves the
matched seed unchanged.

## Guardrails

1. Never merge, rewrite, or delete. Only link. Merging is the writer's call.
2. Never alter an existing seed's body. Only its `links.related_seeds` field.
3. Never cross-link into `corpus/dead/` — dead ideas stay dead.
4. Fingerprint is over the body only (not frontmatter). Retagging must not change fingerprint.
5. The 3-link cap prevents unbounded link chains.
6. Never propose LINK across `status: published` to `status: seed` — published posts are immutable except for typo fixes.

## Quick reference

- Returns one of: `SKIPPED`, `LINK`, `CREATE`.
- LINK can carry up to 3 related-seed ids.
- Side effect: backlinks into matched seeds (additive).
