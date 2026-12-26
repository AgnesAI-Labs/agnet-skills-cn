# PowerShell versions and sources

Grounded on 2026-12-12.

## Dated versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| PowerShell 7 stable | 7.7.1 | 7.7.1 on 2026-12-08; 7.7 on 2026-11-10 | Not stated on the Microsoft page. endoflife.date lists 2028-11-14 (unconfirmed) | https://github.com/PowerShell/PowerShell/releases/tag/v7.7.1; https://endoflife.date/api/v1/products/powershell/ |
| PowerShell 7 LTS | 7.6.11 | 7.6 on 2026-03-18; 7.6.11 on 2026-12-08 | 2028-11-14 (Microsoft and endoflife.date agree) | https://github.com/PowerShell/PowerShell/releases/tag/v7.6.11; https://learn.microsoft.com/en-us/powershell/scripting/install/powershell-support-lifecycle |
| PowerShell 7.5 | 7.5.13 (last release) | 2025-01-23 | 2026-11-10, ended | https://endoflife.date/api/v1/products/powershell/ |
| PowerShell 7.4 LTS | 7.4.22 (last release) | 2023-11-16 | 2026-11-10, ended | https://endoflife.date/api/v1/products/powershell/ |
| Windows PowerShell | 5.1 | Aug 2016 | Windows support lifecycle; Microsoft's PowerShell lifecycle does not cover it | https://learn.microsoft.com/en-us/powershell/scripting/install/powershell-support-lifecycle |
| PSScriptAnalyzer | 1.25.0 | 2026-03-20 | Not stated; no support policy found | https://github.com/PowerShell/PSScriptAnalyzer/releases; https://www.powershellgallery.com/packages/PSScriptAnalyzer |
| Pester | 6.3.0 | 2026-12-05 | Not stated; 5.x line at 5.9.2 (2026-12-05) | https://github.com/pester/Pester/releases; https://www.powershellgallery.com/packages/Pester |
| PSResourceGet (`Microsoft.PowerShell.PSResourceGet`) | 1.3.1 | 2026-11-10 | Not stated; PowerShell 7.6.10 and 7.6.11 bundle 1.2.1, and 7.7.0 and 7.7.1 bundle 1.3.1 | https://www.powershellgallery.com/packages/Microsoft.PowerShell.PSResourceGet; https://github.com/PowerShell/PSResourceGet |
| PowerShellGet (2.x package) | 2.2.6 | 2026-11-10 | Not stated | https://www.powershellgallery.com/packages/PowerShellGet |

## Maintenance checks for picks

Check each pick before each refresh: archive status, open advisories, and adoption evidence. Record the date of each check.

| Pick | Archived | Last push | Adoption evidence (2026-12-12) | Advisories |
|---|---|---|---|---|
| PSScriptAnalyzer | No | 2026-11-23 | 2206 stars; 449 open issues | None listed in the repository security advisories |
| Pester | No | 2026-12-09 | 3397 stars; 63 open issues | None listed in the repository security advisories |
| PSResourceGet | No | 2026-12-10 | 581 stars; 276 open issues | None listed in the repository security advisories |
| PowerShellGet v3 repository (`PowerShell/PowerShellGet`) | No | 2024-06-26 | 97 stars; no GitHub release | Not checked |
| PowerShellGet v2 repository (`PowerShell/PowerShellGetv2`) | Yes | 2024-02-06 | Not checked | Not checked; the gallery still publishes 2.2.6 |

Whether OSV rejects `PowerShellGallery` as an ecosystem is unconfirmed on 2026-12-12, so gallery advisories are unconfirmed. Check the PSScriptAnalyzer changelog each refresh for the rule names in SKILL.md: `UseConsistentWhitespace`, `UseCompatibleSyntax`, `UseCompatibleCommands`, `UseCorrectCasing`, and `AvoidLongLines`. Check the Pester release notes for each major version's breaking changes section.

## PowerShell advisories

Check the PowerShell Announcements repository for each refresh.

| CVE | Announcement | Affected PowerShell 7 before | Platforms (from the page) |
|---|---|---|---|
| CVE-2026-142658 | https://github.com/PowerShell/Announcements/blob/main/pwsh/2026/12/CVE-2026-142658.md | 7.6.11; 7.7.1 | Windows, macOS, Linux |
| CVE-2026-62801 | https://github.com/PowerShell/Announcements/issues/98 (2026-09-11) | 7.6.6; 7.5.11; 7.4.20 | Windows, macOS, Linux |
| CVE-2026-40400 | https://github.com/PowerShell/Announcements/issues/99 (2026-09-11) | 7.6.6; 7.5.11; 7.4.18 | Windows only; the text says it does not affect non-Windows platforms |
| CVE-2026-50523 | https://github.com/PowerShell/Announcements/issues/86 (2026-08-17) | 7.6.5; 7.5.10; 7.4.19 | Windows only (advisory table: Windows Yes; macOS and Linux No) |

