# Odin API design practices

Grounded on 2026-12-12.

Read this when the task reviews existing code or designs a public API. It covers boundary shape choices. Everyday build and style rules stay in `SKILL.md`.

## Boundary rows

| Choice under review | Prefer | Failure it avoids |
|---|---|---|
| Every signature takes a `chan.Chan(T, .Both)` handle | Narrow the handle at the boundary with `chan.as_send` and `chan.as_recv`; create with `chan.create` or `chan.create_buffered` and release with `chan.destroy` <https://pkg.odin-lang.org/core/sync/chan/> | A sender keeps a readable handle and a test reads from the wrong end without a type error |
| One program-wide arena with ad hoc `new` and `free` pairs | One `virtual.Arena` per subsystem or frame; pick the growing, static, or buffer init (`arena_init_growing` and friends) so the lifetime is visible at the call site <https://pkg.odin-lang.org/core/mem/virtual/> | Per-call allocation churn and leaks that only appear under sustained load |
| Hand-rolled sniffing before decoding | Accept a `compress.Context` over a byte slice or an `io.Stream`, and call `compress.which` on the first bytes to pick the decoder <https://pkg.odin-lang.org/core/compress/> | Decoding gzip input as raw deflate and reporting corrupt data for valid input |

## Example

```odin
package main

import "core:sync/chan"

main :: proc() {
	c, err := chan.create(chan.Chan(int), context.allocator)
	ensure(err == nil)
	defer chan.destroy(c)
	send_only := chan.as_send(c)
}
```

The example above follows the documented `Chan` creation and narrowing calls <https://pkg.odin-lang.org/core/sync/chan/>.

## Sources

- https://pkg.odin-lang.org/core/sync/chan/ - supports `Chan`, `Direction`, `create`, `as_recv`, `as_send`, and `destroy`.
- https://pkg.odin-lang.org/core/mem/virtual/ - supports arena kinds and the `arena_init_growing`, `arena_init_static`, and `arena_init_buffer` init forms.
- https://pkg.odin-lang.org/core/compress/ - supports `Context` input forms and `which` format detection.
