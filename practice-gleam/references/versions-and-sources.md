# Gleam versions and sources

Grounded on 2026-12-12.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Gleam | `1.19.2` | 2026-10-12 | Typically the latest minor; no LTS line | https://github.com/gleam-lang/gleam/releases |
| Erlang/OTP | `29` | 2026-05-11 | 2029-05-11 | https://endoflife.date/api/v1/products/erlang/ |
| `gleam_stdlib` | `1.3.1` | 2026-12-07 | Current `1.x` line | https://hex.pm/api/packages/gleam_stdlib |
| `gleeunit` | `1.11.0` | 2026-06-07 | Current `1.x` line | https://hex.pm/api/packages/gleeunit |
| `glinter` | `2.19.2` | 2026-07-26 | Current `2.x` line | https://hex.pm/api/packages/glinter |
| `qcheck` | `1.0.5` | 2026-08-19 | Current `1.x` line | https://hex.pm/api/packages/qcheck |

Gleam ships a new minor release every 1 to 3 months. Typically only the latest minor receives bug and security fixes. Gleam `1.18` and later support Erlang/OTP `29` and `28`. The JavaScript target requires ECMAScript `2022` or newer.

## Pick maintenance checks

| Package | Version | Released | Role and pick note |
|---|---|---|---|
| `gleam_stdlib` | `1.3.1` | 2026-12-07 | Types, collections, `result`, `dynamic/decode` |
| `gleam_time` | `1.12.0` | 2026-12-06 | Time and durations |
| `gleam_json` | `3.1.0` | 2025-11-08 | JSON encoding, decoded with `dynamic/decode` |
| `gleam_http` | `4.5.0` | 2026-10-09 | Request and response types for sans-io clients |
| `gleam_erlang` | `1.3.0` | 2025-08-03 | Erlang and OTP bindings on the Erlang target |
| `gleam_otp` | `1.3.0` | 2026-08-09 | Actors and supervision trees |
| `gleam_javascript` | `1.0.1` | 2026-07-09 | Promises and JS values on the JavaScript target |
| `wisp` | `2.2.2` | 2026-03-27 | Web framework (398k Hex downloads), served by `mist` `6.0.3` (498k Hex downloads) |
| `simplifile` | `2.7.0` | 2026-08-05 | Cross-target file operations |
| `argv` | `1.1.0` | 2026-05-11 | Cross-target command line arguments |
| `envoy` | `1.2.0` | 2026-04-18 | Cross-target environment variables |

Checked on 2026-12-12: all listed packages carry zero unpatched security advisories, zero Hex retirements at the pinned versions, and none of their repositories is archived. `gleam_json`, `gleam_yielder`, `gleam_regexp`, and `gleam_deque` hold 47k to 1.08M Hex downloads.

## Sources

- https://github.com/gleam-lang/gleam/releases
- https://endoflife.date/api/v1/products/gleam/
- https://endoflife.date/api/v1/products/erlang/
- https://gleam.run/documentation/conventions-patterns-and-anti-patterns/
- https://gleam.run/documentation/command-line-reference/
- https://gleam.run/documentation/gleam-toml-reference/
- https://gleam.run/documentation/compatibility-reference/
- https://gleam.run/writing-gleam/
- https://tour.gleam.run/
- https://tour.gleam.run/everything/
- https://tour.gleam.run/flow-control/guards/
- https://tour.gleam.run/advanced-features/use/
- https://gleam.run/news/a-field-day-for-gleams-language-server
- https://gleam.run/news/single-file-gleam-beam-programs-with-escript
- https://gleam.run/news/gleam-doesnt-compile-to-erlang-source-anymore
- https://raw.githubusercontent.com/gleam-lang/stdlib/main/CHANGELOG.md
- https://raw.githubusercontent.com/gleam-lang/gleam/v1.19.2/changelog/v1.18.md
- https://raw.githubusercontent.com/gleam-lang/gleam/v1.19.2/changelog/v1.19.md
- https://raw.githubusercontent.com/gleam-lang/gleam/v1.19.2/compiler-cli/src/new.rs
- https://raw.githubusercontent.com/gleam-lang/gleam/v1.19.2/compiler-cli/src/lib.rs
- https://raw.githubusercontent.com/gleam-lang/gleam/v1.19.2/compiler-cli/src/compile_package.rs
- https://raw.githubusercontent.com/gleam-lang/gleam/v1.19.2/compiler-core/src/build.rs
- https://raw.githubusercontent.com/gleam-lang/gleam/v1.19.2/compiler-core/src/config.rs
- https://raw.githubusercontent.com/gleam-lang/gleam/v1.19.2/compiler-core/src/exhaustiveness.rs
- https://hexdocs.pm/gleam_stdlib/
- https://hexdocs.pm/gleeunit/
- https://hexdocs.pm/qcheck/
- https://hexdocs.pm/simplifile/
- https://gleam-stdlib.hexdocs.pm/gleam/int.html
- https://gleam-stdlib.hexdocs.pm/gleam/string.html
- https://gleam-stdlib.hexdocs.pm/gleam/bool.html
- https://gleam-stdlib.hexdocs.pm/gleam/dynamic.html
- https://gleam-stdlib.hexdocs.pm/gleam/dynamic/decode.html
- https://gleam-yielder.hexdocs.pm/
- https://gleam-regexp.hexdocs.pm/
- https://gleam-deque.hexdocs.pm/
- https://raw.githubusercontent.com/pairshaped/glinter/master/llms.txt
- https://raw.githubusercontent.com/pairshaped/glinter/master/README.md
- https://raw.githubusercontent.com/pairshaped/glinter/master/src/glinter/rules/assert_ok_pattern.gleam
- https://raw.githubusercontent.com/pairshaped/glinter/master/src/glinter/rules/thrown_away_error.gleam
- https://hex.pm/api/packages/glinter
- https://hex.pm/api/packages/qcheck
- https://hex.pm/api/packages/gleeunit
- https://hex.pm/api/packages/gleam_stdlib
- https://hex.pm/api/packages/gleam_time
- https://hex.pm/api/packages/gleam_json
- https://hex.pm/api/packages/gleam_http
- https://hex.pm/api/packages/gleam_erlang
- https://hex.pm/api/packages/gleam_otp
- https://hex.pm/api/packages/gleam_javascript
- https://hex.pm/api/packages/gleam_yielder
- https://hex.pm/api/packages/gleam_regexp
- https://hex.pm/api/packages/gleam_deque
- https://hex.pm/api/packages/simplifile
- https://hex.pm/api/packages/argv
- https://hex.pm/api/packages/envoy
- https://hex.pm/api/packages/wisp
- https://hex.pm/api/packages/mist
- https://github.com/pairshaped/glinter
- https://github.com/mooreryan/gleam_qcheck
- https://github.com/lpil/gleeunit
- https://github.com/gleam-wisp/wisp
- https://github.com/gleam-wisp/wisp/security/advisories
- https://github.com/gleam-lang/gleam/security/advisories
- https://github.com/rawhat/mist
- https://github.com/bcpeinhardt/simplifile
