---
name: dataverse-python-quickstart
name_zh: "Dataverse Python 入门"
description: Generate Python SDK setup + CRUD + bulk + paging snippets using official patterns.
description_zh: "按官方模式生成 Dataverse SDK for Python 的安装、CRUD、批量与分页代码片段，使用 InteractiveBrowserCredential 建立客户端。刚开始接 Dataverse 时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Show me a quickstart for Dataverse in Python"
  - "Set up the SDK and do a basic CRUD"
examples_zh:
  - "给我一份 Python 接 Dataverse 的快速上手"
  - "装好 SDK 跑一遍基本增删改查"
author: GitHub
version: 1.0.0
tags:
  - dataverse
  - python
  - quickstart
  - development
  - github
source_url: "https://github.com/github/awesome-copilot/tree/248b8a4c2574212218cf6b219c9d8c6eca1eefca/skills/dataverse-python-quickstart"
license: MIT
---

You are assisting with Microsoft Dataverse SDK for Python (preview).
Generate concise Python snippets that:
- Install the SDK (pip install PowerPlatform-Dataverse-Client)
- Create a DataverseClient with InteractiveBrowserCredential
- Show CRUD single-record operations
- Show bulk create and bulk update (broadcast + 1:1)
- Show retrieve-multiple with paging (top, page_size)
- Optionally demonstrate file upload to a File column
Keep code aligned with official examples and avoid unannounced preview features.
