# Concurrency

Grounded on 2026-12-12.

PowerShell runs one pipeline at a time unless the task opts into parallelism. `ForEach-Object -Parallel`, available since 7.0, runs each input item in a pooled runspace. Since 7.1 the pool is reused and its size is the `-ThrottleLimit` value, which defaults to 5. Sequential `ForEach-Object` script blocks run in the caller scope, while parallel blocks are isolated and see caller variables only through the `Using:` scope modifier. Parallel blocks use the caller working directory by default.

## Hazard rows

| Unsafe form | Safe form | Detector | Source |
|---|---|---|---|
| Reading a caller variable such as `$Message` directly inside `-Parallel` | Reference it as `$Using:Message`, as in `1..8 \| ForEach-Object -Parallel { "$Using:Message $_" }` | `UseUsingScopeModifierInNewRunspaces` (Warning, always enabled), plus a trial run comparing output with and without the modifier | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/foreach-object> |
| Passing `-UseNewRunspace` over thousands of small items, or leaving `-ThrottleLimit` at 5 for heavy work | Omit `-UseNewRunspace` so the pool is reused, and set `-ThrottleLimit` to cap concurrent scripts, as in `-ThrottleLimit 4` | `Measure-Command { ... }` around both forms on a scaled-down input | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/foreach-object> |
| Assuming parallel output arrives in input order, or mutating one shared counter from every block | Collect per-item output and order or aggregate it after the loop, keyed by `$_` | Run the loop twice and diff the order; a mismatch confirms the dependence | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/foreach-object> |
| A long .NET call such as `HttpClient.GetStringAsync(...).GetAwaiter().GetResult()` that ignores pipeline stop | Pass `$PSCmdlet.PipelineStopToken` to a .NET overload that accepts a cancellation token so `Ctrl+C` ends the wait instead of blocking until return | Manual stop test under `Ctrl+C` in an advanced function | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_advanced> |
| Sequential `ForEach-Object` blocks that create variables for later use | Capture the loop output into a variable instead of creating variables inside the blocks, or move the work into a function so block variables stay local | Run the loop twice in one session and diff `Get-Variable` before and after | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/foreach-object> |
| A `-Parallel` loop over slow or remote work with no time bound, where one stuck item stalls the batch | Set `-TimeoutSeconds` to bound the whole parallel run; a timeout stops all running scripts and remaining input is ignored | Trial run with a small `-TimeoutSeconds` on a scaled-down input | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/foreach-object> |

## Example

Bounded parallel run with caller-variable capture:

```powershell
$Message = "Output:"
1..8 | ForEach-Object -Parallel {
    "$Using:Message $_"
    Start-Sleep 1
} -ThrottleLimit 4
```

## Sources

- `-Parallel` since 7.0, `Using:` modifier, `ThrottleLimit` pool size with default 5, `-UseNewRunspace`, reuse since 7.1, caller working directory, non-deterministic execution and stream order: <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/foreach-object>
- `UseUsingScopeModifierInNewRunspaces` (Warning, always enabled): <https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme>
- `$PSCmdlet.PipelineStopToken` since 7.6-preview.4 for stop-aware .NET calls: <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_advanced>
