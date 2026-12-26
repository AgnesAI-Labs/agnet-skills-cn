# Tauri concurrency

Grounded on 2026-12-12.

How commands, state, listeners, and streams share work at runtime. The one-line command rules live in SKILL.md; this file covers the interactions that break under load or ordering pressure.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| A `MutexGuard` held across `.await` | Holding a std `Mutex` guard while awaiting IO | Drop the guard before the await; use `tokio::sync::Mutex` for IO resources shared across await points | The state page quotes the Tokio rule: an async mutex is for shared mutable access to IO resources, and for holding a guard across await points <https://v2.tauri.app/develop/state-management/> |
| An `Arc` wrapped around state for commands | `Arc<Mutex<T>>` stored and cloned by hand | Store the plain value with `.manage`; Tauri wraps it, and `AppHandle` is deliberately cheap to clone into a new thread | Review for manual `Arc` around `.manage` state <https://v2.tauri.app/develop/state-management/> |
| Relying on event order across windows | Two `emit` calls to a listener that is `async` | Keep the listener `sync`, or move ordered streaming to a `Channel` | Under rapid emission async listeners may process out of order <https://v2.tauri.app/develop/calling-frontend/> |
| Event throughput as a stream | Progress events in a hot loop | `tauri::ipc::Channel` for the stream; the event path evaluates JS under the hood and JSON-copies every payload | Channels exist for ordered streaming such as download progress, child process output, and WebSocket messages <https://v2.tauri.app/develop/calling-frontend/> |

## Sources

- https://v2.tauri.app/develop/state-management/ (the std-`Mutex`-vs-async-mutex rule with the Tokio quote; no manual `Arc` around `.manage` state; cheap-to-clone `AppHandle`)
- https://v2.tauri.app/develop/calling-frontend/ (async listeners may process out of order; the event path evaluates JS and JSON-copies payloads; channels deliver ordered data for streaming)
