---
name: "practice-swift"
name_zh: "《Swift》开发实践"
description: "Use when writing, reviewing, or refactoring Swift code, configuring Swift packages, or adopting Swift 6 concurrency and value types. Not for Objective-C code or SwiftUI visual layout design."
description_zh: "适用于编写、审查或重构 Swift 代码、配置 Swift 包，或采用 Swift 6 并发与值类型。不适用于 Objective-C 代码或 SwiftUI 视觉布局设计。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "swift"
  - "development"
examples:
  - "Use practice swift for this task"
  - "Help me apply practice swift to my current project"
examples_zh:
  - "使用《Swift》开发实践处理此任务"
  - "帮助我将《Swift》开发实践应用到当前项目中"
---

# Swift practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill makes you write Swift 6.4 code with strict concurrency and the newer memory types, and it lists the forms that Swift 6.0 to 6.2 code still uses. You change only the files and symbols the task names, and nothing remote.

## Before you write

Grounded on 2026-12-12 against Swift 6.4.3.

Read `Package.swift` (`swift-tools-version`, `swiftLanguageModes`, `swiftSettings`), `.swift-version`, `.swift-format`, `.swift-format-ignore` (unconfirmed on 2026-12-12), and `.swiftlint.yml` first. The project's pinned Swift version and settings win over this skill. Never raise a pin unasked.

## Picks for new code

| Pick | Replaces | Why |
|---|---|---|
| Toolchain manager: `swiftly` | manual tarball installs | official installer that reads `.swift-version` |
| Formatter: `swift format` (the toolchain's `swift-format`) | SwiftFormat | bundled in the Swift toolchain and shared with SourceKit-LSP |
| Linter: `swift format lint --strict` plus `SwiftLint` | `swiftlint` alone | toolchain syntax rules plus stricter semantic and style checks |
| Test runner: Swift Testing (`import Testing`) | XCTest for unit tests | value-type suites, `#expect`, exit tests, and parameterized `@Test` |
| Property testing: `@Test(arguments:)` | `SwiftCheck` | `SwiftCheck` is unmaintained (still on Travis CI and Carthage) |
| Domain errors: typed `throws(MyError)` | untyped `throws` at module edges | callers handle every case at compile time |
| Subprocesses: `swift-subprocess` 1.0 with the free `run(...)` after `import Subprocess` | `Foundation.Process` | the process lifetime stays inside `run`, and cleanup finishes when it returns |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| Relying on `nonisolated async` to hop to the global executor | approachable concurrency (`-default-isolation MainActor`, `NonisolatedNonsendingByDefault` (unconfirmed on 2026-12-12)) with `@concurrent` on work that must run on the thread pool | Swift 6.2 |
| `UnsafeBufferPointer` for contiguous memory views | `Span` and `RawSpan`; safe loading APIs arrived in 6.4, and `Span` bridges with C++ `std::span` | Swift 6.2 (6.4 for safe loading) |
| Fixed-size tuples or heap `Array` for a fixed buffer | `InlineArray<N, T>` or `[N of T]` | Swift 6.2 |
| `NotificationCenter` string names and untyped `userInfo` dictionaries | typed `MainActorMessage` and `AsyncMessage` structs | Swift 6.2 |
| Manual `withObservationTracking` loops | `Observations` async sequence for transactional `@Observable` updates | Swift 6.2 |
| `@_cdecl` for C exports | `@c`, and `@c @implementation` for an existing C header | Swift 6.3 |
| File-level typealiases to work around ambiguous imports | module selectors `ModuleA::Symbol` (also `Swift::Task`) | Swift 6.3 |
| `(some Protocol)?`, `(any Protocol)?` | `some Protocol?`, `any Protocol?` (SE-0521) | Swift 6.4 |
| Synchronous-only `defer` blocks | `await` inside `defer` (SE-0493) | Swift 6.4 |
| Unshielded async cleanup that aborts when the task is cancelled | `await withTaskCancellationShield { ... }` (SE-0504) | Swift 6.4 |
| Copying elements during iteration, or wrapping `~Copyable` values in classes | `Iterable` borrowing loops, `UniqueBox`, `UniqueArray`, `Ref`, `MutableRef` | Swift 6.4 |
| Consuming a `~Copyable` value to inspect an `Optional` | inspect or mutate the wrapped value without consuming the optional (SE-0532) | Swift 6.4 |
| `withUnsafeTemporaryAllocation` for scratch buffers | `withTemporaryAllocation` yielding an `OutputSpan` or `OutputRawSpan` (SE-0524) | Swift 6.4 |
| Per-file warning flags in build settings only | `@diagnose` source-level warning control (SE-0522) | Swift 6.4 |
| `XCTestCase` subclass with `test*` methods for new unit tests | `import Testing`, `@Test`, `#expect`, `#require` | Swift 6.0 |
| ``@Test("square() returns x * x") func squareIsXTimesX()`` | ``@Test func `square() returns x * x`()`` | Swift 6.2 |
| Untestable `precondition` or `fatalError` paths | exit testing with `#expect(processExitsWith:)` | Swift 6.2 |
| Ad hoc console dumps for failure diagnostics | `Attachment`, including `Transferable` types on Apple platforms | Swift 6.2 (Transferable in 6.4) |
| An early `return` to skip one parameterized case | `try Test.cancel()` | Swift 6.3 |
| Failing a test for a non-fatal diagnostic | `Issue.record("message", severity: .warning)` | Swift 6.3 |
| Rewriting a whole `XCTest` file at once | mix `XCTAssert` into Swift Testing, or `#expect` into XCTest, during migration (ST-0021) | Swift 6.4 |
| Repeating a flaky test by hand | test repetition (ST-0024); flags are in `swift test --help` | Swift 6.4 |
| Warning control through ad hoc `-Xswiftc` flags | `swiftSettings` with `.treatAllWarnings(as: .error)` and `.treatWarning("DeprecatedDeclaration", as: .warning)` | Swift 6.2 |
| Build engine assumed to be the legacy SwiftPM engine | Swift Build is the default SwiftPM engine on Linux, macOS, and Windows | Swift 6.4 |
| External SBOM tool | SwiftPM generates SPDX or CycloneDX directly (SE-0509) | Swift 6.4 |
| Reading traits from `Package.swift` by hand | `swift package show-traits` | Swift 6.3 |

Warning control in `Package.swift`:

```swift
.target(
    name: "MyLibrary",
    swiftSettings: [
        .treatAllWarnings(as: .error),
        .treatWarning("DeprecatedDeclaration", as: .warning),
    ]
)
```

Enable `.treatWarning("EmbeddedRestrictions", as: .warning)` for Embedded Swift targets.

Cleanup under cancellation pairs an async `defer` with `withTaskCancellationShield`, so flushes and file closes finish when the parent task is cancelled:

```swift
func processFile(at url: URL) async throws {
    let handle = try FileHandle(forReadingFrom: url)
    defer {
        await withTaskCancellationShield {
            await flushMetrics(for: url)
            try? handle.close()
        }
    }
    try await processContents(of: handle)
}
```

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Use the repository's own scripts or Makefile targets when they exist. Otherwise run each command under a timeout:

```sh
timeout 300 swift format lint --strict --recursive Sources Tests
timeout 120 swiftlint lint --strict
timeout 900 swift build
timeout 900 swift test --parallel
```

- Run `swiftlint` only when `.swiftlint.yml` exists.
- `swift format format --in-place` rewrites files. It is an edit, not a gate.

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
| `references/versions-and-sources.md` | refreshing this skill or checking where a fact came from |
