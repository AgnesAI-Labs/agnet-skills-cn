# Dart concurrency

Grounded on 2026-12-12.

The model in three sentences: an `async` function returns a `Future` and runs only until its first `await`; `await` suspends until the value is ready, and `try`, `catch`, and `finally` handle errors and cleanup. CPU-bound work moves to `Isolate.run`, which runs the computation in a new isolate and returns the result; only sendable values cross the boundary, so open files and sockets cannot. Streams emit values over time; `await for` processes each value until the stream closes, and `break` or `return` unsubscribes.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Unawaited async call | Calling an `async` function without `await` while later code assumes it finished. | `await` the call; the language tour points at the `unawaited_futures` lint rule for fire-and-forget calls. | `dart analyze` with that rule enabled. |
| Non-sendable isolate capture | A closure passed to `Isolate.run` that captures open files, sockets, or other non-sendable state. | A new function that takes all the required state as arguments. | The runtime failure `Invalid argument(s): Illegal argument in isolate message`. |
| Sequential independent waits | `await`ing independent futures one after another. | `await Future.wait([...])`, which returns results in iterable order; the default waits for all futures and completes with the first error while dropping the rest, `eagerError: true` fails fast, and `cleanUp` releases successful values but must not throw. | Review repeated `await`s on independent futures. |
| Long synchronous work on the event loop | A computation that blocks the main isolate while events wait. | Move it to `Isolate.run`; keep a long-lived `Isolate.spawn` channel only for repeated work. | Late events or a frozen UI while the computation runs. |

## Sources

- `async` return, `await` suspension, `try` handling, unawaited-call note, `unawaited_futures` pointer, `await for` rules: <https://dart.dev/language/async>
- `Isolate.run` boundary, captured-state failure text and fix: <https://api.dart.dev/dart-isolate/Isolate/run.html>
- `Future.wait` ordering, `eagerError`, `cleanUp` contract: <https://api.dart.dev/dart-async/Future/wait.html>
- Blocking work, event-loop model, and `Isolate.run` versus `Isolate.spawn`: <https://dart.dev/language/concurrency>
- Short-lived versus long-lived isolates and their overhead: <https://dart.dev/language/isolates>
