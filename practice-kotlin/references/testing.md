# Kotlin testing

Grounded on 2026-12-12.

Load this file when writing or repairing tests.

## Tools and commands

- Unit and spec runner (Kotest `6.3.0`): configure `tasks.withType<Test>().configureEach { useJUnitPlatform() }` with `io.kotest:kotest-runner-junit5` on JVM <https://kotest.io/docs/framework/project-setup.html>.

```sh
./gradlew test
./gradlew jvmTest jsTest wasmJsTest
```

- Property-based testing (`io.kotest:kotest-property`): use `checkAll` (assertions returning `Unit`) or `forAll` (predicates returning `Boolean`) with explicit `Arb` generators; default iteration count is `1000` <https://kotest.io/docs/proptest/property-based-testing.html> <https://kotest.io/docs/proptest/property-test-functions.html>.
- Coroutine tests (`org.jetbrains.kotlinx:kotlinx-coroutines-test:1.11.0`): run suspending tests in `runTest` (skips `delay`, enforces a 60-second timeout, fails on uncaught child exceptions). In Kotest specs, enable `coroutineTestScope = true` and control virtual time through `testCoroutineScheduler` <https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-test/README.md> <https://kotest.io/docs/framework/coroutines/test-coroutine-dispatcher.html>.
- Flow assertions (`app.cash.turbine:turbine:1.2.1`): collect and assert emissions, completion, and errors with `.test { awaitItem(); awaitComplete() }` or `.testIn(backgroundScope)` <https://github.com/cashapp/turbine/blob/trunk/README.md>.
- Concurrency interleaving tests (Lincheck, JVM only): explore thread schedules with `Lincheck.runConcurrentTest { ... }` using model checking or stress testing <https://kotlinlang.org/docs/lincheck-guide.html>.
- Race reproduction (Kotest `runInParallel`): order two threads with `ParallelRunner.await()` to replay deadlocks and check-then-act races deterministically <https://kotest.io/docs/framework/race_conditions.html>. Use Kotest 6.3.0 or later: before it, an exception or failed assertion inside a task was printed and swallowed, so the test passed <https://github.com/kotest/kotest/releases/tag/v6.3.0>.
- Coverage-guided fuzzing on JVM (Jazzer, `com.code-intelligence:jazzer-junit`): annotate methods with `@FuzzTest`. Default runs execute regression mode against saved inputs; enable fuzzing mode with `JAZZER_FUZZ=1` and mark `.cifuzz-corpus/**` and `src/test/resources/**` as `binary` in `.gitattributes` <https://github.com/CodeIntelligenceTesting/jazzer/blob/main/README.md>.

```sh
JAZZER_FUZZ=1 ./gradlew test --tests 'org.example.ParserTests'
```

- Code coverage: use `kotlinx-kover` in Gradle builds <https://kotlinlang.org/docs/api-guidelines-consistency.html>.

## Kotlin test smells

