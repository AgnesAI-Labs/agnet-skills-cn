# LoGOs concurrency

Grounded on 2026-12-12.

## Concurrency model

`go group (ctx, limit = N)` lowers to `logos/rt.Group`, whose `WaitContext` lets a caller stop waiting on an outer context while leaving children joinable by a later `Wait` <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>. A plain channel send, receive, or range written directly in a child lowers to a `select` with `<-gctx.Done()`, so cancellation reaches siblings blocked on channels <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>. `Locked.WithLock` holds the mutex for the closure and unlocks after a panic <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>.

## Hazards

| Unsafe | Safe | Detector |
|---|---|---|
| Pass the `WithLock` argument to a `go` child or send it on a channel, such as `go use(p)` or `ch <- p` inside the closure | Copy out the needed fields and let the argument die with the closure | `logos build` denies the escape with `correctness::withlock_leak` <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Acquire two `Locked` values in opposite orders from two goroutines | Take the two `Locked` values in one consistent order everywhere, or keep both fields in one `Locked` value | `logos conc test` reports `conc::lock_order_inversion` even when no goroutine blocked <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Call WithLock on the same Locked value inside its own callback | Move the second WithLock call out of the callback | logos build denies it with concurrency::reentrant_withlock_deadlock at forbid <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/plugins/logos/skills/logos-concurrency/SKILL.md> |
| Read or write a field marked //logos:guardedby without its lock held | Hold the named lock at the access | logos lint reports concurrency::unguarded_access at forbid <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Share a mutable multi-word value with a `go group` child while either side writes | Wrap shared state in `logos/sync.Locked[T]` or `Hot[T]`, or pass a `const` view | `logos build` rejects the write with `concurrency::concurrent_multiword_race` at `forbid` <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Fan out with no bound on simultaneous children | Always pass `limit = N` on `go group` and on group stages | `logos conc test` reports `conc::group_unbounded` when running children reach 10000 <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Leave a child parked on a receive with no cancellation arm | Select on the group context `Done` channel or add a timeout case from a local `time.NewTimer` | `logos conc test` reports `conc::group_child_stalled` after `-stall`, default `5s` <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Hold a `Locked` value across slow work while another goroutine waits | Copy the needed state out, release, then compute | `logos conc test` reports `conc::lock_held_long` after `-hold`, default `100ms` <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Park a goroutine on a wait nothing can satisfy | Keep every wait reachable from a goroutine that can still run | `logos conc test` reports `conc::goroutine_leak`, checked at 0.1s, 0.3s, 0.7s, 1.5s, 3.1s, and 6.3s after start, then after garbage collection at least one minute apart <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Copy a `Locked[T]` after first use | Construct the value, then share it by pointer | `go vet` with `copylocks` on the ejected copy; copying races exactly like copying `sync.Mutex` <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/logos/sync/sync.go> |

```lgo
func f(ctx context.Context) error {
    go group (ctx, limit = 8) {
        go { work()? }
    }
    return nil
}
```

## Sources

- Group lowering, join, cancellation, and channel behavior: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- `WithLock` escape rule: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Concurrency monitor findings, `-stall`, and `-hold`: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- `Locked` copy semantics: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/logos/sync/sync.go>
- Official LoGOs concurrency workflow and rule table: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/plugins/logos/skills/logos-concurrency/SKILL.md>