The Announcements commit that adds `CVE-2026-142658.md` is dated 2026-12-08 (commit `83a8a00082`, "December Announcements").

## Conflicts and unconfirmed facts

- The Microsoft lifecycle page (updated 2026-09-09) names 7.5.11 as the stable release, 7.6.6 as the LTS release, and 7.7-preview.3 as the preview. GitHub and endoflife.date name 7.7.1 and 7.6.11. This skill follows GitHub and endoflife.date and treats the Microsoft page as stale for those version numbers.
- The 7.7 end-of-support date (2028-11-14) comes from endoflife.date only. The Microsoft page gives no date for 7.7 (unconfirmed).
- PSResourceGet's master README says it needs PowerShell 7.6 or later on .NET 10. The v1.3.1 release tag says PowerShell 5.0 or higher in its README, and its module manifest declares `PowerShellVersion` 5.1 with `Desktop` and `Core` editions. The 1.3.1 floor is therefore 5.1; the master README describes a later build.
- `New-Guid` returns Version 7 GUIDs: `NewGuidCommand.cs` at tag v7.7.0 calls `Guid.CreateVersion7()`, and the 7.7.0-preview.5 notes list the change as breaking. The v7.7.0 GitHub release body does not mention it.
- The version in which `pwsh` replaced `powershell.exe`, and in which the WMI, EventLog, and transaction cmdlets were removed, is not stated on the cited pages (unconfirmed).
- Windows PowerShell 5.1 does not parse `&&`, `||`, `?:`, or `??`: inferred from their 7.0 introduction, not run on 5.1.
- `Invoke-Formatter` line-ending behavior is unconfirmed. The check in SKILL.md compares the whole text and may fail on line endings alone.
- `-EnableExit` and `Run.Exit` exit codes above 255 wrap on Unix shells (operating system behavior, not checked on these pages).
- Pester's `Run.Exit` page says the exit code is non-zero on failure. It does not say the code equals the failed-test count.

## Sources

- https://endoflife.date/api/v1/products/powershell/
- https://learn.microsoft.com/en-us/powershell/scripting/install/powershell-support-lifecycle
- https://learn.microsoft.com/en-us/powershell/scripting/whats-new/differences-from-windows-powershell
- https://learn.microsoft.com/en-us/powershell/scripting/whats-new/what-s-new-in-powershell-70
- https://learn.microsoft.com/en-us/powershell/scripting/whats-new/what-s-new-in-powershell-76
- https://learn.microsoft.com/en-us/powershell/scripting/whats-new/what-s-new-in-powershell-77
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_preference_variables
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_pipeline_chain_operators
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_operators
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_assignment_operators
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_module_manifests
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/set-strictmode
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_requires
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_pwsh
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-webrequest
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.psresourceget/install-psresource
- https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/overview
- https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/using-scriptanalyzer
- https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/readme
- https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/useconsistentwhitespace
- https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules/usecompatiblesyntax
- https://learn.microsoft.com/en-us/powershell/module/psscriptanalyzer/invoke-scriptanalyzer
- https://learn.microsoft.com/en-us/powershell/module/psscriptanalyzer/invoke-formatter
- https://pester.dev/docs/usage/discovery-and-run
- https://pester.dev/docs/usage/configuration
- https://pester.dev/docs/migrations/v4-to-v5
- https://github.com/pester/Pester/releases/tag/6.0.0
- https://github.com/pester/Pester/releases/tag/6.3.0
- https://github.com/PowerShell/PSScriptAnalyzer/releases/tag/1.25.0
- https://github.com/PowerShell/PSResourceGet
- https://github.com/PowerShell/PSResourceGet/tree/v1.3.1
- https://github.com/PowerShell/PowerShellGet
- https://github.com/PowerShell/PowerShellGetv2
- https://github.com/PowerShell/Announcements/issues/86
- https://github.com/PowerShell/Announcements/issues/98
- https://github.com/PowerShell/Announcements/issues/99
- https://github.com/PowerShell/Announcements/blob/main/pwsh/2026/12/CVE-2026-142658.md
- https://www.powershellgallery.com/packages/PSScriptAnalyzer
- https://www.powershellgallery.com/packages/Pester
- https://www.powershellgallery.com/packages/Microsoft.PowerShell.PSResourceGet
- https://www.powershellgallery.com/packages/PowerShellGet
- https://raw.githubusercontent.com/PowerShell/PowerShell/v7.7.0/src/Microsoft.PowerShell.Commands.Utility/commands/utility/NewGuidCommand.cs
- https://raw.githubusercontent.com/PowerShell/PowerShell/v7.7.1/src/Modules/PSGalleryModules.csproj
- https://api.github.com/repos/PowerShell/Announcements/commits?path=pwsh/2026/12/CVE-2026-142658.md
