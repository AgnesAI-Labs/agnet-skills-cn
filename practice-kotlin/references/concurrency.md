# Kotlin concurrency

Grounded on 2026-12-12.

Load this file when adding threads, coroutines, shared state, locks, channels, flows, or cancellation.

## Concurrency model

`kotlinx.coroutines` (`1.11.0`) schedules suspending coroutines onto `CoroutineDispatcher` thread pools under structured concurrency, where every child `Job` belongs to a parent `CoroutineScope` that waits for all children and propagates cancellation downward <https://kotlinlang.org/docs/coroutine-context-and-dispatchers.html>. A child failure other than `CancellationException` cancels its parent and all siblings unless isolated by `SupervisorJob` or `supervisorScope` <https://kotlinlang.org/docs/exception-handling.html>. Cancellation is cooperative: a coroutine stops only at cancellable suspension points, `yield()`, `ensureActive()`, or `isActive` <https://kotlinlang.org/docs/coroutines-cancellation.html>.

## Hazards

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Swallowed cancellation | `try { work() } catch (e: Exception) { ... }` or `runCatching { suspendWork() }` | Catch and immediately rethrow `CancellationException`, or use Arrow's `catch` / `Either.catchOrThrow`, which rethrow `CancellationException` and fatal errors <https://kotlinlang.org/docs/coroutines-cancellation.html> <https://arrow-kt.io/learn/typed-errors/working-with-typed-errors/> | detekt `SuspendFunSwallowedCancellation` <https://detekt.dev/docs/1.23.8/rules/coroutines> |
| Unstructured coroutine leak | `GlobalScope.launch { ... }`, `launch(Job()) { ... }`, or `launch(NonCancellable) { ... }` | Launch inside an owned `CoroutineScope` cancelled on teardown, or inside `coroutineScope {}`; use `withContext(NonCancellable)` only for suspending cleanup in `finally` <https://kotlinlang.org/docs/coroutine-context-and-dispatchers.html> <https://kotlinlang.org/docs/coroutines-cancellation.html> | detekt `GlobalCoroutineUsage`; `DebugProbes.dumpCoroutines()` <https://detekt.dev/docs/1.23.8/rules/coroutines> <https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-debug/README.md> |
| Blocking pool or UI threads | Calling `Thread.sleep`, JDBC, or blocking I/O on `Dispatchers.Default` or `Dispatchers.Main` | Use `delay()`, or offload blocking calls via `withContext(Dispatchers.IO)` (default parallelism `max(64, cores)`, elastic with `Dispatchers.IO.limitedParallelism(n)`) and `runInterruptible {}` when interruption on cancel is needed <https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-i-o.html> <https://kotlinlang.org/docs/coroutines-cancellation.html> | detekt `SleepInsteadOfDelay`; `kotlinx-coroutines-debug` BlockHound integration <https://detekt.dev/docs/1.23.8/rules/coroutines> <https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-debug/README.md> |
| Uninterruptible CPU loop or `suspendCoroutine` | Tight CPU loop with no suspension, or wrapping callbacks with `suspendCoroutine` instead of `suspendCancellableCoroutine` | Call `yield()` or `ensureActive()` periodically in CPU loops, and bridge callbacks with `suspendCancellableCoroutine` <https://kotlinlang.org/docs/coroutines-cancellation.html> | Timeout tests and `DebugProbes.dumpCoroutines()` |
| Data race on shared `var` or `@Volatile` | Incrementing `var counter = 0` or `@Volatile var counter = 0` from `Dispatchers.Default` | Use `AtomicInteger` (or `kotlin.concurrent.atomics.AtomicInt` behind `@OptIn(ExperimentalAtomicApi::class)`), `Mutex.withLock`, or coarse-grained confinement <https://kotlinlang.org/docs/shared-mutable-state-and-concurrency.html> <https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent.atomics/index.html> | `Lincheck.runConcurrentTest` <https://kotlinlang.org/docs/lincheck-guide.html> |
| Treating `limitedParallelism(1)` as a mutex | Assuming two coroutines on `Dispatchers.Default.limitedParallelism(1)` do not interleave across `delay()` or `suspend` calls | Guard multi-step critical sections that suspend with `kotlinx.coroutines.sync.Mutex.withLock` or `Semaphore` <https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-dispatcher/limited-parallelism.html> | `Lincheck` interleaving tests <https://kotlinlang.org/docs/lincheck-guide.html> |
| Lost updates on `MutableStateFlow` | Reading and writing `state.value = state.value + 1` concurrently | Update atomically with `state.update { it + 1 }` using a pure lambda (it may re-run on contention) <https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/update.html> | `Lincheck` concurrent test |
| Unbounded queue OOM | `Channel(Channel.UNLIMITED)` with a fast producer and slow consumer | Use default rendezvous `Channel()` or a bounded `Channel(capacity)` (for `channelFlow`, default buffer is `64`, tunable with `.buffer(n)`) <https://kotlinlang.org/docs/channels.html> <https://kotlinlang.org/docs/coroutines-flow.html> | Memory profiling under backpressure |
| Context violation in `flow {}` | Calling `withContext(Dispatchers.IO) { emit(x) }` inside a `flow {}` builder | Move dispatcher switching to `.flowOn(Dispatchers.IO)` or emit from multiple coroutines with `channelFlow { launch { send(x) } }` <https://kotlinlang.org/docs/coroutines-flow.html> | Runtime `IllegalStateException` from flow collector |
| Ambiguous scope or eager cold flow | `suspend fun CoroutineScope.work()` or `suspend fun events(): Flow<Event>` | Write `fun CoroutineScope.work()` or `suspend fun work() = coroutineScope {}`, and `fun events(): Flow<Event>` <https://detekt.dev/docs/1.23.8/rules/coroutines> | detekt `SuspendFunWithCoroutineScopeReceiver`, `SuspendFunWithFlowReturnType` |
| Lost `ThreadLocal` across suspensions | Reading a JVM `ThreadLocal` inside a coroutine on a multi-threaded dispatcher without a context element | Pass `threadLocal.asContextElement(value)` in the context, guard with `ensurePresent()`, and change values via `withContext` <https://kotlinlang.org/docs/coroutine-context-and-dispatchers.html> | `ensurePresent()` fails fast at runtime |
| Dead `CoroutineExceptionHandler` on a child | Passing `CoroutineExceptionHandler` to a child `launch` inside a regular `Job` or `async` | Attach `CoroutineExceptionHandler` only on a root `CoroutineScope` or direct children of `supervisorScope` <https://kotlinlang.org/docs/exception-handling.html> | Unit test asserting uncaught child errors reach the handler |
| Leaked dedicated thread | Calling `newSingleThreadContext("name")` without closing it | Close it with `.use { ... }`, reuse one top-level instance, or prefer `Dispatchers.Default.limitedParallelism(1)` <https://kotlinlang.org/docs/coroutine-context-and-dispatchers.html> | Thread dump via `jcmd <pid> Thread.print` |
| Sibling cancellation from one failing child | Launching several children in `coroutineScope` or under a plain `Job` when one child can fail | Isolate fallible children with `supervisorScope` or `SupervisorJob` and handle each child failure locally <https://kotlinlang.org/docs/exception-handling.html> | Unit test where one child throws and the sibling still completes |

