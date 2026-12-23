---
name: blogwatcher
name_ar: "مراقب المدونات"
name_zh: "博客监控"
description_ar: "مراقبة المدونات وتغذيات RSS/Atom للتحديثات باستخدام blogwatcher CLI."
description: Monitor blogs and RSS/Atom feeds for updates using the blogwatcher CLI.
description_zh: "用 blogwatcher CLI 监控博客与 RSS/Atom 订阅源的更新。需要追踪多个博客的最新动态时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Watch this blog for new posts"
  - "List unread updates from my feeds"
examples_zh:
  - "帮我盯一下这个博客的更新"
  - "看看订阅源里有哪些没读的更新"
examples_ar:
  - "راقب هذه المدونة لأجل منشورات جديدة"
  - "اسرد التحديثات غير المقروءة من تغذياتي"
author: OpenClaw
version: 1.0.0
tags:
  - blogwatcher
  - development
  - openclaw
license: MIT
---

# blogwatcher

Track blog and RSS/Atom feed updates with the `blogwatcher` CLI.

Install

- Go: `go install github.com/Hyaxia/blogwatcher/cmd/blogwatcher@latest`

Quick start

- `blogwatcher --help`

Common commands

- Add a blog: `blogwatcher add "My Blog" https://example.com`
- List blogs: `blogwatcher blogs`
- Scan for updates: `blogwatcher scan`
- List articles: `blogwatcher articles`
- Mark an article read: `blogwatcher read 1`
- Mark all articles read: `blogwatcher read-all`
- Remove a blog: `blogwatcher remove "My Blog"`

Example output

```
$ blogwatcher blogs
Tracked blogs (1):

  xkcd
    URL: https://xkcd.com
```

```
$ blogwatcher scan
Scanning 1 blog(s)...

  xkcd
    Source: RSS | Found: 4 | New: 4

Found 4 new article(s) total!
```

Notes

- Use `blogwatcher <command> --help` to discover flags and options.
