---
name: azure-search-nav
name_ar: "روابط مدخل Azure عبر البحث"
name_zh: "Azure 门户导航"
description_ar: "ينشئ رابطًا عميقًا في مدخل Azure إلى شفرة/عنصر قائمة محدد للموارد المدعومة Microsoft.ContainerService وMicrosoft.Kubernetes وMicrosoft.Compute باستخدام واجهة البحث الدلالي aks-search-direct-mid. متى: «find where in the Azure portal to do something»، «search the portal for an operation»، «construct a portal link from a search query and a resource»."
description: "Builds an Azure portal deep link to a specific blade/menu item for supported Microsoft.ContainerService, Microsoft.Kubernetes, and Microsoft.Compute resources using the aks-search-direct-mid semantic search API. WHEN: 'find where in the Azure portal to do something', 'search the portal for an operation', 'construct a portal link from a search query and a resource'."
description_zh: "用语义搜索 API 为 Azure 门户特定页签生成深链接，支持 ContainerService、Kubernetes 和 Compute 资源。想知道某个操作在门户里的位置或想分享门户链接时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Find where in the portal to restart a node pool"
  - "Build a portal link for this resource"
examples_zh:
  - "在门户里去哪里重启节点池？"
  - "给这个资源生成一个门户链接"
examples_ar:
  - "ابحث عن موضع إعادة تشغيل مجمع العُقد في المدخل"
  - "أنشئ رابط مدخل لهذا المورد"
author: Microsoft
version: 1.0.1
tags:
  - azure
  - search
  - nav
  - development
  - microsoft
license: MIT
---

# Azure Portal Search Link Builder

## Quick Reference

| Item | Value |
|------|-------|
| Script | [`references/Invoke-PortalSearchNav.ps1`](references/Invoke-PortalSearchNav.ps1) |
| Resource map | [`references/resource-types.json`](references/resource-types.json) |
| Prerequisite | `Az.Accounts` PowerShell module |
| Auth | Interactive Microsoft sign-in (`Connect-AzAccount`), or device-code with `-UseDeviceAuthentication` |

## When to Use This Skill

- User asks to find where in the Azure portal to perform an operation on a supported
  Container Service, Arc-enabled Kubernetes, or Compute resource.
- User wants a portal deep link for a specific blade/menu item.
- User provides a resource URL or ARM resource ID and a natural-language search query.

## Workflow

1. Collect **resource link** (portal URL or bare ARM resource ID) and **search query** from the user.
2. Run `references/Invoke-PortalSearchNav.ps1 -ResourceUrl '<link>' -Query '<query>'`.
3. The script signs in (browser by default; pass `-UseDeviceAuthentication` in headless/CLI
   environments), calls the search API, and prints portal deep links always rooted at
   `https://portal.azure.com`.

See [references/README.md](references/README.md) for full parameter reference and API details.

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| Resource type not enabled | `armProvider` not in `references/resource-types.json` | Confirm the type is in the enabled-provider list |
| 401 from API | Invalid token, or wrong tenant selected | Re-run and select the account with access to the target subscription's tenant |
| Empty results | No matching navigation item for the query | Try a different search term |
| `Az.Accounts` not found | Module not installed | `Install-Module Az.Accounts -Scope CurrentUser` |
| Browser sign-in fails (no window handle) | Headless/CLI environment | Re-run with `-UseDeviceAuthentication` |
