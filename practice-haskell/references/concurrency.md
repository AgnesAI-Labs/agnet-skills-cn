# Haskell concurrency

Grounded on 2026-12-12.

GHC threads are lightweight and unbound, created with `forkIO`, and multiplexed onto OS threads by the runtime. Threads communicate through `MVar` cells or `STM` transactions. One thread can raise an exception in another with `throwTo`, and delivery synchronizes between source and target. <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/Control-Concurrent.html> <https://hackage.haskell.org/package/stm> <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/GHC-Conc-Sync.html>

| # | Hazard | Unsafe | Safe | Detector |
|---|---|---|---|---|
| 1 | Deadlock on an `MVar` nobody will fill | Taking from an empty `MVar`, or putting to a full one, with no peer thread coming. The blocked thread receives `BlockedIndefinitelyOnMVar` when GHC finds it unreachable <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/Control-Concurrent.html> | Pair every take with a put, or use `STM` with `retry` so the runtime wakes the transaction when a `TVar` changes <https://hackage.haskell.org/package/stm-2.5.3.1/docs/Control-Monad-STM.html> | The thread receives `BlockedIndefinitelyOnMVar` at the blocked take or put. The deadlock check is a debugging aid and not a guarantee, per the same page |
| 2 | Busy-polling a `TVar` in a loop | Reading the `TVar` in `IO` and sleeping between tries | Block inside the transaction with `retry`, and combine alternatives with `orElse` <https://hackage.haskell.org/package/stm-2.5.3.1/docs/Control-Monad-STM.html> | CPU profile shows the polling loop instead of idle blocking |
| 3 | Side effects inside a transaction | Trying to run `IO` inside `atomically`, which takes `STM a` and returns `IO a` <https://hackage.haskell.org/package/stm-2.5.3.1/docs/Control-Monad-STM.html> | Keep the transaction to `TVar` reads and writes; do the `IO` before or after `atomically` <https://hackage.haskell.org/package/stm-2.5.3.1/docs/Control-Monad-STM.html> | The type checker rejects `IO` inside `STM` |
| 4 | Assuming a thrown-to thread died instantly | Firing `throwTo` and immediately releasing a shared resource | Remember `throwTo` synchronizes delivery and returns once the exception is received, then join or confirm shutdown <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/GHC-Conc-Sync.html> | Intermittent use-after-release under load |
| 5 | `main` returning while workers still run | Relying on worker threads to finish after `main` ends; only the main thread must terminate for the process to exit, and the other threads terminate with it <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/Control-Concurrent.html> | Wait for workers explicitly before `main` returns, for example by collecting one `MVar` per child <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/Control-Concurrent.html> | Truncated output or missing writes on fast runs |
| 6 | Child death lost before it signals completion | Joining on an `MVar` that a killed thread never fills | Fork with `forkFinally` so the `MVar` is written even if the thread dies or is killed <https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/Control-Concurrent.html> | The parent blocks in `takeMVar` forever after a child crash |

## Sources

- https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/Control-Concurrent.html
- https://downloads.haskell.org/ghc/9.14.2/docs/libraries/base-4.22.1.0/GHC-Conc-Sync.html
- https://hackage.haskell.org/package/stm
- https://hackage.haskell.org/package/stm-2.5.3.1/docs/Control-Monad-STM.html
