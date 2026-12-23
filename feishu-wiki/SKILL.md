---
name: feishu-wiki
name_ar: "ويكي Feishu"
name_zh: "飞书知识库"
description_ar: "عمليات تنقل قاعدة المعرفة في Feishu. فعّلها عندما يذكر المستخدم قاعدة معرفة أو ويكي أو رابط ويكي."
description: Feishu knowledge-base navigation workflows. Activate when the user mentions a knowledge base, wiki, or wiki link.
description_zh: "飞书知识库导航工作流：提到知识库、wiki 或 wiki 链接时激活，从链接取 token 后走 feishu_wiki 工具浏览节点树与检索内容。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Find our onboarding guide in the wiki"
  - "Browse the engineering knowledge base"
examples_zh:
  - "在知识库里找一下新人指南"
  - "浏览一下工程知识库的结构"
examples_ar:
  - "اعثر على دليل الإعداد لدينا في الويكي"
  - "تصفّح قاعدة المعرفة الهندسية"
author: OpenClaw
version: 1.0.0
tags:
  - feishu
  - wiki
  - development
  - openclaw
license: MIT
---

# Feishu wiki

Use the single `feishu_wiki` tool and its current action schema.

From `https://example.feishu.cn/wiki/ABC123def`, use `ABC123def` as `token`. Treat every `space_id` as an opaque quoted string, even when it contains only digits.

## Navigate

- Use `spaces` to enumerate accessible knowledge spaces and `nodes` for a space or parent node.
- Continue pagination with the returned `page_token` while `has_more` is true, keeping the same space and parent.
- Search is unavailable. Use `nodes` to browse a known space or parent, or `get` when the user provides a wiki token.
- Use `get` to resolve a wiki token to its `node_token`, `obj_token`, and `obj_type`.

## Create and organize

Wiki creation supports only `docx`, `sheet`, and `bitable`; `docx` is the default. Resolve an exact space and parent before create, move, or rename operations, and confirm ambiguous or destructive reorganizations.

## Wiki content workflow

Wiki navigation is independent of the document tool. When `get` returns a `docx` object, use its `obj_token` as `doc_token` with `feishu_doc` to read or edit the page. Other object types require a currently available tool that supports that type; do not treat them as documents.
