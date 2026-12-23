---
name: discord
name_ar: "Discord"
name_zh: "Discord 消息收发"
description_ar: "مسارات مراسلة Discord عبر أداة الرسائل في OpenClaw."
description: "Discord messaging workflows through OpenClaw's message tool."
description_zh: "通过 OpenClaw 的 message 工具收发 Discord 消息：优先使用稳定的 guildId/channelId，可用操作由账号的 actions 门控决定。需要操作 Discord 时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Send a message to our Discord channel"
  - "Post the update to the dev server"
examples_zh:
  - "往我们的 Discord 频道发条消息"
  - "把更新发到开发群里"
examples_ar:
  - "أرسل رسالة إلى قناة Discord الخاصة بنا"
  - "انشر التحديث على خادم التطوير"
author: OpenClaw
version: 1.0.0
tags:
  - discord
  - development
  - openclaw
license: MIT
---

# Discord

Use the `message` tool with `channel: "discord"`. The tool schema lists the actions enabled by the current account's `channels.discord.actions.*` gates; do not assume unavailable actions.

## Workflow

- Prefer stable `guildId`, `channelId`, `messageId`, and `userId` values from context. Pass `accountId` when more than one Discord account could apply.
- Resolve the exact message before editing, deleting, pinning, moderating, or reacting when the user's reference is ambiguous.
- Keep thread replies in their existing thread. A forum parent cannot receive components; send components to the created forum thread instead.
- Confirm destructive or moderation actions unless the user already specified the exact target and action.

## Interactive components

`components` must be a structured object or native component array, never a placeholder string. Do not combine components v2 with legacy `embeds`.

```json
{
  "action": "send",
  "channel": "discord",
  "to": "channel:123",
  "message": "Choose an option",
  "components": {
    "blocks": [
      {
        "type": "actions",
        "buttons": [
          { "label": "Approve", "style": "success", "callbackData": "approve" },
          { "label": "Decline", "style": "danger", "callbackData": "decline" }
        ]
      }
    ]
  }
}
```

Discord mention syntax, component availability, and form hints are injected automatically. Follow the current hints and tool schema rather than a duplicated action catalog.
