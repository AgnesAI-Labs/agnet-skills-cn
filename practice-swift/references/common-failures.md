# Swift common failures

Grounded on 2026-12-12.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `error: global variable 'x' is not concurrency-safe because it is non-isolated global shared mutable state` | A mutable global or `static var` is visible to concurrent code | Make it a `let`, isolate it to an actor or global actor, or guard it with `Mutex` | The Swift 6 mode error disappears without `@unchecked` or `nonisolated(unsafe)` |
| `` error: sending 'x' risks causing data races `` with a note about task-isolated uses | A value captured in one isolation domain is used in another, for example passing task-local state to a `@MainActor` function | Copy the value across the boundary, make the type `Sendable`, or move both the data and its operations into one actor | The region-isolation error no longer fires at the call site |
| `error: call to actor-isolated instance method 'x' in a synchronous nonisolated context` | Synchronous code calls across an actor boundary, such as `deinit` or a nonisolated callback reaching into an actor | Hop with `await` from an async context. In `deinit`, which cannot await, capture the isolated values in an unstructured `Task` that does not capture `self` | The call compiles; the `Task` does not capture `self` |
| `error: main actor-isolated default value in a nonisolated context` | A property default or initializer expression touches `@MainActor` state from outside it | Mark the initializer `nonisolated` when it touches no main-actor state, so it can run from any isolation domain | The static initializer compiles without the error |
| `error: main actor-isolated instance method 'x' cannot be used to satisfy nonisolated protocol requirement` | A protocol requirement is nonisolated but the conforming method needs the main actor | Add isolation to the requirement, split the requirement, or move the effect out of the witness | Conformance checks pass with matching isolation on both sides |
| Exit test fails or refuses to build when capturing surrounding values | Every value captured by an exit-test body must conform to both `Sendable` and `Codable`, and an exit test cannot run inside another exit test | List each captured value in the capture list with an explicit type, make the type `Sendable` and `Codable`, and keep exit tests unnested | `#expect(processExitsWith:)` runs the child body and reports its exit |

## Sources

- Global, sending, and isolation error texts and fixes: <https://github.com/swiftlang/swift-migration-guide/blob/main/Guide.docc/CommonProblems.md>
- Isolation domains and actor rules: <https://github.com/swiftlang/swift-migration-guide/blob/main/Guide.docc/DataRaceSafety.md>
- Exit-test `Sendable` capture rule: <https://github.com/swiftlang/swift-testing/blob/swift-6.4.3-RELEASE/Sources/Testing/Testing.docc/exit-testing.md>
