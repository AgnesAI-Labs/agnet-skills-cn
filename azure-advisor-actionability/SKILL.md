---
name: azure-advisor-actionability
name_ar: "قابلية تنفيذ Azure Advisor"
name_zh: "Advisor 建议修复"
description_ar: "يحصل على تعليمات المعالجة لتوصيات Azure Advisor المحددة. متى: إصلاح توصية محددة، وتوليد أوامر المعالجة. لا يُستخدم لاكتشاف الموارد غير المستخدمة أو الوفورات أو التحقق المسبق من الحذف (استخدم azure-advisor-cost-optimization)."
description: "Get remediation instructions for selected Azure Advisor recommendations. WHEN: fix a selected recommendation, generate remediation commands. DO NOT USE FOR: unused-resource discovery, savings or deletion prevalidation (use azure-advisor-cost-optimization)."
description_zh: "为选定的 Azure Advisor 建议获取修复指引和命令，展示给客户自行执行、未经明确确认不代为执行。需要拿到某条建议的具体修复步骤时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Give me the fix steps for this recommendation"
  - "Generate remediation commands for this finding"
examples_zh:
  - "把这条建议的修复步骤给我"
  - "生成这个发现项的修复命令"
examples_ar:
  - "أعطني خطوات الإصلاح لهذه التوصية"
  - "ولّد أوامر معالجة لهذه النتيجة"
author: Microsoft
version: 1.0.2
tags:
  - azure
  - advisor
  - actionability
  - development
  - microsoft
license: MIT
---

# Azure Advisor Actionability

## Quick reference

Present remediation for the customer to run; never execute without explicit confirmation. Require the `recommendationTypeId` GUID and complete affected `resourceId`; reuse known values, ask for missing values, never guess.

Get `resourceId` from the user or an exact `advisor_recommendation_list` affected-resource record. Ask which resource if ambiguous; never use a recommendation instance ID.

## Workflow

1. Call `advisor_remediation_get` once with only `recommendationTypeId`, never `resourceId`, before generating guidance or substituting values.
2. For `RemediationNotFound`, empty responses, or no usable remediation, state that Advisor remediation is unavailable. Retrieve relevant public Microsoft Learn documentation; ask for the recommendation description if unknown. If none is available, say so; never invent guidance. Report other tool errors without internals, not as empty results.
3. Use only returned remediation or retrieved Learn guidance, including warnings and verification.
4. After retrieval, substitute unambiguous placeholders from the exact affected `resourceId` or confirmed context: subscription, resource group, resource names, full resource ID. Preserve and describe unresolved placeholders.
5. Preserve step order; separate Azure CLI and PowerShell.

For Advisor `guidance`, do not generate commands. For `hybrid` or `executable`, include every manual, decision, and command step. Omit raw JSON and internal labels.

## Final response

Label the source: "Guidance source: Azure Advisor remediation tool" or "Guidance source: publicly available Microsoft Learn documentation" with retrieved `learn.microsoft.com` citations. Never attribute fallback guidance to Advisor or claim execution.
