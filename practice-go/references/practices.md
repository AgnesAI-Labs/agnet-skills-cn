# Code review practices

Grounded on 2026-12-12.

Read this file when a review touches existing code or a public API. Each row names the bad shape, the replacement, and the failure the bad shape causes. Rows cover two lenses: shapes that compile but fail at run time, and exported surface that cannot be taken back once published.

| Bad practice | Best practice | Failure the bad one causes |
|---|---|---|
| Compare `time.Time` with `==` | `t.Equal(u)` for instants; `Before`, `After`, `Compare` for ordering | `==` also compares `Location` and the monotonic reading, so equal instants compare unequal after a marshal round trip, a zone change, or `Truncate`, and equality checks in tests and map keys go flaky |
| Render an integer with `string(n)` | `strconv.Itoa(n)` or `strconv.FormatInt`; reserve `string(b)` for byte slices | `string(65)` is `"A"` (rune conversion), so IDs, ports, and map keys silently become single-character strings |
| `s := make([]T, n)` followed by `append(s, x)` | `make([]T, 0, n)` when appending; `make([]T, n)` only when writing by index | The slice grows to twice the intended length with a zero-value prefix, so counts are wrong and downstream JSON carries stray zero entries |
| Insert keys into a map while ranging over it | Collect the keys first and mutate after the loop (deleting the current key during range is fine) | A created entry may be produced, skipped, or produced twice, and order varies per run, so the loop is flaky by construction |
| `a / b` or `a % b` on integers with an unchecked divisor | Guard the divisor (`if b == 0`) or return the zero case in the type | A zero divisor panics (`integer divide by zero`); the failure hides until production-shaped input arrives |
| Export a wire struct with no `json` tags | Tag every field that crosses a boundary (`json:"user_id"`) | The key defaults to the Go field name, so a rename silently changes the wire format and `UserID` mismatches `snake_case` peers |
| `return nil` after an `err != nil` check, or return a different error than the one checked | Return the checked error itself; keep one error variable per scope | The caller sees success with a zero value, and the real failure disappears from logs and traces |
| Pass a slice to a `...any` parameter without `...` | `report(items...)` to spread; `report(items)` only when the callee wants one slice argument | The callee receives one `[]any` element instead of N values, so helpers and assertions operate on the wrong shape |
| Multiply two `time.Duration` values | Multiply a `Duration` by a plain count (`interval * 3`, `time.Duration(n) * time.Second`) | Units square (nanoseconds times nanoseconds), producing timeouts that are effectively infinite or that overflow to nonsense |
| Type switch over a sealed interface with no failing `default` | Seal the set with one unexported marker method, and end every switch with a `default` that panics or logs | A new variant silently falls through and does nothing, so the bug ships with the feature that added the variant |
| Unexported parameter that is unused or always the same value at every call site; result that never varies | Drop the parameter or name the constant; split the function if a flag selects behavior | Dead surface misleads callers into threading values that change nothing, and tests cover phantom branches |
| Directional overrides or isolates (`U+202A` to `U+202E`, `U+2066` to `U+2069`) in source, identifiers, or literals | Reject them in review; keep identifiers plain ASCII | Display order differs from logical order, so the code a reviewer reads is not the code that runs |

```go
ids := make([]int64, len(rows)) // bad: n zero values already present
for _, r := range rows {
    ids = append(ids, r.ID) // result has length 2 * len(rows)
}
```

Checks that fire on these shapes:

> `string(n)` converts a code point: the `stringintconv` check (in `go vet` and `gglint`).
> Append after non-zero `make`: the `makezero` check (`gglint`).
> Untagged fields on marshaled structs: the `musttag` check (`gglint`).
> Dropped or swapped errors: the `nilerr` and `nilnesserr` checks (`gglint`).
> Silent fall-through on new variants: the `gochecksumtype` check (`gglint`).
> Dead parameters and results: the `unparam` check (`gglint`).
> Slice passed as one variadic element: the `asasalint` check (`gglint`).
> `Duration` times `Duration`: the `durationcheck` check (`gglint`).
> Bidi controls in source: the `bidichk` check (`gglint`).

All checks above fire in the default `gglint run` (`standard` mode): only `stringintconv` and `bidichk` are `basic` rules, the rest are `standard`; `stringintconv` also fires in plain `go vet`.

```go
if err := save(f); err != nil {
    return nil // bad: drops err; the caller sees success with a zero value
}
return nil
```

```sh
gglint run -format agent ./... # runs every check above; exit 1 means findings remain
```

## Sources

- `https://pkg.go.dev/time` (`Time.Equal` docs: most code should use `Equal` instead of `==`; `==` also compares `Location` and the monotonic reading; serialized forms omit the monotonic clock)
- `https://pkg.go.dev/cmd/vet` (`stringintconv`: check for `string(int)` conversions; `unmarshal`, `composites`, `unusedresult`; `go test` invokes the `stdversion` check by default)
- `https://go.dev/ref/spec` (map iteration order and insert-during-range; integer division by zero panics; variadic `...` call rules; `append` growth; nil map assignment panics; false type assertions panic)
- `https://pkg.go.dev/encoding/json` (`Marshal` uses the struct field name or its tag; `Unmarshal` into a struct matches either, case-insensitively by default)
- `https://github.com/gosuda/gglint` (rule catalog: `makezero`, `musttag`, `nilerr`, `nilnesserr`, `gochecksumtype`, `unparam`, `asasalint`, `durationcheck` are `standard`, `bidichk`, `stringintconv` are `basic`; all fire in the default `standard` run)
