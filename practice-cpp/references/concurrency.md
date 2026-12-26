# C++ concurrency hazards

Grounded on 2026-12-12.

C++ threads come from `std::thread` and `std::jthread`, shared state needs a mutex or an atomic, cancellation travels through `std::stop_token`, and the detector is ThreadSanitizer with `-fsanitize=thread`.

| Unsafe form | Safe form | Detector |
|---|---|---|
| Plain member mutated from two threads | `std::mutex` around the invariant, `std::atomic` for single flags and counters | ThreadSanitizer reports the data race at runtime |
| Two mutexes locked in opposite orders on different paths | `std::scoped_lock(a, b)`, which takes both with the deadlock avoidance algorithm | review; the docs state the deadlock avoidance rule for several mutexes |
| `cv.wait(lock)` with an `if` around it | the predicate overload `cv.wait(lock, pred)`, since wakeups can be spurious | review; the docs state a wakeup can happen without notification |
| `std::async` fire and forget with the future discarded | keep the future and call `get()`, or use a `std::jthread` with explicit lifetime | the last future from `std::async` blocks in its destructor until the task finishes, which looks like a hang |
| Manual `join()` on every path next to a `std::jthread` | let the destructor run: it requests a stop, then joins a joinable thread | review; an early return still joins |
| Detached `std::thread` touching scope owned data | `join()` before the data dies, or move ownership into the thread | ThreadSanitizer reports the use after scope exit |
| `std::thread` destroyed while still joinable | `join()` it before it dies, or use a `std::jthread` | review; the destructor calls `std::terminate` when the thread is joinable |

```cpp
std::mutex m1, m2;
{
    std::scoped_lock lock(m1, m2);
}
```

## Shared references

Cross-language concurrency structure (sharding, bounded queues versus lock-free designs, false sharing, structured concurrency) lives in `optimize-extremely/references/concurrency-design.md`; use the shared copies in `optimize/references/` or `fastopt/references/` when those skills are active. Atomic ordering proofs route to `memory-model`. This file keeps the C++ APIs and detector.

## Sources

- `std::scoped_lock` deadlock avoidance with several mutexes: <https://en.cppreference.com/w/cpp/thread/scoped_lock>
- `wait` spurious wakeups and the predicate overload: <https://en.cppreference.com/w/cpp/thread/condition_variable/wait>
- `std::async` future destructor blocks when it was the last reference to a not yet ready `std::async` state: <https://en.cppreference.com/w/cpp/thread/future/~future>
- `std::jthread` destructor requests a stop and joins: <https://en.cppreference.com/w/cpp/thread/jthread/~jthread>
- ThreadSanitizer usage with `-fsanitize=thread`: <https://clang.llvm.org/docs/ThreadSanitizer.html>
- Atomics versus mutexes for shared state: <https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines>
- `std::thread` destructor calls `std::terminate` when joinable: <https://en.cppreference.com/w/cpp/thread/thread/~thread>
