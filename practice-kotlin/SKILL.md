---
name: "practice-kotlin"
name_zh: "《Kotlin》开发实践"
description: "Use when writing, reviewing, or refactoring Kotlin code. Not for Android layout XML, Gradle plugin development, or Swift sources."
description_zh: "适用于编写、审查或重构 Kotlin 代码。不适用于 Android 布局 XML、Gradle 插件开发或 Swift 源码。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "kotlin"
  - "development"
examples:
  - "Use practice kotlin for this task"
  - "Help me apply practice kotlin to my current project"
examples_zh:
  - "使用《Kotlin》开发实践处理此任务"
  - "帮助我将《Kotlin》开发实践应用到当前项目中"
---

# Kotlin practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill moves Kotlin code to Kotlin 2.4 and 2.5 forms, with context parameters, typed errors, and the standard toolchain, and it changes only the code the task names.

## Before you write

Read `build.gradle.kts`, `settings.gradle.kts`, `gradle.properties`, `gradle/wrapper/gradle-wrapper.properties`, or `pom.xml` first, and use the Kotlin version pinned there. The project pin wins over this skill; never raise a pin unasked. Grounded on 2026-12-12 against Kotlin 2.5.0.

Project setup that is easy to get wrong:

- Never pin `-language-version` below 2.2. Kotlin 2.5.0 removed the 2.0 and 2.1 settings, so a stale pin fails the build.
- The compiler must run on JDK 17 or newer since 2.5.0. `-Xallow-pre-17-runtime-jdk` is deprecated in 2.5.20.
- The default JVM target stays 1.8 unless the build sets it. Set the toolchain:

```kotlin
kotlin {
    jvmToolchain(17)
}
```

