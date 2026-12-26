# Tauri common failures

Grounded on 2026-12-12.

The build, test, and run failures an agent hits most, with the cause, the fix, and a confirm step. Design advice lives in `practices.md`; permission hazards live in `security.md`; mock hygiene lives in `testing.md`.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `error[E0255]`: the name `__cmd__<name>` is defined multiple times | A `#[tauri::command]` is marked `pub` in `lib.rs`; the generated glue code collides on the macro name | Apply the command visibility rule in SKILL.md (What changed table) | `forge check` passes <https://v2.tauri.app/develop/calling-rust/> |
| An async command refuses the signature: borrowed `&str` or `State<'_, T>` | Async commands reject borrowed parameter types | Apply the async-command rule in SKILL.md (What changed table) | `forge check` passes <https://v2.tauri.app/develop/calling-rust/> |
| The command compiles, but the promise rejects with an opaque error | The error type does not implement `serde::Serialize` | Apply the error-type rule in SKILL.md (What changed table) | The frontend catches a readable message, not an object dump <https://v2.tauri.app/develop/calling-rust/> |
| The app builds, but `invoke` from a real window fails while the mock test passes | The window is missing the permission, or the capability does not include its label | Add the command or plugin permission to the window's capability file | The real window reproduces the mock result <https://v2.tauri.app/security/capabilities/> |
| A capability file has no effect at runtime | `app.security.capabilities` names a subset, so only the named capabilities are used | Apply the capability enable rule in SKILL.md (What changed table) | The window gains exactly the named permissions <https://v2.tauri.app/security/capabilities/> |
| The updater refuses a plain HTTP endpoint in a release build | TLS is enforced in production mode | Apply the updater rule in references/security.md (unsigned or plaintext updater) | The release build contacts only HTTPS endpoints <https://v2.tauri.app/plugin/updater/> |
| An `fs` call fails at runtime with a `forbidden path` error though the permission is enabled | The permission has no `allow` scope listing the path | Add the path to the scope allow list, per references/security.md (fs permission with no configured scope) | The scoped call succeeds and siblings stay blocked <https://v2.tauri.app/plugin/file-system/> |

## Sources

- https://v2.tauri.app/develop/calling-rust/ (the `pub`-in-`lib.rs` glue-code error text; borrowed arguments rejected in async commands; every returned value must implement `serde::Serialize`)
- https://v2.tauri.app/security/capabilities/ (capabilities auto-enable unless `app.security.capabilities` names a subset; every window needs its own permission grant)
- https://v2.tauri.app/plugin/updater/ (TLS enforced in production; the signature cannot be disabled)
- https://v2.tauri.app/plugin/file-system/ (a permission without a scope allows no path)
