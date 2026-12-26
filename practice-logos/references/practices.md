# LoGOs practices

Grounded on 2026-12-12.

These rows guide review of existing code and design of public API. Everyday forms stay in `SKILL.md`.

## Bad then best

| Bad | Best | Failure the bad form causes |
|---|---|---|
| Export an unnamed tuple such as `(int, error)` in a public signature | Name every field, such as `(id int64, err error)` | Field identity follows names across packages, so a later rename breaks callers; unnamed fields lower to `T_0` style names <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Give keyed members of a closed union overlapping JSON keys | Give each keyed struct member disjoint static JSON keys; a keyless member is tried only when no keyed key occurs in the input, and exactly one must succeed | Two keyed members sharing a JSON key both claim input with that key, so one object can match two members; ambiguity returns UnionTrialError and leaves the target untouched <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Export a generic function that forwards a type parameter into a comptime generic | Keep the forwarder unexported, or instantiate it with concrete types in the defining package | The first forwarding instantiation fails with `[comptime::exported_forwarder]`, because a caller in another package cannot instantiate it <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |
| Mutate a value after `Hot.Store` publishes it | Build the value fully, call `Store` once, and never write through that pointer again | Readers after the store observe the mutation with no ordering, which is a data race with the mutator <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/logos/sync/sync.go> |
| Give `Hot.Update` a closure with side effects, or one that mutates `old` | Build the result from `old` without writes, and expect `f` to run more than once | The closure retries while a concurrent update lands first, so effects repeat and only the returned value is published <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/logos/sync/sync.go> |
| Put `int` or `uint` fields in a struct with `json` tags | Use fixed-width integer kinds such as `int32` or `int64` | An `int` or `uint` field in a JSON-tagged struct warns `portability::serialized_unsized_int` to guard the generated binary layout across architectures <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md> |

```lgo
type Point (x int64, y int64)

func get(id int64) (p Point, err error) {
    p = lookup(id)?
    return p, nil
}
```

```lgo
var c sync.Hot[Config]

func publish(next *Config) {
    c.Store(next)
}
```

## Sources

- Tuple lowering, field identity, and Go-facing forms: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Union static key sets, trial rules, and ambiguity errors: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- Exported forwarder rule: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
- `Hot` store and update contracts: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/src/logos/sync/sync.go>
- Unsized integer serialization warning: <https://raw.githubusercontent.com/gosuda/LoGOs/release-branch.go1.27/logos-doc/SPEC.md>
