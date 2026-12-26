---
name: "attribute-performance"
name_zh: "文章表现归因"
description: "For each substacker post that materially over- or under-performs the rolling baseline (|z| ≥ 1.0), produces a plain-English attribution paragraph with calibrated confidence (high / medium / low / unexplained). Considers subject-line effect, topic zeitgeist, external share, day-of-week, length effect, and audience-notes signals. Labels unexplained outliers explicitly rather than fabricating a story. Use after compute-baseline when outlier posts exist. Trigger keywords — attribution, why did this post work, outlier explanation, performance analysis."
description_zh: "对明显高于或低于滚动基线的文章（|z| ≥ 1.0），生成平实英语的归因段落并标注置信度（高/中/低/无法解释）。会考量标题效应、话题时效、外部分享、星期、长度效应与受众笔记信号；对无法解释的离群值显式标注而非编造故事。适用于 compute-baseline 之后存在离群文章时。触发词：attribution、why did this post work、outlier explanation、performance analysis。"
author: "lyndonkl"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "attribute"
  - "performance"
  - "development"
examples:
  - "Use attribute performance for this task"
  - "Help me apply attribute performance to my current project"
examples_zh:
  - "使用文章表现归因处理此任务"
  - "帮助我将文章表现归因应用到当前项目中"
---

# Attribute Performance

## Workflow

```
First check each supplied post/metric comparison: only status=ready with finite z is eligible.
For each eligible |z| ≥ 1.0 post:
- [ ] Step 1: Check 6 attribution channels (subject line, topic zeitgeist, external share, day-of-week, length, audience-notes match)
- [ ] Step 2: Per channel, rate confidence: high / medium / low / absent
- [ ] Step 3: If no channel ≥ medium, return "unexplained — candidate hypotheses: A, B, C"
- [ ] Step 4: If ≥1 channel ≥ medium, attribute with confidence label
```

For `no-dispersion`, `not-yet-established`, `missing-current`, or `invalid-baseline`, return `comparison-unassessed` with the metric and reason; do not run baseline-driven outlier attribution for that metric. Its current value and raw delta may be described without calling it an outlier or inventing causal confidence. A different, valid metric can still qualify the post; name which metric supports the attribution. `unexplained` is reserved for an assessed outlier whose cause lacks support.

## Six attribution channels

1. **Subject-line effect**: did title-pattern match a known audience-notes signal?
2. **Topic zeitgeist**: was topic trending externally (check trend-scout digests if available)?
3. **External share**: WebFetch public post URL + Notes mentions — did a larger account restack it?
4. **Day-of-week**: send-day different from baseline?
5. **Length effect**: significantly shorter or longer than median?
6. **Audience-notes signals**: does this post fit a previously-medium-confidence pattern?

## Guardrails

1. **Never fabricate attribution.** `unexplained` is a valid output.
2. Confidence = highest single channel. Two mediums do not make a high.
3. External share = highest-confidence driver (WebFetch evidence is verifiable).
4. Day-of-week alone rarely justifies medium confidence.
5. Audience-notes match requires the post to fit the pattern's supporting evidence set, not just semantically match.
6. Keep attribution to 2–4 sentences per outlier. Full weekly report cannot exceed 800 words.
7. Never coerce a null score to 0 or infinity. Unassessed comparisons are neither quiet weeks nor extreme outliers; carry them to the report's data caveats.
