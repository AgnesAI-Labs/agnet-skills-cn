# Common build, test, and run failures

Grounded on 2026-12-12.

Load this file when a build, test, or run fails and the cause is not yet known. Each row quotes the symptom, names the cause, gives the fix, and says how to confirm.

| Symptom | Cause | Fix | How to confirm |
|---|---|---|---|
| `x declared and not used` | A local variable is never read. The compiler rejects unused locals; there is no warning level, only an error. | Use the value, or park it in the blank identifier (`_ = x`) while developing. | `go build ./...` compiles |
| `"os" imported and not used` | An imported package has no referenced identifier. Same rule as above; the compiler names the path. | Delete the import or reference the package; `goimports` (or `gopls` on save) rewrites the block automatically. | `go build ./...` compiles |
| `no Go files in DIR`, or `build constraints exclude all Go files in DIR` | No buildable Go file in the directory: only `_test.go` files, a `//go:build ignore` line, or `GOOS` and `GOARCH` suffixes and tags that exclude the current platform. | Rename or retag: `foo_linux.go` builds only on Linux, `//go:build integration` only with `-tags=integration`. | `go list -f '{{.GoFiles}}\|{{.IgnoredGoFiles}}' ./pkg` shows the file under `GoFiles` |
| `panic: assignment to entry in nil map` | Write to a nil map. A nil map reads like an empty map but has no storage; assigning to an element of a nil map causes a run time panic. A JSON `null` decodes into a nil map without error. | Allocate before writing (`m := make(map[K]V)` or a literal); guard maps received from other packages or from decoding. | A focused test writes every key path: `go test -run TestMap ./...` |
| `panic: runtime error: invalid memory address or nil pointer dereference` | A nil pointer, nil func value, nil interface method value, or nil entry is evaluated. | Nil-check at trust boundaries and initialize before use; never return a half-built struct from a constructor. | The reproducing test passes: `go test -run TestX -count=1 ./...`, and the test stays as the regression guard |
| `panic: interface conversion: interface {} is string, not int` (or `is nil, not int`) | A one-value assertion `x.(T)` on the wrong dynamic type, or on a nil interface. A false assertion causes a run time panic. | Use the comma-ok form or a type switch, and check for nil before asserting. | The reproducing test passes; `go vet ./...` is clean |

```go
id, ok := raw.(string)
if !ok {
    return "", fmt.Errorf("decode id: want string, got %T", raw)
}
```

| Symptom | Cause | Fix | How to confirm |
|---|---|---|---|
| `panic: runtime error: index out of range [3] with length 3`, or `slice bounds out of range` | Indexing or slicing past the end: off-by-one bounds, a shorter-than-expected payload, or length confusion after `append` aliasing. | Guard with an explicit length check, clamp with `min` or `max`, and validate decoded lengths before slicing. | The reproducing test passes with caching off: `go test -run TestX -count=1 ./...` |
| `panic: close of closed channel` | A channel closed twice, usually because two paths share close ownership. Closing a nil channel panics the same way. | Give close ownership to exactly one sender-side path; coordinate shutdown with `sync.Once` or a done channel that one goroutine closes. | A focused test exercises every close path: `go test -run TestShutdown -count=1 ./...` |
| `panic: test timed out after 10m0s` | A test never finishes: a deadlock, a channel with no sender, or a loop that never exits. The default timeout is 10 minutes. | Read the goroutine dump printed after the panic line to find the blocked test, fix the block (add the missing send or close, arm `ctx.Done()`), and shorten the feedback loop with `go test -timeout 60s`. | `go test -timeout 60s -count=1 ./...` passes |
| `testing: warning: no tests to run` (shown as `ok pkg [no tests to run]`) | Nothing matched: either the package has no test, example, fuzz, or benchmark function, or `-run`, `-bench`, or `-skip` filtered everything out. | Check the `-run` regexp (it splits on unbracketed `/` per path segment) and check names (`foo_test.go`, `func TestXxx(t *testing.T)`). | `go test -list . ./...` prints the matched names |
| `go test` fails with a `vet` diagnostic and no test runs | A `go vet` analyzer fired during the test build; `go test` vets by default and refuses to run tests on a vet failure. | Fix the flagged code; use `go test -vet=off ./...` only to prove the block is a vet finding and not a test failure. | `go test ./...` passes with the default vet checks on |
| `json: cannot unmarshal "..." into Go value of type T`, `json: Unmarshal(non-pointer T)`, or `json: Unmarshal(nil)` | The target is not a non-nil pointer (`json.Unmarshal(data, v)` instead of `&v`), or the payload shape does not match the target type. | Pass `&v`, align struct tags with the payload keys, and decode `null` into pointer or `any` fields only. | A focused test asserts both `err == nil` and the decoded value: `go test -run TestDecode ./...` |
| `http: superfluous response.WriteHeader call from ...` in server logs | `WriteHeader` ran after the header was already written: usually an error path calling `http.Error` after a partial `Write`, or middleware and handler both writing headers. The second call is dropped. | Keep one write path per request: set headers and status before the first body byte, and return right after writing an error. | The log line is gone in `go test -v` output, and the handler test asserts the intended status code |

