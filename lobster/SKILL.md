---
name: lobster
name_ar: "Lobster لسير العمل"
name_zh: "工作流管道执行"
description_ar: "شغّل سير عمل متعدد الخطوات قابلًا للتكرار بخطوط أنابيب محددة الأنواع ونقاط تحقق للموافقة."
description: Run repeatable multi-step workflows with typed pipelines and approval checkpoints.
description_zh: "用 Lobster 跑可复现的多步骤工作流：类型化管道与审批检查点，适合分诊、监控、同步类自动化，发送/删除等动作需人工批准后执行。要把多个工具调用编排成一个可审批流程时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Build a triage pipeline with approvals"
  - "Run this multi-step sync as one workflow"
examples_zh:
  - "做一个带审批的分诊管道"
  - "把这几步同步编成一个工作流"
examples_ar:
  - "ابنِ خط أنابيب للفرز مع موافقات"
  - "شغّل هذه المزامنة متعددة الخطوات كسير عمل واحد"
author: OpenClaw
version: 1.0.0
tags:
  - lobster
  - development
  - openclaw
license: MIT
---

# Lobster

Lobster executes multi-step workflows with approval checkpoints. Use it when:

- User wants a repeatable automation (triage, monitor, sync)
- Actions need human approval before executing (send, post, delete)
- Multiple tool calls should run as one repeatable operation

## When to use Lobster

| User intent                                            | Use Lobster?                                  |
| ------------------------------------------------------ | --------------------------------------------- |
| "Triage my email"                                      | Yes — multi-step, may send replies            |
| "Send a message"                                       | No — single action, use message tool directly |
| "Check my email every morning and ask before replying" | Yes — scheduled workflow with approval        |
| "What's the weather?"                                  | No — simple query                             |
| "Monitor this PR and notify me of changes"             | Yes — stateful, recurring                     |

## Basic usage

### Run a pipeline

```json
{
  "action": "run",
  "pipeline": "gog.gmail.search --query 'newer_than:1d' --max 20 | email.triage"
}
```

Returns structured result:

```json
{
  "protocolVersion": 1,
  "ok": true,
  "status": "ok",
  "output": [{ "summary": {...}, "items": [...] }],
  "requiresApproval": null
}
```

### Handle approval

If the workflow needs approval:

```json
{
  "status": "needs_approval",
  "output": [],
  "requiresApproval": {
    "prompt": "Send 3 draft replies?",
    "items": [...],
    "resumeToken": "..."
  }
}
```

Present the prompt to the user. If they approve:

```json
{
  "action": "resume",
  "token": "<resumeToken>",
  "approve": true
}
```

## Example workflows

### Email triage

```
gog.gmail.search --query 'newer_than:1d' --max 20 | email.triage
```

Fetches recent emails, classifies into buckets (needs_reply, needs_action, fyi).

### Email triage with approval gate

```
gog.gmail.search --query 'newer_than:1d' | email.triage | approve --prompt 'Process these?'
```

Same as above, but halts for approval before returning.

## Key behaviors

- **Deterministic**: Same input → same output (no LLM variance in pipeline execution)
- **Approval gates**: `approve` command halts execution, returns token
- **Resumable**: Use `resume` action with token to continue
- **Structured output**: Always returns JSON envelope with `protocolVersion`

## Don't use Lobster for

- Simple single-action requests (just use the tool directly)
- Queries that need LLM interpretation mid-flow
- One-off tasks that won't be repeated
