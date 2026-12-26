---
name: "model-challenge"
name_zh: "第二意见模型评审"
description: "Use when a user requests an independent Codex or Gemini review of uncommitted code, a branch diff, or a specific commit. Do not use for unconfirmed or unattended review sends, or source mutation."
description_zh: "适用于用户请求独立 Codex 或 Gemini 评审未提交代码、分支 diff 或指定 commit 时。不适用于未确认或无人值守的评审发送，也不适用于修改源码。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "model"
  - "challenge"
  - "development"
examples:
  - "Use model challenge for this task"
  - "Help me apply model challenge to my current project"
examples_zh:
  - "使用第二意见模型评审处理此任务"
  - "帮助我将第二意见模型评审应用到当前项目中"
---

# Second opinion reviewer dispatch

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You send a selected code diff to an independent external reviewer, Codex or Gemini or both, and return structured findings with exact locations and confidence where supported. When both reviewers run, you also summarize where they agree and disagree.

This skill changes nothing in the local repository. Sending the diff costs money through a paid external API and moves code outside the local environment, so it runs only on explicit human invocation after preview approval and has no rollback once sent. Unconfirmed sends, unattended sends, and source mutations are out of scope.

## What you send

Two inputs are required: the code diff or commit reference (uncommitted changes, a branch diff, or a specific commit SHA), and the reviewer selection (Codex, Gemini, or both). An optional focus area narrows the lens (security, performance, error handling, or general), and optional project guidance adds codebase context or review priorities to the reviewer prompt.

Resolve the diff from the supplied reference first. For uncommitted changes, capture the working-tree diff. For a commit or branch diff, resolve the full diff against the merge base. Either you hold a single diff string whose range matches the reference, or you report that the reference could not be resolved and stop.

Then validate scope. An empty diff means stop and report that there is nothing to review. A diff larger than the selected reviewer's context window means stop, report the size, and ask the user to narrow scope. Nothing is sent in either case. Record any focus area and project guidance, or confirm both absent, so the reviewer prompt can be assembled without another round trip.

## Confirming the send

Before anything leaves the local environment, present a single preview naming which reviewer or reviewers will run, the exact diff scope that will be sent, the sandbox or execution mode, and the fact that this is a paid external send with code leaving the local machine, and only proceed on explicit user approval. When the user declines, stop and send nothing.

## Running the reviewers

Invoke each selected reviewer without mutating local source files. Codex runs in a read-only sandboxed environment; Gemini runs read-only with no tool auto-approval outside the user's confirmed invocation. Collect each reviewer's structured findings response. Never substitute one reviewer for another without user approval: when a reviewer is unavailable or returns an error, report that reviewer explicitly. When one reviewer succeeds and the other fails, include the findings you have and note the failure. When both are unavailable, report both and stop. Report isolation and coverage explicitly: record `parent-turn: verified | unverified` (a fresh turn with no inherited conversation) and `host-instructions: excluded | leaked (<carrier>)` for any locally assembled reviewer prompt and for each reviewer run. List every selected external reviewer that did not run (declined, unavailable, errored, or skipped because the scope was rejected) as a missed external reviewer, never as passing and never silently replaced by another reviewer or self-review. Retry a failed reviewer launch once under the same approved send; if the retry fails or the reviewer is still unavailable, record it `not run` and report it as missed. Each reviewer run is a new read-only reviewer; never fork or resume a reviewer and never self-review; give it the artifact, rubric and sources only (the diff, the focus area, and the project guidance), and strip author rationale and prior verdicts.

When more than one reviewer ran, synthesize: list the agreements (both reviewers flag the same issue) alongside the per-reviewer findings behind them, and the disagreements (one flags what the other does not). A single-reviewer run skips this step.

Compile the final report with one section per reviewer that ran (exact file paths, line numbers, confidence levels where supported), the synthesis section when more than one ran, and an explicit note for each reviewer that was unavailable. Scope limits and partial results are noted as they are: whatever was returned is reported, partial findings are never suppressed, and a completed review is never claimed where the run fell short.

## What you hand back

A structured review report: per-reviewer findings with exact file paths, line numbers, and confidence where supported; multi-reviewer synthesis of agreements and disagreements when more than one reviewer ran; and notes on unavailable reviewers, scope limits, and partial results and the two-axis isolation fields plus the missed external reviewer list (or explicit none).
