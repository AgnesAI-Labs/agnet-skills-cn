# Scala versions and sources

Grounded on 2026-12-12. The Scala CLI entries were checked on 2026-12-22.

## Distribution lines

| Line | Current | Role |
|---|---|---|
| Scala Next | 3.10.1, released 2026-11-11 | default for most users, per the download page; supported until 3.11, expected around March or April 2027 (unconfirmed on 2026-12-12) |
| Scala LTS | 3.9.0, released 2026-09-03 | advised for publishing libraries; patches until 2029-09 or later (unconfirmed on 2026-12-12) |
| Previous LTS | 3.3.9, released 2026-10-28 | supported until 2027-09 (unconfirmed on 2026-12-12); about 56 percent of Scala 3 libraries were published with 3.3 when 3.9 shipped |
| Scala 2.13 | 2.13.18 | maintenance; scala-lang.org gives 2025-11-24 and endoflife.date gives 2025-11-17 (conflict, unresolved) |

The `lts` tag in Scala CLI resolves to the 3.9 series. Use `3.3.lts` to stay on 3.3.

## Versions

| Tool or library | Version | Released | Source |
|---|---|---|---|
| sbt | 2.1.2 | 2026-11-30 | https://www.scala-sbt.org/download/ and https://repo1.maven.org/maven2/org/scala-sbt/sbt/ |
| sbt 1.x | 1.13.2 | 2026-12-07 | https://repo1.maven.org/maven2/org/scala-sbt/sbt/ and https://github.com/sbt/sbt/releases |
| Scala CLI | 1.20.0 | 2026-12-16 | https://github.com/VirtusLab/scala-cli/releases/tag/v1.20.0 |
| scalafmt | 3.11.5 | 2026-07-27 | https://github.com/scalameta/scalafmt/releases and Maven Central |
| sbt-scalafmt | 2.6.2 | 2026-07-17 | https://github.com/scalameta/sbt-scalafmt/releases and https://repo1.maven.org/maven2/org/scalameta/sbt-scalafmt_sbt2_3/ |
| Scalafix | 0.14.10 | 2026-11-08 | https://github.com/scalacenter/scalafix/releases/tag/v0.14.10 |
| munit | 1.3.6 | 2026-09-03 | https://repo1.maven.org/maven2/org/scalameta/munit_3/ |
| munit-scalacheck | 1.3.1 | 2026-09-03 | https://repo1.maven.org/maven2/org/scalameta/munit-scalacheck_3/ |
| munit-cats-effect | 2.2.1 | 2026-09-19 | https://repo1.maven.org/maven2/org/typelevel/munit-cats-effect_3/ |
| sbt-jmh (`com.github.sbt`) | 0.4.9 | 2026-11-18 | https://repo1.maven.org/maven2/com/github/sbt/sbt-jmh_2.12_1.0/ |
| Jazzer (`com.code-intelligence:jazzer-api`) | 0.30.0 | 2026-02-24 | https://repo1.maven.org/maven2/com/code-intelligence/jazzer-api/ |
| ScalaTest | 3.2.20 | 2026-03-25 | https://repo1.maven.org/maven2/org/scalatest/scalatest_3/ |
| ScalaCheck | 1.20.0 | 2026-08-27 | https://repo1.maven.org/maven2/org/scalacheck/scalacheck_3/ |
| cats-effect | 3.7.1 | 2026-08-24 | https://repo1.maven.org/maven2/org/typelevel/cats-effect_3/ |
| ZIO | 2.1.27 | 2026-10-13 | https://repo1.maven.org/maven2/dev/zio/zio_3/ |
| circe | 0.14.17 | 2026-10-06 | https://repo1.maven.org/maven2/io/circe/circe-core_3/ |
| Scala.js | 1.22.0, shipped inside Scala 3.9 | 2026 | https://www.scala-lang.org/news/3.9/ (the minor version is fixed for each Scala minor line; unconfirmed on 2026-12-12) |
| Scala Native | 0.5.13 | 2026-11-24 | https://repo1.maven.org/maven2/org/scala-native/scala-native-cli_3/ |

## Pre-release artifacts on Maven Central

Maven Central lists these as `latest`, and all are pre-releases. Pick the last stable line.

| Artifact | Pre-release on Maven Central | Last stable |
|---|---|---|
| ScalaTest | 3.3.0-SNAP4 | 3.2.20 |
| circe | 0.15.0-M1 | 0.14.17 |
| http4s ember server | 1.0.0-M50 (2026-11-20) | 0.23.39 (2026-11-18) |
| doobie | 1.0.0-RC12 (2026-02-21) | 0.13.4 (2021-05-23) |
| skunk | 2.0.0-RC3 (2026-09-06) | 1.0.0 (2026-04-15) |

