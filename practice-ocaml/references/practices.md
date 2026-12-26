# OCaml API review practices

Grounded on 2026-12-12.

Read this when the task reviews existing code or designs a public API. It covers interface shape choices. Everyday build and style rules stay in `SKILL.md`.

## Interface rows

| Choice under review | Prefer | Failure it avoids |
|---|---|---|
| A `foo.ml` with no `foo.mli`, so every helper is public by default <https://ocaml.org/docs/modules> | A `foo.mli` that lists only the public `val` declarations; unlisted definitions stay private and outside access is a compile error | Downstream code depends on a helper and breaks on an internal rename |
| A concrete type exposed fully in the interface | An abstract `type t` with constructor and accessor functions, or a `private` row for controlled matching <https://ocaml.org/docs/modules> | Callers pattern-match the representation and break when it changes |
| One `string` error for every failure | A closed `(value, err) result` with one `Error` variant per failure, mapped with `Result.map_error` and consumed with `Result.fold ~ok ~error` <https://ocaml.org/manual/5.5/api/Result.html> | Callers parse message substrings to tell failures apart |
| `None` returned for several different causes | `Option.to_result ~none` at the boundary so each missing value carries its cause <https://ocaml.org/manual/5.5/api/Option.html> | Two unrelated `None` values merge and the caller cannot tell which lookup failed |
| Ad hoc comparison of wrapped values | `Result.compare ~ok ~error` and `Result.equal` for results, `Option.compare` and `Option.equal` with explicit element functions for options <https://ocaml.org/manual/5.5/api/Result.html> | `Map` and `Set` keys built on inconsistent ordering disagree about equality |
| Ad hoc include paths between `bin` and `lib` | A `(public_name ...)` library in `dune` with consumers declaring `(libraries ...)`; outside code refers to `Mylib.Foo` with the capitalized module name <https://dune.readthedocs.io/en/stable/quick-start.html> | An executable cannot resolve library modules after a directory move |
| Test libraries as unconditional dependencies | `(alcotest :with-test)` in the `depends` stanza of `dune-project`, so test-only packages stay out of the default install <https://raw.githubusercontent.com/mirage/alcotest/1.10.2/README.md> | Every user installs the test stack to build the library |

## Sources

- https://ocaml.org/docs/modules - supports default public interfaces, `.mli` masking, and abstract and private types.
- https://ocaml.org/manual/5.5/api/Result.html - supports `map_error`, `fold`, `compare`, and `equal`.
- https://ocaml.org/manual/5.5/api/Option.html - supports `to_result`, `compare`, and `equal`.
- https://dune.readthedocs.io/en/stable/quick-start.html - supports `public_name`, `(libraries ...)`, and capitalized module access.
- https://raw.githubusercontent.com/mirage/alcotest/1.10.2/README.md - supports the `:with-test` dependency stanza.
