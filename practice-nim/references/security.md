# Nim security

Grounded on 2026-12-12.

## Stack-specific security hazards

| Hazard | Unsafe form | Safe form | Detector or flag | Source |
|---|---|---|---|---|
| Shell command injection in `std/osproc` and `std/os` | Calling `os.execShellCmd`, `osproc.execCmd`, `osproc.execCmdEx`, or `osproc.execProcess(cmd)` with default options (`execProcess` includes `poEvalCommand` by default for backwards compatibility) | Use `startProcess(cmd, args = [...], options = {poUsePath})` or `execProcess(cmd, args = [...], options = {poUsePath})` explicitly omitting `poEvalCommand` | Grep for `execShellCmd`, `execCmd`, `poEvalCommand`, and `execProcess` calls missing explicit `options` | <https://nim-lang.org/docs/osproc.html>, <https://nim-lang.org/docs/os.html> |
| SQL injection in `db_connector` | Interpolating untrusted values into SQL with `&`, `%`, or `fmt` | Pass parameterized `sql"SELECT ... WHERE id = ?"` with bound args (or `prepare` + `bindParam`/`bindParams`) and keep SQL queries typed as `SqlQuery` (`distinct string`) | Compile-time type check on `SqlQuery`; grep for `sql(` with non-literal string expressions | <https://nim-lang.org/docs/db_sqlite.html>, <https://nim-lang.org/docs/manual.html> |
| Path traversal and symlink escape | Joining untrusted paths with `base / userInput` (`joinPath` resolves `..` upward without confining to `base`), `absolutePath(userInput, base)` (ignores `base` if `userInput` is absolute), or `copyFile` (defaults to `cfSymlinkFollow`) | Reject `isAbsolute`, check `os.invalidFilenameChars` / `isValidFilename`, canonicalize existing targets with `os.expandFilename` (follows symlinks) or `normalizePath`, and verify `isRelativeTo(resolved, base)` before opening; note `copyFileWithPermissions` copies permissions non-atomically with `ignorePermissionErrors = true` | Unit tests with `../`, `/etc/passwd`, and symlinks; audit `copyFile` and `joinPath` callers | <https://nim-lang.org/docs/ospaths2.html>, <https://nim-lang.org/docs/paths.html>, <https://nim-lang.org/docs/os.html>, <https://nim-lang.org/docs/files.html> |
| Disabled TLS certificate verification and unsafe socket wrappers | Passing `verifyMode = CVerifyNone` to `net.newContext`, compiling with `-d:nimDisableCertificateValidation` (disables verification globally), or omitting `sessionIdContext=` on peer-verifying TLS servers | Keep `CVerifyPeer` or `CVerifyPeerUseEnvVars`, forbid `-d:nimDisableCertificateValidation` in build configs, set `sessionIdContext=` on TLS servers, and treat `net.wrapSocket`/`wrapConnectedSocket` with care (official docs warn they are not well tested) | Grep for `CVerifyNone` and `nimDisableCertificateValidation` across `.nim`, `nim.cfg`, and `config.nims` | <https://nim-lang.org/docs/net.html>, <https://nim-lang.org/docs/httpclient.html> |
| Unbounded HTTP responses, missing timeouts, and SSRF in `std/httpclient` | Using default `newHttpClient()` / `newAsyncHttpClient()` (`maxBodySize = -1`, `timeout = -1` for sync, no built-in timeout for async) on untrusted URLs | Set explicit positive `maxBodySize` and `timeout` (wrap async calls with `withTimeout`), and validate URL scheme, host, and resolved IP before connecting (docs warn URI parsers do not detect malicious URIs); use 2.2.14 or later, which raises `ValueError` on CR, LF, and NUL in request targets and headers | Audit every `newHttpClient` and `newAsyncHttpClient` call site | <https://nim-lang.org/docs/httpclient.html>, <https://nim-lang.org/blog/2026/10/28/nim-2214.html> |
| Request smuggling through `std/asynchttpserver` body framing | Trusting chunked bodies on non-POST methods, chunk extensions, trailer fields, or `Content-Length` combined with `Transfer-Encoding` behind a reverse proxy | Use `2.2.14` or later, which reads request bodies completely and rejects ambiguous framing per RFC 9112 section 6.3; normalize framing at the reverse proxy | Send chunked bodies, duplicate `Content-Length` headers, and mixed framing through the production proxy in tests | <https://nim-lang.org/blog/2026/10/28/nim-2214.html> |
| Untrusted deserialization in `std/marshal` and `std/json` | Feeding untrusted payloads to `std/marshal.to[T]` (uses `typeinfo`, does not serialize runtime subtype tags) or parsing unbounded buffers with `parseJson` | Prefer typed `std/json` parsing with input size limits and catch `JsonParsingError`/`JsonKindError`; note `std/json.parseJson` caps nesting at `const DepthLimit = 1000` | Fuzz parser entry points and test oversized/deeply nested payloads | <https://nim-lang.org/docs/marshal.html>, <https://nim-lang.org/docs/json.html>, <https://raw.githubusercontent.com/nim-lang/Nim/v2.4.2/lib/pure/json.nim> |
| Unchecked `cstring` indexing and dangling `string -> cstring` pointers | Indexing `cstring` directly (no bounds checks), mutating `cstring"literal"`, or letting a source `string` move/free while C holds its `cstring` (GC does not treat `cstring` as a root) | Enable `--warning:CStringConv:on`, convert C strings to `string` (`$cstr`) at the FFI boundary, and keep owning `string` alive (see `SKILL.md` for the stable-pointer API) | `nim c --warning:CStringConv:on` and Clang AddressSanitizer (`--cc:clang -d:useMalloc --passC:-fsanitize=address,undefined --passL:-fsanitize=address,undefined`) | <https://nim-lang.org/docs/manual.html>, <https://nim-lang.org/docs/nimc.html>, <https://clang.llvm.org/docs/AddressSanitizer.html> |
| Silent unsigned integer wrap-around and unchecked conversions | Computing buffer sizes or converting negative/untrusted ints into `uint`/`uint8`..`uint64` assuming overflow checks apply | Remember all unsigned operations AND conversions to/between unsigned types wrap without raising `OverflowDefect`; validate ranges on signed `int` before converting to unsigned | Range-check untrusted counts before unsigned conversion; run with `--overflowChecks:on --rangeChecks:on --boundChecks:on` | <https://nim-lang.org/docs/manual.html>, <https://nim-lang.org/docs/nimc.html> |
| Unsafe enum casts, `ptr`/`cast`, and ABI drift at FFI boundaries | Converting raw integers into hole enums, using `alloc` (uninitialized) instead of `alloc0` for structs containing GC'ed fields, freeing `ptr` structs without `reset(p.field)`, or trusting hand-written C struct layouts | Enable `--warning:HoleEnumConv:on --warning:AnyEnumConv:on`, use `alloc0` + `reset` before `dealloc` (or avoid mixing GC'ed fields into raw `ptr` memory), and compile C-header bindings with `-d:checkAbi` | `nim c --warningAsError:HoleEnumConv:on -d:checkAbi` plus ASan/UBSan | <https://nim-lang.org/docs/manual.html>, <https://nim-lang.org/docs/nimc.html> |
| Dead-store elimination removing secret wiping | Zeroing sensitive byte buffers at end of scope with plain assignments or `zeroMem` under `-d:release` | Write zero bytes via `std/volatile.volatileStore` on C backends so the C optimizer does not elide the wipe (note: stdlib has no built-in constant-time equality proc as of 2.4.2) | Inspect generated C/assembly with `--asm` | <https://nim-lang.org/docs/volatile.html>, <https://nim-lang.org/docs/nimc.html> |
| Supply-chain tampering and NimScript `.nimble` execution | Installing unpinned git URLs without `nimble.lock` or skipping review of third-party `.nimble` scripts | Commit `nimble.lock` so Nimble verifies `vcsRevision` and `sha1` checksums on download (aborting on mismatch), and review `.nimble` files before running `nimble install` | Run `nimble check` and review `nimble.lock` diffs | <https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/workflow.md> |

