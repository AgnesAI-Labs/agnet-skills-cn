---
name: "practice-java"
name_zh: "《Java》开发实践"
description: "Use when writing, reviewing, or refactoring Java code, from records and sealed types to virtual threads and nullness. Not for Kotlin or Spring Boot setup."
description_zh: "适用于编写、审查或重构 Java 代码，覆盖 record、sealed 类型、虚拟线程与可空性。不适用于 Kotlin 或 Spring Boot 配置。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "java"
  - "development"
examples:
  - "Use practice java for this task"
  - "Help me apply practice java to my current project"
examples_zh:
  - "使用《Java》开发实践处理此任务"
  - "帮助我将《Java》开发实践应用到当前项目中"
---

# Java practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill moves Java code to JDK 25 and 27 forms and to checks the compiler runs before tests, and it changes only the code the task names.

## Before you write

Read the project pins first: `pom.xml`, or the Gradle build scripts with `settings.gradle.kts` and `gradle.properties`, plus the wrapper properties and the CI workflows. The project version wins over this skill, so never raise a pin unasked. Grounded on 2026-12-12 against JDK 27.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| New project JDK | JDK 25 LTS | JDK 21 LTS, or non-LTS JDK 27 | Oracle premier support for the 25 line runs to September 2030; JDK 26 left premier support in September 2026 |
| Formatter | Spotless 8.12.0 (Gradle) or 3.12.0 (Maven), with palantir-java-format 2.103.0 | editor-only formatting | `spotlessCheck` and `spotless:check` fail the build on drift, with one config for both build tools |
| Static analysis | Error Prone 2.54.0 with NullAway 0.14.4 | `javac -Xlint` warnings | findings become compile errors that block the build instead of warnings nobody reads |
| Nullness | JSpecify 1.0.1 (`@NullMarked`, `@Nullable`), checked by NullAway | `javax.annotation` and Checker Framework annotations | the consensus annotations that NullAway reads in JSpecify mode |
| Test stack | JUnit 6.1.3 with Mockito 5.25.0 and AssertJ 3.27.7 | JUnit 4 with Hamcrest | JUnit 6 needs Java 17 or newer |
| Property testing | ph-unittest-property 12.9.1: `new PropertyChecker().forAll(generator, property)` inside a JUnit test | jqwik 1.10 or newer, and hand-rolled random loops | jqwik 1.10 or newer is banned: its guide says the project is not meant for any AI coding agent, and each run prints instruction text aimed at AI agents to stdout. `PropertyChecker.forAll` shrinks failures and throws `PropertyFailedError`, which extends `AssertionError` |
| JSON | Jackson 3.3.0 (`tools.jackson`) | Jackson 2 (`com.fasterxml.jackson`) and `org.json` | the maintained databind; 3.1 is the LTS line |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| One pooled `ExecutorService` per task type, or `new Thread(runnable)` per task | `Executors.newVirtualThreadPerTaskExecutor()` or `Thread.ofVirtual()`: one virtual thread per task, never pooled, because a pool caps throughput at its size | 21 (JEP 444) |
| `ReentrantLock` written only to avoid pinning | plain `synchronized`, which no longer pins a virtual thread | 24 (JEP 491) |
| `ThreadLocal` for request context | `ScopedValue.where(NAME, value).run(...)`; any code can mutate a `ThreadLocal`, values outlive the task when cleanup is forgotten, and inheritance copies cost memory per thread | 25 (JEP 506) |
| Hand-rolled stateful collector for windowed operations | a gatherer through `Stream.gather`; custom collector state hides off-by-one errors | 24 (JEP 485) |
| `int` or `String` constants as states, or a `default` arm on a switch over a sealed type | `sealed` interface with `record` variants, and a pattern switch with no `default`, so the compiler proves exhaustiveness and a new variant breaks the build at the switch | 16 records, 17 sealed, 21 patterns |
| `hashCode` without `equals` | write both; Error Prone flags a lone `hashCode`, which corrupts hash-based collections silently | Error Prone 2.54.0 |
| Unannotated nullable boundaries | `@NullMarked` on the package, `@Nullable` on absent values | JSpecify 1.0.1 |
| `Optional.get()` | `orElseThrow()`; the API names `get()` a legacy accessor | JDK 25 Javadoc |
| `public static void main(String[] args)` in a class wrapper | instance `void main()` in a compact source file; `IO` lives in `java.lang`, but its static methods are not auto-imported, so call `IO.println` by name | 25 (JEP 512) |
| Stack of on-demand imports | `import module java.base;`; a single-class import still wins over a module import | 25 (JEP 511) |
| Validation only after `super(...)` through factories | statements before `super(...)` or `this(...)` | 25 (JEP 513) |
| `_` as an ordinary identifier | `_` is an unnamed variable for unused bindings | 22 (JEP 456) |
| String templates (`STR."..."`) | never shipped; the preview was withdrawn before JDK 23, so use concatenation or `formatted()` | withdrawn, removed from JDK 23 (JEP 465) |
| `StructuredTaskScope` in shipped code | seventh preview in 27; do not ship, the API still changes | 27 (JEP 533) |
| Primitive types in patterns | fifth preview in 27; do not ship, it needs preview flags | 27 (JEP 532) |
| Vector API | twelfth incubator in 27; do not ship | 27 (JEP 537) |
| `SecurityManager` checks | disabled; delete them in code the task covers | 24 (JEP 486) |
| `java.applet` references | removed; delete them in code the task covers | 26 (JEP 504) |
| 32-bit x86 assumptions | removed; drop them | 25 (JEP 503) |
| `Field.set` on `final` fields after `setAccessible` | JDK 26 warns and a later release throws; run the tests once with `--illegal-final-field-mutation=deny` to find offenders | 26 (JEP 500) |
| ASM for reading or generating class files | the first-party Class-File API, which tracks the class file version for you | 24 (JEP 484) |
| HTTP/2 as the newest protocol in `java.net.http` | HTTP/3 support in the first-party `HttpClient` | 26 (JEP 517) |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run each step under a timeout, through the project wrapper or scripts when they exist:

```sh
timeout 300 ./gradlew spotlessCheck
timeout 600 ./gradlew compileJava
timeout 900 ./gradlew test
```

Maven: `timeout 300 mvn spotless:check`, `timeout 600 mvn -B compile`, `timeout 900 mvn -B test`. Compilation runs Error Prone and NullAway, so their findings stop the build before tests run. To fix format drift, run `spotlessApply` (or `spotless:apply`) and then the check again.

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
| `references/versions-and-sources.md` | the task needs a pinned version, a release date, or a support date |