Maven Central has no stable `doobie-core_3` 1.0.0 line: its 1.0.0 entries are release candidates, so 0.13.4 is the last stable doobie. Resolve the version on Maven Central before you write it.

## Scala CLI and tooling notes

- Scala CLI 1.20.0 defaults to Scala 3.10.1, the version it is built with. It is built with JDK 25 and its JVM launcher needs Java 17 or newer (JDK version unconfirmed on 2026-12-12). The code it builds can still target older JVMs with `--jvm 11`.
- Scala CLI downloads dependencies through Coursier and compiles through Bloop.
- Scalafix is tested on Scala 2.12.21, 2.13.18, 3.9.0, and 3.10.1. The Scalafix page documents only the sbt 1 plugin line; Maven Central publishes `sbt-scalafix_sbt2_3` 0.14.10 and `sbt-scalafmt_sbt2_3` 2.6.2 for sbt 2, so read the plugin page before you change sbt 2 settings.
- `scalafmtOnCompile` and `scalafixOnCompile` are off by default.
- sbt 2 build files use the same `key := value` shape as sbt 1, per the sbt book. The project-definition syntax is unconfirmed on 2026-12-12.
- The standard source directories are `src/main/scala/` and `src/main/scala-<scala binary version>/`, per the sbt Cross-Build page <https://www.scala-sbt.org/1.x/docs/Cross-Build.html>. Read the project's `build.sbt` before you add a file.

## Targets other than the JVM

| Target | State |
|---|---|
| Scala.js | part of the compiler, not a separate plugin, since 3.9; its minor version is fixed for each Scala minor line |
| Scala.js WebAssembly | stable in 1.22; needs ECMAScript 2022 and the `ESModule` module kind |
| Scala Native | 0.5.13 is on Maven Central; its Scala 3.10 support is unconfirmed on 2026-12-12 |

## Maintenance check

This table is unconfirmed on 2026-12-12: the GitHub API returned rate-limit errors on this host during the second pass, so the advisory counts were not re-read. Re-run the check before you rely on it.

| Repository | Critical or high advisories | Note |
|---|---|---|
| scala/scala3 | 0 | |
| sbt/sbt | 2 | both are BSP remote code execution over TCP, fixed in 1.13.0 and 2.0.7, so 2.1.2 is clear |
| VirtusLab/scala-cli | 0 | |
| scalameta/scalafmt | 0 | |
| scalacenter/scalafix | 0 | |
| scalameta/munit | 0 | |
| typelevel/scalacheck | 0 | |
| typelevel/cats-effect | 0 | |
| circe/circe | 0 | |

Not checked: the advisory page of ZIO and the security advisories of Maven Central.

## Pick checks

For each pick in SKILL.md, open its release page, confirm the repository is not archived, read its published advisories, and confirm that the version in the table is the current stable one. Record the rows that changed in the report.

## Sources

- https://www.scala-lang.org/download/
- https://www.scala-lang.org/download/all.html
- https://www.scala-lang.org/news/3.9/
- https://www.scala-lang.org/news/3.10/
- https://www.scala-lang.org/news/3.10.1/
- https://www.scala-lang.org/news/3.3.9/
- https://endoflife.date/api/v1/products/scala/
- https://www.scala-sbt.org/download/
- https://www.scala-sbt.org/2.x/docs/en/
- https://www.scala-sbt.org/1.x/docs/Cross-Build.html
- https://github.com/sbt/sbt/releases
- https://github.com/VirtusLab/scala-cli/releases/tag/v1.20.0
- https://scala-cli.virtuslab.org/
- https://scala-cli.virtuslab.org/docs/commands/fmt/
- https://scala-cli.virtuslab.org/docs/commands/test/
- https://github.com/scalameta/scalafmt/releases
- https://github.com/scalameta/scalafmt/blob/main/docs/configuration.md
- https://scalameta.org/scalafmt/docs/installation
- https://github.com/scalacenter/scalafix/releases
- https://scalacenter.github.io/scalafix/docs/users/installation.html
- https://repo1.maven.org/maven2/
- https://repo1.maven.org/maven2/ch/epfl/scala/sbt-scalafix_sbt2_3/
- https://api.github.com/repos/
- https://docs.scala-lang.org/sips/sips/typeclasses-syntax.html
