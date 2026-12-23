---
name: gh-attach
name_ar: "إرفاق ملفات GitHub"
name_zh: "GitHub 附件上传"
description_ar: "يرفع ملفًا محليًا (لقطة شاشة أو صورة أو PDF أو zip أو فيديو) إلى GitHub user-attachments، وينزّل GitHub user-attachments، ويدمج الملفات المحلية في طلب سحب أو قضية أو تعليق. يُستخدم عند الطلب «إرفاق لقطة شاشة بطلب السحب»، «إضافة صورة إلى القضية»، «تضمين لقطات قبل/بعد»، «إرفاق هذا الملف»، أو «تنزيل مرفق GitHub هذا». مدعوم بـ `gh-attach`."
description: "Uploads a local file (screenshot, image, PDF, zip, video) to GitHub user-attachments, downloads GitHub user-attachments, and embeds local files in a PR, issue, or comment. Use when asked to \"attach a screenshot to the PR\", \"add an image to the issue\", \"embed before/after screenshots\", \"attach this file\", or \"download this GitHub attachment\". Powered by `gh-attach`."
description_zh: "把本地文件（截图、图片、PDF、zip、视频）上传到 GitHub user-attachments 并嵌入 PR、issue 或评论，也可下载 GitHub 附件；无公开 API，走内部端点，私有仓库上传的 URL 继承仓库可见性。要往 PR 里贴截图时使用。"
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
examples:
  - "Attach this screenshot to the PR"
  - "Embed before/after images in the issue"
examples_zh:
  - "把这张截图挂到 PR 上"
  - "在 issue 里贴上前后对比图"
examples_ar:
  - "أرفق لقطة الشاشة هذه بطلب السحب"
  - "ضمّن صور قبل/بعد في القضية"
author: GitHub
version: 1.0.0
tags:
  - gh
  - attach
  - content
  - github
license: MIT
---

# gh-attach

`gh attach` uploads a file to GitHub's internal user-attachments endpoint (no public API exists) and prints the URL, which GitHub auto-renders (image/video/file) wherever it's pasted. The URL inherits the repo's visibility, so private-repo uploads stay private.

## Prerequisites

```sh
gh extension list | grep -q 'gh attach' || gh extension install sudosubin/gh-attach
```

Uploads use a GitHub browser session cookie, not the `gh` token. By default, `gh` must be authenticated so `gh-attach` can select the matching browser account. If the wrong account is selected, add `--browser <name> --profile <name>`. For headless use, set `GH_ATTACH_SESSION_TOKEN` to the bare `user_session` cookie value. Treat it as a full account credential.

## Steps

**1. Upload**: Use an absolute quoted path. `-R` is optional inside a repository. For GHES, use `-R host/owner/repo`. The command prints the URL on one line. GitHub auto-renders it (image/video/file), so use it as-is:

```sh
URL=$(gh attach "$FILE" -R <owner>/<repo>)
```

**2. Embed** (always `--body-file -`, e.g. `gh pr comment/edit`, `gh issue comment/edit`):

```sh
printf '## Screenshots\n\n%s\n' "$URL" | gh pr comment <pr> -R <owner>/<repo> --body-file -
```

**3. Download**: Specify the destination explicitly. Private attachments use the active `gh` token, with browser cookies as an authorization fallback:

```sh
gh attach download "$URL" -O "$FILE"
```

## Notes

- Private repo: URL renders only for authorized viewers. An anonymous fetch is expected to return 404 or 403.
- Sizing: embed `<img width="800" src="$URL">` instead of the bare URL.
- GitHub Cloud and GHES decide which file extensions and content types they accept.
