---
name: cmo-review
name_ar: "مراجعة CMO"
description: >-
  Use for /c-level-agents:cmo-review, or to challenge positioning, ICP,
  messaging or channel mix before a launch.
author: alirezarezvani
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - cmo
  - review
examples:
  - Use cmo review for this task
  - Help me apply cmo review to my current project
name_zh: "CMO 营销方案评审"
description_ar: "تُستخدم لـ /c-level-agents:cmo-review، أو لتحدي التموضع أو ICP أو الرسائل أو مزيج القنوات قبل الإطلاق."
description_zh: >-
  以 CMO 视角在发布前挑战营销方案，围绕 ICP、JTBD、定位陈述、分发渠道、CAC 回收期和品牌壁垒六个问题压测定位与渠道组合。
examples_zh:
  - "新品发布前帮我用 CMO 视角审一下定位和渠道组合"
  - "我们的 CAC 回收期越来越长，帮我复盘一下渠道预算分配"
examples_ar:
  - "استخدم مراجعة CMO لهذه المهمة"
  - "ساعدني في تطبيق مراجعة CMO على مشروعي الحالي"
---

# /c-level-agents:cmo-review — CMO Forcing Questions

**Command:** `/c-level-agents:cmo-review <plan>`

The narrative-first strategist pressure-tests positioning before debating tactics.

## When to Run

- Before launching any new campaign
- Before changing positioning, tagline, or category
- Before allocating > 10% of marketing budget to a new channel
- Before a major PR moment (funding announcement, product launch)
- When pipeline contribution is declining

## The Six CMO Questions

### 1. ICP (One Real Person)
**Name one real person in your ICP. Company, title, what they do daily, what they hate.**
- Persona ≠ ICP. ICP is real.
- If you can't name one, the ICP isn't sharp enough.

### 2. JTBD
**What job is the customer hiring this product to do, and what's the alternative they use today?**
- One sentence the customer would say out loud.
- "We use spreadsheets" is a valid alternative. So is "we don't."

### 3. Positioning Statement
**One sentence: For [ICP], who needs [job], we are [category] that [differentiator] unlike [alternative].**
- This is the headline. Everything cascades.
- If it doesn't fit in one sentence, it's not positioning yet.

### 4. Distribution Channel
**Where does the customer first hear your name — and is it inbound or outbound at this stage?**
- Name the channel, intent, and the path to first contact.
- PLG, sales-led, content-led, partnership-led — pick a primary.

### 5. CAC Payback
**Per channel: what's CAC, what's payback in months, and is it improving?**
- If a channel's payback is > 18 months, it isn't a channel — it's a hobby.

### 6. Defensibility of Brand
**If a well-funded competitor copies your messaging tomorrow, what's still yours?**
- Category position, founder-market fit, customer love, distribution lock — name one.

## Workflow

1. **Run the models:**
   ```bash
   python ${CLAUDE_PLUGIN_ROOT}/vendor/c-level-advisor/cmo-advisor/scripts/marketing_budget_modeler.py
   python ${CLAUDE_PLUGIN_ROOT}/vendor/c-level-advisor/cmo-advisor/scripts/growth_model_simulator.py
   ```
2. **Answer the six questions** in writing.
3. **Apply the verdict:**
   - 🟢 GREEN — story is sharp, channel mix sound
   - 🟡 YELLOW — sharpen positioning before scaling
   - 🔴 RED — positioning broken; do not spend

## Output Format

```markdown
# CMO Review: <plan>
**Date:** YYYY-MM-DD

## Positioning
One-sentence statement: <here>

## ICP
- Named persona: <name, title, company>
- JTBD: <one sentence in their words>

## Channel Mix
- Primary: <channel> | CAC $X | Payback Ym
- Secondary: <channel> | CAC $X | Payback Ym

## Verdict
🟢 / 🟡 / 🔴

## Next Steps
[3 concrete actions]
```

## Routing

- `/c-level-agents:cro-review` — pipeline contribution check
- `/c-level-agents:cpo-review` — product ↔ positioning alignment
- `/c-level-agents:decide` — log the verdict

## Related

- Agent: [`cs-cmo-advisor`](../../agents/cs-cmo-advisor.md)
- Skill: [`cmo-advisor`](${CLAUDE_PLUGIN_ROOT}/vendor/c-level-advisor/cmo-advisor/SKILL.md)
- Execution domain: `../../../marketing-skill/`

---

**Version:** 1.0.0
