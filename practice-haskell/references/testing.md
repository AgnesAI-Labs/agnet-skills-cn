# Haskell testing
Grounded on 2026-12-12.

The `hspec` driver convention and `QuickCheck` properties. `SKILL.md` already covers the `fourmolu`, `hlint`, and `cabal test` invocations; this file adds only test-writing guidance.

| # | Smell or trap | Better form | Why it matters |
|---|---|---|---|
| 1 | A test suite with no discoverable driver | Define the driver in `test/Spec.hs` with `main = hspec spec` <https://hspec.github.io/running-specs.html> | `cabal test` builds the driver the manual describes; anything else is a custom layout every reader must decode <https://hspec.github.io/running-specs.html> |
| 2 | A hand-maintained driver listing every spec module | Generate the driver with `hspec-discover` <https://hspec.github.io/running-specs.html> | New spec modules run without editing the driver, so none are silently skipped <https://hspec.github.io/running-specs.html> |
| 3 | Example-only tests for parsing and roundtrips | A `QuickCheck` property stating the invariant, with generated inputs <https://hackage.haskell.org/package/QuickCheck/docs/Test-QuickCheck.html> | The generator covers the input space instead of a few fixed cases <https://hackage.haskell.org/package/QuickCheck/docs/Test-QuickCheck.html> |
| 4 | Properties kept separate from the spec suite | The Hspec and QuickCheck integration, which runs properties as spec items <https://hspec.github.io/quickcheck.html> | One `cabal test` run covers examples and properties together <https://hspec.github.io/quickcheck.html> |

```hs
module Main where

import Test.Hspec
import Test.Hspec.QuickCheck (prop)

main :: IO ()
main = hspec spec

parsePort :: String -> Maybe Int
parsePort s = case reads s of
  [(n, "")] | n >= 0 && n <= 65535 -> Just n
  _ -> Nothing

spec :: Spec
spec = describe "parsePort" $ do
  prop "round-trips random port numbers" $ \n ->
    let port = abs n `mod` 65536 in parsePort (show port) `shouldBe` Just port
```

## Sources

- https://hspec.github.io/running-specs.html
- https://hspec.github.io/quickcheck.html
- https://hackage.haskell.org/package/QuickCheck/docs/Test-QuickCheck.html
