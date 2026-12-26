---
name: "find-mods"
name_zh: "查找 Mods"
description: "Search the Agent-Native Store and inspect source compatibility. Use when someone asks whether a mod exists, which mods fit an app, or what a mod changes."
description_zh: "搜索 Agent-Native Store 并检查源兼容性。当有人询问某个 mod 是否存在、哪些 mod 适合某个应用程序或某个 mod 更改了哪些内容时使用。"
author: "BuilderIO"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "find"
  - "mods"
  - "development"
examples:
  - "Use find mods for this task"
  - "Help me apply find mods to my current project"
examples_zh:
  - "使用查找 Mods处理此任务"
  - "帮助我将查找 Mods应用到当前项目中"
---

Run `npx an-mod find "code window" --repo excalidraw --json` with the user's search and target. Omit the query to browse. A path can identify a checkout. Report when discovery used a cached or bundled catalog.

Inspect a match with `npx an-mod info excalidraw-code-window --json`. Describe the intent, target, pinned base and Store URL. A Desktop listing without a source package needs its host. Do not suggest installing it with Git. Source availability alone does not prove compatibility.

For a source package, run `npx an-mod add excalidraw-code-window --repo excalidraw --plan --json` if the target exists. Explain drift, files and checks. Code window was compared on the explicit Desktop base, Paste table on plain upstream. Never infer that another mod should be installed. Use apply-mod only when asked to make the change.