| Smell | Why it breaks or flakes | Better form |
|---|---|---|
| Launching coroutines in `@Test` outside `runTest`, or using `runBlocking` with `delay` | Swallows child failures, waits real wall-clock time, or crashes unrelated tests | Write `fun myTest() = runTest { ... }` and return the `TestResult` directly so Kotlin/JS waits for completion <https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-test/README.md> |
| Hardcoding `Dispatchers.IO` or `Dispatchers.Default` in code under test | `runTest` virtual time does not skip delays on real dispatchers, causing slow or racy tests (detekt `InjectDispatcher` defaults to `['IO', 'Default', 'Unconfined']`) <https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-test/README.md> <https://detekt.dev/docs/1.23.8/rules/coroutines> | Inject `CoroutineDispatcher` (defaulting to `Dispatchers.IO` or `Dispatchers.Default`) and pass `StandardTestDispatcher(testScheduler)` in tests |
| Starting infinite producers or hot-flow collectors in `runTest`'s main scope | `runTest` waits for all children to finish and fails after 60 seconds; Turbine `testIn` hangs if not cancelled <https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-test/README.md> <https://github.com/cashapp/turbine/blob/trunk/README.md> | Launch background work in `backgroundScope.launch { ... }` and pass `backgroundScope` to `flow.testIn(backgroundScope)` |
| Defaulting to `UnconfinedTestDispatcher` for concurrency-sensitive code | Enters child coroutines eagerly without dispatching, hiding ordering assumptions and intermediate states <https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-test/README.md> | Use `StandardTestDispatcher` and drive scheduling explicitly with `runCurrent()`, `advanceTimeBy(...)`, and `advanceUntilIdle()` |
| Assuming JUnit-style per-test instance isolation in Kotest | Kotest defaults to `IsolationMode.SingleInstance`, sharing mutable spec fields across tests; `InstancePerTest` and `InstancePerLeaf` are deprecated in Kotest 6 <https://kotest.io/docs/framework/isolation-mode.html> | Keep spec state immutable or set `isolationMode = IsolationMode.InstancePerRoot` |
| Leaving `mockkObject`, `mockkStatic`, or `mockkConstructor` active across tests | Global bytecode mocks leak into later tests; `mockkStatic` on a top-level function mocks the whole generated `*Kt` file class <https://github.com/mockk/mockk/blob/master/README.md> | Prefer scoped blocks `mockkObject(Obj) { ... }`, call `unmockkAll()` (or use `MockKExtension`), and enable `checkUnnecessaryStub = true` on `MockKRule` |
| Calling `Dispatchers.setMain(...)` without `Dispatchers.resetMain()` | Mutates the global `Main` dispatcher for every subsequent test in the JVM <https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-test/README.md> | Always call `Dispatchers.resetMain()` in teardown (`afterEach` / `@AfterTest`) and close any custom thread context |
| Ignoring unconsumed Flow events | A flow emitting extra values or errors goes unnoticed in manual collectors | Use Turbine `.test { ... }`, which calls `ensureAllEventsConsumed()` automatically (or call `cancelAndIgnoreRemainingEvents()` explicitly) <https://github.com/cashapp/turbine/blob/trunk/README.md> |

```kotlin
fun positiveQuotes(raw: Flow<Int>): Flow<Int> =
    raw.filter { it > 0 }.distinctUntilChanged()

class PriceFeedSpec : FunSpec({
    isolationMode = IsolationMode.InstancePerRoot
    coroutineTestScope = true
    test("drops non-positive and consecutive duplicate quotes") {
        positiveQuotes(flowOf(-5, 10, 10, 0, 20)).test {
            awaitItem() shouldBe 10
            awaitItem() shouldBe 20
            awaitComplete()
        }
    }
})
```

## Sources

- https://kotest.io/docs/framework/project-setup.html (Kotest 6.3 setup, `useJUnitPlatform()`)
- https://kotest.io/docs/proptest/property-based-testing.html (`kotest-property` dependency)
- https://kotest.io/docs/proptest/property-test-functions.html (`checkAll`, `forAll`, `Arb`, default 1000 iterations)
- https://kotest.io/docs/framework/coroutines/test-coroutine-dispatcher.html (`coroutineTestScope`, `testCoroutineScheduler`)
- https://kotest.io/docs/framework/isolation-mode.html (`SingleInstance` default, `InstancePerRoot`, deprecated `InstancePerTest`/`InstancePerLeaf`)
- https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-test/README.md (`runTest` 60s timeout, `TestResult` return for JS, `backgroundScope`, `StandardTestDispatcher`, `UnconfinedTestDispatcher`, `Dispatchers.setMain`/`resetMain`)
- https://github.com/cashapp/turbine/blob/trunk/README.md (`turbine:1.2.1`, `.test`, `.testIn`, `ensureAllEventsConsumed`, `cancelAndIgnoreRemainingEvents`)
- https://kotlinlang.org/docs/lincheck-guide.html (`Lincheck.runConcurrentTest`, JVM only)
- https://kotest.io/docs/framework/race_conditions.html (`runInParallel`, `ParallelRunner.await()`)
- https://github.com/CodeIntelligenceTesting/jazzer/blob/main/README.md (`jazzer-junit`, `@FuzzTest`, `JAZZER_FUZZ=1`, `.gitattributes` binary)
- https://kotlinlang.org/docs/api-guidelines-consistency.html (`kotlinx-kover`)
- https://detekt.dev/docs/1.23.8/rules/coroutines (`InjectDispatcher`)
- https://github.com/mockk/mockk/blob/master/README.md (`mockkObject`, `mockkStatic`, `unmockkAll`, `MockKExtension`, `checkUnnecessaryStub`)
