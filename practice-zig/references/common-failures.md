# Zig build and test failure repair

Grounded on 2026-12-12.

Load when a build, test, or run fails and the cause is not yet known.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| A test fails and the log reports memory the allocator still holds at deinit | An allocation was never freed; `SafeAllocator` deinit reports all leaks and frees the backing memory <https://ziglang.org/download/0.17.0/release-notes.html> <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/heap/SafeAllocator.zig> | Add the missing `defer` free or `deinit`, so every allocation has an owner on both exits | The test passes with no leak report |
| One hanging test stalls the whole `zig build test` run | A test blocks forever and nothing bounds it; `--test-timeout` bounds every test block (see `testing.md`) | Scope first with `zig test file.zig --test-filter "name"` (see `testing.md`), then fix or bound the slow test <https://ziglang.org/documentation/0.17.1/> | The suite finishes inside the timeout |
| `zig build` dies or thrashes on a shared host | By default the build uses all CPU cores and all available memory <https://ziglang.org/learn/build-system> | Cap it with `-j<N>` and `--maxrss <bytes>`; add `--skip-oom-steps` to skip steps that would exceed the cap instead of failing | The build completes within the host budget |
| Compile errors or deprecation warnings name APIs that the 0.16 or 0.17 notes removed or deprecated, such as `@cImport`, `std.Thread.Pool`, or managed `ArrayList` | The toolchain moved on but the code still uses the stale form | Migrate each name with the `What changed` table in `SKILL.md`; keep the pinned toolchain until asked to raise it | `zig build` and `zig build test` pass on the pinned version |
| The build stops on the package version requirement | The active compiler is older than `.minimum_zig_version` in `build.zig.zon` (the exact error text is `unconfirmed on 2026-12-12`) | Run the pinned Zig release for the project; never raise the pin unasked | `zig version` matches the project's required minor |
| A run reports `0 passed` although test blocks exist | The file is not built by `zig test` and is not reached from the test root. The language reference says test declarations are omitted when a source file is not built with `zig test` <https://ziglang.org/documentation/0.17.1/> | Import the file from the tested module, or run it directly with `zig test file.zig` | The run reports the expected test count |
| `--test-timeout` is rejected on the command line | The value has no unit (see `testing.md`) | Write the value with a unit, for example `--test-timeout 500ms` | The suite starts with per-test bounds active |

## Sources

- https://ziglang.org/download/0.17.0/release-notes.html
- https://ziglang.org/download/0.16.0/release-notes.html
- https://ziglang.org/documentation/0.17.1/
- https://ziglang.org/learn/build-system
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/heap/SafeAllocator.zig
