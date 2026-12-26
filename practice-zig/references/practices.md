# Zig module and API practices

Grounded on 2026-12-12.

Load when the task reviews existing code or designs a public API.

| Bad practice | Best practice | Failure the bad one causes |
|---|---|---|
| Allocating inside a helper with a hidden global allocator | Take `allocator: std.mem.Allocator` as a parameter and document that the caller owns the result; the caller frees with the same allocator. The 0.17.1 `ArrayList` takes `gpa` on each call <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/array_list.zig> | Allocations freed with a different allocator, or never freed, trip mismatch panics or leak reports at deinit <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/heap/SafeAllocator.zig> |
| Allocating in a failable scope with no cleanup path | Give each acquisition a `defer` that frees it; `defer` runs at every scope exit, error returns included, so one `defer` covers both paths unless success transfers ownership <https://ziglang.org/documentation/0.17.1/> | Partial allocations leak on the first error return |
| One `test "all"` block covering a module | Co-locate small `test` blocks with the code they cover and name each for the behavior it pins | A single failure hides which behavior broke, and `--test-filter` can only select the whole block, since it keeps the tests whose name contains the filter <https://ziglang.org/documentation/0.17.1/> |
| Global mutable cache shared by callers | Pass state explicitly through arguments or the `Io` value; `std.once` is gone, so avoid global variables <https://ziglang.org/download/0.16.0/release-notes.html>. See `concurrency.md` for the shared-state hazards | Data races and order-dependent test pollution with no lock to point at |
| Arena memory that escapes its scope | `init.arena` is process-lifetime storage, cleaned on exit. Use a local `std.heap.ArenaAllocator` for temporaries tied to one request or pass; deinit or reset it at scope end and never return slices from it past that scope <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/process.zig> | Use-after-free when a local arena resets, or unbounded growth when it never does |
| Swallowing errors mid-stack with a default value | Propagate with `try` and handle once at the boundary: `main` reports, tests assert with `expectError` <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/testing.zig> | Guessed defaults corrupt output far from the failure, with the real error lost |
| Runtime branching on type-level configuration | Take `comptime` parameters, as `std.math.cast(comptime T: type, x)` does, so one generic covers every width <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/math.zig> | Dead branches in the binary and one copy of the bug per type |

```zig
const std = @import("std");

fn upperCopy(allocator: std.mem.Allocator, text: []const u8) ![]u8 {
    var out: std.ArrayList(u8) = .empty;
    errdefer out.deinit(allocator);
    for (text) |c| try out.append(allocator, std.ascii.toUpper(c));
    return out.toOwnedSlice(allocator);
}

test "upperCopy returns caller-owned upper-case text" {
    const gpa = std.testing.allocator;
    const result = try upperCopy(gpa, "abc");
    defer gpa.free(result);
    try std.testing.expectEqualStrings("ABC", result);
}
```

## Sources

- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/array_list.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/heap/SafeAllocator.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/process.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/testing.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/math.zig
- https://ziglang.org/documentation/0.17.1/
- https://ziglang.org/download/0.16.0/release-notes.html
