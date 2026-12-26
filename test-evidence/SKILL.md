---
name: "test-evidence"
name_zh: "测试证据"
description: "ALWAYS USE when tagging or classifying tests with traits, proving tests detect a specific code change, or verifying/closing surviving mutation gaps in ANY language: tag, label, categorize, or audit existing tests by standard traits (positive, negative, boundary, critical-path, smoke, regression; audit happy-vs-error mix; Go defaults to reports); prove tests catch a PR, commit, bug fix, or feature defect with authorized red-green counterfactual runs, or statically predict detection for that identified change; verify surviving mutations (including guard/exception cases) or close verified gaps in a partial suite. DO NOT USE for grading or reviewing a supplied test (A-F, Pass/Failed, readiness), existing-suite blind spots, or \"would tests catch a bug?\" without an identified change or explicit mutation run request, or static gap/quality/smell/assertion reviews (all test-review); new suites (test-authoring); runner-only tasks (dotnet-test-runner); C# seams (dotnet-testability)."
description_zh: "在以下任一场景中一律使用，不限编程语言：为测试打 trait 标签或分类、证明测试能捕获特定代码变更、验证或补齐仍存活的变异缺口。具体包括：按标准 trait 为现有测试打标签、归类或审计（positive、negative、boundary、critical-path、smoke、regression；审计快乐路径与错误路径的比例；Go 默认输出报告）；用经授权的红绿反事实运行证明测试能捕获某次 PR、提交、Bug 修复或特性缺陷，或针对该已识别变更静态预测其捕获能力；验证存活的变异（含守卫/异常分支）或补齐部分测试套件中已确认的缺口。不适用于：对给定测试评分或审查（A-F、Pass/Failed、就绪度）、现有测试套件盲点、没有明确变更或显式变异运行请求时的“would tests catch a bug?”，或静态缺口/质量/坏味道/断言审查（这些都用 test-review）；新测试套件（test-authoring）；仅运行器相关任务（dotnet-test-runner）；C# 接缝（dotnet-testability）。"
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
