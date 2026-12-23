---
name: cro-review
name_ar: "مراجعة CRO"
description: >-
  Challenge a forecast, win-rate drop or sales hires. Use whenever asked or
  /c-level-agents:cro-review.
author: alirezarezvani
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - cro
  - review
examples:
  - Use cro review for this task
  - Help me apply cro review to my current project
name_zh: "CRO 营收评审"
description_ar: "تحدَّ توقعاً أو انخفاض معدل الفوز أو تعيينات المبيعات. استخدمه كلما طُلب ذلك أو لـ /c-level-agents:cro-review."
description_zh: >-
  以 CRO 视角用六个问题审视收入预测、赢单率下滑或销售招聘决策，从管道覆盖、赢单率趋势、NRR 拆解、新人爬坡、折扣纪律和管道来源结构逐项压力测试。
examples_zh:
  - "我们准备下季度招五个销售，帮我用 CRO 视角评审一下这个决定"
  - "下季度收入目标比现在高 40%，帮我检查管道覆盖和赢单率撑不撑得住"
examples_ar:
  - "استخدم مراجعة CRO لهذه المهمة"
  - "ساعدني في تطبيق مراجعة CRO على مشروعي الحالي"
---

# /c-level-agents:cro-review — CRO Forcing Questions

**Command:** `/c-level-agents:cro-review <plan>`

The pipeline-paranoid operator pressure-tests revenue assumptions. Six questions that surface next-quarter pain this quarter.

## When to Run

- Before committing to a quarterly revenue target
- Before changing sales motion (PLG ↔ sales-led, mid-market ↔ enterprise)
- Before hiring a batch of reps
- When pipeline coverage drops below 3x
- When NRR is trending down

## The Six CRO Questions

### 1. Pipeline Coverage
**What is pipeline coverage for the current quarter, by stage?**
- Inbound-heavy: 3x. Outbound-heavy: 4x. Below either threshold = act now.
- Stage-weighted, not just total.

### 2. Win Rate Trajectory
**What's win rate this quarter vs the last 4 — and what's the leak point?**
- Stage-by-stage conversion.
- If a single stage softens, identify why before forecasting.

### 3. NRR Decomposition
**What's gross retention, contraction, and expansion separately?**
- NRR alone hides churn.
- A 110% NRR with 95% gross retention is different from 110% with 80%.

### 4. Ramp Time
**For the last 4 hires, how many days to first deal and to quota?**
- If ramp > 90 days at growth stage, hiring profile or enablement is broken.
- Forecasted hires must build in ramp.

### 5. Discount Discipline
**What's the median discount this quarter vs last 4? Where is it creeping?**
- Discount creep is the leading indicator of pricing or positioning weakness.
- Cap discounts by approver tier.

### 6. Pipeline Source Mix
**What % of pipeline is marketing-sourced, sales-sourced, partner-sourced?**
- If one source dominates > 80%, you have concentration risk.
- Cross-check with cs-cmo-advisor.

## Workflow

```bash
python ${CLAUDE_PLUGIN_ROOT}/vendor/c-level-advisor/cro-advisor/scripts/revenue_forecast_model.py
python ${CLAUDE_PLUGIN_ROOT}/vendor/c-level-advisor/cro-advisor/scripts/churn_analyzer.py
```

## Output Format

```markdown
# CRO Review: <plan>
**Date:** YYYY-MM-DD

## Pipeline
- Coverage: X.Xx (target 3x+)
- Win rate: X% (4Q trend: ↑ / → / ↓)
- Top leaking stage: <name>

## Retention
- Gross retention: X%
- NRR: X%
- Expansion: X%
- Contraction: X%

## Ramp
- New hires last quarter: N
- Median days to first deal: X
- Median days to quota: X

## Discount
- Median discount this quarter: X%
- Trend vs 4Q ago: <delta>

## Source Mix
- Marketing: X% | Sales: X% | Partner: X%

## Verdict
🟢 ON PLAN | 🟡 GAP | 🔴 PIPELINE CRISIS

## Next Steps
[3 concrete actions]
```

## Routing

- `/c-level-agents:cfo-review` — does this hit the cash plan?
- `/c-level-agents:cmo-review` — is pipeline source-mix healthy?
- `/c-level-agents:execute` — quarterly plan if GREEN
- `/c-level-agents:boardroom` — if RED

## Related

- Agent: [`cs-cro-advisor`](../../agents/cs-cro-advisor.md)
- Skill: [`cro-advisor`](${CLAUDE_PLUGIN_ROOT}/vendor/c-level-advisor/cro-advisor/SKILL.md)
- Execution: `../../../business-growth/`

---

**Version:** 1.0.0
