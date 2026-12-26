# Haskell security

Grounded on 2026-12-12.

Hazards specific to this stack. Each row names the unsafe form, the safe form, and the tool or flag that detects it. `unsafePerformIO` handling also constrains API design; the full precautions live here, not in `practices.md`.

| # | Hazard | Unsafe | Safe | Detection |
|---|---|---|---|---|
| 1 | Shell injection through subprocess calls | Interpolating untrusted input into `shell`, `system`, or `callCommand`, which pass the string to a shell <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/process-1.6.30.0/System-Process.html> | `proc`, `readProcess`, or `callProcess` with a `FilePath` plus a `[String]` argument list, which is a raw command with no shell <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/process-1.6.30.0/System-Process.html> | Code review; `ShellCommand` appears only with constant strings |
| 2 | `unsafePerformIO` running effects zero or many times | A top-level `x = unsafePerformIO action` with no pragma. GHC may inline it, float it, or share it, and a polymorphic result type breaks type safety <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/GHC-IO-Unsafe.html> | Keep the action in `IO`, or apply all three precautions: `{-# NOINLINE #-}` on the binding, `-fno-cse` on the module, and either `-fno-full-laziness` or a call that cannot float out of a lambda <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/GHC-IO-Unsafe.html> | Code review; `grep` for `unsafePerformIO` and check each site carries `NOINLINE` |
| 3 | Silent discard of malformed untrusted JSON | `decode` returning `Maybe a`, where bad input collapses to `Nothing` <https://hackage.haskell.org/package/aeson-2.3.3.0/docs/Data-Aeson.html> | `eitherDecode` or `eitherDecodeStrict` returning `Either String a`, and handle the `Left` with a rejection, not a default <https://hackage.haskell.org/package/aeson-2.3.3.0/docs/Data-Aeson.html> | Every untrusted-input decode site returns `Either`, never `Maybe` |
| 4 | Secrets leaked to child processes or process listings | Passing a secret as a command-line argument, or inheriting a secret-filled environment blindly | Pass secrets through the `env` field of `CreateProcess`, which is `Nothing` for inherit or an explicit list <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/process-1.6.30.0/System-Process.html> | Code review of every `CreateProcess` construction |
| 5 | Pinned dependencies with known advisories | Staying on a `cabal-install`, `Cabal`, or `aeson` release below the fixed versions in the advisories HSEC-2025-0005, HSEC-2026-0006, and HSEC-2026-0007 <https://haskell.github.io/security-advisories/advisory/HSEC-2025-0005.html> <https://haskell.github.io/security-advisories/advisory/HSEC-2026-0006.html> <https://haskell.github.io/security-advisories/advisory/HSEC-2026-0007.html> | Pin the patched releases recorded in `references/versions-and-sources.md` | `cabal --version` and the freeze file agree with the pins |
| 6 | Path traversal through user-supplied file names | Joining untrusted input onto a base directory with `</>` and then reading or writing the result, as in `unpackToDir`, where an archive entry path escaped the extraction root <https://haskell.github.io/security-advisories/advisory/HSEC-2026-0014.html> | Confine reads under a data directory and reject `..` segments before opening. That check is lexical and does not see symbolic links, so keep the data directory free of links and entries untrusted users can change. A `sanitizePath` that compares paths wrongly failed this way <https://haskell.github.io/security-advisories/advisory/HSEC-2025-0004.html> | Code review; test the input path with `..` segments |
| 7 | Command injection through batch files on Windows | Passing untrusted arguments to a `.bat` or `.cmd` target through `proc`, `readProcess`, or `RawCommand`. `cmd.exe` parses the command line, so `&` and `"` break out <https://haskell.github.io/security-advisories/advisory/HSEC-2024-0003.html> | Avoid batch targets for untrusted input. `process` `1.6.23.0` or later escapes the arguments, and the advisory advises rejecting `&` and `"` anyway <https://haskell.github.io/security-advisories/advisory/HSEC-2024-0003.html> | Code review of every call whose executable ends in `.bat` or `.cmd` |
| 8 | Dependency confusion across package repositories | `cabal-install` below `3.4.0.0` with several repositories configured picks the highest version across all of them, so a public package can shadow a private one <https://haskell.github.io/security-advisories/advisory/HSEC-2025-0005.html> | `cabal-install` `3.4.0.0` or later, with `:override` on the private repository in `active-repositories` of `cabal.project`, so only that repository serves its packages <https://haskell.github.io/security-advisories/advisory/HSEC-2025-0005.html> | `cabal --version`; `grep` for `active-repositories` in `cabal.project` |

```hs
import System.Process (readProcess)
readUserFile :: FilePath -> [String] -> IO String
readUserFile exe args = readProcess exe args ""
```

## Sources

- https://downloads.haskell.org/ghc/9.14.2/docs/libraries/process-1.6.30.0/System-Process.html
- https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/GHC-IO-Unsafe.html
- https://hackage.haskell.org/package/aeson-2.3.3.0/docs/Data-Aeson.html
- https://haskell.github.io/security-advisories/advisory/HSEC-2025-0005.html
- https://haskell.github.io/security-advisories/advisory/HSEC-2026-0006.html
- https://haskell.github.io/security-advisories/advisory/HSEC-2026-0007.html
- https://haskell.github.io/security-advisories/advisory/HSEC-2026-0014.html
- https://haskell.github.io/security-advisories/advisory/HSEC-2025-0004.html
- https://haskell.github.io/security-advisories/advisory/HSEC-2024-0003.html
- https://haskell.github.io/security-advisories/
