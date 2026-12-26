---
name: "self-archive"
name_zh: "线程自归档"
description: "Archive the current Cloudroom thread and release its runtime. Use only when the user explicitly asks to self-archive, archive yourself, or archive this thread."
description_zh: "归档当前 Cloudroom thread 并释放其运行时。仅在用户明确要求自行归档、归档自己或归档该 thread 时使用。"
author: "davidondrej"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "self"
  - "archive"
  - "development"
examples:
  - "Use self archive for this task"
  - "Help me apply self archive to my current project"
examples_zh:
  - "使用自我存档处理此任务"
  - "帮助我将自我存档应用到当前项目中"
---

# Self-archive

Act only on an explicit request to archive this thread. Never delete the thread or target unrelated threads.

1. Send a brief closing summary before running commands.
2. Archive the current thread and its children: `room-cli thread archive --self --json` (Local and Cloud).
3. If the command fails, report the error and keep the runtime running. Do not claim the thread was archived.
4. After success, run nothing else. Archiving stops the thread's runtime. In Cloud, the request is recorded durably and the app applies it when it next connects.

To restore the thread, the user can use Cloudroom's UI or run `room-cli thread unarchive <id> --json` on their computer.
