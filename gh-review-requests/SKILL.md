---
name: gh-review-requests
name_ar: "طلبات مراجعة GitHub"
name_zh: "评审请求汇总"
description_ar: "يجلب إشعارات GitHub غير المقروءة لطلبات السحب المفتوحة التي طُلبت فيها المراجعة من فريق محدد أو فتحها عضو من الفريق. يُستخدم عند الطلب «اعثر على طلبات السحب التي أحتاج إلى مراجعتها»، «اعرض طلبات المراجعة الخاصة بي»، «ما الذي يحتاج مراجعتي»، «اجلب طلبات مراجعة GitHub»، أو «تحقق من قائمة انتظار مراجعة الفريق»."
description: "Fetch unread GitHub notifications for open PRs where review is requested from a specified team or opened by a team member. Use when asked to \"find PRs I need to review\", \"show my review requests\", \"what needs my review\", \"fetch GitHub review requests\", or \"check team review queue\"."
description_zh: "拉取指定团队请求评审、或团队成员打开的未合并 PR 的未读 review_requested 通知，汇总出你需要评审的清单。需要 gh CLI 认证与 uv。想查我的评审队列时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "What PRs need my review today?"
  - "Check our team's review queue"
examples_zh:
  - "今天有哪些 PR 等我评审？"
  - "看看我们团队的评审队列"
examples_ar:
  - "ما طلبات السحب التي تحتاج إلى مراجعتي اليوم؟"
  - "تحقق من قائمة انتظار مراجعة فريقنا"
author: Sentry
version: 1.0.0
tags:
  - gh
  - review
  - requests
  - development
  - getsentry
license: Apache-2.0
---

# GitHub Review Requests

Fetch unread `review_requested` notifications for open (unmerged) PRs, filtered by a GitHub team.

**Requires**: GitHub CLI (`gh`) authenticated.

**Requires**: The `uv` CLI for python package management, install guide at https://docs.astral.sh/uv/getting-started/installation/

## Step 1: Identify the Team

If the user has not specified a team, ask:

> Which GitHub team should I filter by? (e.g. `streaming-platform`)

Accept either a team slug (`streaming-platform`) or a display name ("Streaming Platform") — convert to lowercase-hyphenated slug before passing to the script.

## Step 2: Run the Script

```bash
uv run scripts/fetch_review_requests.py --org getsentry --teams <team-slug>
```

To filter by multiple teams, pass a comma-separated list:

```bash
uv run scripts/fetch_review_requests.py --org getsentry --teams <team slugs>
```

### Script output

```json
{
  "total": 3,
  "prs": [
    {
      "notification_id": "12345",
      "title": "feat(kafka): add workflow to restart a broker",
      "url": "https://github.com/getsentry/ops/pull/19144",
      "repo": "getsentry/ops",
      "pr_number": 19144,
      "author": "bmckerry",
      "reasons": ["opened by: bmckerry"]
    }
  ]
}
```

`reasons` will contain one or both of:
- `"review requested from: <Team Name>"` — the team is a requested reviewer
- `"opened by: <login>"` — the PR author is a team member

## Step 3: Present Results

Display results as a markdown table with full URLs:

| # | Title | URL | Reason |
|---|-------|-----|--------|
| 1 | feat(kafka): add workflow to restart a broker | https://github.com/getsentry/ops/pull/19144 | opened by: evanh |

If `total` is 0, say: "No unread review requests found for that team."

## Fallback

If the script fails, run manually:

```bash
gh api notifications --paginate
```

Then for each `review_requested` notification, check:
- `gh api repos/{repo}/pulls/{number}` — skip if `state == "closed"` or `merged_at` is set
- `gh api repos/{repo}/pulls/{number}/requested_reviewers` — check `teams[].name`
- `gh api orgs/{org}/teams/{slug}/members` — check if author is a member
