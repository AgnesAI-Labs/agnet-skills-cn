# Scala common failures

Grounded on 2026-12-12.

## Compiler errors

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| The compiler reports no visible `given` instance of type `T` | No `given` instance is visible at the use site | See `references/practices.md`: the given-import row owns the fix (bring the instance into scope from its package or companion) | `sbt compile` or `scala-cli compile .` succeeds |
| Type mismatch output truncates deep type arguments and implicit search traces | Default error output elides them | Pass `-explain` in `scalacOptions` (replaces Scala 2 `-explaintypes`) <https://docs.scala-lang.org/scala3/guides/migration/compiler-options.html> | Re-run compile and read the full type diff |
| `match may not be exhaustive` on a sealed hierarchy | A subtype was added to a `sealed trait` or `enum`, or a guard (`if ...`) makes a case non-total | Handle the missing case explicitly; do not silence with `case _` on closed ADTs | Compile succeeds with every case handled |
| `Values of types A and B cannot be compared with == or !=` | `scala.language.strictEquality` is enabled and no `CanEqual[A, B]` instance exists <https://docs.scala-lang.org/scala3/reference/contextual/multiversal-equality.html> | Align the compared types, or provide the `CanEqual` instance the error names | Compile succeeds without disabling `strictEquality` |
| A superclass constructor observes a subclass `val` as `null`, `0`, or `false` | A superclass or trait constructor reads a subclass `val` before it is initialized | Convert the dependency to a trait parameter or `def`, or initialize it before the superclass reads it | Compile succeeds with the safe-init check on (see `references/practices.md`) |
| `E175: Value Discarding` warning <https://docs.scala-lang.org/scala3/reference/error-codes/E175.html> | A `Future`, `Either`, or `IO` value is unused, and a value-discard check reports it (see `references/practices.md`) | Compose the value with `flatMap` / `for`, inspect the result, or explicitly discard with `val _ = ...` when intentional | Compile clean |

## Build and toolchain failures

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| Both `_2.13` and `_3` artifacts of one library land on the classpath | A dependency declared with `%` and an explicit `_2.13` artifact name, or a transitive `_2.13` artifact pulled in by a Scala 2.13 library <https://www.scala-sbt.org/1.x/docs/Cross-Build.html> | Declare Scala libraries with `%%`, which tells sbt to append the Scala binary version; exclude the transitive `_2.13` artifact or depend on the `_3` release | `sbt compile` succeeds and the classpath holds one binary suffix per library |
| `java.lang.NoSuchMethodError` or `AbstractMethodError` at runtime | Binary-incompatible transitive library versions on the classpath (for example mixing Scala 3.3 and 3.9+ artifacts or mismatched Cats/Circe versions) | Align the conflicting versions across modules so only one binary version remains | `sbt Test/test` passes without linkage errors |
| `sbt` hangs or OOMs with `java.lang.OutOfMemoryError: Metaspace` or `Java heap space` | Default JVM heap or metaspace in `.jvmopts` is too small for large Scala 3 builds or macro expansion | Raise `-Xmx` and `-XX:MaxMetaspaceSize` in `.jvmopts` (for example `-Xmx4G`) <https://docs.oracle.com/javase/8/docs/technotes/guides/troubleshoot/memleaks002.html> | `sbt compile` completes without GC thrashing |
| `scalafmtCheckAll` fails on Scala 3 indentation syntax | `.scalafmt.conf` is missing `runner.dialect = scala3`, which scalafmt requires since 3.1.0 <https://github.com/scalameta/scalafmt/blob/main/docs/configuration.md> | Set `runner.dialect = scala3` in `.scalafmt.conf` | `sbt scalafmtCheckAll` exits 0 |

## Runtime and test failures

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `java.util.concurrent.TimeoutException` from a test awaiting a `Future` | A `Future` blocked on `ExecutionContext.global` or ran on a starved single-thread test pool <https://docs.scala-lang.org/overviews/core/futures.html> | See `references/concurrency.md`: the `ExecutionContext.global` starvation row owns the fix | Re-run the test suite with `sbt Test/test` |
| `Your app's responsiveness to a new asynchronous event ... was in excess of` | Cats Effect starvation checker detected a blocked compute thread or long CPU loop on `io-compute` <https://typelevel.org/cats-effect/docs/core/starvation-and-tuning> | See `references/concurrency.md`: the compute-pool blocking and CPU-bound loop rows own the fix, including the blocked-thread detector | Re-run the failing test and confirm the warning no longer appears |
| ScalaCheck property fails intermittently in CI | Random generator hit an edge case (empty string, `Int.MinValue`, `NaN`) | See `references/testing.md`: the flaky-property row owns the seed pin | Re-run `sbt "testOnly *Suite"` and confirm it fails before the fix and passes after |

## Sources

- https://docs.scala-lang.org/scala3/guides/migration/compiler-options.html (`-explain` replaces `-explaintypes`; `-Wsafe-init`, `-Wvalue-discard`, and `-Werror` names)
- https://docs.scala-lang.org/scala3/reference/contextual/multiversal-equality.html (`strictEquality` and `CanEqual` error text: "Values of types ${L} and ${R} cannot be compared with == or !=")
- https://docs.scala-lang.org/overviews/core/futures.html (`ExecutionContext.global` starvation and `blocking`)
- https://typelevel.org/cats-effect/docs/core/starvation-and-tuning (Cats Effect starvation warning text and blocked-thread detection)
- https://scalameta.org/munit/docs/integrations/scalacheck.html (`Failing seed` and `scalaCheckInitialSeed`)
- https://docs.scala-lang.org/scala3/reference/contextual/given-imports.html (`import pkg.given` brings givens into scope)
- https://github.com/scalameta/scalafmt/blob/main/docs/configuration.md (`runner.dialect` is required since v3.1.0)
- https://www.scala-sbt.org/1.x/docs/Cross-Build.html (`%%` appends the Scala binary version)
- https://docs.oracle.com/javase/8/docs/technotes/guides/troubleshoot/memleaks002.html (`OutOfMemoryError: Java heap space` and `: Metaspace` texts; raise `MaxMetaSpaceSize`)
- https://docs.scala-lang.org/scala3/reference/error-codes/E175.html (`E175: Value Discarding`, a non-Unit value is discarded)
