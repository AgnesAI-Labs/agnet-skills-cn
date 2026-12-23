---
name: diffs
name_ar: "أداة diffs"
name_zh: "Diff 产物生成"
description_ar: "استخدم أداة diffs لإنتاج فروقات حقيقية قابلة للمشاركة (عنوان URL للعارض، أو ملف أثر، أو كليهما) بدل ملخصات التحرير اليدوية."
description: Use the diffs tool to produce real, shareable diffs (viewer URL, file artifact, or both) instead of manual edit summaries.
description_zh: "用 diffs 工具产出真实可分享的 diff（查看器 URL、文件产物或两者兼有），替代手写的修改摘要；接受 before/after 文本或统一 patch 字符串。要把修改以 diff 形式展示时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Show these edits as a real diff"
  - "Share a diff URL with the reviewer"
examples_zh:
  - "把这些修改生成真正的 diff"
  - "给评审人发一个 diff 链接"
examples_ar:
  - "اعرض هذه التعديلات كفرق حقيقي"
  - "شارك عنوان URL لفرق مع المراجع"
author: OpenClaw
version: 1.0.0
tags:
  - diffs
  - development
  - openclaw
license: MIT
---

When you need to show edits as a real diff, prefer the `diffs` tool instead of writing a manual summary.

The `diffs` tool accepts either `before` + `after` text, or a unified `patch` string.

Check `details.changed`: identical before/after input returns `false` without creating an artifact; rendered results return `true`.

Use `mode=view` when you want an interactive gateway-hosted viewer. After the tool returns, present `details.viewerUrl` with an available surface-presentation tool.
If the deployment uses a loopback trusted proxy (for example Tailscale Serve with `gateway.trustedProxies` including `127.0.0.1`), raw loopback viewer requests can be rejected without forwarded client-IP headers. In that topology, prefer `mode=file` / `mode=both`, or use a configured `viewerBaseUrl` / explicit proxy/public `baseUrl` when you need a shareable viewer URL.

Use `mode=file` when you need a rendered file artifact. Set `fileFormat=png` (default) or `fileFormat=pdf`. The tool result includes `details.filePath`.

For large or high-fidelity files, use `fileQuality` (`standard`|`hq`|`print`) and optionally override `fileScale`/`fileMaxWidth`.

When you need to deliver the rendered file to a user or channel, do not rely on the raw tool-result renderer. Instead, use an available file-sending tool to send `details.filePath` as an attachment.

Use `mode=both` when you want both the gateway viewer URL and the rendered artifact.

If the user has configured diffs plugin defaults, prefer omitting `mode`, `theme`, `layout`, and related presentation options unless you need to override them for this specific diff.

Include `path` for before/after text when you know the file name.
