# Tauri security

Grounded on 2026-12-12.

The stack's own hazards: capabilities, the fs and shell scopes, the CSP wiring, the updater signing, and the signing keys. Design advice lives in `practices.md`; build errors live in `common-failures.md`.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Every window allowed every command | A registered command with no manifest restriction; the default allows all windows | Declare `AppManifest::commands` in `build.rs` to restrict the exposed set | Review `build.rs` for `AppManifest::commands` <https://v2.tauri.app/security/capabilities/> |
| One window listed in several capabilities | Overlapping `windows` entries across capability files merge every boundary | One capability file per window or platform, with no overlapping labels | Review `src-tauri/capabilities/` for repeated labels <https://v2.tauri.app/security/capabilities/> |
| Remote host granted broad permissions | `"remote": { "urls": ["https://*.example.com"] }` with plugin defaults | Narrow `remote.urls` to the trusted host with per-command permissions | Review the capability's `remote` block; Tauri cannot distinguish an embedded `<iframe>` from the window on Linux and Android <https://v2.tauri.app/security/capabilities/> |
| fs permission with no configured scope | `fs:allow-read-file` with an empty `allow` scope | An allow scope entry per path in `{ "path": "..." }` form; `deny` takes precedence over `allow` | Review the scope `allow` list; unlisted paths stay blocked at runtime <https://v2.tauri.app/plugin/file-system/> |
| A shell command enabled with no scope | `shell:allow-open` and `shell:allow-spawn` enable their commands with no pre-configured scope | Add an explicit scope for the exact binary and arguments; prefer `tauri-plugin-opener` (`openPath`, `openUrl`, `revealItemInDir`) for opening files and URLs (the opener preference is the SKILL.md `shell.open` row) | Review the shell permission entries <https://v2.tauri.app/plugin/shell/> |
| Missing or permissive CSP | No `app.security.csp`, remote script sources, or `app.withGlobalTauri` set to true; `'wasm-unsafe-eval'` added for a JS-only frontend | `app.security.csp` with a tight policy; Tauri hashes local scripts and adds nonces to styles and external scripts at build time; keep `app.withGlobalTauri` false; add `'wasm-unsafe-eval'` to `script-src` only for Rust or WebAssembly frontends | Review `app.security.csp`; remote content is an attack vector <https://v2.tauri.app/security/csp/> |
| Unsigned or plaintext updater | `createUpdaterArtifacts` off, an HTTP endpoint, or `dangerousInsecureTransportProtocol` outside local testing | `bundle.createUpdaterArtifacts: true`, pinned `pubkey`, HTTPS `endpoints`; the signature cannot be disabled | `forge tauri build` emits the bundle plus its `.sig` <https://v2.tauri.app/plugin/updater/> |
| Private signing key shared or committed | The key leaves the release machine, or the updater ships unsigned | Never share the private key; the updater signature cannot be disabled | Review the release process; the updater signature cannot be disabled <https://v2.tauri.app/plugin/updater/> |

## Sources

- https://v2.tauri.app/security/capabilities/
- https://v2.tauri.app/plugin/file-system/
- https://v2.tauri.app/plugin/shell/
- https://v2.tauri.app/security/csp/
- https://v2.tauri.app/plugin/updater/
