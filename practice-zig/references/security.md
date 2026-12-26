# Zig memory and input safety

Grounded on 2026-12-12.

Load when the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Integer overflow checked in dev but arbitrary in release | `a + b` on fixed-width ints: a safety-checked panic in `debug` and `safe` builds, unchecked illegal behavior in `fast` and `small`, where the optimizer may do anything <https://ziglang.org/documentation/0.17.1/> <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/lang.zig> | Narrow untrusted widths with `std.math.cast(T, x)`, which returns null when the value does not fit <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/math.zig> | Run the suite in a checked mode; never validate overflow behavior from a `fast` run |
| Truncating cast of an out-of-range value | `@intCast(x)` where `x` does not fit; "Cast Truncates Data" is illegal behavior <https://ziglang.org/documentation/0.17.1/> | `std.math.cast(T, x) orelse return error.Overflow` at the trust boundary <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/math.zig> | Checked-mode tests with boundary values from the fuzzer |
| Out-of-bounds indexing on attacker-shaped lengths | `buf[i]` with an unchecked `i`; "Index out of Bounds" is illegal behavior <https://ziglang.org/documentation/0.17.1/> | Check `i < buf.len` first, or iterate the slice with `for` so no index exists to get wrong | Checked-mode tests plus a `std.testing.fuzz` case over the parser |
| Leaked, double-freed, or mismatched allocations | Freeing with a different allocator than the one that allocated, or forgetting a free on an error path | Pair each allocation with `defer`; develop against `SafeAllocator`, whose allocation mismatches panic or fault <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/heap/SafeAllocator.zig> | Mismatch panics in the checked suite; leak reporting lives in `common-failures.md` |
| Untested parser on untrusted bytes | Hand-rolled cases only, with magic inputs nobody regenerates | Drive the parser with `std.testing.fuzz` and `std.testing.Smith` (see `testing.md`), and run it under `--fuzz` with a limit | The fuzzer, run bounded with `--fuzz=<limit>` |
| Run services that parse untrusted input in a checked mode | Shipping a parser service in `fast` for speed while it reads hostile bytes | Prefer `safe` for the deployed artifact when the input is untrusted; unchecked overflow and bounds behavior is only acceptable after measurement proves the cost <https://ziglang.org/documentation/0.17.1/> | Checked-mode suite stays green on the same binary flags |
| Secret compared with early-exit equality | `a == b` or `std.mem.eql` on MACs, tokens, or signatures, which leaks the match position through timing | Compare fixed-size arrays of integers with `std.crypto.timing_safe.eql([N]u8, a, b)`. It runs in constant time for a given length and is a compile error for slices <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/crypto/timing_safe.zig> | Review every `==` on secret bytes; the fuzzer cannot catch timing leaks |

```zig
const std = @import("std");

fn narrowLength(untrusted: u64) error{Overflow}!u32 {
    return std.math.cast(u32, untrusted) orelse error.Overflow;
}
```

## Sources

- https://ziglang.org/documentation/0.17.1/
- https://ziglang.org/download/0.17.0/release-notes.html
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/lang.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/math.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/heap/SafeAllocator.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/crypto/timing_safe.zig
