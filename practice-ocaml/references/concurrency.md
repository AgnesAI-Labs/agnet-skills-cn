# OCaml concurrency hazards

Grounded on 2026-12-12.

Eio is a direct-style effects-based IO stack for OCaml 5 that runs fibers on an event loop started by `Eio_main.run` with capabilities taken from `env` <https://github.com/ocaml-multicore/eio/blob/main/README.md>. Fibers on one domain yield to each other at effects, so blocking or mis-scoped code stalls or cancels its neighbors. True CPU parallelism uses domains, not more fibers.

## Hazard rows

| Hazard | Unsafe form | Safe form | Confirm |
|---|---|---|---|
| Blocking the event loop | Calling a blocking `Unix` function inside a fiber; the old `Unix` interface is not suited to concurrent programs and one blocked fiber stops every fiber on that domain <https://github.com/ocaml-multicore/eio/blob/main/README.md> | Use the `Eio.Flow` and `Eio.Net` equivalents with the capabilities the program extracted from `env` | Run the workload under `eio-trace run -- ./prog.exe` and check that fibers interleave in the trace <https://github.com/ocaml-multicore/eio/blob/main/README.md> |
| Surprise cancellation of a sibling | `Fiber.both` with two branches where one raises; the failing branch cancels the shared context and the survivor gets `Cancelled` at its next yield <https://github.com/ocaml-multicore/eio/blob/main/README.md> | Wrap sections that must finish with `Cancel.protect`, which runs them in a context that the parent cannot cancel | Same trace check: the protected section completes after the sibling fails |
| Opening resources on a switch the function does not own | Taking a `~sw` switch argument and opening resources such as `Eio.Path.open_in ~sw` inside; callers cannot tell what lifetime to give them | Create the switch inside the function with `Switch.run` so every resource releases promptly <https://github.com/ocaml-multicore/eio/blob/main/README.md> | Open a file through the function and confirm the handle closes at return, not at the outer switch |
| Assuming both racers finished | `Fiber.first` with two branches followed by code that reads state written by the loser; the loser is cancelled, not completed <https://github.com/ocaml-multicore/eio/blob/main/README.md> | Read only the winner result that `Fiber.first` returns and treat the loser branch as cancelled | Reproduce with a slow first branch and a fast constant branch, as in the racing example |
| Calling Lwt code as if it were Eio code | Invoking Lwt monadic functions directly from a fiber and blocking on their promises | Run Lwt threads and Eio fibers together with `Lwt_eio`, converting between Lwt and Eio promises <https://github.com/ocaml-multicore/eio/blob/main/README.md> <https://github.com/ocaml-multicore/lwt_eio> | The mixed program links `lwt_eio` and runs under one `Eio_main.run` |
| Tearing a value under marshal | Mutating a mutable value on one domain while another domain is inside `Marshal.to_channel` or `Marshal.to_bytes`; the manual calls this a programming error that can produce torn values <https://ocaml.org/manual/5.5/api/Marshal.html> | Freeze the value or hand over a private copy before marshaling, and never share mutable state between the mutator and the marshaler | Rerun the producer and consumer under `dune test --force` with several seeds and confirm byte-stable output |
| Untestable capability plumbing | Threading the real standard output and clock deep into logic so tests need the live environment | Take resources as arguments and substitute `Eio.Flow.buffer_sink` or `Eio_mock.Flow.make` in tests, with `Eio.traceln` for printf-style debugging <https://github.com/ocaml-multicore/eio/blob/main/README.md> | The test binary passes with mocks and prints the same buffer contents on repeat runs |

## Sources

- https://github.com/ocaml-multicore/eio/blob/main/README.md - supports `Eio_main.run`, `env`, fibers, cancellation, racing, mocks, `eio-trace`, the `Lwt_eio` integration, and the switch lifetime rule.
- https://github.com/ocaml-multicore/lwt_eio - supports running Lwt threads and Eio fibers together with promise conversion.
- https://ocaml.org/manual/5.5/api/Marshal.html - supports the domain tearing warning for in-progress marshaling.
