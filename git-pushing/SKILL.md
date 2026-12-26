---
name: "git-pushing"
name_zh: "Git 推"
description: "Stage, commit, and push git changes with conventional commit messages. Use when user wants to commit and push changes, mentions pushing to remote, or asks to save and push their work. Also activates when user says \"push changes\", \"commit and push\", \"push this\", \"push to github\", or similar git workflow requests."
description_zh: "使用传统的提交消息暂存、提交和推送 git 更改。当用户想要提交并推送更改、提到推送到远程或要求保存并推送其工作时使用。当用户说“推送更改”、“提交并推送”、“推送此”、“推送到 github”或类似的 git 工作流程请求时也会激活。"
author: "davila7"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "git"
  - "pushing"
  - "development"
examples:
  - "Use git pushing for this task"
  - "Help me apply git pushing to my current project"
examples_zh:
  - "使用Git 推处理此任务"
  - "帮助我将Git 推应用到当前项目中"
---

# Git Push Workflow

Stage all changes, create a conventional commit, and push to the remote branch.

## When to Use

Automatically activate when the user:

- Explicitly asks to push changes ("push this", "commit and push")
- Mentions saving work to remote ("save to github", "push to remote")
- Completes a feature and wants to share it
- Says phrases like "let's push this up" or "commit these changes"

## Workflow

**ALWAYS use the script** - do NOT use manual git commands:

```bash
bash skills/git-pushing/scripts/smart_commit.sh
```

With custom message:

```bash
bash skills/git-pushing/scripts/smart_commit.sh "feat: add feature"
```

Script handles: staging, conventional commit message, Claude footer, push with -u flag.
