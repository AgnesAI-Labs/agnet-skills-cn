---
name: slack
name_ar: "Slack"
name_zh: "Slack 消息收发"
description_ar: "سير عمل مراسلة Slack عبر أداة message في OpenClaw."
description: "Slack messaging workflows through OpenClaw's message tool."
description_zh: "通过 OpenClaw 的 message 工具收发 Slack 消息：优先用上下文中的稳定 Slack ID，会话之外的发送属新线程，可用操作以账号门控为准。要操作 Slack 时使用。"
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
examples:
  - "Post an update to our Slack channel"
  - "Reply to that thread on Slack"
examples_zh:
  - "往我们的 Slack 频道发条更新"
  - "在 Slack 上回复那个话题"
examples_ar:
  - "انشر تحديثًا في قناة Slack الخاصة بنا"
  - "ردّ على ذلك الموضوع في Slack"
author: OpenClaw
version: 1.0.0
tags:
  - slack
  - productivity
  - openclaw
license: MIT
---

# Slack

Use the `message` tool with `channel: "slack"`. The tool schema lists the actions enabled for the current Slack account; do not assume an action that is not present.

## Workflow

- Prefer stable Slack IDs from context. Sends outside the current conversation use `channel:<id>` or `user:<id>` targets.
- Keep replies in the current thread unless the user asks for a top-level post. For another thread, pass its Slack timestamp as `threadId`; for message-specific actions, use the timestamp of the exact parent or reply being acted on as `messageId`.
- Before editing, deleting, pinning, or reacting to an ambiguous message, read the conversation and resolve its exact ID.
- When multiple Slack accounts are configured, pass `accountId` rather than guessing.
- Confirm destructive deletes when the target or intent is unclear.

Slack formatting, mentions, and available actions are described automatically by the current `message` tool hints. Follow those hints instead of maintaining a second action catalog here.
