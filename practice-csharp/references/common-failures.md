# C# build and test failures

Grounded on 2026-12-12.

This file owns the failure signature and the confirmation. Cause and fix live in the owning file named in each row.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `Detected package downgrade: 'PackageB' from 4.0.0 to 3.5.0.`, possibly an error when warnings are errors. | Direct-dependency-wins: a direct reference pins a lower version than a transitive one requests. | Add a direct `PackageReference` to the higher version of that package. | Restore and rebuild show no NU1605. |
| A regex answers valid input at once but hangs for seconds on a short near-valid input. | See the regex row in `security.md`. | See the regex row in `security.md`. | The same input set of valid, invalid, and near-valid samples completes in bounded time. |
| An async call hangs; the debugger shows an `await` that never completes, while the same code passes in a console repro. | See the sync-over-async row in `concurrency.md`. | See the sync-over-async row in `concurrency.md`. | The hang is gone under the real UI or request context, with no blocking call left on the path. |

## Sources

- NU1605 text and the direct-dependency-wins rule: <https://learn.microsoft.com/en-us/nuget/reference/errors-and-warnings/nu1605>
- Regex backtracking blowup on near-valid input: <https://learn.microsoft.com/en-us/dotnet/standard/base-types/best-practices-regex>
- Deadlock shape, console versus GUI behavior, debugger symptom: <https://learn.microsoft.com/en-us/archive/msdn-magazine/2013/march/async-await-best-practices-in-asynchronous-programming>
