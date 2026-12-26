---
name: "test-evidence"
name_zh: "测试证据"
description: "ALWAYS USE when tagging or classifying tests with traits, proving tests detect a specific code change, or verifying/closing surviving mutation gaps in ANY language: tag, label, categorize, or audit existing tests by standard traits (positive, negative, boundary, critical-path, smoke, regression; audit happy-vs-error mix; Go defaults to reports); prove tests catch a PR, commit, bug fix, or feature defect with authorized red-green counterfactual runs, or statically predict detection for that identified change; verify surviving mutations (including guard/exception cases) or close verified gaps in a partial suite. DO NOT USE for grading or reviewing a supplied test (A-F, Pass/Failed, readiness), existing-suite blind spots, or \"would tests catch a bug?\" without an identified change or explicit mutation run request, or static gap/quality/smell/assertion reviews (all test-review); new suites (test-authoring); runner-only tasks (dotnet-test-runner); C# seams (dotnet-testability)."
description_zh: "当使用特征标记或分类测试、证明测试检测到特定代码更改或验证/关闭任何语言中的幸存突变间隙时，请始终使用：按标准特征（正、负、边界、关键路径、烟雾、回归；审核快乐与错误混合；Go 默认报告）标记、标记、分类或审核现有测试；通过授权的红绿反事实运行证明测试捕获 PR、提交、错误修复或功能缺陷，或静态预测对已识别更改的检测；验证幸存的突变（包括保护/异常情况）或弥补部分套件中已验证的差距。请勿用于评分或审查提供的测试（A-F、通过/失败、准备情况）、现有套件盲点或“测试会发现错误吗？”没有已识别的更改或明确的突变运行请求，或静态差距/质量/气味/断言审查（所有测试审查）；新套件（测试编写）；仅运行程序任务 (dotnet-test-runner)； C# 接缝（dotnet-可测试性）。"
author: "dotnet"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "test"
  - "evidence"
  - "development"
examples:
  - "Use test evidence for this task"
  - "Help me apply test evidence to my current project"
examples_zh:
  - "使用测试证据处理此任务"
  - "帮助我将测试证据应用到当前项目中"
---

# Test Evidence

Read only the files listed for the matching intent.

## Intent → reference

| Intent | Read |
|---|---|
| Red-green proof for an identified change, PR, or commit | [references/test-value-evidence.md](references/test-value-evidence.md) |
| Tag, classify, or audit the trait mix of existing tests | [references/test-tagging.md](references/test-tagging.md) plus [references/tagging-language-matrix.md](references/tagging-language-matrix.md), read in parallel |
| Execute mutation verification or close verified gaps | [references/test-gap-verify.md](references/test-gap-verify.md); add [references/mutation-catalog.md](references/mutation-catalog.md) for an exhaustive audit or when mutation operators for an unfamiliar language are needed |

## Side-effect gating

| Reference | Default | Only on explicit request |
|---|---|---|
| `test-value-evidence.md` | Read-only static assessment; conclusions are static predictions | Paired counterfactual runs, only in an owned isolated checkout or directory; never mutate the user's working tree |
| `test-tagging.md` | `audit`, `classify`, `report` are always read-only | `tag`/`apply` edit automatically only for `auto-edit` frameworks; `convention-based` frameworks only after the user explicitly confirms the convention; `report-only` frameworks (including XCTest) are never edited, including project/test-plan files: emit the classification report only. Verify edits with a discovery-only or compile command; load `dotnet-test-runner` only for a non-obvious .NET runner or filter syntax |
| `test-gap-verify.md` | Static inventory, no mutation | Temporary mutations only when the user requests survivor verification, an exhaustive mutation audit, or gap closing (to verify candidates before writing tests); follow Step 6 in that reference for isolation, snapshots, and conflict-safe restoration. Add tests only for verified survivors or demonstrated **No coverage** outcomes, and only when gap closing was requested |

## Workflow

1. Match the request to one intent above; ambiguous verbs default to the read-only mode.
2. Lock the authority the user granted. Never exceed it.
3. Follow the selected workflow. If the change under proof cannot be identified, report the missing scope instead of auditing the workspace.
4. Report only evidence obtained, keeping executed results, static predictions, and unverified items distinct.

```text
authority: read-only (default) | isolated execution | edit tests or tags
evidence : executed | static prediction | unverified   (never merged into one count)
cleanup  : follow the selected workflow; remove owned temp files after any required restoration and baseline checks
```

## Route elsewhere

| Need | Skill |
|---|---|
| Smells, assertion quality, A-F per-test grading, static gap analysis | `test-review` |
| Writing or repairing tests, new suites, test-project scaffolding | `test-authoring` |
| Non-obvious .NET test commands or filters, platform detection, coverage, CRAP | `dotnet-test-runner` |
| Production seam refactoring for testability | `dotnet-testability` |
