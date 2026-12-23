---
name: discord-clawd
name_ar: "Discord Clawd"
name_zh: "Discord 代理对话"
description_ar: "استخدمها للتحدث إلى وكيل/جلسة OpenClaw المدعومة بـ Discord؛ وليس لبحث الأرشيف."
description: Use to talk to the Discord-backed OpenClaw agent/session; not for archive search.
description_zh: "与 Discord 后端的 OpenClaw 智能体会话对话或经该路由发消息；查历史和搜索请用 discrawl。需要和 Discord 侧的智能体交互时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Ask the Discord agent about the release"
  - "Reply to that thread through Discord"
examples_zh:
  - "问一下 Discord 上的智能体发布情况"
  - "通过 Discord 回复那条消息"
examples_ar:
  - "اسأل وكيل Discord عن الإصدار"
  - "ردّ على ذلك الموضوع عبر Discord"
author: OpenClaw
version: 1.0.0
tags:
  - discord
  - clawd
  - development
  - openclaw
license: MIT
---

# Discord Clawd

Use this when the task is to talk with the Discord-backed agent/session, ask it a question, or post through that route.

For Discord archive/history/search, use `$discrawl` instead.

## Transport

Use the installed [OpenClaw relay skill](https://github.com/steipete/agent-scripts/tree/main/skills/openclaw-relay).
Read its instructions and resolve its physical skill directory. Set
`relay_script` below to that directory's `scripts/openclaw_relay.py`; report a
missing installation instead of guessing a checkout path. Keep the selected
OpenClaw checkout as the shell cwd for the default local transport. The relay's
instructions own remote transport and target configuration.

```bash
relay_script="/path/to/installed/openclaw-relay/scripts/openclaw_relay.py"
python3 "$relay_script" targets
python3 "$relay_script" resolve --target maintainers
```

If the target alias exists, prefer a private ask first:

```bash
python3 "$relay_script" ask \
  --target maintainers \
  --message "Reply with exactly OK."
```

Use `publish` when the session should decide whether to post. Use `force-send` only when the user explicitly wants a message posted.

## Guardrails

- Resolve the target before sending real content.
- Report the target and delivery mode used.
- Do not use this for local Discord archive queries.
- Do not expose gateway tokens or session secrets.
