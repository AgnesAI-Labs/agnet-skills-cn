---
name: feishu-drive
name_zh: "飞书云盘"
description: Feishu cloud-storage and comment workflows. Activate when the user mentions cloud space, folders, Drive files, or document comments.
description_zh: "飞书云空间与评论工作流：提到云空间、文件夹、Drive 文件或文档评论时激活，从链接取 folder_token 后走 feishu_drive 工具管理文件与评论。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Upload this file to our Feishu folder"
  - "List the files in the project space"
examples_zh:
  - "把这份文件传到我们的飞书文件夹"
  - "列出项目空间里的文件"
author: OpenClaw
version: 1.0.0
tags:
  - feishu
  - drive
  - development
  - openclaw
source_url: "https://github.com/openclaw/openclaw/tree/1ffe80364b43173ea063d06a6c01a797251c15f9/extensions/feishu/skills/feishu-drive"
license: MIT
---

# Feishu Drive

Use the single `feishu_drive` tool and its current action schema.

From `https://example.feishu.cn/drive/folder/ABC123`, use `ABC123` as `folder_token`.

## Files and folders

- Start from a folder shared with the bot. Bot credentials normally have no usable personal root folder.
- For paginated folder listings, keep the same `folder_token` and pass the returned `page_token` until no continuation token remains.
- Use `info` with the exact file token and type returned by Drive or wiki discovery.
- Resolve the exact source and destination before moving or deleting. Confirm destructive deletes when the user's intent or target is unclear.
- Create subfolders inside a shared folder; creating at the account root normally fails for bots.

## Comments

- Use `list_comments`, then `list_comment_replies` with the exact `comment_id` to inspect a discussion.
- Use `add_comment` for a document-level comment. Include `block_id` only when the user wants a comment on one known Docx block.
- Use `reply_comment` for an existing comment thread.
- Preserve the file type and pagination fields returned by the tool. The schema is authoritative for which file types each comment action accepts.

Only expose or forward file and comment contents needed for the user's request; shared Drive data may be private.
