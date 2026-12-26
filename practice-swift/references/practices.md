# Swift practices

Grounded on 2026-12-12.

Read this file only when the task reviews existing code or designs a public API. Everyday writing rules stay in `SKILL.md`.

| Bad practice | Best practice | Failure the bad form causes |
|---|---|---|
| Guarding shared state with `NSLock` and manual `lock()` and `unlock()` calls | Hold the value in `Mutex<Value>` from `import Synchronization` and touch it only inside `withLock` | An early return or thrown error skips `unlock()`, and every later caller blocks forever |
| Sharing mutable state across tasks through a `class` with locks or queues | Model the state as an `actor` so the compiler checks every access for isolation | A missed lock becomes a data race that only ThreadSanitizer or a crash in production reveals |
| Protecting a hot counter with a lock | Use `Atomic<Int>` from `import Synchronization` for the counter | Lock traffic serializes tasks that could otherwise proceed independently |
| Passing a large struct by value through a hot call chain | Pass it as `borrowing` so the call avoids a copy while keeping value semantics | Each call copies the whole value, and the copy cost outweighs the safety of value semantics |
| Naming a mutating method like its nonmutating twin, or vice versa | Use the imperative verb for the mutating form and the `ed`, `ing`, or `form` form for the other (`sort` with `sorted`, `union` with `formUnion`) | Callers cannot tell at the use site which form mutates, and values change unexpectedly |
| Dropping argument labels on multi-parameter functions | Label every parameter with the role it plays at the call site | Two same-type arguments get swapped, the code still compiles, and the bug survives review |

## Sources

- `Mutex` with `withLock` and `Atomic` in the `Synchronization` module: <https://github.com/swiftlang/swift-evolution/blob/main/proposals/0433-mutex.md> and <https://github.com/swiftlang/swift-evolution/blob/main/proposals/0410-atomics.md>
- Actors and data isolation: <https://www.swift.org/migration/documentation/swift-6-concurrency-migration-guide/dataracesafety/>
- Value-type copy costs and large-type tradeoffs: <https://github.com/swiftlang/swift/blob/main/docs/OptimizationTips.rst>
- Mutating and nonmutating names, verb phrases, and argument labels: <https://www.swift.org/documentation/api-design-guidelines/>
- `borrowing` parameter modifier and its copy and ARC savings: <https://github.com/swiftlang/swift-evolution/blob/main/proposals/0377-parameter-ownership-modifiers.md>
