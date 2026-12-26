# LoGOs testing

Grounded on 2026-12-12.

Run the base gates in `SKILL.md` first. This file adds selection and diagnosis for tests.

## Test tools

| Tool | Command | Note |
|---|---|---|
| `logos vet` | `Base gate in SKILL.md` | Compiles each LoGOs package production source first with the build header, then test variants with the test header; runs no analyzers on LoGOs sources and suppresses compiler messages unless `-x` or `-n` is set <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| JSON diagnostics | `logos build --json-diagnostics`, `logos lint --json-diagnostics` | One object per line on stderr with schema version `1.0`; `logos conc` keeps its review brief on stdout while findings move to stderr <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Race detector | `Base gate in SKILL.md` | Runs under `[build] cgo = "forbid"` by linking only `runtime/cgo` when a C compiler or `zig` is in `PATH`; darwin needs no cgo, and explicit `CGO_ENABLED=0` fails with an error naming it <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Concurrency monitor | `Base gate in SKILL.md` | Place conc flags before `-args` or `--`; adds `-count=1` unless already set; exits with the test status when nonzero, else `1` on any finding and `0` when clean <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/cmd/go/internal/logos/conccmd/conc.go> |
| Schedule shaking | `GOMAXPROCS=1 timeout 600 logos conc test -shake=1 -count=1 ./...` | Yields at group and lock hooks from a decimal seed, or from the clock on bare `-shake` (printed on stderr); pin `GOMAXPROCS=1` so cross-processor stealing does not hide order faults <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/plugins/logos/skills/logos-concurrency/SKILL.md> |
| Concurrency autofix | `logos conc --fix`, `logos conc --ai-patch` | `--fix` rewrites only plain `<-x` receives that meet every guard: `.lgo` file, one-line header 1 to 21 lines above with a non-`_` `context.Context` parameter, no result or one `error` result; `--fix` and `--ai-patch` are exclusive; `--ai-patch` prints the brief without touching files <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Ejected parity test | `logos eject -o <dir>`, then upstream `go test ./...` in `<dir>` | Native and ejected programs share the checker and lowering, so behavior must match across both <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |

Test processes preserve the inherited `GOEXPERIMENT` value, including absence and explicit empty values, and the test input cache hashes that value, so set the experiment explicitly when comparing matrix legs <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>.

## Test smells

- Omitting `./...` on `logos lint` or `logos test -race`: with no package pattern both check only the current directory, not subpackages <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/plugins/logos/skills/logos-concurrency/SKILL.md>.
- Treating a `-shake` seed as an exact replay: each hook mixes in the goroutine ID and hook count, so rerunning the printed seed retries the perturbation rather than replaying one schedule <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/plugins/logos/skills/logos-concurrency/SKILL.md>.
- Parsing `logos conc` text output breaks under flags: with `--json-diagnostics` each finding becomes one object on stderr, and with `-json` each stdout line becomes a `test2json` event <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>.
- Committing a `--fix` result without review: `--fix` rewrites only lines that still hold the reported receive and refuses generated files, files outside the main module, and files changed mid-run <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>.

## Sources

- `logos vet` compilation order and headers: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- JSON diagnostics schema: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Concurrency monitor flags, output, and fix guards: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- `GOEXPERIMENT` inheritance in test processes: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Eject output contract: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Race detector under cgo forbid policy: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/cmd/go/testdata/script/logos_race_cgo_forbid.txt>
- Concurrency CLI flags and schedule shaking: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/cmd/go/internal/logos/conccmd/conc.go>
- Official LoGOs concurrency testing guide: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/plugins/logos/skills/logos-concurrency/SKILL.md>
