---
name: discord-user-post
name_ar: "منشور مستخدم Discord"
name_zh: "Discord 用户发帖"
description_ar: "انشر رسالة معتمدة باسم مستخدم Discord المسجّل الدخول عبر تطبيق Discord المكتبي. استخدمها لإعلانات الإصدارات أو منشورات Discord الأخرى التي يكتبها المستخدم مباشرة؛ وليس لإرسال قنوات OpenClaw أو الروبوتات أو webhooks أو المرحّلات أو جلسات الوكلاء أو بحث الأرشيف."
description: Post an approved message as the logged-in Discord user through the Discord desktop app. Use for release announcements or other direct user-authored Discord posts; not for OpenClaw channel sends, bots, webhooks, relays, agent sessions, or archive search.
description_zh: "通过 Discord 桌面应用以已登录用户身份发送已批准的消息：代表用户本人发发布公告等内容；不适用于 OpenClaw 渠道发送、机器人或 webhook。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Post the announcement as me on Discord"
  - "Send my message from the Discord app"
examples_zh:
  - "以我的身份在 Discord 发公告"
  - "从 Discord 客户端把这条消息发出去"
examples_ar:
  - "انشر الإعلان باسمي على Discord"
  - "أرسل رسالتي من تطبيق Discord"
author: OpenClaw
version: 1.0.0
tags:
  - discord
  - user
  - post
  - development
  - openclaw
license: MIT
---

# Discord User Post

Use `$computer-use` to operate `/Applications/Discord.app` in the user's
existing logged-in session. This workflow represents the user directly.

## Prepare

1. Draft the complete final message outside Discord.
2. Confirm the intended server and channel with the user when either is
   ambiguous.
3. Open Discord and navigate to the exact destination without entering the
   message.
4. Verify the visible server name, channel header, and logged-in account.

Do not infer the target from unrelated Discord content. Stop if Discord is not
logged in, the account is wrong, or the exact destination cannot be verified.

## Confirm and Post

Posting is representational communication. Follow the `$computer-use`
confirmation policy even when the user previously asked for an announcement:

1. Show the user the exact final body and verified destination.
2. Request action-time confirmation before typing into Discord.
3. After confirmation, enter the approved body unchanged.
4. Visually inspect the composed message and destination again.
5. Send once.

If the body or destination changes after confirmation, request confirmation
again before sending.

## Verify

- Confirm the message appears once, from the user's account, in the intended
  channel.
- Report the server, channel, and visible send result.
- Do not edit, delete, react, or send a follow-up without the corresponding
  user instruction and confirmation.

## Guardrails

- Never use `openclaw message`, an OpenClaw agent, a Discord bot, webhook, relay,
  or token for this workflow.
- Never expose private Discord content or account details in public output.
- Never send a draft, partial message, duplicate, or unreviewed attachment.
- For Discord archive/history/search, use `$discrawl` instead.
