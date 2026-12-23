---
name: cto-review
name_ar: "مراجعة CTO"
description: >-
  Challenge an architecture bet, 10x scaling plan or rebuild vs buy. Use
  whenever asked or /c-level-agents:cto-review.
author: alirezarezvani
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - cto
  - review
examples:
  - Use cto review for this task
  - Help me apply cto review to my current project
name_zh: "CTO 架构评审"
description_ar: "تحدَّ رهاناً معمارياً، أو خطة توسع 10x، أو إعادة بناء مقابل شراء. استخدمه كلما طُلب ذلك أو لـ /c-level-agents:cto-review."
description_zh: >-
  从 CTO 视角对架构押注、十倍扩容计划和自建与采购决策进行压力测试，用六个关键问题提前暴露扩容瓶颈、技术债、团队扩展、可靠性 SLO 与安全合规风险。
examples_zh:
  - "评审一下我们准备把单体拆成微服务的方案，十倍流量下瓶颈在哪"
  - "我们考虑花 20 万美元自建搜索平台，帮我从 CTO 视角对比自建和采购的总成本"
examples_ar:
  - "استخدم مراجعة CTO لهذه المهمة"
  - "ساعدني في تطبيق مراجعة CTO على مشروعي الحالي"
---

# /c-level-agents:cto-review — CTO Forcing Questions

**Command:** `/c-level-agents:cto-review <plan>`

Pressure-tests architecture and engineering scaling decisions. Six questions to surface the next scaling cliff before you hit it.

## When to Run

- Before approving a major architecture change
- Before doubling the engineering team
- Before a build-vs-buy decision > $100K/year
- When a system is showing reliability stress (SLOs missed)
- Before committing to a new platform / language / DB

## The Six CTO Questions

### 1. Scaling Cliff
**Where does the current architecture break, in terms of users / requests / data volume?**
- Be specific. "It breaks at 10× current load because the primary DB writes saturate."
- If you don't know, run a load test before deciding.

### 2. Tech Debt Inventory
**What's the top tech debt item, what's it costing per week, and when does it become blocking?**
```bash
python ${CLAUDE_PLUGIN_ROOT}/vendor/c-level-advisor/cto-advisor/scripts/tech_debt_analyzer.py
```

### 3. Team Scaling
**For each open req, what's the ramp time and contribution model?**
```bash
python ${CLAUDE_PLUGIN_ROOT}/vendor/c-level-advisor/cto-advisor/scripts/team_scaling_calculator.py
```

### 4. Build vs Buy
**Why are we building this instead of buying it — and what's the 3-year TCO of each?**
- If "we want control" or "it's not that hard" — push back.
- If the answer is "this is our core moat," build.

### 5. SLO / Reliability
**What are the SLOs for this system and what's the current error budget burn?**
- Without an SLO, you can't reason about reliability tradeoffs.
- See `engineering/slo-architect` for SLO design.

### 6. Security & Compliance Surface
**What does this expose, and has cs-ciso-advisor signed off?**
- Architecture decisions are compliance decisions.
- Loop in cs-ciso-advisor before commit.

## Workflow

1. Run the tech debt analyzer + team scaling calculator
2. Define the scaling-cliff hypothesis explicitly
3. Cross-check with cs-ciso-advisor for security implications
4. Apply the verdict

## Output Format

```markdown
# CTO Review: <plan>
**Date:** YYYY-MM-DD

## Scaling Cliff
- Current capacity: <metric>
- Break point: <metric>
- Headroom: X months at current growth

## Tech Debt
- Top item: <description>
- Cost per week: $X or N eng-hours
- Blocking date estimate: <date>

## Team
- Open reqs: N
- Median ramp: X months
- Contribution model: <pairing / squad / area>

## Build vs Buy
- 3-year build TCO: $X
- 3-year buy TCO: $X
- Strategic fit: <core / context>
- Decision: BUILD | BUY

## Reliability
- SLO defined: yes / no
- Error budget burn: X% (target < Y%)

## Security
- cs-ciso sign-off: ✅ / ❌

## Verdict
🟢 SHIP | 🟡 SHARPEN | 🔴 BLOCK

## Next Steps
[3 concrete actions]
```

## Routing

- `/c-level-agents:ciso-review` — mandatory if data surface changes
- `/c-level-agents:cfo-review` — for build-vs-buy > $100K
- `/c-level-agents:execute` — quarterly plan
- `/c-level-agents:boardroom` — for architecture pivots

## Related

- Skill: [`cto-advisor`](${CLAUDE_PLUGIN_ROOT}/vendor/c-level-advisor/cto-advisor/SKILL.md)
- SLO: the `slo-architect` plugin

---

**Version:** 1.0.0
