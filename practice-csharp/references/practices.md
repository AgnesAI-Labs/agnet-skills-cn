# C# review practices

Grounded on 2026-12-12.

Read this when the task reviews existing code or designs a public API. Everyday forms stay in `SKILL.md`. Concurrency hazards (blocking on async work, `async void`, context capture, cancellation, channels, pool threads) live in `concurrency.md`; this file holds construction and composition shapes only.

| Bad practice | Best practice | Failure the bad one causes |
|---|---|---|
| Build `new Regex(pattern)` on every call in a repeated path. | Use static `Regex` methods, whose compiled form the engine caches, or a `[GeneratedRegex]` partial method for patterns used often. | The engine recompiles the same pattern on each call. |
| `await` independent I/O operations one after another. | Start each operation, then `await Task.WhenAll` on the group. | Total latency is the sum of the parts instead of the slowest part. |
| Pass an `async` lambda where an `Action` is expected. | Use a delegate type that returns `Task`, such as `Func<Task>`. | Fire-and-forget semantics; see the fire-and-forget-void row in `concurrency.md`. |
| Catch `Exception` or `SystemException` to handle a failure. | Catch the most specific exception the call throws, or rethrow with `throw;` to keep the original stack trace. | A general catch hides runtime problems and makes debugging harder. |

## Sources

- Regex static caching and source generation: <https://learn.microsoft.com/en-us/dotnet/standard/base-types/best-practices-regex>
- `WhenAll` for multiple tasks, `async` lambda converted to `Action`: <https://learn.microsoft.com/en-us/archive/msdn-magazine/2013/march/async-await-best-practices-in-asynchronous-programming>
- General exception catches and the rethrow fix: <https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca1031>
- Rethrow shape that preserves stack details: <https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca2200>
