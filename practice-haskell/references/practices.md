# Haskell practices
Grounded on 2026-12-12.

Paired rows for reviewing existing Haskell code or designing a public API. Each row is specific to this stack. Facts already in `SKILL.md` are not repeated here.

| # | Bad practice | Best practice | Failure the bad one causes |
|---|---|---|---|
| 1 | Composing `MVar` locks by hand for a concurrent abstraction | `STM` actions combined with `atomically`, `retry`, and `orElse`; STM is built for composability while locks and `MVar`s are not <https://hackage.haskell.org/package/stm> <https://hackage.haskell.org/package/stm-2.5.3.1/docs/Control-Monad-STM.html> | Two lock-based pieces cannot be combined without exposing their locking protocol; STM pieces compose directly <https://hackage.haskell.org/package/stm> |
| 2 | Lazy file reading combined with early handle cleanup | Strict reads for files the program fully consumes. Lazy reading defers the IO until the value is demanded <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/GHC-IO-Unsafe.html> | The read holds a semi-closed handle, and closing the handle before the contents are demanded makes the read fail far from the cause <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/System-IO.html> |

## Sources

- https://hackage.haskell.org/package/stm
- https://hackage.haskell.org/package/stm-2.5.3.1/docs/Control-Monad-STM.html
- https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/GHC-IO-Unsafe.html
- https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/System-IO.html
