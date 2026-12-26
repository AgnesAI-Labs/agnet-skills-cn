# Testing

Grounded on 2026-12-12.

The gate commands and the Pester 6 run model live in `SKILL.md`. This file adds the configuration knobs, parallel and shuffle options, and smell checks that the gate does not state. Versions follow the picks in `SKILL.md` (Pester 6.3.0).

## Configuration commands

| Task | Command | Source |
|---|---|---|
| Run only one tag, or drop one tag | `$c.Filter.Tag = 'Acceptance'`, `$c.Filter.ExcludeTag = 'WindowsOnly'` | <https://pester.dev/docs/usage/configuration> |
| Keep going after a failed `Should` so one test reports every bad value | `$c.Should.ErrorAction = 'Continue'` (default is `Stop`) | <https://pester.dev/docs/usage/configuration> |
| Emit NUnit or JUnit results for CI | `$c.TestResult.OutputFormat = 'NUnitXml'` with `$c.TestResult.OutputPath = 'testResults.xml'` | <https://pester.dev/docs/usage/configuration> |
| Emit JaCoCo or Cobertura coverage toward the 75 percent target | `$c.CodeCoverage.OutputFormat = 'JaCoCo'` with `$c.CodeCoverage.CoveragePercentTarget = 75` | <https://pester.dev/docs/usage/configuration> |
| Return the result object for custom triage | `$c.Run.PassThru = $true`, or `$c.Run.Throw = $true` to throw instead of exiting | <https://pester.dev/docs/usage/configuration> |
| Run test files in parallel, capped at the machine width (experimental) | `$c.Run.Parallel = $true` with `$c.Run.ParallelThrottleLimit = 0` for processor count | <https://pester.dev/docs/usage/configuration> |
| Surface hidden order dependence with a repeatable seed (experimental) | `$c.Run.Shuffle = $true` with `$c.Run.ShuffleSeed = 42` | <https://pester.dev/docs/usage/configuration> |

In Pester 6, setting any non-default option in the `TestResult` or `CodeCoverage` section enables that feature, so a configured report is never silently skipped. `Run.Exit` still sets `$LASTEXITCODE` even when `$false`. <https://pester.dev/docs/usage/configuration>

Both knobs are marked experimental on the configuration page. A file opts out of parallel runs with a `#pester:no-parallel` comment and out of shuffling with a `#pester:no-shuffle`. Parallel runs fall back to sequential on Windows PowerShell 5.1 and when non-file containers are used. <https://pester.dev/docs/usage/configuration>

## Smell checks

| Smell | Why it fails here | Fix | Source |
|---|---|---|---|
| Tests pass alone but fail in the full run | Files share setup through discovery-time imports, and parallel workers start from an empty runspace | Confirm with `$c.Run.Shuffle = $true` and a fixed seed, then give each file its own imports or a `Pester.BeforeContainer.ps1` under `Run.RepoRoot` | <https://pester.dev/docs/usage/configuration> |
| One `Should` failure hides the rest of the values | `Should.ErrorAction` defaults to `Stop`, which ends the test at the first failure | Set `$c.Should.ErrorAction = 'Continue'` to fail at the end of the test instead | <https://pester.dev/docs/usage/configuration> |
| A coverage or result file is configured but never written | The author set `Enabled` habits from Pester 5 instead of any real option | Set a real option such as `CodeCoverage.OutputPath`; v6 auto-enables on any non-default option | <https://pester.dev/docs/usage/configuration> |
| Two `BeforeAll` blocks in one `Describe` after a copy-paste | Version 5 ignored the duplicate and version 6 throws, so the suite breaks on upgrade | Combine them into a single `BeforeAll` | <https://pester.dev/docs/migrations/v5-to-v6> |

## Example

Tagged run with coverage and a result file:

```powershell
$c = New-PesterConfiguration
$c.Run.Path = "./tests"
$c.Filter.Tag = "Acceptance"
$c.CodeCoverage.Path = "./src"
$c.TestResult.OutputPath = "testResults.xml"
$c.Run.Exit = $true
Invoke-Pester -Configuration $c
```

## Sources

- `New-PesterConfiguration` construction forms, `$PesterPreference` merge, every section default above: <https://pester.dev/docs/usage/configuration>
- Per-file discovery and run model behind the gate: <https://pester.dev/docs/usage/discovery-and-run>
- Duplicate setup blocks, empty `-ForEach`, and mock fall-through changes: <https://pester.dev/docs/migrations/v5-to-v6>
