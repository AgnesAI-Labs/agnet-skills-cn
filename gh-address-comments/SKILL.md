---
name: gh-address-comments
description_ar: "يساعد في معالجة تعليقات المراجعة/القضايا على طلب السحب المفتوح في GitHub للفرع الحالي باستخدام gh CLI؛ يتحقق من مصادقة gh أولًا ويطلب من المستخدم المصادقة إن لم يكن مسجّل الدخول."
name_ar: "معالجة تعليقات GitHub"
description: >-
  Help address review/issue comments on the open GitHub PR for the current
  branch using gh CLI; verify gh auth first and prompt the user to authenticate
  if not logged in.
description_zh: 处理 Pull Request 上的 review 评论
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples_zh:
  - 处理一下这个 PR 上的评审意见
  - 把这条 PR 的评论逐条回复并修改
  - 看看这个 PR 还有哪些评论没处理
examples_ar:
  - "عالج تعليقات المراجعة على طلب السحب هذا"
  - "رُدّ على كل تعليق في طلب السحب هذا وأغلقه"
  - "اعرض التعليقات التي ما زالت مفتوحة"
examples:
  - Address the review comments on this PR
  - Reply to and resolve each comment on this PR
  - Show which comments are still open
author: openai
version: '1.0'
tags:
  - git
  - pr
  - review
---

# PR Comment Handler

Guide to find the open PR for the current branch and address its comments with gh CLI. Run all `gh` commands with elevated network access.

Prereq: ensure `gh` is authenticated (for example, run `gh auth login` once), then run `gh auth status` with escalated permissions (include workflow/repo scopes) so `gh` commands succeed. If sandboxing blocks `gh auth status`, rerun it with `sandbox_permissions=require_escalated`.

## 1) Inspect comments needing attention
- Run scripts/fetch_comments.py which will print out all the comments and review threads on the PR

## 2) Ask the user for clarification
- Number all the review threads and comments and provide a short summary of what would be required to apply a fix for it
- Ask the user which numbered comments should be addressed

## 3) If user chooses comments
- Apply fixes for the selected comments

Notes:
- If gh hits auth/rate issues mid-run, prompt the user to re-authenticate with `gh auth login`, then retry.
