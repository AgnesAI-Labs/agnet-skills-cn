---
name: c-level-agents
description: >-
  Use when the founder wants a virtual executive team or a /c-level-agents
  command. Lists the 13 C-suite agents and 21 commands and routes multi-role
  decisions.
author: Alireza Rezvani
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/c-level-agents/skills/c-level-agents
category: development
category_name: Developer Tools
category_name_zh: 开发工具
tags:
  - level
  - agents
examples:
  - Use c level agents for this task
  - Help me apply c level agents to my current project
name_zh: 虚拟高管团队
description_zh: 组建虚拟高管决策团队，集成13位C-suite顾问与21个指令，统一路由并协调多角色决策。
examples_zh:
  - 使用虚拟高管团队完成此任务
  - 帮我在当前项目中调用虚拟高管团队进行决策
---

# c-level-agents — Founder-Mode Executive Team

A virtual C-suite delivered through slash commands and persona agents.

## Keywords

founder mode, virtual c-suite, executive team, boardroom, office hours, cfo review, cmo review, strategic sprint, decision logging, cross-model consensus, persona agents, chief of staff, forcing questions

## What This Plugin Provides

### 13 cs-* Agents (in `agents/`)

Each agent wraps an existing c-level skill and adds:
- A distinct cognitive voice (numerate skeptic, narrative-first, etc.)
- Forcing questions specific to the role
- Workflow orchestration tied to skill Python tools
- Output template: Bottom Line → What → Why → How to Act → Your Decision

See `../../references/persona-voices.md` for voice specs.

### 21 /c-level-agents:* Slash Commands (in `skills/`)

**Forcing-question office hours (12):**
- `/c-level-agents:office-hours` — YC-style 6-question intake
- `/c-level-agents:cfo-review` — unit economics, runway, dilution
- `/c-level-agents:cmo-review` — ICP, CAC payback, positioning
- `/c-level-agents:cpo-review` — RICE, JTBD, North Star, PMF
- `/c-level-agents:cro-review` — pipeline coverage, win rate, NRR
- `/c-level-agents:cto-review` — architecture risk, scaling cliff
- `/c-level-agents:ciso-review` — threat model, blast radius, compliance
- `/c-level-agents:gc-review` — contracts, IP, regulatory, term sheets
- `/c-level-agents:cdo-review` — training-data rights, data products, data assets
- `/c-level-agents:caio-review` — model selection, evals, AI risk, AI costs
- `/c-level-agents:cco-review` — GRR/NRR decomposition, churn root cause, CS coverage
- `/c-level-agents:vpe-review` — DORA metrics, cycle time, eng hiring funnel, team structure

**Strategic sprint pipeline (5):**
- `/c-level-agents:brief` → `/c-level-agents:boardroom` → `/c-level-agents:decide` → `/c-level-agents:execute` → `/c-level-agents:post-mortem`

**Meta + safety (4):**
- `/c-level-agents:founder-mode` — auto-routes to the right C-role
- `/cs-onboard` — founder interview → `company-context.md`
- `/c-level-agents:cross-eval` — multi-model consensus
- `/c-level-agents:freeze` — cooldown lock on a decision

## Quick Start

```
/cs-onboard                          # populate company context first
/c-level-agents:office-hours "should we hire a VP Sales?"
/c-level-agents:founder-mode "runway pressure"   # auto-routes to CFO
/c-level-agents:boardroom briefs/pricing-v3.md   # full panel
```

## Architecture

```
User question
   │
   ├─ Single-role? → cs-{role}-advisor agent
   │                     ↓
   │                  /cs-{role}-review command (forcing Qs)
   │                     ↓
   │                  Skill tools + references
   │                     ↓
   │                  Bottom Line + Memo
   │
   └─ Multi-role?  → /c-level-agents:boardroom
                        ↓
                     6-phase deliberation (Phase 2 isolation)
                        ↓
                     /c-level-agents:decide → decision-logger (two-layer memory)
                        ↓
                     /c-level-agents:execute → 90-day plan
```

## Integration Points

- **Existing 33 c-level skills** — wrapped, not replaced
- **decision-logger** — every `/c-level-agents:decide` writes here
- **chief-of-staff** — routing layer the agent orchestrates
- **board-meeting** — protocol the `/c-level-agents:boardroom` command runs
- **llm-wiki** — optional persistent memory bridge (see `../../references/llm-wiki-bridge.md`)
- **executive-mentor** — adversarial `/executive-mentor:*` commands stack cleanly on top

## Design Principles

1. **Voice is bookended, analysis is neutral.**
2. **Artifacts over chat.** Every command produces a Markdown artifact the next command consumes.
3. **Phase 2 isolation in boardroom.** Independent thinking before cross-examination.
4. **Graceful degradation.** `/c-level-agents:cross-eval` falls back to Claude-only.
5. **No paid dependencies.** All Python tools are stdlib-only.

## References

- [persona-voices.md](../../references/persona-voices.md)
- [llm-wiki-bridge.md](../../references/llm-wiki-bridge.md)
- [Existing executive-mentor sibling](${CLAUDE_PLUGIN_ROOT}/vendor/c-level-advisor/executive-mentor/executive-mentor/SKILL.md)

---

**Version:** 1.0.0
**Last Updated:** 2026-05-12
**Status:** Production Ready
