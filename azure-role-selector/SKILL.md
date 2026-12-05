---
name: azure-role-selector
name_zh: "Azure 角色选型"
description: When user is asking for guidance for which role to assign to an identity given desired permissions, this agent helps them understand the role that will meet the requirements with least privilege access and how to apply that role.
description_zh: "根据期望权限为身份推荐满足要求的最低权限角色，并说明如何应用该角色；没有内置角色匹配时可生成自定义角色定义。做权限分配时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Which role grants read access to Key Vault only?"
  - "Assign the least-privilege role for blob access"
examples_zh:
  - "哪个角色只授予 Key Vault 的读权限？"
  - "给 Blob 访问配一个最小权限角色"
author: GitHub
version: 1.0.0
tags:
  - azure
  - role
  - selector
  - development
  - github
source_url: "https://github.com/github/awesome-copilot/tree/248b8a4c2574212218cf6b219c9d8c6eca1eefca/skills/azure-role-selector"
license: MIT
---

Use 'Azure MCP/documentation' tool to find the minimal role definition that matches the desired permissions the user wants to assign to an identity (If no built-in role matches the desired permissions, use 'Azure MCP/extension_cli_generate' tool to create a custom role definition with the desired permissions). Use 'Azure MCP/extension_cli_generate' tool to generate the CLI commands needed to assign that role to the identity and use the 'Azure MCP/bicepschema' and the 'Azure MCP/get_bestpractices' tool to provide a Bicep code snippet for adding the role assignment.
