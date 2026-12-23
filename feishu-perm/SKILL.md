---
name: feishu-perm
name_ar: "صلاحيات Feishu"
name_zh: "飞书权限管理"
description_ar: "عمليات المتعاونين والصلاحيات في Feishu. فعّلها عندما يطلب المستخدم صراحة فحص أو تغيير المشاركة أو الصلاحيات أو المتعاونين."
description: Feishu collaborator and permission workflows. Activate when the user explicitly asks to inspect or change sharing, permissions, or collaborators.
description_zh: "飞书协作者与权限工作流：明确要求查看或修改分享、权限、协作者时激活；工具默认关闭（会改变用户数据访问），需先启用 channels.feishu.tools.perm。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Who can edit this doc?"
  - "Share the folder with the new teammate"
examples_zh:
  - "看看谁能编辑这篇文档"
  - "把文件夹分享给新同事"
examples_ar:
  - "من يستطيع تحرير هذا المستند؟"
  - "شارك المجلد مع زميل العمل الجديد"
author: OpenClaw
version: 1.0.0
tags:
  - feishu
  - perm
  - development
  - openclaw
license: MIT
---

# Feishu permissions

Use the single `feishu_perm` tool and its current action schema. This tool is disabled by default because it changes access to user data; if it is unavailable, explain that `channels.feishu.tools.perm` must be enabled.

## Workflow

1. Resolve the exact file token and type.
2. Use `list` to inspect current collaborators before changing access.
3. For `add`, resolve the collaborator's exact identifier and choose the least permission that satisfies the request.
4. For `remove`, confirm the exact collaborator and file when the request is ambiguous or broad.
5. Report the resulting permission change without exposing unrelated collaborator data.

Never infer an email, user ID, department, or chat from a display name alone. Follow the current schema for supported member types, token types, and permission levels.
