# Scala testing

Grounded on 2026-12-12.

## Tools and commands

- Unit tests: MUnit, `"org.scalameta" %% "munit" % <pin> % Test`, with `munit.FunSuite` <https://scalameta.org/munit/docs/getting-started.html>. The pin is in `references/versions-and-sources.md`.
- Property-based tests: `munit-scalacheck`, `"org.scalameta" %% "munit-scalacheck" % <pin> % Test`, with `munit.ScalaCheckSuite` and `org.scalacheck.Prop.forAll` <https://scalameta.org/munit/docs/integrations/scalacheck.html>. Its POM depends on `munit_3` and `scalacheck_3` at the pins in the versions file <https://repo1.maven.org/maven2/org/scalameta/munit-scalacheck_3/1.3.1/munit-scalacheck_3-1.3.1.pom>.
- Cats Effect tests: `"org.typelevel" %% "munit-cats-effect" % <pin> % Test` (`munit.CatsEffectSuite`) for testing `IO` and `SyncIO` without calling unsafe runners <https://github.com/typelevel/munit-cats-effect>.
- Fuzzing: Jazzer (`com.code-intelligence:jazzer-api`, pin in the versions file) is a JVM coverage-guided fuzzer. Running it on Scala bytecode via JUnit 5 or standalone targets is unconfirmed on 2026-12-12; verify before use.

Exact commands:

```sh
timeout 20m sbt "Test/testOnly com.example.MySuite"
timeout 20m sbt Test/test
timeout 10m scala-cli test .
```

In MUnit CI logs, search for `==> X` to jump to failed tests, `==> i` for ignored or pending tests, and `==> s` for skipped tests <https://scalameta.org/munit/docs/getting-started.html>.

## Scala-specific test smells

| Smell | Why it fails | Fix |
|---|---|---|
| Using `assert(a == b)` instead of `assertEquals(obtained, expected)` | `assert(a == b)` prints no diff and compiles even when `a` and `b` have unrelated types without `strictEquality` | Use MUnit `assertEquals(obtained, expected)` for typed comparison and colored diffs <https://scalameta.org/munit/docs/getting-started.html> |
| Calling `Await.result(f, 5.seconds)` in a `FunSuite` test | Blocks a test thread and hides async stack traces; hangs if the pool is starved | Return `Future[Unit]` directly from the test body; MUnit handles `Future[T]` results <https://scalameta.org/munit/docs/tests.html> |
| Leaving `.only` on a `test("name".only)` in committed code | MUnit skips every other test in the suite | Remove `.only` before committing <https://scalameta.org/munit/docs/getting-started.html> |
| Boolean-only ScalaCheck properties (`a == b && c == d`) | Failure output does not show which sub-assertion failed or its source line | Use MUnit assertions (`assertEquals`) inside `forAll` <https://scalameta.org/munit/docs/integrations/scalacheck.html> |
| Ignoring a flaky property failure instead of pinning the seed | Random inputs hide the bug on the next run | Override `scalaCheckInitialSeed` with the printed `Failing seed:` until fixed, then remove the override <https://scalameta.org/munit/docs/integrations/scalacheck.html> |
| Real `Thread.sleep` or `IO.sleep` in concurrent tests | Slows the suite and flakes under CI CPU contention | Use Cats Effect `TestControl` (`cats-effect-testkit`) to advance virtual time deterministically via `tick` and `advance` <https://typelevel.org/cats-effect/docs/core/test-runtime> |
| Async test body returns a lazy value that is never run | The test passes without checking anything; the guide's example is a `LazyFuture` whose `run()` is never called | Return a `Future`, which MUnit awaits, or override `munitValueTransforms` so MUnit runs the lazy type <https://scalameta.org/munit/docs/tests.html> |

## Example: MUnit property test with assertions

```scala
import munit.ScalaCheckSuite
import org.scalacheck.Gen
import org.scalacheck.Prop.forAll

object Tags:
  def dedupe(tags: List[String]): List[String] = tags.distinctBy(_.toLowerCase)

class TagSuite extends ScalaCheckSuite:
  override def scalaCheckTestParameters =
    super.scalaCheckTestParameters.withMinSuccessfulTests(200)

  property("dedupe keeps one tag per lowercase key") {
    forAll(Gen.listOf(Gen.oneOf("a", "A", "bc", "BC"))) { tags =>
      val kept = Tags.dedupe(tags).map(_.toLowerCase)
      assertEquals(kept.distinct, kept)
      assertEquals(kept.toSet, tags.map(_.toLowerCase).toSet)
    }
  }
```

## Sources

- https://scalameta.org/munit/docs/getting-started.html (`munit.FunSuite`, `assertEquals`, `testOnly`, `.only`, CI log prefixes)
- https://scalameta.org/munit/docs/integrations/scalacheck.html (`munit-scalacheck`, `ScalaCheckSuite`, `forAll` with assertions, `scalaCheckTestParameters`, `scalaCheckInitialSeed`)
- https://repo1.maven.org/maven2/org/scalameta/munit-scalacheck_3/1.3.1/munit-scalacheck_3-1.3.1.pom (dependencies of the ScalaCheck integration)
- https://github.com/typelevel/munit-cats-effect (`org.typelevel %%% munit-cats-effect`, `munit.CatsEffectSuite` for `IO` and `SyncIO`)
- https://typelevel.org/cats-effect/docs/core/test-runtime (`TestControl` mock runtime with `tick`, `advance`, and `nextInterval`)
- https://scalameta.org/munit/docs/tests.html (async tests return `Future[T]`; `munitTimeout`; `Test / parallelExecution`) (async tests; `munitValueTransforms` and the `LazyFuture` warning)
- `references/versions-and-sources.md` (the pins)
