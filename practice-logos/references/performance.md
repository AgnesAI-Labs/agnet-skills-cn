# LoGOs performance

Grounded on 2026-12-12.

## How to profile

- Build A/B pairs with explicit `-O` (`-O=0`, `-O=1`, `-O=2`, `-O=3`, `-O=s`); the flag beats `logos.toml` `opt_level`, and one level applies to every package of the build <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>.
- Time with `hyperfine --warmup 3 --min-runs 10 --export-json timing.json`, then corroborate with `logos test -bench` (or `go test -bench` for Go packages) with `-run='^$'` and `-benchmem` at a fixed `-benchtime` and `-count=10`; require standard deviation at most 20 percent of the median before scoring <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/IMPLEMENTATION.md>.
- Locate heap use with `logos lsp` inlay allocation badges `[stack]`, `[arena]`, `[heap]`, and `[rodata]`, and enforce hot functions with `//logos:zeroalloc`, which fails with `[perf::zeroalloc_violation]` <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>.
- Capture CPU profiles separately from timed runs with `-cpuprofile=cpu.out` so profiling overhead does not skew latency samples <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/IMPLEMENTATION.md>.

## Changes that matter

| Change | How to measure it |
|---|---|
| Raise `-O` for inline budget and stack buffer: `O2` sets budget 120 and a 256 byte variable `make` buffer, `O3` sets 400 with 80 inside recursive cycles and 4096 bytes; standard library packages and functions in a recursive cycle keep 32 bytes | Same workload, same flags, frozen iteration count; keep the candidate only at a median ratio of at least 1.05 <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Contrast `target_cpu` `baseline` (`GOAMD64=v1`, `GOARM64=v8.0`) and `native` for vector forms; `native` is the host CPU, falls back to baseline when cross-compiling for another architecture, and explicit `GOAMD64`/`GOARM64` env vars win | Measure on the target host, since `native` follows host hardware <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| `[build] arena` (default `true`, sets `GOEXPERIMENT=logosarena`) enables implicit frame/loop placement and `logos/arena` placement regions | `perf::arena_fallback` reports escaping `logos/arena` calls; compare `B/op` and `allocs/op` with the experiment on and off <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Keep serialized structs eligible for static `MarshalJSON`: no interfaces, no maps with non-string keys, no embedded fields, and invalid JSON tag names (such as `U+2028` or `U+2029`) skip static `MarshalJSON` for the reflective path | Benchmark marshal against the reflective fallback path <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Prefer const maps for fixed lookup tables: up to 8 keys lower to a `switch`, more keys to a static perfect hash table, and lookup cost does not grow with key count | Benchmark lookup latency and init heap bytes; range visits keys in sorted order <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |

## Sources

- Optimization levels and CPU targets: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Measurement procedure and acceptance gate: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/IMPLEMENTATION.md>
- Arena rules and fallback report: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Static JSON eligibility: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Const map lowering: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
