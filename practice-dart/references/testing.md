# Dart testing

Grounded on 2026-12-12.

The runner pick, the property-testing pick, and the plain `dart test` command stay in `SKILL.md`. This file adds selection, placement, and the property-test hookup.

| Practice | Command or shape | Why it matters |
|---|---|---|
| Run a subset by path, name, or tag. | `dart test test/library_tour/io_test.dart` for paths; `dart test --name String`, `--tags/-t`, `--exclude-tags/-x` for matching; repeating a flag keeps only tests matching all conditions. | Fast, exact reruns of the failing slice. |
| Keep every test under the `test` directory. | `dart test` runs tests under the `test` directory of the current project. | A test file anywhere else never runs and fails silently by absence. |
| Run property tests through the same runner. | `package:kiri_check` integrates with `package:test`, so plain `dart test` runs generators, shrinking, and stateful tests with no extra harness. | One command covers example and property tests. |
| Tune run behavior per suite. | `dart test --help` lists the flags controlling which tests run, how they run such as concurrency and timeout, and where output goes. | Slow or platform-specific suites get explicit bounds instead of defaults. |
| Bound slow or platform-specific tests. | Mark them with `@Tag` and describe the selection in `dart_test.yaml`; select with `--tags` and `--exclude-tags`. | One command runs the fast slice or the full suite without editing tests. |

## Sources

- Test directory scope, path selection, name and tag flags, flag intersection, concurrency and timeout flag categories: <https://dart.dev/tools/dart-test>
- `kiri_check` integration with `package:test`: `references/versions-and-sources.md` in this skill
- Unit, component, and integration kinds, `@Tag`, and `dart_test.yaml`: <https://dart.dev/tools/testing>
