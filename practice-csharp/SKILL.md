---
name: "practice-csharp"
name_zh: "《C#》开发实践"
description: "Use when writing, reviewing, or refactoring C# and .NET code, project files, tests, and NuGet dependencies. Not for F# or Visual Basic work, and not for web UI design."
description_zh: "适用于编写、审查或重构 C# 与 .NET 代码、项目文件、测试及 NuGet 依赖。不适用于 F# 或 Visual Basic，也不适用于 Web UI 设计。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "csharp"
  - "development"
examples:
  - "Use practice csharp for this task"
  - "Help me apply practice csharp to my current project"
examples_zh:
  - "使用《C#》开发实践处理此任务"
  - "帮助我将《C#》开发实践应用到当前项目中"
---

# C# practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill makes you write C# for .NET 10 and C# 14 by default, and it lists the forms that older code and older training still produce. You change only the C#, project, and test files the task names, and nothing remote.

## Before you write

Grounded on 2026-12-12 against .NET 11.0.1 and .NET 10.0.16.

Read the project's pins first: `global.json` (SDK version and `test.runner`), `*.csproj` (`TargetFramework`, `LangVersion`, `Nullable`, `AnalysisMode`), `Directory.Build.props`, `Directory.Packages.props`, `.editorconfig`, `nuget.config`, and `.config/dotnet-tools.json`. The project's pinned version and existing tools win over this skill. Never migrate a project to a pick unless the task asks, and never raise a target or package version unasked. Do not start new code on `net8.0` or `net9.0`; both are out of support since 2026-11-10.

## Picks for new code

