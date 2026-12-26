# Haskell common failures

Grounded on 2026-12-12.

Symptom, cause, fix, and how to confirm. Each row is specific to this stack. Facts already in `SKILL.md` are not repeated here.

| # | Symptom | Cause | Fix | Confirm |
|---|---|---|---|---|
| 1 | `hlint` fails to parse a file that GHC accepts | HLint `3.11` depends on `ghc-lib-parser >=9.12 && <9.13` and declares `tested-with` GHC `9.8`, `9.10`, and `9.12`, so newer syntax can choke it <https://hackage.haskell.org/package/hlint-3.11/hlint.cabal> | Keep HLint findings advisory on `9.14`-only files, or isolate the new syntax behind a CPP-free helper HLint can parse | `ghc` builds the file while `hlint` reports a parse error on it |
| 2 | `cabal check` complains after editing `.cabal` metadata | A required field is missing or malformed in the package description <https://cabal.readthedocs.io/en/stable/cabal-commands.html> | Fill in the flagged field in `<name>.cabal` and re-run `cabal check` | `cabal check` exits clean |
| 3 | HLS reports no cradle or stale module paths after files move | `hie.yaml` still points at the old layout <https://haskell-language-server.readthedocs.io/en/latest/configuration.html> | Update `hie.yaml` to the new paths, or delete it if the project layout is now auto-discoverable | HLS serves hover and diagnostics in the moved file again |
| 4 | `ghcup` does not offer the pinned GHC or `cabal-install` | The default GHCup listing can lag upstream releases (see `references/versions-and-sources.md`) <https://www.haskell.org/ghcup/install/support/> | Install the exact version with `ghcup install ghc 9.14.2` and `ghcup install cabal 3.18.2.0` by version number instead of trusting the default listing | `ghc --version` and `cabal --version` print the pinned versions |

## Sources

- https://hackage.haskell.org/package/hlint-3.11/hlint.cabal
- https://hackage.haskell.org/package/hlint-3.11
- https://cabal.readthedocs.io/en/stable/cabal-commands.html
- https://haskell-language-server.readthedocs.io/en/latest/configuration.html
- https://www.haskell.org/ghcup/install/support/
