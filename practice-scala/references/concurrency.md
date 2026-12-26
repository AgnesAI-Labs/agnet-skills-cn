# Scala concurrency

Grounded on 2026-12-12.

## Concurrency model

Scala on the JVM offers two main concurrency models: eager `scala.concurrent.Future` scheduled on an `ExecutionContext` (by default `ExecutionContext.global`, a `ForkJoinPool` sized to `Runtime.availableProcessors`), and lazy fiber runtimes such as Cats Effect `IO` or ZIO. `Future` starts executing immediately upon creation and has no built-in cooperative cancellation. Fiber runtimes multiplex lightweight fibers (roughly 150 bytes per fiber in Cats Effect) onto a fixed compute pool and a separate blocking pool, with cooperative cancellation and structured concurrency <https://docs.scala-lang.org/overviews/core/futures.html> <https://typelevel.org/cats-effect/docs/concepts>.

## Hazards

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Starving `ExecutionContext.global` with blocking I/O | `Future { jdbcQuery() }` directly on `ExecutionContext.global` | Wrap short blocking calls in `scala.concurrent.blocking { ... }`, or run long blocking I/O on a dedicated `ExecutionContext.fromExecutor(...)` <https://docs.scala-lang.org/overviews/core/futures.html> | Thread dumps (`kill -3`) showing pool workers in `BLOCKED` or `WAITING` |
| Spawning unbounded threads via `blocking` on `ForkJoinPool` | Launching thousands of long `Future { blocking { ... } }` tasks (can spawn up to 32767 threads) <https://docs.scala-lang.org/overviews/core/futures.html> | Use a bounded `ThreadPoolExecutor` wrapped with `ExecutionContext.fromExecutor` | JVM thread count metrics and thread dumps |
| Blocking on the Cats Effect compute pool | Blocking calls such as `IO(Thread.sleep(500))` or `IO(Files.readString(p))` on `io-compute` | Use `IO.sleep(1.second)` for timers and `IO.blocking` or `IO.interruptible` for blocking I/O <https://typelevel.org/cats-effect/docs/core/starvation-and-tuning> | `-Dcats.effect.detectBlockedThreads=true` or `override protected def blockedThreadDetectionEnabled = true` in `IOApp` <https://typelevel.org/cats-effect/docs/core/starvation-and-tuning> |
| CPU-bound loop starving other fibers | A long compute step inside one `IO.map` or `IO(...)` exceeding 1024 stages | Split into smaller `IO` steps, wrap with `IO.cede *> work.guarantee(IO.cede)`, or bound concurrency with `Semaphore` <https://typelevel.org/cats-effect/docs/core/starvation-and-tuning> | Cats Effect starvation checker warning (default threshold 100 ms) <https://typelevel.org/cats-effect/docs/core/starvation-and-tuning> |
| Fiber leak from unstructured `start` | Calling `io.start` and dropping the `Fiber` handle | Use structured operators (`parTupled`, `parTraverse`, `background`, or `Supervisor`) <https://typelevel.org/cats-effect/docs/concepts> | Cats Effect fiber dumps |
| Synchronous `ExecutionContext` running on caller thread | `ExecutionContext.fromExecutor(r => r.run())` | Use `ExecutionContext.global` or a real thread pool <https://docs.scala-lang.org/overviews/core/futures.html> | Code review |
| Data race on shared mutable `var` or mutable collection | Mutating a `var` or `mutable.Map` from multiple `Future`s or fibers without synchronization | Share state through `cats.effect.Ref` instead of a mutable `var` <https://typelevel.org/cats-effect/docs/concepts> | Code review and stress tests |
| Lost cancellation during resource acquisition | Acquiring a resource in one `IO` step and releasing it in a separate `flatMap` | Use `Resource.make(acquire)(release)` or `IO.uncancelable` so finalizers always run on cancellation <https://typelevel.org/cats-effect/docs/concepts> <https://typelevel.org/cats-effect/docs/std/resource> | Code review; test with `.timeout` and `cancel` |
| Unbounded queue memory growth | `Queue.unbounded` under a fast producer and slow consumer | Use `Queue.bounded(capacity)` or `Backpressure` to apply backpressure <https://typelevel.org/cats-effect/docs/std/queue> | Heap profiling under load |
| Callback that blocks or never completes | A blocking call or an infinite loop inside an `onComplete` or `foreach` callback; the guide says other callbacks on that future may then never run | Wrap the blocking part in `scala.concurrent.blocking { ... }`, or move the callback to a dedicated `ExecutionContext` <https://docs.scala-lang.org/overviews/core/futures.html> | Other callbacks on the same future stop firing; thread dumps show the callback thread blocked |
| `blocking` on a fixed thread pool | `ExecutionContext.fromExecutor(Executors.newFixedThreadPool(n))` expecting `blocking { ... }` to add a worker | Size the pool for the blocking calls, or use a dedicated `ExecutionContext`; the guide says `blocking` 'will do nothing' on a fixed thread pool <https://docs.scala-lang.org/overviews/core/futures.html> | Pool thread count stays at `n` while tasks queue behind blocked threads |

## Example: structured concurrency with timeout in Cats Effect

```scala
import cats.effect.*
import cats.syntax.all.*
import scala.concurrent.duration.*

def fetchBoth(a: IO[String], b: IO[String]): IO[(String, String)] =
  (a, b).parTupled.timeout(5.seconds)
```

## Sources

- https://docs.scala-lang.org/overviews/core/futures.html (`ExecutionContext.global`, `ForkJoinPool`, `blocking`, `ExecutionContext.fromExecutor`, synchronous `ExecutionContext` hazard) (also callbacks that never complete and fixed thread pools)
- https://typelevel.org/cats-effect/docs/concepts (fibers, cooperative cancellation, `IO.uncancelable`, `parTupled`, `Supervisor`, `Ref`)
- https://typelevel.org/cats-effect/docs/core/starvation-and-tuning (starvation checker 100 ms default, `cats.effect.detectBlockedThreads`, `IO.blocking`, `IO.cede`, `Semaphore`)
- https://typelevel.org/cats-effect/docs/std/resource (`Resource.make` acquires with non-interruptible acquire and release)
- https://typelevel.org/cats-effect/docs/std/queue (`Queue.bounded` blocks `offer` when full; `unbounded` never blocks)
