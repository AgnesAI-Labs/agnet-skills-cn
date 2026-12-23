---
name: openclaw-live-updater
name_ar: "محدّث OpenClaw المباشر"
name_zh: "OpenClaw 线上更新"
description_ar: "لـ macOS LaunchAgent فقط: حدّث نسخة OpenClaw main المباشرة والتطبيق، أو أصلح إخفاقات CI المنسوبة إليه، أو شغّل تحقق إصدار دون نشر."
description: "macOS LaunchAgent only: update the canonical live OpenClaw main checkout and app, repair attributable CI failures, or run non-publishing release validation."
description_zh: "仅限 macOS LaunchAgent：更新权威的 live OpenClaw 主检出与应用（agent 只读的部署镜像，保持干净、独立、完整、在 main 上且只 fast-forward），修复可归因的 CI 失败或跑非发布的发布校验。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Update the live OpenClaw checkout"
  - "Repair this CI failure on the live mirror"
examples_zh:
  - "更新一下 live 的 OpenClaw 检出"
  - "修复 live 镜像上这个 CI 失败"
examples_ar:
  - "حدّث نسخة OpenClaw المباشرة"
  - "أصلح إخفاق CI هذا على النسخة المطابقة المباشرة"
author: OpenClaw
version: 1.0.0
tags:
  - openclaw
  - live
  - updater
  - development
license: MIT
---

# OpenClaw Live Updater

Keep one operator-selected canonical live checkout as a read-only-to-the-agent deployment mirror: clean, standalone, full, on `main`, and fast-forwarded only. Make every repair in the controlling Codex project worktree.

## Boundaries

- Report only in the controlling Codex thread. Never send Slack, Discord, email, or other external messages.
- Never release, tag, bump versions, publish npm, create a GitHub Release, rotate credentials, or weaken a gate.
- Escalate only irreversible or materially risky security, privacy, auth, destructive migration/data-loss, protocol-version, credential-rotation, dependency patch/override, or product choices.
- Diagnose ordinary update, runtime, app, CI, test, and release-validation failures; fix them through a focused PR; prove exact head; land with `scripts/pr`.
- Never edit, stash, reset, clean, or create a branch in the live mirror.
- Never use `launchctl submit` or create an ad-hoc KeepAlive job to run updates or Gateway lifecycle commands. A submitted job can relaunch `openclaw gateway restart` after every exit and cause a persistent restart storm, even without a plist.

## Fast Update And Maintenance

Before updating or maintaining the live checkout, Gateway, or app, or accepting
maintenance proof, read [the maintenance procedure](references/maintenance.md) in full.

## Full Release Validation

Before scheduling, running, recovering, or accepting full validation, read
[the full-validation procedure](references/full-validation.md) in full.
For source repairs and PR landing, also read
[the maintenance procedure](references/maintenance.md) in full.

## Failure Discipline

- Recheck live mirror invariants before every mutation and after every fetch.
- Attribute failures from exact SHA, job, logs, and current source. Provider or infrastructure flakes need independent proof before code edits.
- Keep the task branch focused. No `CHANGELOG.md` change.
- Finish with the mirror clean/on `main`, the Codex worktree clean on the expected branch, remote Testbox stopped, and every public GitHub write linked in the controlling thread.
