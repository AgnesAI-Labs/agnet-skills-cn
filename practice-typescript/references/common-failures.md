# TypeScript common failures

Grounded on 2026-12-12.

Symptoms for a build, test, or run failure whose cause is not yet known. The concrete `tsc`-error repair flow lives in `type-repair.md`; rows about slow linting or slow compiles live in `performance.md`.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `pnpm install` fails with `ERR_PNPM_CRATE_BUILD_NOT_APPROVED` | A `crate:` development dependency ships a build nobody approved (fails regardless of `strictDepBuilds`, and pnpm does not add the key automatically) | Add `crate:<name>: true` or `<name>@crate:<version>: true` to `allowBuilds` in `pnpm-workspace.yaml` | `pnpm install` exits 0 <https://pnpm.io/settings/build> |
| `pnpm install` fails with `ERR_PNPM_WORKSPACE_REMOTE_CACHE_TRUST` or `ERR_PNPM_WORKSPACE_REMOTE_SIDE_EFFECTS_TRUST` | Remote cache URL, team, or signing/trust keys were placed in `pnpm-workspace.yaml` | Move trust and server settings to the global `~/.config/pnpm/config.yaml` or `PNPM_REMOTE_CACHE_*` environment variables | `pnpm install` exits 0 <https://pnpm.io/settings/build> |
| Type-aware oxlint rules do not run in a package, while `tsc --noEmit` reports errors | `options.typeAware` or `options.typeCheck` was set in a nested config instead of the root config | Move `options.typeAware` (and `options.typeCheck` if used) to the root oxlint config only | `oxlint --type-aware` reports diagnostics for the package <https://oxc.rs/docs/guide/usage/linter/type-aware> |
| `oxlint --type-aware` fails to resolve workspace package types in a monorepo | Dependent workspace packages have not emitted their `.d.ts` files yet | Run `pnpm install` and `pnpm -r build` before `oxlint --type-aware` | `oxlint --type-aware` exits 0 with resolved workspace types <https://oxc.rs/docs/guide/usage/linter/type-aware> |
| `node --permission` fails with `ERR_ACCESS_DENIED` or `ERR_DLOPEN_DISABLED` | The Permission Model blocks filesystem, child-process, FFI, or native addon access unless granted | Pass the narrowest explicit allow flag (`--allow-fs-read=...`, `--allow-child-process`, `--allow-addons`, `--allow-ffi`) | The process runs with only the granted permissions <https://nodejs.org/api/cli.html> |
| `port.postMessage(buf, [buf.buffer])` throws `DataCloneError` in `worker_threads` | The underlying `ArrayBuffer` was marked untransferable (for example, a pooled `Buffer` from `Buffer.allocUnsafe()`) | Clone or copy into a dedicated `ArrayBuffer` instead of transferring the pooled backing store | `postMessage` succeeds without `DataCloneError` <https://nodejs.org/api/worker_threads.html> |

## Sources

- https://pnpm.io/settings/build (`ERR_PNPM_CRATE_BUILD_NOT_APPROVED` for `crate:` devDependencies added in pnpm 12.29.0; `ERR_PNPM_WORKSPACE_REMOTE_CACHE_TRUST` and `ERR_PNPM_WORKSPACE_REMOTE_SIDE_EFFECTS_TRUST`)
- https://oxc.rs/docs/guide/usage/linter/type-aware (`options.typeAware` and `options.typeCheck` supported in root config only; monorepos require `pnpm -r build` for `.d.ts` files)
- https://nodejs.org/api/cli.html (Permission Model `ERR_ACCESS_DENIED` and `ERR_DLOPEN_DISABLED` flags)
- https://nodejs.org/api/worker_threads.html (`markAsUntransferable` and `DataCloneError` on pooled `Buffer` transfers)
