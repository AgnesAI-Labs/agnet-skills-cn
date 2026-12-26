---
name: "dotnet-testability"
name_zh: ".NET 可测试性"
description: "ALWAYS USE for C#/.NET (.cs/.csproj/.sln) testability audits or production seams: locating or replacing DateTime.Now/UtcNow, DateTimeOffset, Task.Delay, File.*, Environment.*, Guid, Random, HttpClient, Console, or Process calls; adopting TimeProvider, IFileSystem, IHttpClientFactory, minimal wrappers, or AsyncLocal seams that preserve static APIs and nested/parallel scopes; migrating static calls with constructor injection, DI wiring, DateTimeKind preservation, and replacing temp-file/real-I/O tests with fakes; unblocking a deterministic test with the smallest production seam. Production edits require explicit opt-in. DO NOT USE for calls already using an injected dependency (IFileSystem, TimeProvider, IHttpClientFactory), even if asked to \"generate a wrapper\" (use test-authoring for tests); non-C#/.NET code; runs (dotnet-test-runner); reviews (test-review); framework migration."
description_zh: "涉及 C#/.NET（.cs/.csproj/.sln）可测试性审计或生产代码接缝时一律使用：定位或替换 DateTime.Now/UtcNow、DateTimeOffset、Task.Delay、File.*、Environment.*、Guid、Random、HttpClient、Console 或 Process 调用；采用 TimeProvider、IFileSystem、IHttpClientFactory、最小包装器或 AsyncLocal 接缝，同时保留静态 API 以及嵌套/并行作用域；用构造函数注入、DI 接线、保留 DateTimeKind 来迁移静态调用，并用 fake 替换临时文件/真实 I/O 测试；用最小的生产代码接缝解除确定性测试的阻塞。修改生产代码需用户明确同意。不适用于已使用注入依赖（IFileSystem、TimeProvider、IHttpClientFactory）的调用，即使对方要求“generate a wrapper”也一样（测试相关用 test-authoring）；也不适用于非 C#/.NET 代码、执行测试（dotnet-test-runner）、审查（test-review）或框架迁移。"
author: "dotnet"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "dotnet"
  - "testability"
  - "development"
examples:
  - "Use dotnet testability for this task"
  - "Help me apply dotnet testability to my current project"
examples_zh:
  - "使用.NET Testability处理此任务"
  - "帮助我将.NET Testability应用到当前项目中"
---

# .NET Testability

Find or remove a specific obstacle to deterministic C# tests without changing unrelated production behavior.

## Boundaries

- **C# only.** Confirm that the requested scope contains relevant C# code. An unrelated C# project in a mixed-language workspace does not qualify a non-C# target.
- **Production edits are opt-in.** An audit or request for tests alone does not authorize a production change. Refactor only when the user explicitly requests testability changes or allows a seam and repository rules permit it.
- **No second seam.** If the target call already uses a dependency supplied by a caller or DI, stop without edits; use `test-authoring` if the user wants tests through it. An injected concrete `HttpClient` is testable via a controlled handler. In a wider audit, exclude the already-injectable calls and continue only for the remaining scope.
- **Ignore generated code.** Never scan or edit `*.g.cs`, `*.Designer.cs`, generated outputs, `obj/`, or `bin/`.

## Intent → Reference

Read only the first matching workflow. Select by the requested deliverable, not by the API name. A test of one specific behavior takes precedence over seam delivery when seam selection is open; a fake that only demonstrates substitution is part of seam delivery.

| Intent | Reference |
|---|---|
| Locate, count, or rank hard-to-test dependencies; no edits | [references/detect-static-dependencies.md](references/detect-static-dependencies.md) |
| Mechanically replace scoped static calls with a named or existing seam and wire real callers; stop if the named abstraction is unavailable | [references/migrate-static-to-wrapper.md](references/migrate-static-to-wrapper.md) |
| Deliver a deterministic test of one behavior, when the user permits a minimal seam and leaves seam selection open | [references/testability-obstacle.md](references/testability-obstacle.md) |
| Deliver a seam: choose, create, or adopt one with default wiring or a signature-preserving override | [references/generate-testability-wrappers.md](references/generate-testability-wrappers.md) |

## Workflow

1. Locate the narrowest requested production scope. Trace how the dependency enters the target before assuming it needs a seam. Apply the boundaries above before reading a reference.
2. Follow the selected reference. If it is unavailable, state which workflow is blocked; do not substitute a different workflow.
3. If editing, preserve signatures unless an API change is authorized, and preserve behavior, including the exact number, order, and location of reads. Never hoist or combine reads in a mechanical refactor. Preserve values and `DateTimeKind`, never using `.DateTime` to replace a UTC or local read:

   ```csharp
   var utcNow = timeProvider.GetUtcNow().UtcDateTime;       // DateTime.UtcNow
   var localNow = timeProvider.GetLocalNow().LocalDateTime; // DateTime.Now
   ```

4. If editing, verify affected production paths: host registration (such as `Program.cs` or its registration extension), factories, manual `new` sites, or the real default behind a static API. An instantiable class does not need a DI container to receive a dependency. Build affected code and run the narrowest applicable tests. Prefer the repository's documented test command. Otherwise, where `dotnet test` is valid, use `dotnet test <affected-test-project.csproj>` in VSTest command mode or `dotnet test --project <affected-test-project.csproj>` in native Microsoft.Testing.Platform mode. Load `dotnet-test-runner` only when command or flag selection is unresolved or explicitly requested as a deliverable. A runnable command that covers the requested scope resolves selection; knowing the test subset alone is not a reason to load the skill. Report what actually ran and passed, or name the blocker. An audit needs reconciled findings, not a build.
