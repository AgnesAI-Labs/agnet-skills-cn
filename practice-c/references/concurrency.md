# C concurrency hazards

Grounded on 2026-12-12.

C has no built in threads. Threads come from pthreads or C11 `<threads.h>`, every shared object needs explicit synchronization, and the detector is ThreadSanitizer with `-fsanitize=thread`.

| Unsafe form | Safe form | Detector |
|---|---|---|
| Plain `int` flag shared between threads | `_Atomic int` with `atomic_store` and `atomic_load`, or a mutex around every access | ThreadSanitizer reports the data race at runtime |
| `pthread_mutex_lock` in one order here, the reverse order there | one global lock order, or a single coarse mutex when contention is low | review confirms the order; a stress test with watchdog timeouts exposes the cycle |
| `cnd_wait(&cond, &mtx)` with an `if` around it | a `while (!ready)` loop around `cnd_wait`, since wakeups can be spurious | review; the C thread docs state spurious wakeups happen |
| Thread created joinable and never joined | `pthread_join` every joinable thread, or create it detached when nobody waits | review; a thread is created joinable unless the attribute says detached, and a second thread must collect it |
| `printf`, `malloc`, or locking calls inside a signal handler | only async signal safe functions in the handler, with `errno` saved and restored | review against the signal safety list |
| Sleeping while holding a kernel spinlock | use a sleeping lock such as a mutex for any path that can block | review; lockdep reports the violation at runtime |

```c
pthread_mutex_lock(&q->mtx);
while (!q->ready) {
    pthread_cond_wait(&q->cond, &q->mtx);
}
pthread_mutex_unlock(&q->mtx);
```

## Shared references

Cross-language concurrency structure (sharding, bounded queues versus lock-free designs, false sharing, structured concurrency) lives in `optimize-extremely/references/concurrency-design.md`; use the shared copies in `optimize/references/` or `fastopt/references/` when those skills are active. Atomic ordering proofs route to `memory-model`. This file keeps the C APIs and detector.

## Sources

- C atomic types and operations: <https://en.cppreference.com/w/c/atomic>
- `cnd_wait` spurious wake ups: <https://en.cppreference.com/w/c/thread/cnd_wait>
- Joinable versus detached threads, and the default state of a new thread, `pthread_join`: <https://man7.org/linux/man-pages/man3/pthread_create.3.html>
- Async signal safe functions: <https://man7.org/linux/man-pages/man7/signal-safety.7.html>
- `pthread_mutex_lock`, `pthread_mutex_trylock`, `pthread_mutex_unlock`: <https://man7.org/linux/man-pages/man3/pthread_mutex_lock.3p.html>
- ThreadSanitizer usage with `-fsanitize=thread`: <https://clang.llvm.org/docs/ThreadSanitizer.html>
- Kernel lock categories: sleeping locks cannot nest inside spinning locks, and lockdep reports the violation: <https://www.kernel.org/doc/html/latest/locking/locktypes.html>
