# Nim versions and sources

Grounded on 2026-12-12.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Nim | `2.4.2` | 2026-11-13 | Current stable line; no EOL published | https://nim-lang.org/blog/2026/11/13/nim-242.html |
| Nim 2.2 maintenance branch | `2.2.14` | 2026-10-28 | Previous stable line still patched; no EOL published | https://nim-lang.org/blog/2026/10/28/nim-2214.html |
| Nimble | `0.28.1` | 2026-12-10 | No EOL published; not archived | https://github.com/nim-lang/nimble/releases |
| cligen | `1.12.0` | 2026-12-01 | No EOL published; not archived | https://github.com/c-blake/cligen/releases |
| nph | `0.7.0` | 2026-02-16 | No EOL published; repository active 2026-12-05; not archived | https://github.com/arnetheduck/nph/releases |
| nimlangserver | `v1.18.0` | 2026-11-16 | Not archived | https://github.com/nim-lang/langserver/releases |
| results | `v0.5.1` (tag metadata 2024-12-07; repository activity 2026-10-18) | 2024-12-07 | Not archived | https://github.com/arnetheduck/nim-results |

No LTS line is named in the release notes opened on 2026-12-12. `2.4.x` is the current stable line, and `2.2.14` arrived alongside `2.4.0` for users who stay on `2.2`.

## Maintenance checks for picks

- `nimfmt`: repository archived on 2026-12-12, so it stays out.
- `nimalyzer`: its README calls it beta.
- `npbt`: its repository describes it as work in progress.
- `proptest` (`kaio-souza/nim-proptest`): one star and no forks when checked.
- `atlas`: the official workspace tool; it stays the alternative because `nimble lock` is the clearer pin.
- `jsony`, `chronicles`: active, not picked because the standard library covers ordinary work.
- Advisories: no advisory feed for Nim packages was checked.

## Facts checked on 2026-12-12

- `nimpretty` source has no check mode; its default maximum line length is `80`.
- `nimble lock` writes the lock file; `nimble lock --refresh` refreshes it; `nimble upgrade` is a deprecated alias.
- The compiler guide still documents `--incremental:on|off` as experimental; the `2.4` release notes present `--ic:on` as the shipping parallel rebuild switch.
- `results` is added with `requires "results"`; wrapper modules `export results`.
- `std/isolation` supplies `Isolated[T]`; `std/sysrand` supplies `urandom`.

## Sources

https://nim-lang.org/
https://nim-lang.org/install.html
https://nim-lang.org/blog.html
https://nim-lang.org/blog/2026/11/13/nim-242.html
https://nim-lang.org/blog/2026/10/28/nim-240.html
https://nim-lang.org/blog/2026/10/28/nim-2214.html
https://nim-lang.org/documentation.html
https://nim-lang.org/docs/nimc.html
https://nim-lang.org/docs/manual.html
https://nim-lang.org/docs/manual_experimental.html
https://nim-lang.org/docs/lib.html
https://nim-lang.org/docs/unittest.html
https://nim-lang.org/docs/options.html
https://nim-lang.org/docs/json.html
https://nim-lang.org/docs/logging.html
https://nim-lang.org/docs/strformat.html
https://nim-lang.org/docs/random.html
https://nim-lang.org/docs/sysrand.html
https://nim-lang.org/docs/destructors.html
https://nim-lang.org/docs/nimsuggest.html
https://nim-lang.org/docs/tools.html
https://nim-lang.org/docs/nep1.html
https://nim-lang.org/docs/isolation.html
https://raw.githubusercontent.com/nim-lang/Nim/v2.4.2/lib/system.nim
https://raw.githubusercontent.com/nim-lang/Nim/devel/nimpretty/nimpretty.nim
https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/folder-structure.md
https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/workflow.md
https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/use-packages.md
https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/nimble-reference.md
https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/config.md
https://raw.githubusercontent.com/nim-lang/atlas/master/readme.md
https://raw.githubusercontent.com/arnetheduck/nph/master/README.md
https://raw.githubusercontent.com/thindil/nimalyzer/master/README.md
https://raw.githubusercontent.com/arnetheduck/nim-results/master/README.md
https://raw.githubusercontent.com/c-blake/cligen/master/README.md
https://github.com/nim-lang/nimble/releases
https://github.com/c-blake/cligen/releases
https://github.com/arnetheduck/nph/releases
https://github.com/nim-lang/langserver/releases
https://github.com/nim-works/npbt
https://api.github.com/repos/arnetheduck/nim-results/tags
https://api.github.com/repos/arnetheduck/nim-results/commits/v0.5.1
https://github.com/kaio-souza/nim-proptest