```sh
go list -f '{{.GoFiles}}|{{.IgnoredGoFiles}}|{{.TestGoFiles}}' ./pkg/thing
```

Not in this file on purpose (each lives in the chapter that owns it):

- Module graph, checksum, vendor, workspace, and toolchain errors: `missing go.sum entry`, `no required module provides package`, `module declares its path as`, `ambiguous import`, `checksum mismatch`, `go.mod requires go >=`: see `modules-and-dependencies.md#10-troubleshooting`.
- Hangs, leaks, heap growth, OOM near `GOMEMLIMIT`, contention, latency spikes: see `debugging-and-diagnostics.md#symptom-guide`.
- Data races (`WARNING: DATA RACE`), concurrent map access, send on a closed channel, lock and `WaitGroup` misuse: see `concurrency.md`.
- Flaky or slow tests, `synctest` misuse, coverage, fuzz setup: see `testing.md` and `testing-advanced.md`.
- Unclosed response bodies, missing `rows.Close`, `bufio.Scanner` limits, write flush errors lost in `Close`: see `http-and-apis.md`, `database.md`, `file-io.md`.
- Import cycles: see `project-patterns.md`.

## Sources

- `https://go.dev/doc/faq` (unused variables and imports are compile errors, not warnings; the blank identifier workaround; `goimports` and `gopls`)
- `https://go.googlesource.com/go/+/go1.27.5/src/cmd/compile/internal/types2/resolver.go` (`"%q imported and not used"`; the gc README names `declared and not used` as a type-checking rule)
- `https://go.dev/ref/spec` (nil map assignment panics; false type assertions panic; integer division by zero panics; map insert-during-range is unspecified)
- `https://go.googlesource.com/go/+/go1.27.5/src/runtime/panic.go` (`invalid memory address or nil pointer dereference`; `integer divide by zero`)
- `https://go.googlesource.com/go/+/go1.27.5/src/runtime/chan.go` (`send on closed channel`; `close of nil channel`; `close of closed channel`)
- `https://go.googlesource.com/go/+/go1.27.5/src/runtime/error.go` (`interface conversion` message formats)
- `https://go.googlesource.com/go/+/go1.27.5/src/cmd/go/internal/load/pkg.go` (`no Go files in`; `build constraints exclude all Go files in`)
- `https://go.googlesource.com/go/+/go1.27.5/src/testing/testing.go` (`testing: warning: no tests to run`; `panic: test timed out after ...`)
- `https://go.googlesource.com/go/+/go1.27.5/src/cmd/go/alldocs.go` (`go help testflag`: `-timeout` defaults to 10 minutes; `-vet` lists checks and `off` disables vet; `-count=1` disables caching; `-run` splits on unbracketed `/`; `-list` lists matches)
- `https://pkg.go.dev/cmd/go` (`go list -f` template fields `GoFiles`, `IgnoredGoFiles`, `TestGoFiles`; `-mod` modes `readonly`, `vendor`, `mod`)
- `https://pkg.go.dev/cmd/vet` (analyzer list: `nilness`, `copylocks`, `atomic`, `lostcancel`, `waitgroup`, `hostport`, `httpresponse`, `stringintconv`, `unmarshal`, `stdversion`)
- `https://go.googlesource.com/go/+/go1.27.5/src/encoding/json/decode.go` (`json: cannot unmarshal ... into Go value of type ...`; `json: Unmarshal(nil)`; `json: Unmarshal(non-pointer ...)`; the argument must be a non-nil pointer)
- `https://go.googlesource.com/go/+/go1.27.5/src/net/http/server.go` (`http: superfluous response.WriteHeader call from ...` when the header was already written)
- Skill files: `references/modules-and-dependencies.md`, `references/debugging-and-diagnostics.md`, `references/concurrency.md`, `references/http-and-apis.md`, `references/database.md`, `references/file-io.md`, `references/project-patterns.md`, `references/testing.md`
