---
name: "practice-scala"
name_zh: "《Scala》开发实践"
description: "Use when writing, reviewing, or refactoring Scala source, sbt or Scala CLI builds, and their tests. Not for Java or Kotlin code, or for Spark jobs written in another language."
description_zh: "适用于编写、审查或重构 Scala 源码、sbt 或 Scala CLI 构建及其测试。不适用于 Java/Kotlin 代码，或用其他语言编写的 Spark 作业。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "scala"
  - "development"
examples:
  - "Use practice scala for this task"
  - "Help me apply practice scala to my current project"
examples_zh:
  - "使用《Scala》开发实践处理此任务"
  - "帮助我将《Scala》开发实践应用到当前项目中"
---

# Scala practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill makes the agent write Scala 3 as the current compiler reads it, with fewer brace levels, typed errors, and `given` instances the checker can see, and it changes only the code the task names.

## Before you write

Read the project's own pins first: `build.sbt` for `scalaVersion` and `scalacOptions`, the sbt version file, `project/plugins.sbt`, `.scalafmt.conf`, `.scalafix.conf`, `.jvmopts`, and any `//> using` directive at the top of a source file. Scala 3.8 and later need JDK 17 or newer (<https://www.scala-lang.org/news/3.8/>; <https://docs.scala-lang.org/overviews/jdk-compatibility/overview.html>). The project's version wins over this skill; never raise a pin unasked. Grounded on 2026-12-12 against Scala 3.10.1.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Scala version | Scala 3.9 LTS | Scala 3.10 Next | LTS patches until 2029-09 or later; 3.10 drops cross-compilation with Scala 2 |
| Build tool | sbt 2.1.2 | sbt 1.13.2, Mill, Maven | the current sbt line; the scalafmt and Scalafix plugins are published for it |
| Single module or script | Scala CLI 1.20.0 | hand-written packaging | no task system to set up; `scala-cli --power package` builds the artifact |
| Test runner | munit 1.3.6 | ScalaTest 3.2.20 | the current stable line; the next ScalaTest line is a snapshot |
| JSON | circe 0.14.17 | zio-json, hand parsing | the latest stable line; 0.15.0-M1 is a milestone |
| Library versions | the last stable release | the milestone or RC that Maven Central lists as `latest` | ScalaTest 3.3.0-SNAP4, circe 0.15.0-M1, http4s 1.0.0-M50, doobie 1.0.0-RC12, and skunk 2.0.0-RC3 are pre-releases |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `A with B` | `A & B`; the old form is an error on 3.10 | legacy since 3.4 |
| `List[_]` | `List[?]` | legacy since 3.4 |
| `xs: _*` | `xs*` | legacy since 3.4 |
| `var x = _` | `var x: T = scala.compiletime.uninitialized` | legacy since 3.4 |
| `private[this] val x` | `private val x` | legacy since 3.4 |
| `xs.map(f _)` | `xs.map(f)`; a trailing `_` no longer forces expansion | legacy since 3.4 |
| A backtick operator not declared `infix` | declare it `infix`, or drop the backticks | legacy since 3.4 |
| A refutable `for` generator without `case` | `for case x: Int <- xs yield x` | legacy since 3.4 |
| An explicit argument to a context-bound parameter without `using` | `Array.empty(using ClassTag.Int)`; the standard library is compiled with Scala 3 since 3.8 | legacy since 3.4 |
| One `-rewrite` run across several minors | run `-source:3.4-migration` through `-source:3.9-migration`, each with `-rewrite`, in that order; later flags do not replay earlier ones | 3.4 to 3.9 |
| `summon` to name a context-bound instance | `def reduce[A: Monoid as m](xs: List[A]): A` | 3.6 |
| Several context bounds written as separate bounds | `def showMax[X: {Ordering, Show}](x: X, y: X): String` | 3.6 |
| A conversion applied to every element by hand | `ys: into IterableOnce[A]` on one parameter, or `Conversion.into[T]` | 3.9 |
| Unnamed tuple elements | named tuple elements (SIP-58) | 3.7 |
| An inline method that breaks binary compatibility | `@publicInBinary` | 3.7 |
| A match under `strictEquality` that needs `CanEqual` | match without `CanEqual` (SIP-67) | 3.10 |
| Matching a Java record through accessors | `case Point(x, y) =>` | 3.10 |
| no `\s` escape for a space in a string literal | `"a\sb"` | 3.10 |
| `@unroll` default arguments, a lambda on the line of `:` (`xs.map: v => v + 1`), a package object used as a value, `'''` dedented strings, end markers | these need `-preview` or `-language:experimental.*`; do not use them unless the project enables the flag; a single-line lambda after `:` rejects the `_` placeholder | 3.10 (end markers since 3.10.1) |
| `given` search that picks the most specific matching instance | the most general matching instance; `-source:3.7-migration` warns where the rules differ | 3.7 |
| Context bounds passed implicitly | `using` parameters; pass explicit arguments with `using` | 3.6 |
| `.tail` or `.init` on the empty string | they throw; check `nonEmpty` first | 3.7 |
| A `given` in a private companion | not found; move it to a public object or public companion | 3.10 |
| `->` as an implicit class | an inline extension method; `Predef.ArrowAssoc` is deprecated, so define a DSL `->` as an extension method | 3.10 |
| `runtime.RichInt` and the other `Rich*` implicit classes | gone; `1 to 10` still works; macros must match the extension method | 3.10 |
| `this` in a top-level definition | rejected; move the definition into an object | 3.10 |
| `Throwable`, `Error`, or `case _` in a catch | `-Wunreasonable-catch` warns; catch `Exception` or `NonFatal` | 3.10.1 |
| `synchronized` on an instance of a Java value-based class | warns; lock on a dedicated object, because it fails on JDK 28 | 3.10.1 |
| `StackOverflowError` from deep types | `Recursion limit exceeded`; raise `-Xmax-fuel` and `-Xss` together only when the depth is intended | 3.10 |
| `lazy val` on JDK 24 or newer, compiled with 3.0 to 3.7 | those versions use `sun.misc.Unsafe`, which JDK 24 terminally deprecated; 3.8 uses `VarHandle` | 3.8 |
| `scala` as the Scala 2 runner | `scala` is Scala CLI | 3.5.0 |
| `--jvm 11` omitted when targeting an older JVM | pass `--jvm 11`; the Scala CLI launcher itself needs Java 17 or newer | Scala CLI 1.19.0 |
| Ammonite for scripts | Scala CLI; Ammonite support was dropped inside 3.9 | 3.9 |
| 3.9 artifacts offered to 3.3 consumers | 3.3 projects cannot consume 3.9 artifacts | 3.9 |
| Scala 2.13 `-Ytasty-reader` reading Scala 3 artifacts | it reads up to 3.7, not 3.8 or later | 3.8 |
| `scala-reflect` against the 3.8+ standard library | can fail at runtime; Apache Spark is the best-known case | 3.8 |
| Scala 2 cross-build with 3.10 | no longer supported | 3.10 |
| MiMa older than 1.2.1 on a 3.9 or 3.10 artifact | use MiMa 1.2.1 or later | 3.9 |
| ZIO on Scala 3.10 with the old versions | upgrade to ZIO 2.1.26, zio-blocks 0.0.54, izumi-reflect 3.0.10, and neotype 0.7.2 first | 3.10 |
| Upgrading the compiler and libraries together | upgrade in this order and let CI pass after each step: the build tool, JDK 17 or newer, Scala.js, Scala (start on 3.7.4 when the code passes explicit arguments to standard-library methods, and on 3.9.0 when it has many `with` types), then the libraries | 3.9 |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run these under a timeout. A project's own scripts in `build.sbt` or a `Makefile` win. Type-check and lint are one step for Scala. Add `-Wall` to `scalacOptions` in `build.sbt` before you rely on it as a lint. To use Scalafix `RemoveUnused`, set `semanticdbEnabled := true` and add `-Wunused:imports` first; its sbt 2 plugin is `sbt-scalafix_sbt2_3`.

sbt project:

```sh
timeout 10m sbt scalafmtCheckAll
timeout 20m sbt compile
timeout 20m sbt Test/test
```

Single module or script:

```sh
timeout 5m scala-cli fmt --check .
timeout 10m scala-cli compile .
timeout 10m scala-cli test .
```

To format, run `sbt scalafmtAll` or `scala-cli fmt .`, then run the check again; both rewrite files.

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
| `references/versions-and-sources.md` | the task needs a version pin, a release date, or a source URL |
