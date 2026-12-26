# Zig hot-path performance

Grounded on 2026-12-12.

Load when the task optimizes a measured hot path.

Measure the binary built the way it ships, usually `-Doptimize=fast` per this skill's gates. Never compare Debug timings against release timings; the mode rules are in `security.md`.

| Change | How to measure it |
|---|---|
| Say what the arithmetic means: `+%`, `-%`, `*%` for intended wrap and `+\|`, `-\|`, `*\|` for intended saturation, instead of checked `+`, `-`, `*` in a hot loop <https://ziglang.org/documentation/0.17.1/> | Time the loop in a checked build before and after; the check branches disappear from the hot path |
| Keep safety on where it protects the measurement: validate overflow and bounds behavior in `debug` or `safe`, then benchmark the `fast` artifact; see `security.md` for the per-mode rules | Same input, two binaries; correctness evidence from the checked run, numbers from the release run |
| Bound allocation traffic in the loop: reuse caller-owned buffers across iterations instead of allocating per item | Time steady-state iterations; allocation count per iteration should be zero |
| Single-threaded binaries with `-fsingle-threaded`: thread-local variables become plain namespace variables and async calls cost a plain function call. The language reference's example also names a locking primitive that 0.17 no longer has; whether `std.Io.Mutex` sheds its overhead is `unconfirmed on 2026-12-12` <https://ziglang.org/documentation/0.17.1/> | Compare binary size and hot-loop time with and without the flag; use it only when no thread ever spawns |

## Shared references

Cross-language principles and failure modes live in `optimize-extremely/references/zero-copy-and-allocation.md` (allocation, slicing, layout, buffer reuse) and `optimize-extremely/references/simd-vectorization.md` (vectorization reports, dispatch, intrinsics). Use the shared copies in `optimize/references/` or `fastopt/references/` when those skills are active. This file keeps the Zig APIs and tool commands.

## Sources

- https://ziglang.org/documentation/0.17.1/
