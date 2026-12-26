---
name: "browse-flows"
name_zh: "《Power Automate》环境与流程浏览"
description: "Browse Power Automate environments and flows interactively. Use when the user wants to browse, list, or explore their flows and environments."
description_zh: "以交互方式浏览 Power Automate 环境和流程。适用于用户想浏览、列出或查看其流程和环境时。"
author: "microsoft"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "browse"
  - "flows"
  - "development"
examples:
  - "Use browse flows for this task"
  - "Help me apply browse flows to my current project"
examples_zh:
  - "使用浏览 Flows处理此任务"
  - "帮助我将浏览 Flows应用到当前项目中"
---

# Browse Environments and Flows

Interactive skill for discovering Power Automate environments and flows.

## Tools

This skill uses the **FlowAgent MCP tools**, referred to by bare name (clients
surface them as `mcp__flowagent__<tool>` in Claude Code or `flowagent-<tool>` in
Copilot CLI). If no MCP tools are present, the plugin is not wired up — run the `setup` skill.

## Steps

1. **Resolve environment**:
   - If `$ARGUMENTS` contains an environment ID, use it.
   - Otherwise call `list_environments` (use `query` to filter if user mentioned a name).
   - Reuse the returned environment metadata while browsing. It is cached in memory for up to 60 seconds; use `fresh: true` when the user explicitly needs current discovery or permissions.
   - If multiple environments, use AskUserQuestion to let user pick.

2. **List flows**: Call `list_flows` on the selected environment. Use `name` param if user is looking for something specific.
   - A partial response contains `flows`, `complete: false` and `nextCursor`. Continue with `cursor: nextCursor`, keeping `env`, `top`, `name` and `filter` unchanged.
   - Follow cursors before reporting a complete count or claiming a search found nothing. If stopping early, label the results partial.
   - Continuations may reuse one metadata page for up to 60 seconds, not a fresh inventory. Omit the cursor for a fresh search. If the service page changed, restart without a cursor and discard that search's earlier partial counts.

3. **Present results** in a table:

   | # | Name | State | Trigger | Actions | Last Modified |
   |---|------|-------|---------|---------|---------------|

4. **Offer next steps** via AskUserQuestion:
   - View flow details (`get_flow`)
   - Check run history (`get_run_history`)
   - Debug a failed flow (use `/debug-flow`)
   - Create a new flow (use `/create-flow`)
