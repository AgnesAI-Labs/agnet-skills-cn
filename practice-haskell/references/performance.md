# Haskell performance

Grounded on 2026-12-12.

Measure on this stack with GHC profiling, never by guessing. Compile for profiling, run with `+RTS` flags, read the report, then change code and repeat.

| # | Step | Command or action | What it tells you |
|---|---|---|---|
| 1 | Time and allocation profile | `ghc -prof -fprof-late -rtsopts Main.hs` then `./Main +RTS -p`, which writes `prog.prof` with per-cost-centre time and allocation. The 9.14.2 guide recommends `-fprof-late`; `-fprof-auto` is also accepted <https://downloads.haskell.org/ghc/9.14.2/docs/users_guide/profiling.html> | Which cost centre burns the time and allocates the most |
| 2 | Heap profile | `./Main +RTS -hc -l`, where `-hc` breaks the live heap down by cost-centre stack and requires `-prof`, and `-hy` breaks it down by type. Render the eventlog with `eventlog2html`; the legacy `.hp` format is deprecated in favour of the eventlog <https://downloads.haskell.org/ghc/9.14.2/docs/users_guide/profiling.html> | What the residency is and which centre retains it |
| 3 | Eventlog for concurrent runs | Link with `ghc -prof -eventlog -rtsopts Main.hs`, then run with `./Main +RTS -l`. The eventlog carries the profile samples and the RTS events <https://downloads.haskell.org/ghc/9.14.2/docs/users_guide/profiling.html> <https://downloads.haskell.org/ghc/9.14.2/docs/users_guide/runtime_control.html> | Thread scheduling and GC pauses over time |
| 4 | Retainer questions on a live heap | `ghc-debug`, which has a terminal interface for queries such as what retains a given closure <https://downloads.haskell.org/ghc/9.14.2/docs/users_guide/profiling.html> <https://ghc.gitlab.haskell.org/ghc-debug/> | Which closure keeps a large structure alive |

## Sources

- https://downloads.haskell.org/ghc/9.14.2/docs/users_guide/profiling.html
- https://downloads.haskell.org/ghc/9.14.2/docs/users_guide/runtime_control.html
- https://ghc.gitlab.haskell.org/ghc-debug/
