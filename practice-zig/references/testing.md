# Zig test layout and fuzz runs

Grounded on 2026-12-12.

Load when the task writes or repairs tests.

| Practice | Command or shape |
|---|---|
| Run one file while iterating | `zig test file.zig` runs the tests in that file. The language reference omits test declarations from a source file that is not built with `zig test` <https://ziglang.org/documentation/0.17.1/> |
| Isolate one test by name | `zig test file.zig --test-filter "name"` includes only tests whose name contains the filter; unnamed tests still run <https://ziglang.org/documentation/0.17.1/> |
| Bound every test block in CI | `zig build test --test-timeout 500ms`; the value needs a unit (`ns`, `us`, `ms`, `s`, `m`, `h`), and the runner terminates an overrun test, then moves on <https://ziglang.org/learn/build-system> <https://ziglang.org/download/0.16.0/release-notes.html> |
| Fuzz with a limit | `--fuzz[=limit]` takes an optional limit with a `K`, `M`, or `G` suffix. Without a limit it runs until stopped and implies `--webui` <https://ziglang.org/learn/build-system> |
| Check the fuzzer for a target | The 0.17.0 support table marks the Fuzzer column ❌ for `x86_64-windows`, `aarch64-windows`, `x86-linux`, and `riscv32-linux`, and ✅ for `riscv32-netbsd`. Check the table row before fuzzing a target <https://ziglang.org/download/0.17.0/release-notes.html> |
| Drive parsers with generated inputs | `try std.testing.fuzz({}, caseFn, .{})`, where `caseFn` has the shape `fn (context, smith: *std.testing.Smith) anyerror!void` <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/testing.zig> |
| Get longer traces for a failure | Add `-freference-trace[=num]` to the failing compile or test command <https://ziglang.org/learn/build-system> |

Test smells specific to this stack:

- An unnamed test runs under every `--test-filter`, and a named test can be selected alone. Name each test for the behavior it pins <https://ziglang.org/documentation/0.17.1/>.
- A test that passes only in `debug` leans on safety panics; re-run the suite with `-Doptimize=fast` and decide whether the check belongs in the code or the test.
- A leak reported at allocator deinit is a test failure, not noise; fix the owner, see `common-failures.md`.
- Prefer the typed helpers over bare boolean asserts: `expectEqual` for values, `expectEqualStrings` for text, `expectError` for error unions. The `expectEqual` failure path prints both the expected and the actual value <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/testing.zig>.
- A test that hangs the suite with no output is usually a deadlock or a missing settle; reproduce it alone with `--test-filter`, then read `concurrency.md`.

## Sources

- https://ziglang.org/documentation/0.17.1/
- https://ziglang.org/learn/build-system
- https://ziglang.org/download/0.16.0/release-notes.html
- https://ziglang.org/download/0.17.0/release-notes.html
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/testing.zig
