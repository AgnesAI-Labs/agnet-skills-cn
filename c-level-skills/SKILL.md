---
name: c-level-skills
name_ar: "مهارات C-level"
description: >-
  Find which C-level advisor fits a question: 14 C-suite roles, board meetings,
  culture, M&A. Use whenever the user asks which advisor to use.
author: Alireza Rezvani
version: 2.1.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - level
  - skills
examples:
  - Use c level skills for this task
  - Help me apply c level skills to my current project
name_zh: "高管技能导航"
description_ar: "اعثر على المستشار C-level المناسب للسؤال: 14 دورًا في C-suite، واجتماعات مجلس الإدارة، والثقافة، والاندماج والاستحواذ. تُستخدم كلما سأل المستخدم أي مستشار يستخدم."
description_zh: >-
  高管顾问技能包的索引，说明 14 个 C-suite 角色、董事会会议、文化与并购等 33 个技能分别解决什么问题，帮助用户找到该用哪位顾问。
examples_zh:
  - "我有个关于企业文化的问题，应该找哪个高管顾问技能"
  - "帮我看一下这个技能包里有没有适合做并购评估的顾问"
examples_ar:
  - "استخدم مهارات C-level لهذه المهمة"
  - "ساعدني في تطبيق مهارات C-level على مشروعي الحالي"
---

# C-Level Advisory Bundle — Index

This is the bundle index, not an advisor. It tells you what exists and where to start; the skills below do the work.

## Start Here

1. **Onboard** — the `cs-onboard` skill runs the founder interview (`/cs-onboard setup`, 7 dimensions, ~45 min) and writes `~/.claude/company-context.md`. Refresh quarterly with `/cs-onboard update`. This is the canonical context schema every advisor reads.
2. **Ask** — the `chief-of-staff` skill routes any question to the right advisor(s). See its routing matrix for all 14 roles.
3. **Big decisions** — the `board-meeting` skill runs a **6-phase** deliberation: (1) context gathering → (2) independent contributions (isolated) → (3) critic analysis → (4) synthesis → (5) founder review (full stop) → (6) decision extraction. Invoked via `/c-level-agents:boardroom` in the c-level-agents plugin.
4. **Memory** — decisions land in the canonical two-layer layout `~/.claude/decisions/{raw,approved}/` (see `../agent-protocol/SKILL.md` → "Decision Memory (Canonical Layout)").

## What's in the Bundle (33 skills)

**14 C-suite roles + critic (15):** ceo-advisor, cfo-advisor, cto-advisor, coo-advisor, cpo-advisor, cmo-advisor, cro-advisor, ciso-advisor, chro-advisor, general-counsel-advisor, chief-data-officer-advisor, chief-ai-officer-advisor, chief-customer-officer-advisor, vpe-advisor — plus the executive-mentor critic (sibling plugin).

**Orchestration (6):** cs-onboard, chief-of-staff, board-meeting, decision-logger, agent-protocol, context-engine.

**Cross-cutting (6):** board-deck-builder, scenario-war-room, competitive-intel, org-health-diagnostic, ma-playbook, intl-expansion.

**Culture & collaboration (6):** culture-architect, company-os, founder-coach, strategic-alignment, change-management, internal-narrative.

Plus this index (1). 37 stdlib-only Python tools and 68 reference docs across the bundle.

## Routing Quick Reference

Full matrix in `../chief-of-staff/SKILL.md` and `../chief-of-staff/references/routing-matrix.md`. Primary roles: CFO (capital/burn), CRO (pipeline/sales), CMO (positioning), CPO (roadmap/PMF), CTO (architecture), COO (ops/OKRs), CHRO (people), CISO (security), GC (contracts/term sheets), CDO (data strategy/training-data rights), CAIO (AI strategy/evals), CCO (retention/GRR), VPE (delivery/DORA), CEO (direction). Multi-domain or irreversible → board meeting.

## Related Layers

- `../../../c-level-agents/` — 13 cs-* persona agents + 21 `/cs-*` slash commands on top of these skills
- `../../executive-mentor/` — adversarial `/executive-mentor:*` critic commands
- `../../CLAUDE.md` — full architecture diagram and integration guide
