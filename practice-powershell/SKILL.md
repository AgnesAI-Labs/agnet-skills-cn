---
name: "practice-powershell"
name_zh: "《PowerShell》开发实践"
description: "Use when writing, reviewing, or refactoring PowerShell scripts, modules, module manifests, or Pester tests for PowerShell 7 or Windows PowerShell 5.1. Not for Bash or POSIX shell scripts, or for CI service configuration."
description_zh: "适用于为 PowerShell 7 或 Windows PowerShell 5.1 编写、审查或重构脚本、模块、模块清单或 Pester 测试。不适用于 Bash/POSIX shell 脚本或 CI 服务配置。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "powershell"
  - "development"
examples:
  - "Use practice powershell for this task"
  - "Help me apply practice powershell to my current project"
examples_zh:
  - "使用《PowerShell》开发实践处理此任务"
  - "帮助我将《PowerShell》开发实践应用到当前项目中"
---

# PowerShell practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill lists only the PowerShell 7.2 to 7.7, Windows PowerShell 5.1, PSScriptAnalyzer, Pester, and PSResourceGet changes an agent would miss, and it changes no pin or remote system.

## Before you write

Read the project's pins first: the `#Requires -Version` and `#Requires -PSEdition` lines, the manifest's `PowerShellVersion` and `CompatiblePSEditions`, the CI image or workflow that sets `pwsh`, `PSScriptAnalyzerSettings.psd1`, and any Pester configuration file. The project's pinned version wins: never raise a version floor unasked.

Grounded on 2026-12-12 against PowerShell 7.7.1 (stable) and 7.6.11 (LTS), PSScriptAnalyzer 1.25.0, Pester 6.3.0, and PSResourceGet 1.3.1.

