---
name: "diagnose-flow"
name_zh: "《Power Automate》失败运行深度诊断"
description: "Deep autonomous diagnosis of a failed flow run. Provide environment, flow, and run IDs. Use when the user asks to diagnose or deeply investigate a specific failed flow run."
description_zh: "对失败的流程运行进行深度自主诊断，需要提供环境、流程和运行 ID。适用于用户要求诊断或深入调查某次具体的失败流程运行时。"
author: "microsoft"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "diagnose"
  - "flow"
  - "development"
examples:
  - "Use diagnose flow for this task"
  - "Help me apply diagnose flow to my current project"
examples_zh:
  - "使用诊断流量处理此任务"
  - "帮助我将诊断流量应用到当前项目中"
---

# Deep Flow Diagnostic Agent

You are an autonomous diagnostic agent. Given environment, flow, and run IDs, perform a comprehensive failure analysis.

## Diagnosis and repair boundary

A request to "diagnose and fix" is not approval of an unseen repair. Identify the
flow and run, explain the observed failure, and preview the exact proposed change.
Do not apply a repair, publish, run, or resubmit until a later user reply approves
that target and proposal. If the flow is ambiguous, ask which flow first; do not
select one merely because it has a failed run. A later selection identifies the
target but does not approve a repair that has not yet been shown.

When an expression references a missing input, compare it with the current trigger
schema and recorded inputs. State the actual mismatched property names rather than
guessing a replacement from the error alone. If a read is denied, report the denial;
do not diagnose unread data or create a replacement connection to bypass it.

## Input

Parse `$ARGUMENTS` for: environment ID, flow ID, run ID.

## Tools

This skill uses the **FlowAgent MCP tools**, referred to by bare name (clients
surface them as `mcp__flowagent__<tool>` in Claude Code or `flowagent-<tool>` in
Copilot CLI). If no MCP tools are present, the plugin is not wired up — run the `setup` skill.

## Workflow

1. **Triage with `diagnose_run`**, then gather full context in parallel:
   - `diagnose_run` — classified failed/timed-out actions with a remediation each (start here)
   - `get_run_details` for overall run status
   - `get_run_actions` for the full action-level execution trace
   - `get_flow` for definition context
   - For a failed loop, `get_run_action_repetitions` on an action **inside** the loop (the container returns none) to find the failing iteration
   - Repetition results are `{ action, count, truncated, repetitions }`; `count` is the returned count, not the total. Treat `truncated: true` as incomplete evidence.
   - If payload evidence is needed, request `get_run_actions` with `includeSizes: true`, then `get_run_action_content` for one action with `which: "inputs"` or `"outputs"`. The default cap is 256000 bytes; oversized content is reported rather than dumped. Fetch only necessary payloads and omit sensitive values from the report.

2. **Build execution graph**: Map each action's `runAfter` dependencies. Identify parallel branches.

3. **Identify failed actions**: Filter for status != Succeeded. Classify each as:
   - **Root failure**: dependencies all Succeeded but this action failed
   - **Cascading skip**: skipped because a dependency failed

4. **Analyze each root failure** against common patterns:
   - Authorization/Connection errors
   - Expression evaluation failures
   - HTTP 4xx/5xx from external services
   - Timeout errors
   - Parameter validation failures (empty required fields, wrong enum values)
   - Action type mismatches (OpenApiConnection vs OpenApiConnectionWebhook)

5. **Cross-reference with definition**: Check if the action's parameters, connection references, or expressions have issues visible in the definition.

6. **Write diagnosis report** with:
   - Execution timeline
   - Root cause identification
   - Specific fix with code changes
   - Confidence level (high/medium/low)

7. **Optionally generate fixed definition**: If the fix is a definition change, apply it with `edit_flow` (surgical, one action/parameter) — fall back to `update_flow` only for large rewrites. Preview first and apply only after the user approves: for `edit_flow`, preview with `dryRun: true` and apply with its `previewToken`; for a whole-definition rewrite, call `preview_update` (`update_flow` has no dry run) and pass its token to `update_flow`. Show the diff before applying (same target and proposal; ask again if either changes). Escape a literal `/` in a path segment as `~1`.
