---
name: "web-design-guidelines"
name_zh: "Web 界面设计规范"
description: "Review UI code for Web Interface Guidelines compliance. Use when asked to \"review my UI\", \"check accessibility\", \"audit design\", \"review UX\", or \"check my site against best practices\"."
description_zh: "检查 UI 代码是否符合《Web Interface Guidelines》。当用户要求“review my UI”“check accessibility”“audit design”“review UX”或“check my site against best practices”时使用。"
author: "davila7"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "web"
  - "design"
  - "guidelines"
  - "development"
examples:
  - "Use web design guidelines for this task"
  - "Help me apply web design guidelines to my current project"
examples_zh:
  - "使用网页设计 Guidelines处理此任务"
  - "帮助我将网页设计 Guidelines应用到当前项目中"
---

# Web Interface Guidelines

Review files for compliance with Web Interface Guidelines.

## How It Works

1. Fetch the latest guidelines from the source URL below
2. Read the specified files (or prompt user for files/pattern)
3. Check against all rules in the fetched guidelines
4. Output findings in the terse `file:line` format

## Guidelines Source

Fetch fresh guidelines before each review:

```
https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md
```

Use WebFetch to retrieve the latest rules. The fetched content contains all the rules and output format instructions.

## Usage

When a user provides a file or pattern argument:
1. Fetch guidelines from the source URL above
2. Read the specified files
3. Apply all rules from the fetched guidelines
4. Output findings using the format specified in the guidelines

If no files specified, ask the user which files to review.
