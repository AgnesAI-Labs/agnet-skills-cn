# Security

Grounded on 2026-12-12.

Each row names the unsafe shape, the safe replacement, and the check that detects it. Manifest, encoding, and lint-default facts live in `SKILL.md`.

## Hazard rows

| Unsafe form | Safe form | Detector | Source |
|---|---|---|---|
| `Invoke-Expression $userInput` or a download-and-run pipe into `iex` | Build a script block from trusted code only, or call the command directly with arguments | `Invoke-ScriptAnalyzer` flags any `Invoke-Expression` use under `AvoidUsingInvokeExpression` (Warning, always enabled) | <https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme> |
| A password parameter declared as `[string]$Password` | Declare `[securestring]$Password` or a `PSCredential` with `UsePSCredentialType`, and read it with `Get-Credential` | `AvoidUsingPlainTextForPassword` (Warning), `AvoidUsingUsernameAndPasswordParams` (Error), and `UsePSCredentialType` (Warning), all always enabled | <https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme> |
| `ConvertTo-SecureString -AsPlainText -Force $secret` in committed code | Keep secrets out of source; pass a credential object through the pipeline or an environment-backed secret store | `AvoidUsingConvertToSecureStringWithPlainText` (Error, always enabled) | <https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme> |
| File hashes checked with `Get-FileHash -Algorithm MD5` or `SHA1` | Use `SHA256` or stronger for integrity checks | `AvoidUsingBrokenHashAlgorithms` (Warning, always enabled) | <https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme> |
| Remoting or download steps that allow unencrypted authentication | Require encrypted authentication and default certificate validation; prefer `Install-PSResource` from a trusted repository over a pipe-into-`iex` install | `AvoidUsingAllowUnencryptedAuthentication` (Warning, always enabled) | <https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme> |
| `catch {}` with an empty body around auth, crypto, or remoting calls | Catch the specific exception, write it with `Write-Error` or `Write-Verbose`, or rethrow when the caller must decide | `AvoidUsingEmptyCatchBlock` (Warning, always enabled) | <https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme> |
| Secret values printed with `Write-Host $token` | Keep secrets out of host output; emit data with `Write-Output` and diagnostics with `Write-Verbose` | `AvoidUsingWriteHost` (Warning, always enabled) | <https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme> |
| A remoting or inventory step with a hardcoded computer name such as `-ComputerName 'srv01'` | Take the target as a `[string]$ComputerName` parameter or read it from configuration | `Invoke-ScriptAnalyzer` flags it under `AvoidUsingComputerNameHardcoded` (Error, always enabled) | <https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme> |

## Example

Credential parameter instead of plain text:

```powershell
function Connect-Service {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory)]
        [System.Management.Automation.PSCredential]$Credential
    )
    process {
        Write-Verbose ("Connecting as " + $Credential.UserName)
    }
}
```

## Sources

- Full rule table with severity and default state for every rule named above: <https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme>
- `Install-PSResource` from PSResourceGet 1.3.1 as the module-install pick: <https://www.powershellgallery.com/packages/Microsoft.PowerShell.PSResourceGet>