- Sources live in `src/main/kotlin`. Never put `.java` files under `src/*/kotlin`, and never commit the `.kotlin` project-data directory.
- The `kotlin("multiplatform")` plugin needs Gradle 8.14 or later. Use 8.14.9, or 9.9.4 or later: 8.14 through 8.14.8 and 9.0.0 through 9.9.3 have critical code injection advisories. AGP 9.0 and later need Gradle 9.1.0 or later, so use 9.9.4 or later with them. They also enable built-in Kotlin support, so new Android modules omit the `kotlin-android` plugin.
- Maven pins the version as `<kotlin.version>` in `pom.xml`.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Formatter | `ktlint` 2.0.0 | IDE-only formatting | CI applies the same rules that the IDE shows locally |
| Linter | `detekt` | `ktlint` rules alone | type-aware rules catch complexity and bug patterns that style rules miss |
| Unused results | unused-return-value checker in `full` mode | `check` mode for project code | flags dropped results in project code, not only in the standard library |
| Test runner and properties | Kotest with `useJUnitPlatform()`, plus `kotest-property` | plain JUnit 5 and example-only tests | one framework covers JVM, JS, Native, and Wasm specs, and generators feed edge cases |
| Domain errors | Arrow `Either` with the `Raise` DSL | exceptions for domain failures | logical failures become values the compiler tracks |
| Dependency injection | Dagger, Hilt on Android | Koin | compile-time graph validation fails the build instead of startup; Koin stays for modules Dagger cannot reach |
| Code generation | KSP2 | KAPT | processors read a stable symbol API; KAPT is for legacy processors only |
| Dates in shared code | `kotlinx.datetime` | `java.time` | one API outside the JVM |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| A shared dependency threaded through each signature by hand | `context(users: UserService) fun outputMessage(...)`, resolved by type at the call site | 2.4.0 |
| Context receivers from the 1.6.20 prototype | context parameters with the `context` keyword; migrate with the IntelliJ assist | 2.4.0 |
| `context(...)` wrapped around one call to disambiguate overloads | keep `context(...)` unless the build enables `-Xexplicit-context-arguments`; with it, pass the argument explicitly: `sendNotification(emailSender = defaultEmailSender)` | experimental on 2026-12-12 |
| Explicit context arguments and callable references | experimental behind `-Xexplicit-context-arguments` | experimental on 2026-12-12 |
| Context parameters on a constructor, or on a property with a backing field, initializer, or delegate | not allowed; anonymous parameters use `_` and read back through `contextOf<T>()` | 2.4.0 |
| `val (name, age) = person` assumed to match by name | positional by default (`only-syntax`); `(val name, val age) = person` binds by property name, and the explicit rename form `(val personName = name, var personAge = age)` is the migration target | 2.5.0 |
| Name-based short destructuring switched on without checking | experimental behind `-Xname-based-destructuring=complete`; run `name-mismatch` mode and fix every warning first | 2.5.0 |
| `if (x == y) x.foo()` with `y` of a type-parameter type with nullable bounds, or a Java platform type | explicit null check; for a Java declaration, `@NotNull` on it | 2.5.0 |
| `select(1.0, 1L)!!` inferred as `Any` | give the declaration an explicit type when intersection bounds break callers | 2.5.0 |
| Bare `error("...")` on its own line before a local `class` or `fun` | move the call or end the statement; a leading `error` parses as a modifier of `error class NoData`, and the code stops compiling | 2.5.0 |
| Fallible APIs whose dropped `Either` or status results compile silently | `@MustUseReturnValues` on the API; the checker runs in `full` mode for project code; `val _ = ...` at one call site; `returnsResultOf()` on let-like wrappers | 2.5.0 |
| Derived strings in `val` initializers that run at startup | `const val` with `.lowercase()`, `.uppercase()`, `.trim()`, unsigned operations, enum `.name`, and `KCallable` references, folded at compile time | 2.5.0 |
| `java.util.UUID` in shared code | `kotlin.uuid.Uuid` in common code; V4 and V7 generators stay experimental | 2.4.0 |
| Hand-rolled loops that test sorted order | `.isSorted()`, `.isSortedDescending()`, `.isSortedWith()`, `.isSortedBy()`, `.isSortedByDescending()`, which stop at the first out-of-order pair | 2.4.0 |
| `.getOrElseIfNull()`, `.getOrPutIfNull()`, `.getOrElseIfMissing()`, `.getOrPutIfMissing()` on nullable-value maps | experimental; needs `@OptIn(ExperimentalStdlibApi::class)` | experimental on 2026-12-12 |
| `.allDistinct()`, `.allDistinctBy()`, `.allEqual()`, `.allEqualBy()` | experimental; needs `@OptIn(ExperimentalStdlibApi::class)` | 2.4.20 |
| `kotlin.test` assertions with a lazy message lambda | experimental; needs `@OptIn(ExperimentalKotlinTestApi::class)` | 2.4.20 |
| `2 * PI` for a full turn | `kotlin.math.TAU` | 2.5.0 |
| `.onTrue()`, `.onFalse()`, `.ifOrNull()` on `Boolean` | experimental; needs `@OptIn(ExperimentalStdlibApi::class)` | 2.5.0 |
| `Char` as a code point | `CodePoint` in `kotlin.text.unicode`, experimental behind `@OptIn(ExperimentalUnicodeApi::class)`; `Char` stays a UTF-16 code unit | 2.5.0 |
| `StackTraceRecoverable` with `copyForStackTraceRecovery()` | experimental; JVM only in effect | 2.4.20 |
| Multi-property identity-free `data class` (reference-equality bugs) | `@JvmInline value class` for one property; full value classes behind `-Xfull-value-classes`, which generate `equals()`, `hashCode()`, and `toString()` but no `copy()` or `componentN()`; empty ones are `value object` | flag version unconfirmed on 2026-12-12; recursive value classes through a type-parameter bound are an error since 2.5.0 |
| `@JvmOverloads` piled on new optional parameters | `@IntroducedAt("x.y")` on each new optional parameter, no opt-in; the compiler emits only the overloads each version needs; never combine both on one declaration | 2.5.0 |
| Casts to internal `PropertyReferenceImpl` to read a member's container | `KCallable.container`: the `KClass` for members, the file facade for top-level declarations, and `null` for locals | stable on 2026-12-12; version unconfirmed |
| Companion blocks, or the `companion` modifier on extensions | experimental behind `-Xcompanion-blocks-and-extensions`; keep declaring companion objects | experimental on 2026-12-12 |
| A domain failure thrown as an exception, such as a missing user | `Either<Problem, User>` or a `Raise<Problem>` computation: `either { }`, `.bind()`, `ensure`, and `ensureNotNull`, which smart-cast on success; convert at the boundary with `fold`, `getOrElse`, or `recover`; in new code prefer `context(_: Raise<E>)` so the receiver slot stays free | Arrow 2.3.0.1 |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run each step under a timeout, from the project root:

```sh
timeout 300 ktlint
timeout 600 ./gradlew detekt
timeout 600 ./gradlew compileKotlin compileTestKotlin
timeout 900 ./gradlew test
```

Use the project script when one wraps these tasks. To fix findings, run `ktlint --format` or `./gradlew detekt --auto-correct`, then run the check again; both rewrite files, so they never count as the check.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, coroutines, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
