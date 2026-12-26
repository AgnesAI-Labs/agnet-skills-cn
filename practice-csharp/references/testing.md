# C# testing

Grounded on 2026-12-12.

The runner, the property-testing pick, and the `dotnet test` commands stay in `SKILL.md`. This file adds mutation testing, the async test shape, and clock control in time-dependent tests.

| Practice | Command or shape | Why it matters |
|---|---|---|
| Mutation-test the suite with Stryker.NET. | Install with `dotnet tool install -g dotnet-stryker`, or per project with `dotnet new tool-manifest`, `dotnet tool install dotnet-stryker`, and `dotnet tool restore`; run `dotnet stryker` from the unit test project directory. Stryker needs the .NET 10 runtime or newer to run, whatever the project targets. Store options in `stryker-config.json`; debug a bad run with `dotnet stryker --verbosity trace --log-to-file`. | Surviving mutants name the assertions the suite does not check. |
| Keep every async test awaitable. | `public async Task MyTest()`, so the runner observes the result. | An unawaitable test hides its outcome; the `void` failure mode lives in the fire-and-forget-void row in concurrency.md. |
| Control the clock in time-dependent tests. | Pass a `TimeProvider` into code that reads the clock; in tests substitute `FakeTimeProvider` and move time with `Advance`. | A test that reads the system clock directly passes or fails by the day it runs. |

## Sources

- Stryker.NET install, run directory, config file, trace logging: <https://stryker-mutator.io/docs/stryker-net/getting-started/>
- Async test support only for `Task`-returning methods: <https://learn.microsoft.com/en-us/archive/msdn-magazine/2013/march/async-await-best-practices-in-asynchronous-programming>
- Seams for static time references: <https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices>
- `TimeProvider` abstraction and testing support: <https://learn.microsoft.com/en-us/dotnet/api/system.timeprovider?view=net-11.0>
- `FakeTimeProvider` deterministic behavior and `Advance`: <https://learn.microsoft.com/en-us/dotnet/api/microsoft.extensions.time.testing.faketimeprovider?view=net-11.0-pp>
