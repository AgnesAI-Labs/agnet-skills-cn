---
name: vscode-ext-commands
name_zh: "VS Code 命令规范"
description: Guidelines for contributing commands in VS Code extensions. Indicates naming convention, visibility, localization and other relevant attributes, following VS Code extension development guidelines, libraries and good practices
description_zh: "为 VS Code 扩展贡献命令的规范指南：命名约定、可见性、本地化与相关属性，遵循 VS Code 扩展开发指引。给扩展加命令时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Add a command to our extension properly"
  - "Review the command naming conventions"
examples_zh:
  - "给我们的扩展规范地加一个命令"
  - "核对一下命令命名约定"
author: GitHub
version: 1.0.0
tags:
  - vscode
  - ext
  - commands
  - development
  - github
source_url: "https://github.com/github/awesome-copilot/tree/248b8a4c2574212218cf6b219c9d8c6eca1eefca/skills/vscode-ext-commands"
license: MIT
---

# VS Code extension command contribution

This skill helps you to contribute commands in VS Code extensions

## When to use this skill

Use this skill when you need to:
- Add or update commands to your VS Code extension

# Instructions

VS Code commands must always define a `title`, independent of its category, visibility or location. We use a few patterns for each "kind" of command, with some characteristics, described below:

* Regular commands: By default, all commands should be accessible in the Command Palette, must define a `category`, and don't need an `icon`, unless the command will be used in the Side Bar.

* Side Bar commands: Its name follows a special pattern, starting with underscore (`_`) and suffixed with `#sideBar`, like `_extensionId.someCommand#sideBar` for instance. Must define an `icon`, and may or may not have some rule for `enablement`. Side Bar exclusive commands should not be visible in the Command Palette. Contributing it to the `view/title` or `view/item/context`, we must inform _order/position_ that it will be displayed, and we can use terms "relative to other command/button" in order to you identify the correct `group` to be used. Also, it's a good practice to define the condition (`when`) for the new command is visible.
