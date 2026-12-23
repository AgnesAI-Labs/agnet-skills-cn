---
name: wacli
name_ar: "أداة wacli"
name_zh: "WhatsApp 代理收发"
description_ar: "أرسل رسائل WhatsApp عبر واجهات الطرف الثالث أو زامن/ابحث في سجل WhatsApp عبر wacli، وليس الدردشات النشطة العادية."
description: Send third-party WhatsApp messages or sync/search WhatsApp history via wacli, not normal active chats.
description_zh: "仅在用户明确要求代发第三方 WhatsApp 消息或要同步/搜索 WhatsApp 历史时使用 wacli；普通聊天由 OpenClaw 自动路由，不经 wacli。需要非会话类 WhatsApp 操作时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Send a WhatsApp message to this contact"
  - "Sync and search my WhatsApp history"
examples_zh:
  - "用 WhatsApp 给这位联系人发条消息"
  - "同步并搜索一下我的 WhatsApp 历史"
examples_ar:
  - "أرسل رسالة WhatsApp إلى جهة الاتصال هذه"
  - "زامن سجل WhatsApp الخاص بي وابحث فيه"
author: OpenClaw
version: 1.0.0
tags:
  - wacli
  - development
  - openclaw
license: MIT
---

# wacli

Use `wacli` only when the user explicitly asks you to message someone else on WhatsApp or when they ask to sync/search WhatsApp history.
Do NOT use `wacli` for normal user chats; OpenClaw routes WhatsApp conversations automatically.

Safety

- Require explicit recipient + message text.
- Confirm recipient + message before sending.
- If anything is ambiguous, ask a clarifying question.

Auth + sync

- `wacli auth` (QR login + initial sync)
- `wacli sync --follow` (continuous sync)
- `wacli doctor`

Find chats + messages

- `wacli chats list --limit 20 --query "name or number"`
- `wacli messages search "query" --limit 20 --chat <jid>`
- `wacli messages search "invoice" --after 2025-01-01 --before 2025-12-31`

Inspect / verify messages

- `wacli messages show --chat <jid> --id <message_id> --json --full`
- `messages show` requires both `--chat` and `--id`; do not pass the message ID as a positional argument.
- After sending, verify the stored message when exact formatting matters, especially multiline text.

History backfill

- `wacli history backfill --chat <jid> --requests 2 --count 50`

Send

- Text: `wacli send text --to "+14155551212" --message "Hello! Are you free at 3pm?"`
- Group: `wacli send text --to "1234567890-123456789@g.us" --message "Running 5 min late."`
- File: `wacli send file --to "+14155551212" --file /path/agenda.pdf --caption "Agenda"`
- Multiline: `--message` is literal by default; pass `--message-escapes` to interpret `\n`, `\r`, `\t`.

Notes

- Store dir: `~/.wacli` (override with `--store`).
- Use `--json` for machine-readable output when parsing.
- Backfill requires your phone online; results are best-effort.
- WhatsApp CLI is not needed for routine user chats; it's for messaging other people.
- JIDs: direct chats look like `<number>@s.whatsapp.net`; groups look like `<id>@g.us` (use `wacli chats list` to find).
