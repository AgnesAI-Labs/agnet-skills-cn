# C++ performance work

Grounded on 2026-12-12.

Read this file when the task optimizes a measured hot path. Profile first, change second, and measure again after each change.

| Change | How to measure it |
|---|---|
| Build with profile guided optimization: `-fprofile-generate` for the training build, `-fprofile-use` for the final build | compare wall time of the same workload before and after; keep the training input representative |
| Benchmark the hot path with google/benchmark before changing it | run the benchmark binary, record ns per op, rerun after the change on the same machine |
| Find the hot function and its cache behavior with Callgrind, the call graph and cache profiler | run the workload under Callgrind, fix the top entry, then rerun and confirm it dropped |
| Run `clang-tidy` with `clang-analyzer-optin.performance.Padding` on hot structs | confirm `sizeof` shrank, then measure the loop again |
| Replace per iteration allocation in a hot loop with a reused buffer sized up front | confirm the allocator frames leave the top of the profile and wall time drops |

```cpp
BENCHMARK(BM_Parse);
BENCHMARK_MAIN();
```

## Shared references

Cross-language principles and failure modes live in `optimize-extremely/references/zero-copy-and-allocation.md` (allocation, slicing, layout, buffer reuse) and `optimize-extremely/references/simd-vectorization.md` (vectorization reports, dispatch, intrinsics). Use the shared copies in `optimize/references/` or `fastopt/references/` when those skills are active. This file keeps the C++ APIs and tool commands.

## Sources

- `-fprofile-generate` and `-fprofile-use`: <https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html>
- `BENCHMARK` macro and `BENCHMARK_MAIN`: <https://github.com/google/benchmark>
- google/benchmark 1.10.0 is the picked harness: versions-and-sources.md in this skill
- Callgrind as a call graph and cache profiler: <https://valgrind.org/docs/manual/cl-manual.html>
- `clang-analyzer-optin.performance.Padding` check: <https://clang.llvm.org/extra/clang-tidy/checks/list.html>
