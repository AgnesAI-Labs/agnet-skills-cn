---
name: himalaya
name_ar: "Himalaya"
name_zh: "Himalaya 邮件 CLI"
description_ar: "Himalaya CLI لبريد IMAP/SMTP: عرض وقراءة وبحث وإنشاء ورد وإعادة توجيه ونسخ ونقل وحذف."
description: "Himalaya CLI for IMAP/SMTP mail: list, read, search, compose, reply, forward, copy, move, delete."
description_zh: "用 Himalaya CLI 在终端操作 IMAP/SMTP 邮件：列表、阅读、搜索、撰写、回复、转发、复制、移动与删除。需要命令行收发邮件时使用。"
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
examples:
  - "List today's unread emails"
  - "Reply to the latest message from Ops"
examples_zh:
  - "列出今天未读的邮件"
  - "回复运维发来的最新一封"
examples_ar:
  - "اعرض رسائل البريد غير المقروءة اليوم"
  - "رد على أحدث رسالة من Ops"
author: OpenClaw
version: 1.0.0
tags:
  - himalaya
  - content
  - openclaw
license: MIT
---

# Himalaya

Use `himalaya` for IMAP/SMTP email from shell.

## References

- `references/configuration.md`: account config, auth, backend setup.
- `references/message-composition.md`: MML compose syntax.

## Setup

```bash
himalaya --version
himalaya account configure
```

Config path: `~/.config/himalaya/config.toml`.

Prefer password managers/keyrings for credentials; do not paste secrets into chat/logs.

## Read/search

```bash
himalaya folder list
himalaya envelope list
himalaya message read <id>
himalaya envelope list from alice@example.com subject invoice
```

## Write

```bash
himalaya message write
himalaya template write
himalaya template send < /tmp/message.txt
himalaya message reply <id>
himalaya message forward <id>
```

Use MML for attachments and rich messages; read `references/message-composition.md` first.

## Organize

```bash
himalaya message copy <id> --to <folder>
himalaya message move <id> --to <folder>
himalaya message delete <id>
himalaya flag add <id> --flag seen
himalaya flag remove <id> --flag seen
```

## Notes

- Use `--account` when multiple accounts exist.
- Quote exact message IDs in summaries.
