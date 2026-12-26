# OCaml versions and sources

Grounded on 2026-12-12.

## Compiler and tool versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| `OCaml` | `5.5.2` | 2026-10-23 | No published end date | https://github.com/ocaml/ocaml |
| `dune` | `3.25.0` | 2026-11-11 | No published end date | https://github.com/ocaml/dune |
| `opam` | `2.6.1` | 2026-10-07 | No published end date | https://github.com/ocaml/opam |
| `ocamlformat` | `0.30.0` | 2026-11-24 | No published end date | https://github.com/ocaml-ppx/ocamlformat |
| `ocaml-lsp` | `1.28.1` | 2026-11-04 | No published end date | https://github.com/ocaml/ocaml-lsp |
| `odoc` | `3.2.2` | 2026-10-26 | No published end date | https://github.com/ocaml/odoc |
| `alcotest` | `1.10.2` | 2026-11-20 | No published end date | https://github.com/mirage/alcotest |
| `qcheck` | `0.91` | 2025-12-21 | No published end date | https://github.com/c-cube/qcheck |
| `eio` | `1.7` | 2026-11-16 | No published end date | https://github.com/ocaml-multicore/eio |

## Library versions

| Library | Version | Use |
|---|---|---|
| `Base` | `v0.17.3` | Portable standard library replacement; no system I/O |
| `Core` | `v0.17.2` | System-independent companion to `Base`; Unix parts live in `Core_unix` |
| `Eio` | `1.7` | Direct-style concurrent I/O; needs OCaml 5.4.0 or later |
| `Alcotest` | `1.10.2` | Named unit tests with filters and JUnit reports |
| `QCheck` | `0.91` | Property tests with shrinking and an `Alcotest` runner |
| `Yojson` | `3.0.0` | Standard JSON parsing and printing |
| `Cmdliner` | `2.1.2` | Command line interfaces and man pages |
| `Logs` | `0.10.0` | Levelled logging with separate reporters |
| `Fmt` | `0.11.0` | Formatting combinators, including `Logs_fmt` output |
| `Ptime` | `1.2.0` | POSIX timestamps with picosecond precision |
| `Bos` | `0.3.0` | Basic OS interaction on POSIX and Windows |

## Maintenance checks on 2026-12-12

- Each version was checked against the opam repository, and each project repository reported `archived=false`.
- The OCaml security team publishes OSEC advisories for opam packages at https://github.com/ocaml/security-advisories, and OSV serves them. On 2026-12-22 no published advisory covered the versions listed above. OCaml `5.5.2` fixes OSEC-2026-21 to OSEC-2026-26; OSEC-2026-24 (high) is a command-quoting flaw on Windows.
- `Base` and `Core` package metadata was read from the opam repository; the `Base` and `Core` READMEs are the source for the `Stdlib` replacement claims.
- The String (includes, replace_first, split_first) and List (split_map) additions in the What changed table were confirmed against the OCaml 5.5 manual pages on 2026-12-12; each carries a Since 5.5 tag.

## Interface and standard library facts

- `Result` and `Option` modules: `Result.Syntax` and `Option.Syntax` provide `let*` for pipelines.
- `Option.get` raises `Invalid_argument` on `None`.
- `dune-project` holds metadata and dependencies; `dune` generates `*.opam` files from it.
- `dune` project layout: `bin/`, `lib/`, `test/` each hold one `dune` file per directory; `.ocamlformat` and `dune-workspace` sit at the root.
- Docs: `dune build @doc` writes `_build/default/_doc/_html/index.html`; write doc comments as `(** ... *)`.
- `utop` loads an installed library with `#require`.

## Sources

https://ocaml.org/releases
https://ocaml.org/manual/comp.html
https://ocaml.org/manual/api/Result.html
https://ocaml.org/manual/api/Option.html
https://ocaml.org/manual/api/List.html
https://ocaml.org/manual/api/String.html
https://ocaml.org/docs/modules
https://ocaml.org/docs/toplevel-introduction
https://raw.githubusercontent.com/ocaml/ocaml/5.5/Changes
https://dune.readthedocs.io/en/stable/quick-start.html
https://raw.githubusercontent.com/ocaml/dune/3.25.0/doc/howto/formatting.rst
https://raw.githubusercontent.com/ocaml/dune/3.25.0/doc/tests.rst
https://raw.githubusercontent.com/ocaml/dune/3.25.0/doc/reference/aliases/lint.rst
https://raw.githubusercontent.com/ocaml/dune/3.25.0/doc/reference/aliases/check.rst
https://raw.githubusercontent.com/ocaml-ppx/ocamlformat/0.30.0/README.md
https://raw.githubusercontent.com/ocaml-ppx/ocamlformat/0.30.0/lib/Conf.ml
https://opam.ocaml.org/doc/Usage.html
https://opam.ocaml.org/doc/Manual.html
https://raw.githubusercontent.com/mirage/alcotest/1.10.2/README.md
https://raw.githubusercontent.com/c-cube/qcheck/main/CHANGELOG.md
https://raw.githubusercontent.com/ocaml-community/yojson/master/CHANGES.md
https://raw.githubusercontent.com/dbuenzli/cmdliner/v2.1.2/CHANGES.md
https://raw.githubusercontent.com/dbuenzli/cmdliner/v2.1.2/README.md
https://raw.githubusercontent.com/dbuenzli/cmdliner/v2.1.2/test/blueprint_min.ml
https://raw.githubusercontent.com/dbuenzli/logs/v0.10.0/README.md
https://raw.githubusercontent.com/dbuenzli/ptime/v1.2.0/README.md
https://raw.githubusercontent.com/dbuenzli/bos/v0.3.0/README.md
https://raw.githubusercontent.com/ocaml/odoc/3.2.2/README.md
https://raw.githubusercontent.com/janestreet/base/v0.17.3/README.org
https://github.com/ocaml-multicore/eio/blob/v1.7/README.md
https://raw.githubusercontent.com/ocaml/opam-repository/master/packages/core/core.v0.17.2/opam
https://raw.githubusercontent.com/ocaml/opam-repository/master/packages/base/base.v0.17.3/opam
https://raw.githubusercontent.com/ocaml/opam-repository/master/packages/async/async.v0.17.0/opam
https://raw.githubusercontent.com/ocaml/opam-repository/master/packages/eio/eio.1.7/opam
https://raw.githubusercontent.com/ocaml/opam-repository/master/packages/alcotest/alcotest.1.10.2/opam