Target PowerShell 7.6 LTS for new code unless the project pins 7.7. PowerShell 7.4 and 7.5 reached end of support on 2026-11-10. Check the patch level with `pwsh -v`: PowerShell 7.6 below 7.6.11 and 7.7 below 7.7.1 are affected by CVE-2026-142658.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Tests | Pester 6.3.0, configured with `New-PesterConfiguration` | Pester 5.9.2 and older suites, and Pester 4 syntax | Pester 6 runs discovery and run per file, so 5.x suites that rely on cross-file discovery side effects break. Pester 6 still runs on Windows PowerShell 5.1 |
| Install modules | `Install-PSResource` from PSResourceGet 1.3.1 | `Install-Module` from PowerShellGet 2.x | PSResourceGet ships in PowerShell 7.6, and its 1.3.1 release declares PowerShell 5.1 support. The PowerShellGetv2 repository is archived. Check the release tag you install, because the master README says 7.6 or later. |
| Lint | PSScriptAnalyzer 1.25.0 with a settings file | Analyzer defaults | Rules that check whitespace, casing, line length, and 5.1 compatibility are off by default |
| Formatting | `Invoke-Formatter` with the `CodeFormatting` preset, or another named preset | Hand formatting, or an editor setting that CI cannot read | The formatter takes a string and returns text. It never writes a file, so CI compares its output with the source |
| Strict mode | `Set-StrictMode -Version 3.0` | `Set-StrictMode -Version Latest` | A version above 3 means Latest, and Latest tightens when newer releases add rules |
| Native failures | `$PSNativeCommandUseErrorActionPreference = $true` with `$ErrorActionPreference = 'Stop'`, in 7.4 and later | Checking `$LASTEXITCODE` after each native call by hand | With the default `$false`, `Stop` does not stop on a failing native command. Keep `$LASTEXITCODE` checks in code that must also run on 5.1 |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Area | Stale form | Current form | Since |
|---|---|---|---|
| Pipeline chains | `cmd1; if ($?) { cmd2 }`, or `-and` between commands | `cmd1 && cmd2` runs `cmd2` only when `cmd1` succeeds. The double-pipe operator runs its right side only when the left side fails. Both bind looser than the pipe and group left to right. Success is the value of `$?` | 7.0. Not parsed by Windows PowerShell 5.1 (inferred from the 7.0 introduction) |
| Ternary and null operators | `if`/`else` blocks for a value choice; `if ($null -eq $x)` guards for defaults | `$c ? 'a' : 'b'`; `$x ?? 'default'`, which evaluates the right side only when the left side is null; `$x ??= 'default'`; `${o}?.Name` and `${a}?[0]`, which return null on a null operand; the braces are required because `?` is legal in a variable name, so `$o?.Name` reads a variable named `o?` | 7.0 for `?:`, `??`, and `??=`; `?.` and `?[]` were experimental in 7.0 and became mainstream in 7.1. Not in Windows PowerShell 5.1 |
| Parallel loops | PSWorkflow `parallel` blocks | `ForEach-Object -Parallel` | 7.0. PSWorkflow is not shipped in PowerShell 7 |
| Native exit codes | `$ErrorActionPreference = 'Stop'` makes a failed native command throw | Off by default: `$PSNativeCommandUseErrorActionPreference` is `$false`. Set it to `$true` and a non-zero exit follows `$ErrorActionPreference`. Windows PowerShell 5.1 has no such variable, so native exit codes do not throw there (inferred) | 7.4 (promoted from experimental; the 7.3 release notes already name the variable) |
| Native stderr | Native stderr under `Stop` ends the script | Error records redirected from native commands (`2>&1`) skip `$Error`, and `$ErrorActionPreference` does not affect them (the `$Error` clause is unconfirmed on 2026-12-12) | 7.2 |
| Native argument passing | One quoting rule for every program | `$PSNativeCommandArgumentPassing` takes `Windows`, `Standard`, or `Legacy`. On Windows the default is `Windows`, which keeps `Legacy` argument passing for `cmd.exe`, `cscript.exe`, `find.exe`, `sqlcmd.exe`, `wscript.exe`, and files ending in `.bat`, `.cmd`, `.js`, `.vbs`, or `.wsf` | 7.3, a breaking change |
| Output encoding | `>`, `>>`, and `Out-File` write UTF-16LE, and `Set-Content -Encoding UTF8` writes a BOM, in Windows PowerShell 5.1. `New-ModuleManifest` and `Export-Clixml` also write UTF-16LE there (unconfirmed on 2026-12-12) | PowerShell 6 and later default to UTF-8 without BOM for all text output. `-Encoding utf8` means UTF-8 without BOM (unconfirmed on 2026-12-12) | 6.0 |
| Script file encoding | A BOM-less UTF-8 `.ps1` with non-ASCII text is assumed to work everywhere | Windows PowerShell 5.1 reads a BOM-less file as ANSI, so non-ASCII text breaks there (unconfirmed on 2026-12-12). Save as UTF-8 with BOM only when the script must run on 5.1 with non-ASCII text | 5.1 |
| Manifest exports | `FunctionsToExport` or `VariablesToExport` left unset, or set to a wildcard | Unset exports every function or variable in the root and nested modules. A list can remove members but never add them. List names explicitly, without wildcards | Current |
| Manifest versions and editions | `PowerShellVersion` and `CompatiblePSEditions` omitted | Set `PowerShellVersion` to a value that converts to `System.Version`, and `CompatiblePSEditions` to `Desktop`, `Core`, or both. Unset means the module imports on any version and edition | Current |
| Manifest GUID | `GUID` omitted | Set one. Omitting it has no benefit and can cause name collisions | Current |
| New-Guid | Random Version 4 GUIDs | Version 7, time-sortable GUIDs by default. Use `[guid]::NewGuid()` for random ones. The 7.7.0-preview.5 notes list this as breaking; the v7.7.0 source (`NewGuidCommand.cs`) calls `Guid.CreateVersion7()` | 7.7 |
| String split | `"1111p2222q3333".Split('pq')` splits at each `p` or `q`, the Windows PowerShell 5.1 result | PowerShell 7 treats `'pq'` as one separator and returns the whole string. Use `[char[]]'pq'` to split on characters | 7 (.NET Core) |
| WMI cmdlets | `Get-WmiObject`, `Set-WmiInstance`, `Invoke-WmiMethod`, `Remove-WmiObject`, `Register-WmiEvent` | `Get-CimInstance` and the other CimCmdlets cmdlets, which do the same work | 7 (version not stated on the page) |
| Removed cmdlets | `Get-EventLog` and the other `*-EventLog` cmdlets; `New-WebServiceProxy`; `Start-Transaction` and the other `*-Transaction` cmdlets; `ConvertFrom-String`; `Add-PSSnapin` | `Get-WinEvent` for event logs. The page names no replacement for SOAP proxies | 7 (version not stated on the page) |
| Modules not shipped | `Get-LocalUser` and the other LocalAccounts cmdlets assumed built in; PSWorkflow; PSScheduledJob; ISE | Not in the PowerShell release package. `Import-Module -UseWindowsPowerShell` (Windows only) runs a Windows PowerShell module through a proxy. PSDesiredStateConfiguration moved to the gallery in 7.2 | 7; DSC in 7.2 |
| Web cmdlets | `Invoke-WebRequest -UseBasicParsing` on each call; `file://` and `ftp://` URIs; loose header parsing | `-UseBasicParsing` has no effect. `file://` and `ftp://` are unsupported. Header parsing is strict unless `-SkipHeaderValidation` is set. Exceeding `-MaximumRedirection` throws (this cell is unconfirmed on 2026-12-12) | 6.0 for basic parsing; the other rows have no version on the page |
| Executable and entry point | `powershell` assumed to run PowerShell 7; `pwsh foo.ps1` assumed to need `-File` | `pwsh` runs PowerShell 7 and `powershell.exe` runs 5.1. The first positional parameter of `pwsh` is `-File`, so a command string needs `-Command` or `-c` | 6.0 (version unconfirmed) |
| Pester discovery | Code in `Describe` or `Context` bodies, or at file top level, runs at run time, as in Pester 4 | Code outside `It`, `BeforeAll`, `BeforeEach`, `AfterAll`, and `AfterEach` runs during Discovery, and its results are not visible during Run. Put data-driven setup in `BeforeDiscovery` | 5.0 |
| Pester run model | One global discovery of every file, then one run | Discovery and run happen per file. A module imported during discovery in one file is not guaranteed to be loaded while another file is discovered, and under parallel runs it is not | 6.0 |
| Pester removed commands | `Assert-MockCalled`, `Assert-VerifiableMock`, `-Focus` (unconfirmed on 2026-12-12), the `Pending` status, mock fall-through to the real command | `Should -Invoke`, `Should -InvokeVerifiable`, `-Skip`, `Set-ItResult -Skipped` or `-Inconclusive`, tags, or Filter. Mocks do not call the real command | 6.0 |
| Pester empty data | `-ForEach` with an empty collection assumed harmless | Discovery fails for `-ForEach $null` or `@()` unless `-AllowNullOrEmptyForEach` is set (`Run.FailOnNullOrEmptyForEach`) | 6.0 |
| Pester names | Test names parsed as double-quoted strings | Only `<...>` tokens expand. Backticks, `$`, and `$()` elsewhere in a name stay literal, and the content of `<...>` runs as an expression | 6.0 |
| Pester assertions | Classic `Should -Be` only | `Should-Be` and other `Should-*` assertions. Classic `Should` still works, and `Should.DisableV5` turns it off | 6.0 |
| Pester platforms | Pester 4 syntax assumed for PowerShell 3, 4, or 6 | Pester 6 supports Windows PowerShell 5.1 and PowerShell 7.4 and later | 6.0 |
| Analyzer defaults | `Invoke-ScriptAnalyzer` with no settings assumed to check whitespace, casing, line length, and 5.1 compatibility | Those rules are disabled by default. Enable them in a settings file under the `PS` prefix, for example `PSUseCompatibleSyntax` with `TargetVersions` | Rules readme dated 2026-07-23 |
| Analyzer settings | Command-line parameters assumed to win | A settings file overrides command-line parameters, and invalid values in it are ignored with no error, which can silently drop a rule | Current |
| Analyzer exit | `Invoke-ScriptAnalyzer -EnableExit` assumed to return to the caller | `-EnableExit` exits the PowerShell session with a code equal to the number of reported violations of every severity, not only errors | Current |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Each check runs in its own child process with a deadline, inside a PowerShell runner. `Invoke-Check` waits with `WaitForExit` and kills the process tree at the deadline, so a hung check fails instead of blocking. Bound the whole runner too, above the sum of the inner deadlines: 1500 seconds for the checks below, 1620 with the Windows PowerShell 5.1 check. Save the runner as `tools/check.ps1` and run it from the project root.

