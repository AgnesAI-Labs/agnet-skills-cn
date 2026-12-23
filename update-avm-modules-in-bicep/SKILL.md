---
name: update-avm-modules-in-bicep
name_ar: "تحديث وحدات AVM في Bicep"
name_zh: "Bicep AVM 升级"
description_ar: "حدّث Azure Verified Modules (AVM) إلى أحدث الإصدارات في ملفات Bicep."
description: Update Azure Verified Modules (AVM) to latest versions in Bicep files.
description_zh: "把 Bicep 文件中的 Azure Verified Modules（AVM）更新到最新版本，仅限非破坏性变更，输出最终表格与摘要。要升级 AVM 模块版本时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Update the AVM modules in this Bicep file"
  - "Bump our AVM references to latest"
examples_zh:
  - "更新这个 Bicep 文件里的 AVM 模块"
  - "把我们引用的 AVM 升到最新版"
examples_ar:
  - "حدّث وحدات AVM في ملف Bicep هذا"
  - "ارفع مراجع AVM لدينا إلى الأحدث"
author: GitHub
version: 1.0.0
tags:
  - update
  - avm
  - modules
  - in
  - bicep
license: MIT
---

# Update Azure Verified Modules in Bicep Files

Update Bicep file `${file}` to use latest Azure Verified Module (AVM) versions. Limit progress updates to non-breaking changes. Don't output information other than the final output table and summary.

## Process

1. **Scan**: Extract AVM modules and current versions from `${file}`
1. **Identify**: List all unique AVM modules used by matching `avm/res/{service}/{resource}` using `#search` tool
1. **Check**: Use `#fetch` tool to get latest version of each AVM module from MCR: `https://mcr.microsoft.com/v2/bicep/avm/res/{service}/{resource}/tags/list`
1. **Compare**: Parse semantic versions to identify AVM modules needing update
1. **Review**: For breaking changes, use `#fetch` tool to get docs from: `https://github.com/Azure/bicep-registry-modules/tree/main/avm/res/{service}/{resource}`
1. **Update**: Apply version updates and parameter changes using `#editFiles` tool
1. **Validate**: Run `bicep lint` and `bicep build` using `#runCommands` tool to ensure compliance.
1. **Output**: Summarize changes in a table format with summary of updates below.

## Tool Usage

Always use tools `#search`, `#searchResults`,`#fetch`, `#editFiles`, `#runCommands`, `#todos` if available. Avoid writing code to perform tasks.

## Breaking Change Policy

⚠️ **PAUSE for approval** if updates involve:

- Incompatible parameter changes
- Security/compliance modifications
- Behavioral changes

## Output Format

Only display results in table with icons:

```markdown
| Module | Current | Latest | Status | Action | Docs |
|--------|---------|--------|--------|--------|------|
| avm/res/compute/vm | 0.1.0 | 0.2.0 | 🔄 | Updated | [📖](link) |
| avm/res/storage/account | 0.3.0 | 0.3.0 | ✅ | Current | [📖](link) |

### Summary of Updates

Describe updates made, any manual reviews needed or issues encountered.
```

## Icons

- 🔄 Updated
- ✅ Current
- ⚠️ Manual review required
- ❌ Failed
- 📖 Documentation

## Requirements

- Use MCR tags API only for version discovery
- Parse JSON tags array and sort by semantic versioning
- Maintain Bicep file validity and linting compliance
