# Swift concurrency

Grounded on 2026-12-12.

Swift checks data races at compile time through actor isolation and `Sendable`: mutable state belongs to exactly one isolation domain, and values crossing domains must be safe to send. Child tasks are scoped to their parents through task groups and `async let`, so structured work cannot outlive its parent. Cancellation is cooperative, and the Swift 6 language mode turns isolation violations into errors instead of runtime surprises.

| Unsafe form | Safe form | Detector |
|---|---|---|
| Enqueuing thousands of items with `group.addTask` in a loop | Throttle: seed a bounded number of tasks and submit one more each time a result returns | Memory growth from suspended tasks under load; the migration guide shows the throttle pattern |
| Submitting more group work with `addTask` after cancellation was requested | Submit with `addTaskUnlessCancelled` so a cancelled group refuses the new work | Cancelled work keeps consuming time and memory instead of winding down |
| Marking an unsynchronized type `@unchecked Sendable` to silence the checker | Synchronize first with an actor or `Mutex`, then declare conformance, or split the type so only the safe part crosses | ThreadSanitizer reports the racing access when the suite runs under the thread sanitizer (run flag in testing.md) |

## Sources

- Task-group throttling pattern: <https://github.com/swiftlang/swift-migration-guide/blob/main/Guide.docc/RuntimeBehavior.md>
- Data isolation, actors, and `Sendable`: <https://github.com/swiftlang/swift-migration-guide/blob/main/Guide.docc/DataRaceSafety.md>
- `Mutex` and `Atomic` in `Synchronization`: <https://github.com/swiftlang/swift-evolution/blob/main/proposals/0433-mutex.md>
- Enabling Swift 6 mode per package and target: <https://github.com/swiftlang/swift-migration-guide/blob/main/Guide.docc/EnableDataRaceSafety.md>
- Sanitizer values for `swift test`: <https://docs.swift.org/latest/documentation/packagemanagerdocs/swifttest/>
