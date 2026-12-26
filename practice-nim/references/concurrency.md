# Nim concurrency

Grounded on 2026-12-12.

Nim supports OS threads (`std/typedthreads`, `std/locks`, `std/atomics`, `Channel[T]`) with `--threads:on` enabled by default, alongside single-threaded cooperative async I/O (`std/asyncdispatch` and `Future[T]`) (<https://nim-lang.org/docs/manual.html>, <https://nim-lang.org/docs/asyncdispatch.html>). Under `--mm:orc` and `--mm:arc`, the heap is shared but reference counting is non-atomic, so sharing GC-managed `ref` graphs across threads is unsafe unless subgraphs move via isolation or you compile with `--mm:atomicArc` or `--mm:yrc` (<https://nim-lang.org/docs/mm.html>, <https://nim-lang.org/docs/typedthreads.html>). The standard library deprecates `std/threadpool` and recommends `malebolgia`, `taskpools`, or `weave` for structured parallel work instead of raw threads (<https://nim-lang.org/docs/threadpool.html>, <https://nim-lang.org/docs/typedthreads.html>).

## Concurrency hazards

| Hazard | Unsafe form | Safe form | Detector or flag | Source |
|---|---|---|---|---|
| Data race on shared globals, pointers, or default `std/random` state | Mutating unguarded global `var` or shared `ptr` across threads, or calling default `std/random` procs (`rand`, `gauss`) without a `Rand` parameter from multiple threads | Guard shared globals or object fields with `std/locks.Lock` + `{.guard: L.}` (compiler enforces access inside a `{.locks: [L].}` template such as `withLock`), use `std/atomics.Atomic[T]`, and give each thread its own `var rng = initRand(seed)` | Compile-time `{.guard.}` check; runtime Clang ThreadSanitizer (`--cc:clang -d:useMalloc --passC:-fsanitize=thread --passL:-fsanitize=thread --passC:-O1 --debugger:native`) | <https://nim-lang.org/docs/manual.html>, <https://nim-lang.org/docs/random.html>, <https://clang.llvm.org/docs/ThreadSanitizer.html>, <https://nim-lang.org/docs/nimc.html> |
| Deadlock from non-reentrant `Lock` or leaked `acquire` | Acquiring a `std/locks.Lock` recursively on the same thread (re-entrancy is unspecified), or pairing manual `acquire(L)` with `release(L)` across raising code | Use `withLock(L): ...` for scoped release, and switch to `std/rlocks.RLock` (`withRLock`) whenever re-entrant locking is required; acquire multiple locks in one fixed order | Review lock nesting and `acquire` calls without `withLock` | <https://nim-lang.org/docs/locks.html>, <https://nim-lang.org/docs/rlocks.html> |
| Use-after-free on thread arguments or dynamic `Channel`s | Letting stack-allocated memory passed as `ptr` or a `Channel` go out of scope before `joinThread`/`joinThreads`, or calling `dealloc` from a different thread than `create` | Join every thread before freeing argument memory or closing the `Channel`; allocate dynamic cross-thread channels with `create`/`dealloc` on the owning thread or `createShared`/`deallocShared` across threads | Review `joinThreads` ordering and test under ThreadSanitizer (`-fsanitize=thread`) | <https://nim-lang.org/docs/typedthreads.html>, <https://nim-lang.org/docs/system.html> |
| Unhandled exception in one thread killing the whole process | Letting a `CatchableError` escape a `{.thread.}` entry proc | Catch `CatchableError` inside the `{.thread.}` entry proc and report the error back over a `Channel` or `Result` | Run threaded tests covering error paths | <https://nim-lang.org/docs/manual.html> |
| Unbounded `Channel[T]` memory growth | Opening a channel with default `channel.open()` (`maxItems = 0` means unbounded queue) under a faster producer | Pass a positive `maxItems` (`channel.open(maxItems = 256)`) so `send` blocks on backpressure, or handle `trySend` returning `false` | Audit every `Channel.open` call for explicit `maxItems` | <https://nim-lang.org/docs/system.html> |
| Blocking the `std/asyncdispatch` event loop | Calling `waitFor`, `os.sleep`, synchronous `std/net`, or `HttpClient` inside an `{.async.}` proc | Use `await`, `sleepAsync`, `std/asyncnet`, and `AsyncHttpClient`; offload blocking/CPU work to a worker thread and wake the dispatcher via thread-safe `newAsyncEvent()` + `trigger(ev)` | Grep `{.async.}` procs for `waitFor`, `os.sleep`, `newSocket`, and `newHttpClient` | <https://nim-lang.org/docs/asyncdispatch.html>, <https://nim-lang.org/docs/net.html> |
| Concurrent requests sharing one `AsyncHttpClient` | Launching multiple `await client.get(...)` calls concurrently on the same `AsyncHttpClient` instance | Create one `AsyncHttpClient` instance per concurrent request (official docs state one instance handles only one request at a time) | Concurrent request integration tests | <https://nim-lang.org/docs/httpclient.html> |
| Silently dropped errors from discarded `Future[T]` | Writing `discard someAsyncProc()` | Always `await` inside `{.async.}`, `waitFor` from sync code, or call `asyncCheck` for fire-and-forget futures so failures raise | Grep for `discard ` before async calls | <https://nim-lang.org/docs/asyncdispatch.html>, <https://nim-lang.org/docs/asyncfutures.html> |
| Uncancelled work after `withTimeout` and leaked pending futures | Calling `withTimeout(fut, ms)` and assuming the timed-out I/O operation stopped or freed its resources | Close the underlying socket/resource when `withTimeout` resolves to `false`, and hunt stuck futures with `-d:futureLogging` and `getFuturesInProgress()` | Compile with `-d:futureLogging` and inspect `getFuturesInProgress()` | <https://nim-lang.org/docs/asyncdispatch.html> |
| Missing memory ordering on `std/atomics` | Using `moRelaxed` when publishing non-atomic payload writes to another thread | Pair `store(..., moRelease)` with `load(moAcquire)`, or keep the default `moSequentiallyConsistent` (note `std/atomics` is marked unstable; C++ `std::atomic` uses `-d:nimUseCppAtomics`) | Audit `moRelaxed` and `moConsume` (discouraged) uses; test with ThreadSanitizer | <https://nim-lang.org/docs/atomics.html> |

## Guarded shared state and bounded channel

```nim
import std/locks

var
  stateLock: Lock
  counter {.guard: stateLock.}: int

initLock(stateLock)
withLock stateLock:
  inc counter
deinitLock(stateLock)
```

```nim
var ch = create(Channel[string])
ch[].open(maxItems = 128)
```

## Sources

- <https://nim-lang.org/docs/manual.html> (supports: `--threads:on` default, `{.guard.}` and `{.locks.}` pragmas, unhandled thread exception terminating the whole process)
- <https://nim-lang.org/docs/mm.html> (supports: shared heap with non-atomic RC on `arc`/`orc` vs atomic `atomicArc`/`yrc`)
- <https://nim-lang.org/docs/typedthreads.html> (supports: `createThread`, `joinThread`/`joinThreads`, `malebolgia`/`taskpools`/`weave` recommendation, shared-pointer lifetime rule under `arc`/`orc`)
- <https://nim-lang.org/docs/threadpool.html> (supports: `std/threadpool` deprecation notice)
- <https://nim-lang.org/docs/locks.html> (supports: `Lock` unspecified re-entrancy, `withLock`, `initLock`/`deinitLock`)
- <https://nim-lang.org/docs/rlocks.html> (supports: re-entrant `RLock` and `withRLock`)
- <https://nim-lang.org/docs/system.html> (supports: `Channel.open(maxItems = 0)` unbounded default, `trySend`, dynamic channel `create`/`dealloc` vs `createShared`/`deallocShared`)
- <https://nim-lang.org/docs/atomics.html> (supports: `Atomic[T]`, `MemoryOrder` `moRelaxed`/`moAcquire`/`moRelease`/`moSequentiallyConsistent`, `moConsume` discouraged, unstable API note, `-d:nimUseCppAtomics`)
- <https://nim-lang.org/docs/asyncdispatch.html> (supports: `waitFor` blocking rule, `sleepAsync`, `asyncCheck` vs `discard`, `withTimeout`, `newAsyncEvent`/`trigger`, `-d:futureLogging` and `getFuturesInProgress`)
- <https://nim-lang.org/docs/asyncfutures.html> (supports: `asyncCheck` semantics)
- <https://nim-lang.org/docs/httpclient.html> (supports: single-request-at-a-time limit per `AsyncHttpClient` instance)
- <https://nim-lang.org/docs/net.html> (supports: `std/net` blocking sockets vs `asyncnet`)
- <https://nim-lang.org/docs/random.html> (supports: default RNG procs not thread-safe; per-thread `initRand(seed)`)
- <https://nim-lang.org/docs/nimc.html> (supports: `--cc:clang`, `-d:useMalloc`, `--passC`/`--passL`, `--debugger:native`)
- <https://clang.llvm.org/docs/ThreadSanitizer.html> (supports: `-fsanitize=thread` with `-O1` and `-g`)