```powershell
function Invoke-Check([string]$Name, [string]$Command, [int]$Seconds, [string]$Shell = 'pwsh') {
    $info = [System.Diagnostics.ProcessStartInfo]::new($Shell)
    foreach ($arg in '-NoProfile', '-Command', $Command) { $info.ArgumentList.Add($arg) }
    $info.UseShellExecute = $false
    $proc = [System.Diagnostics.Process]::Start($info)
    if (-not $proc.WaitForExit($Seconds * 1000)) { $proc.Kill($true); Write-Warning "${Name}: timed out after $Seconds s"; return $false }
    if ($proc.ExitCode -ne 0) { Write-Warning "${Name}: exit code $($proc.ExitCode)"; return $false }
    return $true
}
$results = @(
    Invoke-Check 'lint' 'Invoke-ScriptAnalyzer -Path ./src -Recurse -Settings ./PSScriptAnalyzerSettings.psd1 -Severity Error,Warning -EnableExit' 300
    Invoke-Check 'format' '$u = @(Get-ChildItem -Path ./src -Recurse -Filter *.ps1 | Where-Object { (Invoke-Formatter -ScriptDefinition (Get-Content -Raw -LiteralPath $_.FullName) -Settings CodeFormatting) -cne (Get-Content -Raw -LiteralPath $_.FullName) }); if ($u) { $u.FullName; exit 1 }' 120
    Invoke-Check 'tests' '$c = New-PesterConfiguration; $c.Run.Path = "./tests"; $c.Run.Exit = $true; Invoke-Pester -Configuration $c' 900
    Invoke-Check 'manifest' 'Test-ModuleManifest -Path ./src/MyModule/MyModule.psd1 | Out-Null' 60
)
if (Invoke-Check 'lint-canary' 'Invoke-ScriptAnalyzer -Path ./tests/lint/canary.ps1 -Settings ./PSScriptAnalyzerSettings.psd1 -Severity Error,Warning -EnableExit' 120) {
    Write-Warning 'lint settings did not load: the canary passed'
    exit 1
}
if ($results -contains $false) { exit 1 }
```

