---
name: hub-status
name_ar: "حالة AgentHub"
description: >-
  Use for /hub-status, or to check AgentHub agent progress, branches and DAG
  state.
author: alirezarezvani
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - hub
  - status
examples:
  - Use hub status for this task
  - Help me apply hub status to my current project
name_zh: "AgentHub 状态查询"
description_ar: "استخدمه لـ /hub-status، أو للتحقق من تقدم وكلاء AgentHub وفروعهم وحالة DAG."
description_zh: >-
  查看 AgentHub 会话当前状态，包括各智能体分支、提交数量、前沿进展和看板更新，并给出评估或继续等待等下一步建议。
examples_zh:
  - "用 /hub-status 看看各个智能体分支的进度和提交数"
  - "所有智能体都跑完了吗，帮我查一下 AgentHub 会话状态"
examples_ar:
  - "استخدم حالة AgentHub لهذه المهمة"
  - "ساعدني في تطبيق حالة AgentHub على مشروعي الحالي"
---

# /hub-status — Session Status

Display the current state of an AgentHub session: agent branches, commit counts, frontier status, and board updates.

## Usage

```
/hub-status                        # Status for latest session
/hub-status 20260317-143022        # Status for specific session
```

## What It Does

1. Run session overview:
```bash
python {skill_path}/scripts/session_manager.py --status {session-id}
```

2. Run DAG analysis:
```bash
python {skill_path}/scripts/dag_analyzer.py --status --session {session-id}
```

3. Read recent board updates:
```bash
python {skill_path}/scripts/board_manager.py --read progress
```

## Output Format

```
Session: 20260317-143022 (running)
Task: Optimize API response time below 100ms
Agents: 3 | Base: dev

AGENT    BRANCH                                        COMMITS  STATUS     LAST UPDATE
agent-1  hub/20260317-143022/agent-1/attempt-1         3        frontier   2026-03-17 14:35:10
agent-2  hub/20260317-143022/agent-2/attempt-1         5        frontier   2026-03-17 14:36:45
agent-3  hub/20260317-143022/agent-3/attempt-1         2        frontier   2026-03-17 14:34:22

Recent Board Activity:
  [progress] agent-1: Implemented caching, running tests
  [progress] agent-2: Hash map approach working, benchmarking
  [results]  agent-2: Final result posted
```

Example output for a content task:

```
Session: 20260317-151200 (running)
Task: Draft 3 competing taglines for product launch
Agents: 3 | Base: dev

AGENT    BRANCH                                        COMMITS  STATUS     LAST UPDATE
agent-1  hub/20260317-151200/agent-1/attempt-1         2        frontier   2026-03-17 15:18:30
agent-2  hub/20260317-151200/agent-2/attempt-1         2        frontier   2026-03-17 15:19:12
agent-3  hub/20260317-151200/agent-3/attempt-1         1        frontier   2026-03-17 15:17:55

Recent Board Activity:
  [progress] agent-1: Storytelling angle draft complete, refining CTA
  [progress] agent-2: Benefit-led draft done, testing urgency variant
  [results]  agent-3: Final result posted
```

## After Status

If all agents have posted results:
- Suggest `/agenthub:eval` to rank results

If some agents are still running:
- Show which are done vs in-progress
- Suggest waiting or checking again later
