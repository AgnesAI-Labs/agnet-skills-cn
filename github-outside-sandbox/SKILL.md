---
name: "github-outside-sandbox"
name_zh: "《GitHub》沙箱外执行"
description: "Run Git and GitHub CLI commands on the host when sandboxing blocks Keychain auth, network access, or .git writes. Use for gh auth, repo/PR operations, index.lock, or permission errors; covers execution context only."
description_zh: "当沙箱阻止 Keychain 认证、网络访问或 .git 写入时，在宿主机上运行 Git 和 GitHub CLI 命令。适用于 gh auth、repo/PR 操作、index.lock 或权限报错；仅涉及执行上下文。"
author: "davidondrej"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "github"
  - "outside"
  - "sandbox"
  - "development"
examples:
  - "Use github outside sandbox for this task"
  - "Help me apply github outside sandbox to my current project"
examples_zh:
  - "使用GitHub 外面沙箱处理此任务"
  - "帮助我将GitHub 外面沙箱应用到当前项目中"
---

# GitHub Outside Sandbox

1. Start normally. Escalate only the blocked command and only within the user's authorization.
2. If sandboxed `gh auth status` fails, rerun it outside the sandbox before claiming authentication is broken. Never expose or copy tokens.
3. Run GitHub CLI network operations outside the sandbox when required: `gh repo ...`, `gh pr ...`, and related `gh` commands.
4. Run Git writes outside the sandbox when `.git` is outside writable roots or errors mention `index.lock` or `Operation not permitted`: `git add`, `git commit`, and `git push`.
5. Use the harness's official host-execution mechanism. In Codex, set `sandbox_permissions: "require_escalated"`, give a concrete `justification`, and use only a narrow safe `prefix_rule` when appropriate.
6. Never use shell wrappers, credential copying, or broad approval prefixes to bypass the sandbox.
7. Verify from the host context with `git status -sb`, `git remote -v`, and the relevant `gh ... view` command. Ask the user to authenticate only if the host-context check also fails.
