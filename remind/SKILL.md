---
name: "remind"
name_zh: "回复精简提醒"
description: "Rewrite the last response simpler and shorter in plain English, prefixed with a 3-5 sentence TLDR of the conversation so far. Manual-only, invoked as /remind."
description_zh: "用更简单、更短的平实英文重写上一条回复，并在开头附上对迄今对话的 3-5 句 TLDR。仅限手动使用，通过 /remind 调用。"
author: "davidondrej"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "remind"
  - "development"
examples:
  - "Use remind for this task"
  - "Help me apply remind to my current project"
examples_zh:
  - "使用提醒处理此任务"
  - "帮助我将提醒应用到当前项目中"
---

Rewrite your last response to make it simpler, shorter, and wrritten in Plain English.

Also, start with a short one-paragraph summary in plain English of the topic/problem of this conversation, just give me the 80/20 of the most important context (what we are doing, why we are doing it, what we already did, and what's next)

But make this paragraph very clear & easy to understand, literally 3-5 sentences max. THE PARAGRAPH SHOULD BE VERY CONCISE.

MAKE SURE to always repeat the very first user prompt in this conversation, reminding the user of the very first user message in this chat, so they are aware how the entire converastion started.

Below the "tldr" paragraph, output your previous response, but make the whole thing simpler and shorter than before, formatted in nice readable markdown. be concise.
