# C# performance

Grounded on 2026-12-12.

Profile before changing anything. Run the counters live, then take a trace of the same load.

```sh
dnx dotnet-counters monitor --process-id 1234 --counters System.Runtime
dotnet-trace collect --process-id 1234 --profile dotnet-sampled-thread-time
```

`dnx` runs the tool without a permanent install on SDK 10.0.100 and later. The tool and the target must run as the same user or root, and share `TMPDIR` on Linux and macOS. Useful `System.Runtime` counters are CPU usage, GC heap size, generation collection counts, percent time in GC, `dotnet.thread_pool.queue.length`, and `dotnet.monitor.lock_contentions`. The default trace profiles are `dotnet-common` plus `dotnet-sampled-thread-time`; other built-ins are `gc-verbose`, `gc-collect`, and `database`.

| Signal | Change | How to measure |
|---|---|---|
| Slow first JSON serialization, reflection cost, trim warnings on the serialize path. | Source-generated `System.Text.Json`: a partial `JsonSerializerContext` class with `[JsonSerializable]` on each root type, and `GenerationMode.Serialization` for a serialize-only fast path. | Compare first-call latency and allocated bytes before and after under the same input. |
| Rising percent time in GC with growing generation 2 collections in the counters. | Cut allocations on the measured path, starting with the source-generated JSON row above. | `System.Runtime` GC counters before and after the change under the same load. |
| Growing `dotnet.thread_pool.queue.length` with flat CPU usage. | See the blocked-pool-threads row in concurrency.md. | Queue length and CPU time in the `System.Runtime` counters. |
| Frequent generation 2 collections while the app allocates short-lived large buffers. | Reuse buffers instead of allocating per operation; objects of 85,000 bytes or more land on the large object heap, which is collected only with generation 2. | Generation 2 collection counts in the `System.Runtime` counters before and after the change under the same load. |

## Sources

- `dotnet-counters` one-shot run, monitor output, counter names: <https://learn.microsoft.com/en-us/dotnet/core/diagnostics/dotnet-counters>
- `dotnet-trace collect` profiles, providers, formats: <https://learn.microsoft.com/en-us/dotnet/core/diagnostics/dotnet-trace>
- Large object threshold, collection timing, and reuse guidance: <https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/large-object-heap>
- Source-generated `System.Text.Json` shape and fast path mode: <https://learn.microsoft.com/en-us/dotnet/standard/serialization/system-text-json/source-generation>
