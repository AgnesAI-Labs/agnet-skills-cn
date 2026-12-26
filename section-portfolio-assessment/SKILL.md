---
name: "section-portfolio-assessment"
name_zh: "栏目组合评估"
description: "Assesses each substacker section as healthy / drifting / candidate-for-prune / unassessed based on post volume, engagement trend, and niche alignment. Produces table + 2-4 paragraph narrative. Used in every quarterly review. Trigger keywords — portfolio, section health, healthy drifting prune, section assessment, which section is carrying."
description_zh: "依据文章量、互动趋势与领域契合度，把每个 substacker 栏目评为 healthy / drifting / candidate-for-prune / unassessed，输出表格加 2-4 段叙事。每次季度评审使用。触发关键词：portfolio、section health、healthy drifting prune、section assessment、which section is carrying。"
author: "lyndonkl"
version: "1.0.0"
license: MIT
category: professional
category_name: "Professional Domains"
category_name_zh: "专业领域"
tags:
  - "section"
  - "portfolio"
  - "assessment"
  - "professional"
examples:
  - "Use section portfolio assessment for this task"
  - "Help me apply section portfolio assessment to my current project"
examples_zh:
  - "使用栏目组合评估处理此任务"
  - "帮助我将栏目组合评估应用到当前项目中"
---

# Section Portfolio Assessment

## Classification rules

- **Healthy**: ≥2 posts this quarter AND engagement at or above publication baseline AND clearly inside the stated niche.
- **Drifting**: posts exist but one of: engagement below baseline, niche drift, or cadence collapse (0-1 posts).
- **Candidate for prune**: 0 posts in 2 consecutive quarters OR writer has admitted they no longer find it interesting OR its removal would make the publication more coherent.

On an assessed boundary → "drifting" (conservative). When an engagement comparison is unavailable, record `engagement: unassessed` and its reason. Independent evidence of niche drift, cadence collapse, or the stated pruning criteria can still support a status. Otherwise return `unassessed`; missing/zero-dispersion scores alone establish neither health nor decline.

## Workflow

```
Per section in section-map.md:
- [ ] Step 1: Count posts this quarter + trailing 4 weeks
- [ ] Step 2: Read the baseline/comparison status; compute engagement only for a finite ready open-rate z-score. Preserve unavailable status and raw observations without inventing a normalized verdict.
- [ ] Step 3: Check niche-fit (does the section's promise still describe what ran?)
- [ ] Step 4: Assign status: healthy | drifting | candidate-for-prune | unassessed; name the evidence supporting it
- [ ] Step 5: Write 1-sentence "why" per section
```

## Output format

```markdown
| Section | Posts this quarter | Status | Read verdict |
|---|---|---|---|
| kalshi-log | 6 | healthy | Carrying the publication; 63% avg open; clear niche fit |
| agent-workshop | 2 | drifting | 2 posts is below cadence target; engagement on-baseline |
| book-reviews | 0 | candidate-for-prune | 0 posts in 2 consecutive quarters; unassign its 2 historical posts and retire the section |
```

Followed by 2-4 paragraphs of narrative: what the portfolio shape tells us, which section is carrying, which has gone cold.

## Guardrails

1. Label conservatively. "Drifting" beats "candidate-for-prune" on ambiguity.
2. Narrative is where the agent earns its keep. Status labels are mechanical; "why" is judgement.
3. Don't recommend pruning in this skill — that's `recommend-prune` inside Curator. Strategist flags candidates only.
4. A section can stay "healthy" on low volume if engagement is strong and assessed. Unavailable comparisons cannot be filled with zero or interpreted as on-baseline.
