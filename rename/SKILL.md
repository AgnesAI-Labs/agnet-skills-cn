---
name: "rename"
name_zh: "会话重命名"
description: "Manually-invoked skill that renames the current thread or session to 2-5 lowercase descriptive words. Use when the user says \"rename\", \"rename this\", \"rename thread\", or \"rename session\"."
description_zh: "手动调用的技能：把当前 thread 或会话重命名为 2-5 个描述性小写单词。适用于用户说 “rename”、“rename this”、“rename thread” 或 “rename session” 时。"
author: "davidondrej"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "rename"
  - "development"
examples:
  - "Use rename for this task"
  - "Help me apply rename to my current project"
examples_zh:
  - "使用重命名处理此任务"
  - "帮助我将重命名应用到当前项目中"
---

Rename this thread now. Pick a name for the main thing happening here: 2-5 clear lowercase words. Don't overthink it.

## Do it in one command

```bash
room-cli thread update --self --title "your new name"
```

- Run exactly this. No `--help`, no searching, no `--json`, no pipes.
- If `room-cli` is missing (not in Cloudroom), say so in one line. Don't hunt for another way.
- Reply with one line: the new name.
