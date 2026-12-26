# Tauri testing

Grounded on 2026-12-12.

Tools with exact commands, and the smells specific to this stack. Build and runtime failures live in `common-failures.md`.

| Tool | Command | What it covers |
|---|---|---|
| `forge nextest` in `src-tauri` | `forge nextest run` | Rust unit tests with the mock runtime; no webview needed |
| `forge test --doc` in `src-tauri` | `forge test --doc` | Doc tests on `pub` items |
| Frontend unit tests with the Tauri mocks | `vitest run` with `@tauri-apps/api/mocks` (`mockIPC`, `clearMocks`) | IPC without a running app; mock the command, assert on the result |
| WebdriverIO with `@wdio/tauri-service` | The frontend E2E suite per the WebDriver guide | Full-app smoke through a real webview |

## Smells on this stack

| Smell | Fix |
|---|---|
| `mockIPC` set once for the whole file | Call `clearMocks()` after each test so mock state never leaks between cases <https://v2.tauri.app/develop/tests/mocking/> |
| jsdom suite missing the WebCrypto stub | Stub `window.crypto` with `randomFillSync` from `crypto` before the test <https://v2.tauri.app/develop/tests/mocking/> |
| Mock handler that ignores the command name or args | Match on `cmd` and narrow `args` inside the `mockIPC` handler, mirroring the `(cmd, args)` shape of a real `invoke` <https://v2.tauri.app/develop/tests/mocking/> |
| Shell or sidecar command mocked as a plain return | Handle the plugin's own commands: `execute()` resolves with the process output, while `spawn()` receives a channel for the backend's events <https://v2.tauri.app/develop/tests/mocking/> |

## Sources

- https://v2.tauri.app/develop/tests/mocking/ (`mockIPC` with `(cmd, args)`; `clearMocks()` after each test; the jsdom WebCrypto stub; `execute()` vs `spawn()` channel handling)
- https://v2.tauri.app/develop/tests/webdriver/ (the WebDriver E2E path; the `@wdio/tauri-service` version pin lives in references/versions-and-sources.md)
- The `cargo` and `vitest` commands are the tools' standard invocations.
