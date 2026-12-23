---
name: xurl
name_ar: "أداة xurl لـ X API"
name_zh: "xurl X 命令行"
description_ar: "أداة xurl CLI للمنشورات والردود والقراءة/البحث على X مع المصادقة، والرسائل المباشرة، ورفع الوسائط، والمتابعين، وحالة المصادقة، أو استدعاءات v2 API الخام."
description: xurl CLI for authenticated X posts, replies, reads/search, DMs, media upload, followers, auth status, or raw v2 API calls.
description_zh: "xurl CLI 操作 X：认证发推、回复、读取搜索、私信、媒体上传、粉丝管理与原始 v2 API 调用；快捷命令返回 JSON，令牌存于 ~/.xurl（用 auth status 查状态而非读文件）。要用命令行操作 X 时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Post a tweet via xurl"
  - "Check the auth status first"
examples_zh:
  - "用 xurl 发一条推文"
  - "先查一下登录状态"
examples_ar:
  - "انشر تغريدة عبر xurl"
  - "تحقق من حالة المصادقة أولًا"
author: OpenClaw
version: 1.0.0
tags:
  - xurl
  - development
  - openclaw
license: MIT
---

# xurl

Use `xurl` for X API work. Shortcut commands return JSON; raw mode works for any v2 endpoint.

## Auth

- `~/.xurl` holds tokens; check auth with `xurl auth status` instead of reading it.
- Have the operator enter credentials in the local CLI prompt, not chat, captured tool input, or shell arguments.
- `--verbose` prints auth headers into tool output.

## Common shortcuts

```bash
xurl post "Hello world!"
xurl reply POST_ID "Nice."
xurl quote POST_ID "My take"
xurl delete POST_ID
xurl read POST_ID
xurl search "query" -n 20
xurl whoami
xurl user @handle
xurl timeline -n 20
xurl mentions -n 10
xurl like POST_ID
xurl unlike POST_ID
xurl repost POST_ID
xurl unrepost POST_ID
xurl bookmark POST_ID
xurl unbookmark POST_ID
xurl followers -n 20
xurl following -n 20
xurl follow @handle
xurl unfollow @handle
xurl block @handle
xurl unblock @handle
xurl mute @handle
xurl unmute @handle
xurl dm @handle "message"
xurl dms -n 10
```

`POST_ID` can be a full `https://x.com/<user>/status/<id>` URL.

## Media

```bash
xurl media upload image.jpg
xurl media upload clip.mp4
xurl media status MEDIA_ID
xurl post "caption" --media-id MEDIA_ID
```

For video, wait for successful processing before posting. Stop and report a failed status or timeout instead of posting an unready upload.

## Auth/app management

```bash
xurl auth status
xurl auth apps list
xurl auth default
xurl auth default APP_NAME USERNAME
xurl auth apps remove APP_NAME
```

Per request:

```bash
xurl --app APP_NAME /2/users/me
xurl --auth oauth2 /2/users/me
```

## Raw API

```bash
xurl /2/users/me
xurl -X POST /2/tweets -d '{"text":"Hello world!"}'
xurl '/2/tweets/search/recent?query=openclaw&max_results=10'
```

Use raw mode when shortcuts do not cover the endpoint. Keep payloads in temp files for complex JSON.

## Output and errors

- JSON stdout on success.
- Non-zero exit on API/auth/network errors.
- 401/403: auth, scope, or app mismatch; check `xurl auth status`.
- 429: rate limited; back off.
- Media upload failures: check file type/size and media processing status.
