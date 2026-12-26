# C# concurrency

Grounded on 2026-12-12.

The model in three sentences: async methods return `Task`, and `await` suspends the method until the task completes. By default the continuation posts back to the captured `SynchronizationContext`, or to the thread pool when there is none. GUI frameworks process one chunk at a time on their context thread, so blocking that thread while waiting on async work deadlocks, while ASP.NET Core sets no `SynchronizationContext` and `ConfigureAwait` changes nothing there.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Fire-and-forget void | `async void` outside event handlers. | `async Task`; handlers await one `Task` method that holds the logic. | Review: every `async void` that is not a handler. |
| Sync over async | `Wait()`, `Result`, or `GetAwaiter().GetResult()` on async work under a context. | `await`; `await Task.WhenAny` for the first completion; `await Task.Delay` for waits. | Hang repro under the real context; CA2007 when enabled. |
| Context capture in libraries | `await` without `ConfigureAwait(false)` in context-free library code. | Add `.ConfigureAwait(false)`; exempt UI handlers and ASP.NET Core paths. | CA2007, which is off by default on .NET 10 and .NET 11. |
| Lost cancellation | Accepting a token and calling inner overloads without it. | Forward the token as the last argument; CA2016 suggests missed forwards on .NET 10 and .NET 11 by default. | CA2016. |
| Unbounded queue | `Channel.CreateUnbounded`, or an open-ended task list, fed faster than drained. | `Channel.CreateBounded` with an explicit `BoundedChannelFullMode`: `Wait` applies backpressure, `DropNewest`, `DropOldest`, and `DropWrite` drop data by stated policy. | Review unbounded creations; watch memory growth under load. |
| Blocked pool threads | `Thread.Sleep` or sync I/O inside an async method. | `await Task.Delay` for waits; async I/O for I/O; `Task.Run` for CPU-bound work; `SemaphoreSlim` for async mutual exclusion. | Rising queue length with flat CPU usage in the `System.Runtime` counters; see performance.md for the exact counter names. |
| Locking on shared-identity objects | `lock(this)`, `lock(typeof(X))`, or a string literal, which code outside the type can also lock. | Lock a dedicated private `Lock` instance and hold it for the shortest time. | CA2002, which is off by default on .NET 10 and .NET 11. |

## Sources

- Context capture, deadlock shape, `async void`, `WhenAll` and `Delay` replacements, `SemaphoreSlim`, `Task.Run`: <https://learn.microsoft.com/en-us/archive/msdn-magazine/2013/march/async-await-best-practices-in-asynchronous-programming>
- CA2007 cause, fix, library versus app scope, ASP.NET Core note: <https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca2007>
- CA2016 forwarding rule and default suggestion severity: <https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca2016>
- `BoundedChannelFullMode` meanings: <https://learn.microsoft.com/en-us/dotnet/api/system.threading.channels.boundedchannelfullmode?view=net-11.0>
- `dotnet-counters` monitor output and counters: <https://learn.microsoft.com/en-us/dotnet/core/diagnostics/dotnet-counters>
- Lock objects to avoid and dedicated `Lock` guidance: <https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/lock>
- CA2002 weak-identity list and default state: <https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca2002>
