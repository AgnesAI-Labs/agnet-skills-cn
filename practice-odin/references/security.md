# Odin security hazards

Grounded on 2026-12-12.

Read this when the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses. Each row names the unsafe form and the safe form.

## Hazard rows

| Hazard | Unsafe form | Safe form |
|---|---|---|
| Decompression bomb | `deflate.decompress_zlib`, `decompress_gzip`, or `decompress_raw` on unbounded network input with no output cap <https://pkg.odin-lang.org/core/compress/deflate/> | Pass `compress.Options` to cap output size and working memory with a progress callback, or stream through `reader_init` and the `_to_writer` procs instead of whole-slice decode <https://pkg.odin-lang.org/core/compress/> |
| Predictable secrets | `math/rand` output used for keys, nonces, or tokens | `crypto.rand_bytes`, which zero-fills `dst` first, draws from the system entropy source, and treats entropy failure as fatal; gate portable code on `crypto.HAS_RAND_BYTES` <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/crypto/crypto.odin> |
| Lenient wire parsing | Decoding external JSON with the `JSON5` or `MJSON` `Specification`, which accepts comments, trailing commas, single quotes, hex numbers, and infinities <https://pkg.odin-lang.org/core/encoding/json/> | Decode external input with the strict `JSON` `Specification`; note that trailing NUL bytes after the value are ignored, so validate length separately when it matters |
| Path traversal | Joining user input that contains `..` into a filesystem path; `filepath.is_abs` alone is not a check, since a relative `../secret` still escapes the root | Join the root and the user input with `filepath.join` over an element slice, normalize both the root and the result with `filepath.clean` and `filepath.abs`, then call `filepath.rel` from the root to the result and reject when the error is not `.None` or the relative path is `..` or starts with a `..` segment <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/path/filepath/path.odin>. That check is lexical and does not see symbolic links, so keep the root free of links and entries untrusted users can change |
| Subprocess output leaks | `process_exec` with the default allocator and no `delete` of the captured slices | `process_exec` with an explicit allocator followed by `delete` on `stdout` and `stderr`, noting it waits internally and returns `state` with no handle so no `process_wait` call applies <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/os/process.odin> |
| Subprocess handle leaks | `process_start` with hand-wired pipes and a missed `process_wait`, leaving handles open | Always close the returned `Process` handle with `process_wait`, optionally preceded by `process_kill` on timeout <https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/os/process.odin> |

## Sources

- https://pkg.odin-lang.org/core/compress/ - supports `Options` caps and progress reporting.
- https://pkg.odin-lang.org/core/compress/deflate/ - supports the compress and decompress entry points and `Deflate_Level`.
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/crypto/crypto.odin - supports `rand_bytes` entropy behavior and `HAS_RAND_BYTES`.
- https://pkg.odin-lang.org/core/encoding/json/ - supports the `JSON`, `JSON5`, and `MJSON` specification differences.
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/path/filepath/path.odin - supports `clean`, `join`, `abs`, and `is_abs`.
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/os/process.odin - supports `process_exec` capture rules and `process_wait` discipline.
