# Odin hot path profiling

Grounded on 2026-12-12.

Read this when the task optimizes a measured hot path. Profile first with the stack tracer, then change one thing and remeasure.

## How to profile

Use `core:prof/spall` to emit a trace file and inspect where time goes <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/prof/spall/spall.odin>. The call sequence is fixed: create a `Context`, create a `Buffer` on a backing slice, emit `SCOPED_EVENT` in the hot procedures, and flush before exit.

```odin
package main

import "core:prof/spall"

main :: proc() {
	ctx, ok := spall.context_create_with_sleep("trace.spall")
	ensure(ok)
	defer spall.context_destroy(&ctx)
	backing := make([]u8, spall.BUFFER_DEFAULT_SIZE)
	buffer, _ := spall.buffer_create(backing)
	defer spall.buffer_flush(&ctx, &buffer)
}
```

`context_create_with_sleep` calibrates the timestamp scale from the cycle counter, `buffer_create` needs at least 1024 bytes, and `buffer_flush` writes the framed events to the file <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/prof/spall/spall.odin>.

## Changes that reliably matter

| Change | How to measure it |
|---|---|
| Pick the `deflate.Deflate_Level` that fits the payload: a higher level shrinks output but costs CPU in `compress_raw`, `compress_zlib`, and `compress_gzip` <https://pkg.odin-lang.org/core/compress/deflate/> | Compress a representative corpus at two levels and compare output bytes against wall time; keep the level where extra time stops buying bytes |
| Stream large payloads instead of whole-slice convert: `writer_init` compresses as data is written and `reader_init` decompresses as it is read, with `_to_writer` variants for the decode side <https://pkg.odin-lang.org/core/compress/deflate/> | Trace a large transfer with `spall` before and after; peak memory in the trace drops while throughput stays flat |

## Sources

- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/prof/spall/spall.odin - supports `context_create_with_sleep`, `buffer_create`, `SCOPED_EVENT`, and `buffer_flush`.
- https://pkg.odin-lang.org/core/compress/deflate/ - supports `Deflate_Level`, the compress entry points, and the streaming `Writer` and `Reader`.
