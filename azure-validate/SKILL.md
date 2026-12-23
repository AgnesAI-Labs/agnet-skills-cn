---
name: azure-validate
name_ar: "التحقق من تهيئة Azure"
name_zh: "Azure 部署校验"
description_ar: "تحقق قبل النشر من جاهزية Azure. شغّل فحوصات معمّقة للتهيئة والبنية التحتية (Bicep أو Terraform) وتعيينات أدوار RBAC وصلاحيات managed identity والمتطلبات الأساسية قبل النشر. متى: تحقق من تطبيقي، افحص جاهزية النشر، شغّل فحوصات preflight، تحقق من التهيئة، افحص إن كان جاهزًا للنشر، تحقق من azure.yaml، تحقق من Bicep، اختبر قبل النشر، استكشف أخطاء النشر وأصلحها، تحقق من Azure Functions، تحقق من تطبيق الدوال، تحقق من النشر بدون خادم، تحقق من أدوار RBAC، افحص تعيينات الأدوار، راجع صلاحيات managed identity، تحليل what-if، تحقق من نشر Container Apps."
description: "Pre-deployment validation for Azure readiness. Run deep checks on configuration, infrastructure (Bicep or Terraform), RBAC role assignments, managed identity permissions, and prerequisites before deploying. WHEN: validate my app, check deployment readiness, run preflight checks, verify configuration, check if ready to deploy, validate azure.yaml, validate Bicep, test before deploying, troubleshoot deployment errors, validate Azure Functions, validate function app, validate serverless deployment, verify RBAC roles, check role assignments, review managed identity permissions, what-if analysis, validate Container Apps deployment."
description_zh: "部署前的 Azure 就绪校验：深度检查配置、基建（Bicep/Terraform）、RBAC 角色分配、托管标识权限与前置条件，含 what-if 分析。部署前想知道能不能部署成功时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Validate this app is ready to deploy"
  - "Verify RBAC roles before deployment"
examples_zh:
  - "校验一下这个应用能不能部署"
  - "部署前核对 RBAC 角色分配"
examples_ar:
  - "تحقق من أن هذا التطبيق جاهز للنشر"
  - "تحقق من أدوار RBAC قبل النشر"
author: Microsoft
version: 1.2.5
tags:
  - azure
  - validate
  - development
  - microsoft
license: MIT
---

# Azure Validate

> **AUTHORITATIVE GUIDANCE** — Follow these instructions exactly unless they contradict security policies given to you.

> **⛔ STOP — PREREQUISITE CHECK REQUIRED**
>
> Before proceeding, verify this prerequisite is met:
>
> **azure-prepare** was invoked and completed → `.azure/deployment-plan.md` exists with status `Approved` or later
>
> If the plan is missing, **STOP IMMEDIATELY** and invoke **azure-prepare** first.
>
> The complete workflow ensures success:
>
> `azure-prepare` → `azure-validate` → `azure-deploy`

## Triggers

- Check if app is ready to deploy
- Validate azure.yaml or Bicep
- Run preflight checks
- Troubleshoot deployment errors

## Rules

1. Run after azure-prepare, before azure-deploy
2. All checks must pass—do not deploy with failures
3. ⛔ **Destructive actions require `ask_user`** — [global-rules](references/global-rules.md)

## Steps

Run the workflow script and follow its instructions. It walks you through each validation step one at a time, recording progress in `.azure/validate-status.json`. Use [references/scripts/workflow.ps1](references/scripts/workflow.ps1) on Windows or [references/scripts/workflow.sh](references/scripts/workflow.sh) on macOS/Linux.

Start by calling the script **without** the completed-step argument:

```bash
pwsh references/scripts/workflow.ps1 -WorkspacePath <workspace-path>
# macOS/Linux: bash references/scripts/workflow.sh --workspace-path <workspace-path>
```

Each run prints the next action and the value to pass next. Perform the action, then re-run with that value (`-CompletedStep <value>` for pwsh, `--completed-step <value>` for bash). Repeat until it reports the azure-validate workflow is complete.

Read [references/recipes/README.md](references/recipes/README.md) and apply its Node.js runtime check for **every recipe** before provisioning or deployment. The steps also reference [role checks](references/role-verification.md).

> **⛔ VALIDATION AUTHORITY**
>
> This skill is the officially verified way to set plan status to `Validated`. You MUST follow the script's instructions to completion before setting status to `Validated`.
> Do NOT set status to `Validated` without doing so.

---

> **⚠️ NEXT STEP — DEPENDS ON USER INTENT**
>
> After ALL validations pass, check whether the user asked to deploy:
> - **If the user explicitly requested deployment**, you **MUST** invoke **azure-deploy** to execute it. Do NOT run `azd up`, `azd deploy`, or any deployment commands directly — let azure-deploy handle execution.
> - **If the user only asked to validate or prepare** (not deploy), STOP after recording proof and setting status to `Validated`. Report the validation results and do NOT invoke azure-deploy.
>
> If any validation failed, fix the issues and re-run azure-validate before proceeding.
