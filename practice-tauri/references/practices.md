# Tauri practices

Grounded on 2026-12-12.

Paired rows for designing the Rust command surface of a Tauri 2 app. Load this file when the task reviews existing code or designs the command or capability API. SKILL.md covers the conventions for new code; this file covers review-only judgment calls the conventions do not name.

| Bad practice | Best practice | Failure the bad one causes |
|---|---|---|
| A per-command permission granted with the object form but no scope entries | Pair the object form with a minimal `scope.allow` list; the file-system scope form lives in `security.md` and the runtime error for an unlisted path lives in `common-failures.md` | Calls fail at runtime, including the paths the feature needs <https://v2.tauri.app/plugin/file-system/> |
| `verify` logic living in the frontend `invoke` callback | Put the decision in the command handler or `.setup()`; the frontend only renders what the command returns | A renderer compromise flips the verdict; the capabilities model exists to minimize the impact of a frontend compromise <https://v2.tauri.app/security/capabilities/> |
| Commands that mutate shared state without returning the new state | Return the new value from the command so the frontend never re-reads a stale copy | The renderer keeps a copy that the command already replaced <https://v2.tauri.app/develop/state-management/> |
| A command reaching for a global handle to find its caller | Take `webview_window: tauri::WebviewWindow` as a command parameter and read its label | Routing logic guesses the caller instead of receiving it <https://v2.tauri.app/develop/calling-rust/> |
| A broadcast `emit` for an update only one window needs | `emit_to` for one webview label, or `emit_filter` with an `EventTarget` match for a list of labels | Every listener pays for traffic meant for one window <https://v2.tauri.app/develop/calling-frontend/> |

## Sources

- https://v2.tauri.app/plugin/file-system/
- https://v2.tauri.app/security/capabilities/ (the boundary model minimizes the impact of a frontend compromise)
- https://v2.tauri.app/develop/state-management/
- https://v2.tauri.app/develop/calling-rust/ (commands take `WebviewWindow`, `AppHandle`, and `State` as parameters)
- https://v2.tauri.app/develop/calling-frontend/ (`emit_to` targets one webview label; `emit_filter` selects by `EventTarget`)
