---
name: "install-app"
name_zh: "应用本地安装"
description: "Set up a customizable source checkout and launcher. Use when someone asks for their own version of an app, such as a custom Excalidraw, or wants to open an installed app."
description_zh: "配置一套可定制的源码检出与启动器。适用于有人想要自己版本的应用（例如定制化的 Excalidraw），或想打开已安装的应用时。"
author: "BuilderIO"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "install"
  - "app"
  - "development"
examples:
  - "Use install app for this task"
  - "Help me apply install app to my current project"
examples_zh:
  - "使用安装应用处理此任务"
  - "帮助我将安装应用应用到当前项目中"
---

Use Node 24 or newer and Git. Confirm the intended upstream and apps directory. Reuse a checkout the user already identified. Never replace an existing folder or write into a Desktop profile.

1. For a new macOS install, run `npx an-mod install excalidraw --dock --json`, substituting the requested slug. Omit `--dock` elsewhere. For a GitHub project use `owner/repo@ref`. Use `--dir <apps-home>` consistently for a custom home. The default is `~/.agent-native/apps`.
2. Read the returned root, base, setup and launch command. Use `--desktop-base` only when the user wants the pinned Desktop source recipe, for example for Code window. Check the repository and package scripts before running code. Use `--no-setup` to inspect first. If setup is incomplete, run only the authorized project setup in that root.
3. Run `npx an-mod open excalidraw --json`. A PID means the process started. Verify the app opens and a real action works before reporting success. If the app lacks a launch command, inspect its README and report what remains.
4. On macOS verify `~/Applications/Excalidraw Custom.app` with `plutil -lint` on Contents/Info.plist and open the bundle when testing the shortcut. It is ready to drag to the Dock. Do not change Dock preferences. Use `shortcut add` or `shortcut remove` with the same app ID to manage the bundle.

Report the checkout path, launch command and verification. Use find-mods for customization.