| Pick | Replaces | Why |
|---|---|---|
| Target: `net10.0` with C# 14 | `net11.0` with C# 15 | LTS, supported to 2028-11-14; C# 15 features need `net11.0` |
| Analysis: `AnalysisMode` `All`, `TreatWarningsAsErrors` `true`, `EnforceCodeStyleInBuild` `true` | default `AnalysisMode` | the default enables about thirty rules as warnings; `All` catches more problems at build |
| Test runner: `xunit.v3` 4.0.4 on `Microsoft.Testing.Platform`, run by `dotnet test` in MTP mode | `xUnit` v2 on `VSTest` | the built-in templates default to xUnit v3 on MTP; the test project is a plain executable |
| Property testing: `FsCheck` 3.6.0 | example-only tests | generates inputs and shrinks a failure to a minimal case |
| Expected failures: `ErrorOr` 2.1.1 | exceptions | the failure is in the return type, so a caller cannot skip it; throw only for programmer errors and broken invariants |
| Package commands: `dotnet package add` and `dotnet package list` | `dotnet add package` | Microsoft recommends the noun-first form |
| Dependency audit: NuGet Audit plus `dotnet package list --vulnerable --include-transitive` | no dependency scan | `NuGetAuditMode` defaults to `all` on `net10.0` |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `new List<string> { "a", "b" }`, `new[] { 1, 2 }`, `Enumerable.Empty<T>()` | `["a", "b"]`, `[1, 2]`, `[]`; spread with `[.. xs, y]` | C# 12 |
| Hand-written backing field plus accessors | accessor using `field`; `field` is stable | C# 14 |
| A member named `field` in a type that uses the keyword | rename the member, or write `@field`; the keyword shadows the member inside accessors | C# 14 |
| Static class of `this` extension methods only | `extension` block with a named receiver; adds properties, operators, and static members | C# 14 |
| `if (x is not null) { x.P = v; }` | `x?.P = v` | C# 14 |
| `customer?.Count++` | plain null check, then `++`; `++` and `--` are not allowed on `?.` | C# 14 |
| `nameof(List<int>)` | `nameof(List<>)` | C# 14 |
| Lambda with typed parameters, `(string s, out int r) => ...` | `(s, out r) => ...`, modifiers without types | C# 14 |
| `"\u001b"`, `"\x1b"` | `"\e"` | C# 13 |
| Separate declaring and implementing files for a property | `partial` property with one declaring and one implementing declaration | C# 13 |
| Generic code that cannot take a `ref struct` | `where T : allows ref struct` | C# 13 |
| `lock` on a `Lock` cast to `object` | lock the `Lock` directly; the cast falls back to the `Monitor` path | C# 13 |
| `ref` local read across `await` in an `async` method | the method may declare `ref` and `ref struct` locals, but reading them across `await` is rejected | C# 13 |
| `goto` or a Boolean flag to leave nested loops | `break outer;` and `continue outer;` on a labeled loop | C# 15 (net11.0) |
| Abstract class with a `default` arm in `switch` | `closed` hierarchy with no `default` arm | C# 15 (net11.0) |
| Class hierarchy for one-of-a-few values | `union` type with an exhaustive `switch` | C# 15 (net11.0) |
| `Span<T>` collection expression assigned out of its block | declare it as `T[]`; the safe context is the declaration block | C# 15 |
| `with(x)` meant as a call inside a collection expression | `@with(x)`; C# 15 binds it as constructor arguments | C# 15 |
| A type named `closed` or `safe` | `@closed`, `@safe`; `safe` is contextual only in the memory safety preview | C# 15 |
| `<LangVersion>preview</LangVersion>` for C# 15 features | target `net11.0` without preview; the memory safety preview changes what `unsafe` means and preview features break between releases | C# 15 |
| `Span<T>` compared with `null` or `default` | `.IsEmpty`; the comparison is always false by boxing (CA2265) | always |
| `stream.Read(buffer, 0, buffer.Length)` assumed to fill `buffer` | loop until the buffer is full; a short read leaves zeroed bytes (CA2022) | always |
| `stackalloc` inside a loop | allocate once outside the loop (CA2014) | always |
| `ReferenceEquals(valueType, valueType)` | `==`; boxing makes the result false (CA2013) | always |
| `obj.Cast<DifferentType>()` | `OfType<T>` or a real conversion; the cast throws at run time (CA2021) | always |
| `nameof(this.P)` inside an attribute | `nameof(P)` | .NET SDK 10.0.200 |
| `null!` or `default!` to end a nullable warning | make the type nullable or initialize the value | always |
| Project without `<Nullable>enable</Nullable>`, or per-file `#nullable` directives | set it once in the project; a project without it is oblivious, not safe; generated code is oblivious unless it starts with `#nullable enable` | .NET 6 templates set it |
| Finalizer on a type derived from `MemoryManager<T>` | none (CA2015) | always |
| `LogInformation($"Saved {count} rows")` | `LogInformation("Saved {Count} rows", count)`; interpolation in a log call is flagged (CA1873) | always |
| `dotnet tool install` for a one-off tool | `dotnet tool exec <tool>` or `dnx`; no global install | .NET 10 |
| VSTest as the default `dotnet test` mode | MTP mode: `global.json` with `"test": { "runner": "Microsoft.Testing.Platform" }`, or `<UseMicrosoftTestingPlatformRunner>true</UseMicrosoftTestingPlatformRunner>` for xUnit v3; `DOTNET_TEST_RUNNER` overrides `global.json` for one process | MTP in the .NET 10 SDK; env var in .NET 11 |
| VSTest and MTP projects in one solution run | not allowed; framework switches fail with exit code 5 | .NET 10 SDK |
| `Program.Main` boilerplate for a small tool | top-level statements, or a file-based app (`dotnet run app.cs`) with `#:package`, `#:project`, `#:ref`, `#:property`, and `#:include` directives | C# 9; file-based apps .NET 10 |
| `System.Text.Json` with default parsing | strict settings and a check for duplicate properties | .NET 10 |
| `EnableSdkContainerSupport` set for container images | not needed | .NET 10 |
| A script that runs CLI commands in a terminal | pass `--interactive false`; commands prompt by default in an interactive terminal | .NET 10 |
| Analyzer warnings assumed the same in every .NET | CA2023 and CA2266 warn by default on .NET 10; CA2267 on .NET 11 | .NET 10, .NET 11 |
| `AnalysisLevel=latest` assumed to mean .NET 9 rules | .NET 11 applies the .NET 11 rules; a fixed value such as `10.0` locks the set | .NET 11 |
| Manual full outer join in LINQ | `FullJoin`, plus tuple-returning `Join` and `GroupJoin` | .NET 11 |
| Hand-written memory-backed streams | `ReadOnlyMemoryStream`, `WritableMemoryStream`, `ReadOnlySequenceStream`, `StringStream` | .NET 11 |
| `System.Text.Json` without union support or JSON Lines | union support and JSON Lines output | .NET 11 |
| `EnablePreviewFeatures` for Runtime Async | not needed on `net11.0` | .NET 11 |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run each command under a timeout, through the project's own scripts or CI targets when they exist:

```sh
timeout 300s dotnet format --verify-no-changes
timeout 600s dotnet build -warnaserror
timeout 600s dotnet test
timeout 300s dotnet package list --vulnerable --include-transitive
```

- `dotnet format --verify-no-changes` may restore, compile, and run analyzers, so run it only on trusted code. Bare `dotnet format` rewrites files; it is not a gate.
- In MTP mode, pass `--solution`, `--project`, or `--test-modules`; arguments after `--` go to the test application. Filter flags differ by framework: xUnit uses `--filter-trait`, MSTest uses `--filter`.
- Silence one analyzer rule in `.editorconfig` with `dotnet_diagnostic.<ID>.severity = none`.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