```kotlin
suspend fun fetchSafely(client: Client): Result<String> = try {
    Result.success(client.fetch())
} catch (e: CancellationException) {
    throw e
} catch (e: Exception) {
    Result.failure(e)
}
```

## Debugging live coroutines

- Pass `-Dkotlinx.coroutines.debug` (or `-ea`) on JVM to include `@<name>#<id>` in `Thread.currentThread().name`, paired with `CoroutineName("...")` <https://kotlinlang.org/docs/coroutine-context-and-dispatchers.html>.
- Attach `-javaagent:kotlinx-coroutines-debug-1.11.0.jar` and send `kill -5 <pid>` on Linux/macOS (or call `DebugProbes.dumpCoroutines()`). Keep `DebugProbes.enableCreationStackTraces = false` in production to limit overhead to single-digit percent <https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-debug/README.md>.

## Sources

- https://kotlinlang.org/docs/coroutine-context-and-dispatchers.html (structured concurrency, `CoroutineName`, `-Dkotlinx.coroutines.debug`, `newSingleThreadContext`, `ThreadLocal.asContextElement`)
- https://kotlinlang.org/docs/coroutines-cancellation.html (cooperative cancellation, `yield`, `ensureActive`, `runInterruptible`, `NonCancellable`, `suspendCancellableCoroutine`)
- https://kotlinlang.org/docs/exception-handling.html (`SupervisorJob`, `supervisorScope`, `CoroutineExceptionHandler` scope)
- https://kotlinlang.org/docs/shared-mutable-state-and-concurrency.html (`@Volatile` pitfall, `AtomicInteger`, `Mutex.withLock`, thread confinement)
- https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent.atomics/index.html (`kotlin.concurrent.atomics` `@ExperimentalAtomicApi`)
- https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-i-o.html (`Dispatchers.IO` 64-thread default and elasticity)
- https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-dispatcher/limited-parallelism.html (`limitedParallelism(1)` is not a mutex)
- https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/update.html (`MutableStateFlow.update`)
- https://kotlinlang.org/docs/channels.html (`Channel.UNLIMITED` OOM vs rendezvous and bounded channels)
- https://kotlinlang.org/docs/coroutines-flow.html (`flowOn`, `channelFlow` default buffer 64, `.buffer()`)
- https://arrow-kt.io/learn/typed-errors/working-with-typed-errors/ (Arrow `catch` and `Either.catchOrThrow` rethrow `CancellationException`)
- https://detekt.dev/docs/1.23.8/rules/coroutines (`SuspendFunSwallowedCancellation`, `GlobalCoroutineUsage`, `SleepInsteadOfDelay`, `SuspendFunWithCoroutineScopeReceiver`, `SuspendFunWithFlowReturnType`)
- https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-debug/README.md (`DebugProbes`, `-javaagent`, `kill -5`, BlockHound)
- https://kotlinlang.org/docs/lincheck-guide.html (`Lincheck.runConcurrentTest`)
