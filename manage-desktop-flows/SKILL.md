---
name: "manage-desktop-flows"
name_zh: "《Power Automate》桌面流程管理"
description: "Manage and run Power Automate Desktop (RPA) flows and machine groups. Use when the user asks about desktop flows, RPA, or machine groups."
description_zh: "管理和运行 Power Automate Desktop（RPA）流程及计算机组。适用于用户询问桌面流程、RPA 或计算机组时。"
author: "microsoft"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "manage"
  - "desktop"
  - "flows"
  - "development"
examples:
  - "Use manage desktop flows for this task"
  - "Help me apply manage desktop flows to my current project"
examples_zh:
  - "使用管理桌面 Flows处理此任务"
  - "帮助我将管理桌面 Flows应用到当前项目中"
---

# Desktop Flow Manager

Manage Power Automate Desktop (RPA) flows, machine groups, and run sessions.

## Tools

This skill uses the **FlowAgent MCP tools**, referred to by bare name (clients
surface them as `mcp__flowagent__<tool>` in Claude Code or `flowagent-<tool>` in
Copilot CLI). If no MCP tools are present, the plugin is not wired up — run the `setup` skill.

| Tool | Purpose |
|------|---------|
| `list_desktop_flows` | Browse RPA flows (filter by `name`) |
| `run_desktop_flow` | Trigger with optional `machineGroup`, `body`, `timeout` |
| `list_machine_groups` | Browse machine infrastructure |

## Operations

### List Desktop Flows
Call `list_desktop_flows`. Present in table: Name | Status | Created | Modified

### Run Desktop Flow
1. Call `list_desktop_flows` to find the flow (if name given, use `name` filter)
2. Optionally call `list_machine_groups` to target a specific group
3. Tell the user which desktop flow (and machine group) you are about to run, then call `run_desktop_flow` with optional `machineGroup`, `body` (input data), `timeout`. The confirmation form is the user's confirmation, so do not ask in chat first; it may run automation on a machine with real side effects
4. Report: session status (Waiting/InProgress/Failed/Cancelled/Succeeded), outputs

### Machine Infrastructure
Call `list_machine_groups`. Present: Name | Type | Status | Machines