## Safe subprocess execution

```nim
import std/osproc

let userPath = "src/main.nim"
let output = execProcess(
  "git",
  args = ["status", "--short", userPath],
  options = {poUsePath},
)
```

## Sources

- <https://nim-lang.org/docs/osproc.html> (supports: `execProcess` defaulting to `poEvalCommand`, `execCmd`/`execCmdEx`, `startProcess` explicit `options`)
- <https://nim-lang.org/docs/os.html> (supports: `execShellCmd`, `expandFilename`, `invalidFilenameChars`, `isValidFilename`)
- <https://nim-lang.org/docs/db_sqlite.html> (supports: `sql"..."` with `?` placeholders, `prepare`, `bindParam`/`bindParams`)
- <https://nim-lang.org/docs/manual.html> (supports: `distinct string` SQL injection guard, `cstring` unchecked indexing and non-GC-root warning, unsigned wrap-around and unchecked conversions to/between unsigned types, `alloc0` + `reset` before `dealloc`)
- <https://nim-lang.org/docs/ospaths2.html> (supports: `joinPath`/`/` resolving `..`, `absolutePath` ignoring `root` for absolute inputs, `isRelativeTo`)
- <https://nim-lang.org/docs/paths.html> (supports: `Path`, `isAbsolute`, `normalizePath`, `isRelativeTo`)
- <https://nim-lang.org/docs/files.html> (supports: `copyFile` defaulting to `cfSymlinkFollow`, `copyFileWithPermissions` non-atomic race and `ignorePermissionErrors = true`)
- <https://nim-lang.org/docs/net.html> (supports: `CVerifyNone`, `CVerifyPeer`, `CVerifyPeerUseEnvVars`, `nimDisableCertificateValidation`, `sessionIdContext=`, `wrapSocket`/`wrapConnectedSocket` security disclaimer)
- <https://nim-lang.org/docs/httpclient.html> (supports: `maxBodySize = -1`, `timeout = -1`, no async timeout, malicious URI parser warning)
- <https://nim-lang.org/docs/marshal.html> (supports: `std/marshal` `typeinfo` usage and omitted runtime subtype tags)
- <https://nim-lang.org/docs/json.html> (supports: `std/json.parseJson` and `JsonParsingError`/`JsonKindError`)
- <https://raw.githubusercontent.com/nim-lang/Nim/v2.4.2/lib/pure/json.nim> (supports: `const DepthLimit = 1000` in `parseJson`)
- <https://nim-lang.org/docs/nimc.html> (supports: `--warning:CStringConv:on`, `--warning:HoleEnumConv:on`, `--warning:AnyEnumConv:on`, `-d:checkAbi`, `-d:useMalloc`, `--overflowChecks:on`, `--rangeChecks:on`, `--boundChecks:on`, `--asm`)
- <https://clang.llvm.org/docs/AddressSanitizer.html> (supports: `-fsanitize=address` memory error detection)
- <https://nim-lang.org/docs/volatile.html> (supports: `volatileStore` preventing C backend dead-store elimination)
- <https://raw.githubusercontent.com/nim-lang/nimble/master/nimble-guide/docs/workflow.md> (supports: `nimble.lock` `vcsRevision` and `sha1` verification)
