# Dart versions and sources

Grounded on 2026-12-12.

## SDK releases and support

Only the latest stable Dart SDK is supported, and a new stable ships about every three months. No LTS line exists.

| Item | Version | Released | Support |
|---|---|---|---|
| Dart SDK stable | 3.14.3 | 2026-12-08 | only the latest stable is supported (3.14.0 shipped 2026-11-11) |
| Previous stable | 3.13 | 2026-08-12 | superseded; unsupported |
| `endoflife.date` record for Dart | none | not applicable | no product record exists there; the SDK overview page is the authority |

## Dated package versions

| Package | Version | Released | Job |
|---|---|---|---|
| `package:test` | 1.34.0 | 2026-12-08 | unit, component, and integration tests |
| `package:kiri_check` | 1.4.0 | 2026-10-25 | property-based testing with generators, shrinking, and stateful testing |
| `package:checks` | 0.4.0 | 2026-11-19 | fluent expectations from the Dart-team test repository |
| `package:mocktail` | 1.0.5 | 2026-04-10 | mocks without code generation |
| `package:lints` | 6.1.0 | 2026-01-30 | core and recommended lint sets |
| `very_good_analysis` | 11.1.0 | 2026-12-01 | stricter lint set; requires SDK `^3.14.0` |
| `package:http` | 1.7.0 | 2026-12-10 | composable HTTP client |
| `package:shelf` | 1.4.3 | 2026-10-16 | server middleware composition |
| `package:args` | 2.7.0 | 2025-03-12 | command-line argument parsing |
| `package:logging` | 1.3.0 | 2024-10-17 | hierarchical logging |
| `package:json_serializable` | 6.15.2 | 2026-10-20 | JSON code generation with `build_runner` 2.17.1 |
| `package:freezed` | 4.0.3 | 2026-10-17 | immutable model generation |

## Maintenance checks

Checked 2026-12-12 on `pub.dev`: each package above shows a current stable release with no discontinued flag and no open security advisories on its latest version. The stale property-testing packages are `glados` 1.1.7 (2023-12-04, SDK `<3.0.0`) and `propcheck` 0.6.0 (2018-03-02, SDK `<2.0.0`).

Checked 2026-12-12 against the `very_good_analysis` 11.1.0 archive: `lib/analysis_options.11.1.0.yaml` sets `strict-casts`, `strict-inference`, and `strict-raw-types` under `analyzer: language:`, and it names neither `no_dynamic_casts` nor `no_raw_types`. The dart.dev analysis page lists the three analyzer options, and the lint pages for `no_dynamic_casts`, `no_raw_types`, and `use_declaring_parameters` say each was released in Dart 3.13. Neither page says a 3.13 lint replaces an analyzer option, so SKILL.md does not claim one.

Before each refresh, check each pick for archive status, open advisories, and release cadence, then record the date of the check. The picks are `very_good_analysis`, the analyzer options, `kiri_check`, `package:http`, and the `sealed` pattern.

## Sources

- https://dart.dev/changelog
- https://github.com/dart-lang/sdk/blob/stable/CHANGELOG.md
- https://dart.dev/tools/analysis
- https://dart.dev/tools/linter-rules/no_dynamic_casts
- https://dart.dev/tools/linter-rules/no_raw_types
- https://dart.dev/tools/linter-rules/use_declaring_parameters
- https://dart.dev/tools/linter-rules/future_sync_value
- https://dart.dev/language/primary-constructors
- https://dart.dev/language/dot-shorthands
- https://dart.dev/language/error-handling
- https://dart.dev/effective-dart/style
- https://api.dart.dev/dart-async/Future/Future.syncValue.html
- https://api.dart.dev/dart-async/Future/pause.html
- https://api.dart.dev/dart-core/List/List.unmodifiableOf.html
- https://api.dart.dev/dart-core/Map/Map.unmodifiableOf.html
- https://pub.dev/api/packages/very_good_analysis
- https://pub.dev/api/packages/kiri_check
- https://pub.dev/api/packages/test
- https://pub.dev/api/packages/http
- https://pub.dev/api/packages/very_good_analysis/advisories
- https://pub.dev/api/packages/kiri_check/advisories
- https://pub.dev/api/packages/http/advisories