Run it with `timeout 1800 pwsh -NoProfile -File ./tools/check.ps1` on Linux and macOS. On a Windows runner, run `pwsh -NoProfile -File .\tools\check.ps1` under a job timeout of at least 30 minutes. Windows ships its own `timeout.exe`, which is not GNU `timeout`, so do not use it here.

The canary is a file, `tests/lint/canary.ps1`, that breaks only a rule the analyzer leaves off by default and the settings file enables, such as line length (`PSAvoidLongLines`). The lint command must fail on it. A pass means the settings did not take effect.

The formatter check fails on any file whose formatted text differs from its source. If the formatter changes line endings, every file fails; whether it does is unconfirmed on 2026-12-12.

When a script claims Windows PowerShell 5.1, add this line to the runner, directly above the final `if ($results -contains $false)` line. Run it on a Windows runner only, because it needs `powershell.exe`:

```powershell
$results += Invoke-Check 'parse-51' '$t = $null; $e = $null; [void][System.Management.Automation.Language.Parser]::ParseFile((Resolve-Path ./src/MyModule/Get-Thing.ps1).ProviderPath, [ref]$t, [ref]$e); if ($e) { $e; exit 1 }' 120 'powershell.exe'
```

A new check needs a case that fails before it counts: the lint canary for the settings, an unformatted file for the formatter, and a broken test for a new suite.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task checks a pinned version, a support date, or the source behind a claim |
