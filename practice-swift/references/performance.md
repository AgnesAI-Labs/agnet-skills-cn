# Swift performance

Grounded on 2026-12-12.

Profile before changing code. On macOS use the Time Profiler instrument in Instruments and turn the capture into a flame graph; on Linux use `perf`. Both flows are described in the server performance guide. Benchmark one change at a time against the previous build, and always measure the release configuration (`swift build -c release`), never a debug build. For allocation-heavy workloads, also benchmark the default allocator against a custom malloc interposed with an environment variable before committing to it.

| Change | When it pays off | How to measure it |
|---|---|---|
| Store reference types in `ContiguousArray<C>` instead of `Array<C>` | Hot collections of classes with no Objective-C bridging need | Time the hot loop before and after; bridging overhead disappears from the profile |
| Keep collections of values in typed `Array<Value>` of value types | Untyped or `NSArray`-bridged collections on a hot path | Allocation and retain-release counts drop in Instruments or `perf` |
| Enable whole-module optimization for release builds | Cross-module call chains where per-file compilation blocks specialization | Benchmark the release build with the flag on against the same build without it |
| Give large copied values a dedicated copy-on-write box instead of passing big structs by value | A large struct crosses several calls per iteration and copies dominate the profile | Copy counts and cycle time in the hot loop before and after |
| Swap in a custom malloc for an allocation-heavy service without benchmarking | Allocation-heavy workloads where the allocator dominates the profile | Benchmark default against custom through an environment-variable interpose on the same workload; keep the change only on a measured win |

## Sources

- Instruments, `perf`, flame graphs, and allocator benchmarking: <https://www.swift.org/documentation/server/guides/performance.html>
- Value types in `Array`, `ContiguousArray`, whole-module optimization, copy-on-write, and allocator benchmarking: <https://github.com/swiftlang/swift/blob/main/docs/OptimizationTips.rst>
