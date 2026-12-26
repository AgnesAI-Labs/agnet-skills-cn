# LoGOs common failures

Grounded on 2026-12-12.

Each row names the symptom, the cause, the fix, and how to confirm. Everyday forms stay in `SKILL.md`.

## Failures

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `correctness::duplicate_stem_filename` naming two files | Two active files share a stem and differ only by alias extension | Keep one `.lgo` spelling and delete the alias copy | `logos build ./...` passes <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| `correctness::extension_not_enabled` with `<file>: extension <ext> is not enabled by logos.toml strict_files` | A source file uses an alias extension that `strict_files` does not list | Add the extension to `strict_files`, or rename the file to `.lgo` | `logos build ./...` passes <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| `restriction::cgo_usage` with `cgo is disabled` | `import "C"` in a LoGOs package outside `cgo_allowlist` | Set `[build] cgo` to `restricted` with a matching `cgo_allowlist` glob, or move the C code to a Go package | `logos build ./...` passes <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| `configuration::forbid_lowered` | `logos.toml [lints]` lowers `correctness` or `concurrency` below `forbid` | Restore `forbid` for those two groups | `logos lint ./...` passes <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| `[comptime::ctfe_step_limit]` or `[comptime::const_too_large]` | A const composite or `const func` exceeds `max_ctfe_steps` or the 1 MB value cap | Shrink the constant, or raise `max_ctfe_steps` in `logos.toml` | `logos build ./...` passes <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| `correctness::region_escape` on a `logos/arena` value | A `Region` is stored outside a local, returned, sent on a channel, or captured by a `go` statement or an escaping closure | Keep the region in its owner block and return computed values, not the region | `logos build ./...` passes <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Run-time panic `logos: group stage limit must be positive` | A group stage range starts with `limit <= 0` | Pass a positive `limit = N` on the stage | The failing test passes under `logos test` <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| `portability::fork_stdlib_api` during `logos eject` | Code references a fork-only standard-library selector that has no upstream Go spelling | Replace the selector with an upstream Go equivalent, or use a supported call shape such as direct `net/http.Server.EnableHTTP2ExtendedConnect()` | `logos eject -o` and upstream `go build ./...` pass <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |

## Sources

- Loader, alias extensions, and `strict_files`: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- `cgo` policy and `cgo_allowlist`: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Lint severities and `forbid` rule: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Const evaluation limits: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Region escape rule: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Group stage limit panic: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Eject fork-only stdlib rejection: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
