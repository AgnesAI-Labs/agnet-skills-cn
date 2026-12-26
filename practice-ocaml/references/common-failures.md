# OCaml build and test failures

Grounded on 2026-12-12.

Read this when a build, test, or run fails and the cause is not yet known. Each row gives the symptom, the cause, the fix, and how to confirm.

## Failure rows

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `dune` or `ocaml` still resolves to the previous compiler after `opam switch create` or `opam switch set` | The shell environment still points at the old switch until it is refreshed <https://ocaml.org/docs/opam-switch-introduction> | Run `eval $(opam env)` after every create, set, or `cd` into a local-switch directory | `which ocaml` points inside `~/.opam/<switch>` or the project `_opam` directory |
| `dune test` passes but the new or changed test never ran, or the JUnit report directory is empty | Dune skips tests whose results are cached and writes no report for skipped tests <https://raw.githubusercontent.com/mirage/alcotest/1.10.2/README.md> | Rerun with `dune test --force` so every test executes | The run id changes and `_build/_tests/junit` gains fresh `<name>-<time>-<id>.xml` files |
| `opam install foo` reports no matching package although the package exists in the online index | The local package database predates the package and `opam install` only sees the local copy <https://opam.ocaml.org/doc/Usage.html> | Run `opam update` first, then retry the install | `opam show foo` prints the package details |
| The build sees an older API than the code expects after installing a dependency | `opam install` picks the newest allowed version, which may not be the one the code targets <https://opam.ocaml.org/doc/Usage.html> | Constrain the version, for example `opam install foo.1.0.2` or `opam install "ocamlfind>=1.4.0"`, and check with `opam show foo` | `opam list` shows the pinned version in the active switch |
| Tests must run in one workspace context but they run in all of them, or in the wrong one | `dune build @runtest` builds the alias as a normal target in every configured context, while `dune runtest` picks the `default` context <https://dune.readthedocs.io/en/stable/tests.html> | Run tests with `dune runtest`, optionally with `--context` or a path under `_build/<context>` | Only the intended context directory gains fresh test output |

## Sources

- https://ocaml.org/docs/opam-switch-introduction - supports the `eval $(opam env)` step and local versus global switch layout.
- https://raw.githubusercontent.com/mirage/alcotest/1.10.2/README.md - supports the `--force` rerun rule and the `_build/_tests/junit` report path.
- https://opam.ocaml.org/doc/Usage.html - supports `opam update` before install and version constraint syntax.
- https://dune.readthedocs.io/en/stable/tests.html - supports `dune runtest` versus `dune build @runtest` context behavior.
