# C performance work

Grounded on 2026-12-12.

Read this file when the task optimizes a measured hot path. Profile first, change second, and measure again after each change.

| Change | How to measure it |
|---|---|
| Build with profile guided optimization: `-fprofile-generate` for the training build, `-fprofile-use` for the final build | compare wall time of the same workload before and after; keep the training input representative |
| Find the hot function and its cache behavior with Callgrind, the call graph and cache profiler | run the workload under Callgrind, fix the top entry, then rerun and confirm it dropped |
| Run `clang-tidy` with `clang-analyzer-optin.performance.Padding` on hot structs | confirm padding shrank with `pahole` or `sizeof` checks, then measure the loop again |
| Replace per iteration `malloc` and `free` in a hot loop with a reused buffer or arena | confirm the allocator frames leave the top of the profile and wall time drops |
| Hoist `strlen` and other linear scans out of loops over the same string | confirm the scan no longer repeats per iteration in the profile |

```sh
gcc -O2 -fprofile-generate -o app_train app.c
./app_train < representative-input
gcc -O2 -fprofile-use -o app app.c
```

## Shared references

Cross-language principles and failure modes live in `optimize-extremely/references/zero-copy-and-allocation.md` (allocation, slicing, layout, buffer reuse) and `optimize-extremely/references/simd-vectorization.md` (vectorization reports, dispatch, intrinsics). Use the shared copies in `optimize/references/` or `fastopt/references/` when those skills are active. This file keeps the C APIs and tool commands.

## Sources

- `-fprofile-generate` and `-fprofile-use`: <https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html>
- Callgrind as a call graph and cache profiler: <https://valgrind.org/docs/manual/cl-manual.html>
- `clang-analyzer-optin.performance.Padding` check: <https://clang.llvm.org/extra/clang-tidy/checks/list.html>
- `malloc`, `strlen`, and string semantics in standard C: <https://www.open-std.org/jtc1/sc22/wg14/>
