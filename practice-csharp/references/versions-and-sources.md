# C# versions and sources

Grounded on 2026-12-12.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| .NET 10 (LTS) | 10.0.16 (latest, 2026-12-08) | line released 2025-11-11 | 2028-11-14 | https://endoflife.date/api/v1/products/dotnet/ |
| .NET 11 (STS) | 11.0.1 (latest, 2026-12-08) | line released 2026-11-10 | 2028-11-14 | https://endoflife.date/api/v1/products/dotnet/ |
| .NET 9 | 9.0.23 | out of support since 2026-11-10 | none | https://endoflife.date/api/v1/products/dotnet/ |
| .NET 8 (LTS) | 8.0.34 | out of support since 2026-11-10 | none | https://endoflife.date/api/v1/products/dotnet/ |
| C# | 14 on .NET 10; 15 on .NET 11 | with the runtime | as the runtime | https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-14 and https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-15 |
| Visual Studio | 2026 December update 18.13.0 (2026-12-08) | pairs with the .NET 10 SDK | not stated | https://learn.microsoft.com/en-us/visualstudio/releases/2026/release-notes |
| `xunit.v3` | 4.0.4 | 2026-12-04 | not stated by the registry | https://www.nuget.org/packages/xunit.v3 |
| `FsCheck` | 3.6.0 | 2026-10-21 | not stated by the registry | https://www.nuget.org/packages/FsCheck |
| `ErrorOr` | 2.1.1 | 2026-05-15 | not stated by the registry | https://www.nuget.org/packages/ErrorOr |

## Maintenance checks for picks

- On 2026-12-12, `xunit.v3`, `FsCheck`, and `ErrorOr` each showed a stable 2026 release on nuget.org with no prerelease as latest.
- The `ErrorOr` repository (https://github.com/error-or/error-or) is public and unarchived.
- A GitHub Advisory Database search for each of the three package names in the NuGet ecosystem returned 0 advisories.

## Unconfirmed on 2026-12-12

- The FsCheck API shape for C# property methods.

## Sources

- https://endoflife.date/api/v1/products/dotnet/
- https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-11/overview
- https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-11/sdk
- https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-10/overview
- https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-10/sdk
- https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-15
- https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-14
- https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-13
- https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/breaking-changes/compiler%20breaking%20changes%20-%20dotnet%2011
- https://learn.microsoft.com/en-us/dotnet/csharp/tour-of-csharp/overview
- https://learn.microsoft.com/en-us/dotnet/csharp/advanced-topics/update-applications/nullable-migration-strategies
- https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/overview
- https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-format
- https://learn.microsoft.com/en-us/dotnet/core/testing/microsoft-testing-platform-intro
- https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-with-dotnet-test
- https://learn.microsoft.com/en-us/nuget/concepts/auditing-packages
- https://learn.microsoft.com/en-us/dotnet/api/system.threading.lock
- https://learn.microsoft.com/en-us/visualstudio/releases/2026/release-notes
- https://xunit.net/docs/getting-started/v3/microsoft-testing-platform
- https://www.nuget.org/packages/xunit.v3
- https://www.nuget.org/packages/FsCheck
- https://www.nuget.org/packages/CsCheck
- https://www.nuget.org/packages/ErrorOr
- https://github.com/error-or/error-or
- https://github.com/advisories?query=ecosystem%3Anuget+xunit.v3
- https://github.com/advisories?query=ecosystem%3Anuget+FsCheck
- https://github.com/advisories?query=ecosystem%3Anuget+ErrorOr
- https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-11.0/whatsnew
- https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files
