# Practices

Grounded on 2026-12-12.

This file loads only when the task reviews existing code or designs a public API. Each row pairs a shape found in review with the replacement and the failure the shape causes. Version facts and gate commands live in `SKILL.md` and are not repeated here.

## Function and module review checklist

| Bad practice | Best practice | Failure the bad form causes | Source |
|---|---|---|---|
| A plain `function Get-Thing { param($x) ... }` that reads `$args` and does the work inline | Add `[CmdletBinding()]`, declare each input in `param()` with `[Parameter(Mandatory)]`, and put per-item work in a `process` block with `begin` and `end` around it | Without the attribute there are no common parameters, `$PSCmdlet` is missing, and pipeline input binds as one array instead of per item | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_advanced> |
| A state-changing function with no confirmation support | Add `[CmdletBinding(SupportsShouldProcess)]`, gate the change with `$PSCmdlet.ShouldProcess()`, and set `ConfirmImpact` to match the risk | Callers get no `-WhatIf` or `-Confirm`, and review flags it under the `ShouldProcess` rule family | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_cmdletbindingattribute> |
| A name such as `Fetch-Data` or `Do-Stuff`, or a plural noun such as `Get-Things` | Pick the verb from `Get-Verb` output and use a singular noun, as in `Get-Thing` | `Import-Module` prints a warning for the unapproved verb (unconfirmed on 2026-12-12), and plural nouns trip the singular-noun rule | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-verb> |
| A public function with no help block | Add a comment block with `.SYNOPSIS`, `.DESCRIPTION`, one `.PARAMETER` per parameter, and at least one `.EXAMPLE`, placed before the `function` keyword or at the top or bottom of the function body | `Get-Help` shows an empty topic and review flags it under `ProvideCommentHelp` | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_comment_based_help> |
| A pipeline function that collects `$input` into an array with no `process` block | Declare the pipeline parameter once with value-from-pipeline binding and handle one item per `process` call | Collecting breaks streaming on large input and trips `UseProcessBlockForPipelineCommand` | <https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme> |

## Examples

Advanced function scaffold:

```powershell
function Send-Greeting {
    [CmdletBinding(SupportsShouldProcess)]
    param(
        [Parameter(Mandatory)]
        [string]$Name
    )
    process {
        if ($PSCmdlet.ShouldProcess($Name)) {
            Write-Output ("Hello " + $Name)
        }
    }
}
```

Comment-based help placement before the function:

```powershell
<#
.SYNOPSIS
    Sends a greeting.
.PARAMETER Name
    The name to greet.
.EXAMPLE
    Send-Greeting -Name Ada
#>
function Send-Greeting { }
```

## Sources

- Advanced functions, `CmdletBinding`, `param()`, `[Parameter(Mandatory)]`, `begin` and `process` and `end` blocks, verb-noun naming, `$PSCmdlet.PipelineStopToken`: <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_advanced>
- `SupportsShouldProcess` adding `-Confirm` and `-WhatIf`, `ConfirmImpact` against `$ConfirmPreference`, `SupportsPaging`, `PositionalBinding` default `$true`: <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_cmdletbindingattribute>
- Verb-noun format, `Get-Verb` checks, `Import-Module` warning on unapproved verbs, reserved exceptions such as `Tee-Object`: <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-verb>
- Help keyword set, `.SYNOPSIS` once, `.PARAMETER` per parameter, allowed positions, `Get-Help` flags: <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_comment_based_help>
- `UseShouldProcessForStateChangingFunctions`, `UseSupportsShouldProcess`, `ShouldProcess`, `UseApprovedVerbs`, `UseSingularNouns`, `ProvideCommentHelp`, `UseProcessBlockForPipelineCommand`, `UseSingleValueFromPipelineParameter`: <https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme>
