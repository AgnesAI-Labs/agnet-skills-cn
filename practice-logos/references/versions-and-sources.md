# LoGOs versions and sources

Grounded on 2026-12-12.

Loaded only when refreshing the skill or checking where a fact came from.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| LoGOs toolchain, base release | go1.27.5 | 2026-12-08 | not published | `VERSION` in the LoGOs `release-branch.go1.27`; Go release page |
| Go language baseline | 1.27.0 | 2026-08-19 | Go 1.29 ships | Go release page; `src/go.mod` |
| Eject floor, oldest toolchain that builds ejected output; ship with 1.27.5 or newer for its security fixes | Go 1.27.2 | 2026-10-08 | not published | `logos-doc/SPEC.md` header |
| Upstream behavior oracles | 1.27.2 and 1.27.3 build ejected output; 1.27.5 is the oracle | not dated | not dated | `logos-doc/IMPLEMENTATION.md`, G2 |
| `gopls` behind `logos lsp` | 0.24.0 | 2026-10-14 | not published | `https://proxy.golang.org/golang.org/x/tools/gopls/@v/v0.24.0.info` |
| `golangci-lint` for the fork's Go packages | 2.15.0, built with go1.27.2 | 2026-10-16 | not published | `AGENTS.md`; `https://github.com/golangci/golangci-lint/releases/tag/v2.15.0` |
| Zig, fallback C compiler for cgo | 0.17.0 | 2026-10-01 | not published | `logos-doc/IMPLEMENTATION.md`; `https://ziglang.org/download/index.json` |
| Node, wasm guest runner and CI pin | 26.13.1 | 2026-11-10 | not published | `https://nodejs.org/dist/index.json`; `IMPLEMENTATION.md` CI pin |

Newer releases exist on 2026-12-12 and the pins above stay until a task asks: `gopls` 0.25.0 (2026-12-04) and `golangci-lint` 2.16.0 (2026-12-09). The Node row records the version that the LoGOs CI pins. For your own wasm guest runs, install Node 26.15.1 or later instead: every 26.x before 26.15.1 has CVE-2026-143945, a critical memory corruption in `JSON.parse`, fixed on 2026-12-17 (https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability).

Go 1.27 stays supported until two newer major releases ship, so until Go 1.29 ships. endoflife.date lists 1.27 as maintained with no end date. No end date is published for the other rows.

## Pick checks on 2026-12-12

- `logos test -race` is confirmed under `[build] cgo = "forbid"` (`logos-doc/SPEC.md` Sec 1.1; `src/cmd/go/testdata/script/logos_race_cgo_forbid.txt`; `plugins/logos/skills/logos-concurrency/SKILL.md`).
- `testing.F` fuzz targets in `_test.lgo` files are confirmed (`test/logos/run/json_marshal_test.lgo`; `logos-doc/IMPLEMENTATION.md` M11-S1).
- `simd/archsimd` lowering for fixed-array operators under `GOEXPERIMENT=simd` on `amd64` and `arm64` is confirmed (`logos-doc/SPEC.md` Sec 2.4; `plugins/logos/skills/logos-performance/SKILL.md`).

## Sources

- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/VERSION`
- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md`
- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/IMPLEMENTATION.md`
- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/golangci.yml`
- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/AGENTS.md`
- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/go.mod`, `src/cmd/go.mod`
- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/cmd/go/internal/logos/command.go`
- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/logos/rt/` (`rt.go`, `group.go`, `freeze.go`, `viewas.go`, `errtrace_runtime.go`)
- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/logos/sync/sync.go`, `src/logos/arena/arena.go`, `src/logos/io/io.go`, `src/logos/enum/enum.go`, `src/logos/json/json.lgo`
- `https://go.dev/doc/devel/release`
- `https://go.dev/dl/?mode=json`
- `https://endoflife.date/api/v1/products/go/releases/1.27/`
- `https://proxy.golang.org/golang.org/x/tools/gopls/@v/v0.24.0.info`
- `https://github.com/golangci/golangci-lint/releases/tag/v2.15.0`
- `https://nodejs.org/dist/index.json`
- `https://ziglang.org/download/index.json`
- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/cmd/go/testdata/script/logos_race_cgo_forbid.txt`
- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/test/logos/run/json_marshal_test.lgo`
- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/plugins/logos/skills/logos-concurrency/SKILL.md`
- `https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/plugins/logos/skills/logos-performance/SKILL.md`
