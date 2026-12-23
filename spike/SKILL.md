---
name: spike
name_ar: "أداة spike"
name_zh: "可行性验证"
description_ar: "شغّل نماذج أولية سريعة للتخلص منها للتحقق من الجدوى، ومقارنة المناهج، وإصدار حكم."
description: Run throwaway prototypes to validate feasibility, compare approaches, and report a verdict.
description_zh: "用一次性的原型（spike）验证可行性、比较方案并给出裁决：用户说先验证一下、快速做个原型、A/B 哪个行时使用；查文档或代码就能回答的问题不适用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Spike whether this approach is feasible"
  - "Compare approaches A and B with a prototype"
examples_zh:
  - "先做个 spike 验证这条路走不走得通"
  - "用原型对比一下 A 和 B 两个方案"
examples_ar:
  - "اختبر جدوى هذا المنهج بنموذج أولي"
  - "قارن المنهجين A وB بنموذج أولي"
author: OpenClaw
version: 1.0.0
tags:
  - spike
  - development
  - openclaw
license: MIT
---

# Spike

Use when the user wants to test an idea before committing to a real build: "spike this", "quick prototype", "is this possible", "compare A/B", "before we build".

Do not use when reading docs/code can answer the question, or when the user clearly asked for production implementation.

Loop

1. Question: state the concrete feasibility question.
2. Research: read enough docs/source to choose credible approach.
3. Build: create the smallest runnable artifact that validates or invalidates the idea.
4. Stress: try one edge case or failure mode.
5. Verdict: `VALIDATED`, `PARTIAL`, or `INVALIDATED`.

Output shape

- Default workspace: `.tmp/openclaw-spikes/<slug>` unless user asks for a tracked repo-local path.
- Repo-local option: `spikes/<NNN-slug>/` with `README.md` and minimal code.
- Prefer runnable CLI, tiny HTML, one endpoint, or focused test.
- Avoid package sprawl, Docker, env files, app frameworks, and production cleanup.

Multi-spike ideas

- Split into 2-5 independent questions.
- Run the riskiest question first.
- For A/B comparisons, keep inputs equal and measure the same dimensions.
- Ask before building all variants if the work is more than a small prototype.

Verdict format

```markdown
## Verdict: VALIDATED | PARTIAL | INVALIDATED

Question: ...
Evidence: exact command/output/measurement.
What worked: ...
What failed or surprised us: ...
Recommendation: ship / adjust / avoid, with the next production step.
```

Rules

- An invalidated spike is useful when it rules out a path with evidence.
- Do not merge spike code into production without rewriting it normally.
- If external dependencies are evaluated, check health: recent release/commit, docs, license, install friction.
