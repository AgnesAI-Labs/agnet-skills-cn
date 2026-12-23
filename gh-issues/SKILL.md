---
name: gh-issues
name_ar: "معالجة قضايا GitHub"
name_zh: "Issue 自动修复"
description_ar: "أتمتة إصلاح القضايا إلى طلبات سحب أو معالجة ملاحظات المراجعة على تلك الطلبات باستخدام عمّال خلفيين."
description: Automate issue-to-PR fixes or address review feedback on those PRs with background workers.
description_zh: "用后台 worker 把 GitHub issue 自动转成修复 PR，或在其 PR 上处理评审意见：优先 gh CLI，高级命令缺字段时才用 gh api。要做 issue 到 PR 的自动化闭环时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Turn this issue into a fix PR"
  - "Address the review comments on that PR"
examples_zh:
  - "把这个 issue 自动修成 PR"
  - "处理那个 PR 上的评审意见"
examples_ar:
  - "حوّل هذه القضية إلى طلب سحب للإصلاح"
  - "عالج تعليقات المراجعة على ذلك الطلب"
author: OpenClaw
version: 1.0.0
tags:
  - gh
  - issues
  - development
  - openclaw
license: MIT
---

# gh-issues

Use for issue-to-PR automation. Prefer `gh` CLI; fall back to `gh api` only when a high-level command lacks the needed field.

## Arguments

- positional `owner/repo`: optional; else infer from `git remote get-url origin`.
- `--label <label>`: filter.
- `--limit <n>`: default 10.
- `--milestone <title>`: filter.
- `--assignee <login|@me>`: filter.
- `--state open|closed|all`: default open.
- `--fork <owner/repo>`: push branches to fork, PR to source.
- `--watch`: poll issues + reviews.
- `--interval <minutes>`: default 5.
- `--dry-run`: list only.
- `--yes`: no confirmation.
- `--reviews-only`: skip issue fixing; handle PR reviews.
- `--cron`: spawn and exit; implies `--yes`.
- `--model <id>`: pass to workers when supported.
- `--notify-channel <id>`: optional final notification target.

## Resolve the repository

```bash
git remote get-url origin
if [ -z "${GH_TOKEN:-}" ]; then
  CONFIG_PATH="${OPENCLAW_CONFIG_PATH:-${OPENCLAW_STATE_DIR:-$HOME/.openclaw}/openclaw.json}"
  GH_TOKEN=$(jq -r '.skills.entries["gh-issues"].apiKey // empty' "$CONFIG_PATH" 2>/dev/null || true)
  if [ -n "$GH_TOKEN" ]; then export GH_TOKEN; fi
fi
gh auth status
gh repo view OWNER/REPO --json nameWithOwner,defaultBranchRef
```

If `gh auth status` fails and `GH_TOKEN` is missing, stop and ask for GitHub auth/config.

Derived:

- `SOURCE_REPO`: issue repo.
- `PUSH_REPO`: fork if set, else source.
- `BASE_BRANCH`: source default branch unless user says otherwise.
- `PUSH_REMOTE`: `fork` in fork mode, else `origin`.

Stop on dirty worktree unless user confirms that workers should ignore uncommitted changes.

In fork mode, do not mutate remotes before confirmation or during `--dry-run`.

Verify auth/read access only:

```bash
gh auth token >/dev/null || test -n "${GH_TOKEN:-}"
gh repo view "$PUSH_REPO" --json nameWithOwner
git ls-remote --exit-code origin HEAD
```

## Select the workflow

- Issue fixes: follow [fix selected issues](references/issue-fixes.md), including candidate selection and confirmation.
- `--reviews-only`: follow [address PR review feedback](references/reviews.md). With `--dry-run`, list matching PRs and stop before starting workers.
- `--watch`: repeat the selected workflow every `--interval` until stopped. In issue-fix mode also process reviews each cycle. Keep the cumulative summary small.

For either workflow, launch up to eight background workers using `coding-agent` launch rules when available. In interactive mode, the parent collects results and sends the requested final summary. With `--cron`, the parent exits after spawning: if `--notify-channel` is set, pass that exact destination to each worker and have it send its own terminal result there once (issue or PR, outcome, and link or failure reason). Do not also send a parent notification for the same result.
