# Java concurrency

Grounded on 2026-12-12.

Virtual threads are cheap units of work: the scheduler mounts them on carrier platform threads and unmounts them at blocking calls. Since 24 the monitor implementation unmounts too, so `synchronized` methods no longer pin their carriers except around native frames and class initialization. Blocking calls therefore release the carrier, and throughput scales with tasks rather than platform threads.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| map updater blocks the table | long, blocking, or mutating function inside `computeIfAbsent` | a short side effect free function; precompute the value outside the call <https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html> | review plus a contention test |
| nulls and shifting aggregates | `null` keys or values, or `size()` for program control during updates | avoid `null`; use `mappingCount()` only for monitoring <https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html> | `NullPointerException` or flaky counts in a test |
| missed wakeup | `obj.wait()` outside a loop | `while (!condition) obj.wait()` <https://errorprone.info/bugpattern/WaitNotInLoop> | Error Prone `WaitNotInLoop` reports the call |
| swallowed interruption | catching `InterruptedException` as `Exception` with no separate handling, or `Future.cancel(true)` by habit | handle interruption separately and restore the status; pass `false` to `cancel` unless propagating a cancel with interrupt <https://errorprone.info/bugpattern/InterruptedExceptionSwallowed> <https://errorprone.info/bugpattern/Interruption> | the two named checks report the code |
| unsafe publication | double checked locking on a non `volatile` field | a `volatile` field or the holder idiom <https://errorprone.info/bugpattern/DoubleCheckedLocking> | Error Prone `DoubleCheckedLocking` reports the field |
| lock released on the wrong path | `lock.lock()` far from its `try` block | call `lock()` immediately before `try` and unlock in `finally` <https://errorprone.info/bugpattern/LockNotBeforeTry> | Error Prone `LockNotBeforeTry` reports the call |
| lost async failures | ignoring a method return of type `Future` | check or wire the returned `Future` <https://errorprone.info/bugpattern/FutureReturnValueIgnored> | Error Prone `FutureReturnValueIgnored` reports the call |
| hidden pinning on virtual threads | blocking inside native frames or class initializers assuming no pinning | keep native and class init paths nonblocking <https://openjdk.org/jeps/491> | JFR `jdk.VirtualThreadPinned` events name the cause and carrier |

## Sources

- `https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html` supports the map rows.
- `https://errorprone.info/bugpattern/WaitNotInLoop` supports the wait loop row.
- `https://errorprone.info/bugpattern/InterruptedExceptionSwallowed` and `https://errorprone.info/bugpattern/Interruption` support the interruption row.
- `https://errorprone.info/bugpattern/DoubleCheckedLocking` supports the publication row.
- `https://errorprone.info/bugpattern/LockNotBeforeTry` supports the lock row.
- `https://errorprone.info/bugpattern/FutureReturnValueIgnored` supports the future row.
- `https://openjdk.org/jeps/491` supports the model sentences and the pinning row.
