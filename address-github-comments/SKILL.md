---
name: "address-github-comments"
name_zh: "处理 GitHub 评论"
description: "Use when you need to address review or issue comments on an open GitHub Pull Request using the gh CLI."
description_zh: "当你需要用 gh CLI 处理开放的 GitHub Pull Request 上的 review 评论或 issue 评论时使用。"
author: "davila7"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "address"
  - "github"
  - "comments"
  - "development"
examples:
  - "Use address github comments for this task"
  - "Help me apply address github comments to my current project"
examples_zh:
  - "使用地址 GitHub Comments处理此任务"
  - "帮助我将地址 GitHub Comments应用到当前项目中"
---

# Address GitHub Comments

## Overview

Efficiently address PR review comments or issue feedback using the GitHub CLI (`gh`). This skill ensures all feedback is addressed systematically.

## Prerequisites

Ensure `gh` is authenticated.

```bash
gh auth status
```

If not logged in, run `gh auth login`.

## Workflow

### 1. Inspect Comments

Fetch the comments for the current branch's PR.

```bash
gh pr view --comments
```

Or use a custom script if available to list threads.

### 2. Categorize and Plan

- List the comments and review threads.
- Propose a fix for each.
- **Wait for user confirmation** on which comments to address first if there are many.

### 3. Apply Fixes

Apply the code changes for the selected comments.

### 4. Respond to Comments

Once fixed, respond to the threads as resolved.

```bash
gh pr comment <PR_NUMBER> --body "Addressed in latest commit."
```

## Common Mistakes

- **Applying fixes without understanding context**: Always read the surrounding code of a comment.
- **Not verifying auth**: Check `gh auth status` before starting.
