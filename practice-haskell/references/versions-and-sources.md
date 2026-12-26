# Haskell versions and sources

Grounded on 2026-12-22.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| GHC `9.14` (LTS line) | `9.14.2` | 2026-12-01 | At least 2027-12. The LTS policy promises at least two years from `9.14.1` (2025-12-19), with no fixed end date | https://www.haskell.org/ghc/blog/20261201-ghc-9.14.2-released.html |
| GHC `9.12` | `9.12.5` | 2026-12-13 | See endoflife.date | https://www.haskell.org/ghc/blog/20261213-ghc-9.12.5-released.html |
| GHC `9.10` | `9.10.3` | 2025-09-10 | See endoflife.date | https://www.haskell.org/ghc/blog/20250910-ghc-9.10.3-released.html |
| `cabal-install` | `3.18.2.0` | 2026-09-30 | Current release | https://github.com/haskell/cabal/releases/tag/cabal-install-v3.18.2.0 |
| HLS | `2.15.0.0` | 2026-09-03 | Current release | https://github.com/haskell/haskell-language-server/releases/tag/2.15.0.0 |
| Fourmolu | `0.21.1.0` | 2026-12-08 | Current release | https://hackage.haskell.org/package/fourmolu-0.21.1.0 |
| Ormolu (rival) | `0.9.0.0` | 2026-10-01 | Current release | https://github.com/tweag/ormolu/releases/tag/0.9.0.0 |
| HLint | `3.11` | 2026-12-09 | Current release | https://hackage.haskell.org/package/hlint-3.11 |
| Hspec | `2.11.18` | 2026-10-01 | Current release | https://hackage.haskell.org/package/hspec-2.11.18 |
| Tasty (rival) | `1.5.5` | 2026-10-20 | Current release | https://hackage.haskell.org/package/tasty-1.5.5 |
| QuickCheck | `2.19.0.0` | 2026-09-16 | Current release | https://hackage.haskell.org/package/QuickCheck-2.19.0.0 |
| `aeson` | `2.3.3.0` | 2026-11-23 | Current release | https://hackage.haskell.org/package/aeson-2.3.3.0 |
| `stm` | `2.5.3.1` | 2024-04-12 (revision 1 on 2025-06-12) | Ships with GHC `9.14.2` | https://hackage.haskell.org/package/stm-2.5.3.1 |

The release dates for Fourmolu, HLint, Hspec, Tasty, QuickCheck, aeson, and stm are Hackage upload dates. The dates for `cabal-install`, HLS, and Ormolu are the GitHub release dates. The GHC dates are the release blog post dates.

Boot libraries shipped with GHC `9.14.2`: `base` `4.22.1.0`, `bytestring` `0.12.2.0`, `containers` `0.8.1`, `text` `2.1.4`, `transformers` `0.6.3.0`, `exceptions` `0.10.12`, `stm` `2.5.3.1`, `template-haskell` `2.24.0.0`, `mtl` `2.3.1`, `Cabal` `3.16.1.0`.

GHCup installs GHC, `cabal-install`, and HLS. The HLS 2.15.0.0 release names GHCup as its installer. On 2026-12-12 the GHCup support page listed `cabal-install` `3.16.1.0`, HLS `2.13.0.0`, and GHC `9.14.1` as latest, which lags the upstream releases above.

## Pick maintenance checks

| Pick | Latest release | Archive status | Advisory status |
|---|---|---|---|
| `cabal-install` `3.18.2.0` | 2026-09-30 | Repository live, not archived | No `cabal-install` advisory against `3.18.2.0`. HSEC-2025-0005 covers `cabal-install` below `3.4.0.0`. HSEC-2026-0006 covers the `Cabal` library from `>=2.2` to below `3.18.1.0` |
| Fourmolu `0.21.1.0` | 2026-12-08 | Repository live, not archived | Not listed in the Haskell security advisory database |
| HLint `3.11` | 2026-12-09 | Repository live, not archived | Not listed in the Haskell security advisory database |
| Hspec `2.11.18` | 2026-10-01 | Repository live, not archived | Not listed in the Haskell security advisory database |
| QuickCheck `2.19.0.0` | 2026-09-16 | Repository live, not archived | Not listed in the Haskell security advisory database |
| `aeson` `2.3.3.0` | 2026-11-23 | Repository live, not archived | HSEC-2026-0007 is fixed in `2.3.0.0` and backported to `2.2.5.1`. Nothing open against `2.3.3.0` |
| `stm` `2.5.3.1` | 2024-04-12 (revision 2025-06-12) | Repository live, not archived | Not listed in the Haskell security advisory database |

## Sources

- https://www.haskell.org/ghc/blog/20261201-ghc-9.14.2-released.html
- https://www.haskell.org/ghc/blog/20261213-ghc-9.12.5-released.html
- https://www.haskell.org/ghc/blog/20250910-ghc-9.10.3-released.html
- https://www.haskell.org/ghc/blog/20250702-ghc-release-schedules.html
- https://endoflife.date/api/v1/products/ghc/
- https://downloads.haskell.org/ghc/9.14.2/docs/libraries/index.html
- https://downloads.haskell.org/ghc/9.14.2/docs/users_guide/9.14.2-notes.html
- https://github.com/haskell/cabal/releases/tag/cabal-install-v3.18.2.0
- https://raw.githubusercontent.com/haskell/cabal/master/release-notes/cabal-install-3.18.2.0.md
- https://github.com/haskell/haskell-language-server/releases/tag/2.15.0.0
- https://github.com/tweag/ormolu/releases/tag/0.9.0.0
- https://hackage.haskell.org/package/fourmolu-0.21.1.0
- https://hackage.haskell.org/package/hlint-3.11
- https://hackage.haskell.org/package/hspec-2.11.18
- https://hackage.haskell.org/package/tasty-1.5.5
- https://hackage.haskell.org/package/QuickCheck-2.19.0.0
- https://hackage.haskell.org/package/aeson-2.3.3.0
- https://hackage.haskell.org/package/stm-2.5.3.1
- https://www.haskell.org/ghcup/install/support/
- https://haskell.github.io/security-advisories/
- https://haskell.github.io/security-advisories/advisory/HSEC-2025-0005.html
- https://haskell.github.io/security-advisories/advisory/HSEC-2026-0006.html
- https://haskell.github.io/security-advisories/advisory/HSEC-2026-0007.html
- https://github.com/haskell/cabal
- https://github.com/fourmolu/fourmolu
- https://github.com/ndmitchell/hlint
- https://github.com/hspec/hspec
- https://github.com/nick8325/quickcheck
- https://github.com/haskell/stm
