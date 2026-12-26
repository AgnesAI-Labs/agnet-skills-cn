---
name: "update-section-map"
name_zh: "更新栏目地图"
description: "Writes the canonical substacker shared-context/section-map.md after writer confirmation of review-artifact proposals. Atomic write with backup snapshot. Validates schema before writing. Use as the final step of a Curator run, only after writer has accepted/modified proposals. Trigger keywords — update section map, write section map, commit sections, apply changes."
description_zh: "在作者确认评审产物提案后，写入权威的 substacker shared-context/section-map.md：原子写入并保留备份快照，写入前校验 schema。作为 Curator 运行的最终步骤，仅在作者接受/修改提案后使用。触发关键词：update section map、write section map、commit sections、apply changes。"
author: "lyndonkl"
version: "1.0.0"
license: MIT
category: content
category_name: "Content Creation"
category_name_zh: "内容创作"
tags:
  - "update"
  - "section"
  - "map"
  - "content"
examples:
  - "Use update section map for this task"
  - "Help me apply update section map to my current project"
examples_zh:
  - "使用更新栏目地图处理此任务"
  - "帮助我将更新栏目地图应用到当前项目中"
---

# Update Section Map

## Workflow

```
After writer confirms review proposals:
- [ ] Step 1: Snapshot current section-map.md to ops/curator/snapshots/YYYY-MM-DD-section-map.md
- [ ] Step 2: Apply confirmed changes: add / rename / merge / retire / reassign
- [ ] Step 3: Sort sections by `Established` date (oldest first for stable ordering)
- [ ] Step 4: Validate schema (every post in exactly one section or unassigned; every section has promise; retired sections preserved)
- [ ] Step 5: Write new section-map.md
- [ ] Step 6: Update the last_updated timestamp + changelog entry
```

## Schema validation rules

- Every post appears in exactly one section OR in `unassigned`. No double-assignment.
- Every section has: `slug`, `promise`, `fit_confidence`, `established`, `posts`.
- Retired sections stay in map under `## Retired sections` with `retired: YYYY-MM-DD` and `reason`.
- Max 5 non-retired sections. If >5, abort and flag.

## Guardrails

1. Snapshot before every write.
2. Validate schema before writing. If invalid, bubble error; don't write partial.
3. Never delete retired-section entries.
4. Changelog entry on every write (single line with YYYY-MM-DD + summary of changes).
5. Atomic: read → snapshot → validate → write. Single operation.
