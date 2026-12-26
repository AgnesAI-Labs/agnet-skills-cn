# Mojo API design practices

Grounded on 2026-12-12.

Use this file when the task reviews existing code or designs a public API. Command picks, syntax changes, and build flags stay in `SKILL.md`.

| Bad practice | Best practice | Failure the bad form causes |
|---|---|---|
| A generic function bound on `T: AnyType` that drops its argument, such as `def drain[T: AnyType](var v: T): pass` | Bound the parameter on `Deinitable` when the function destroys it; pass values through with `-> T` and `return v^`; or accept a deinitializer with `Cleanup: def(var T)` and call `consume(v^)` <https://mojolang.org/docs/manual/lifecycle/explicit-destroy.md> | The compiler rejects the value as abandoned without explicit destruction, including on raising paths |
| A runtime check for a capability the type system can prove, such as branching at runtime on whether `T` prints | Gate the API with `where conforms_to(T, Writable)` or a conditional conformance such as `struct Box[T: AnyType](Writable where conforms_to(T, Writable))`; write the `else` message lowercase, in single quotes, with no final period <https://mojolang.org/docs/reference/cheat-sheets/traits.md> <https://mojolang.org/docs/reference/cheat-sheets/compile-time.md> | Unsupported types fail at runtime instead of failing to compile, and the message tells the reader nothing to do |
| A read-only API that takes an owned `String` or `List`, copying on every call | Take `StringSpan` or `Span` views for read-only parameters (`var hi = text[codepoint=0:5]` borrows without copying); hand back an owned value only where the caller must own it <https://mojolang.org/docs/reference/cheat-sheets/ownership.md> | Repeated copies on hot paths, or a returned view that outlives its source |
| A lookup table rebuilt on every call | Hoist it with `comptime table: List[Int] = [3, 5, 7]`, hand it to runtime code with `materialize[table]()`, and index fixed scalar tables through `global_constant[POWERS]()` <https://mojolang.org/docs/reference/cheat-sheets/compile-time.md> | Per-call allocation and lost constant folding on data the compiler already knows |
| A public error struct with no text form | Implement `Writable` (`write_to`) on every error struct, as the errors guide recommends for custom error types <https://mojolang.org/docs/manual/errors.md> | Unhandled failures print without a readable message, and `String(e)` checks in handlers match on noise |

## Sources

- https://mojolang.org/docs/manual/lifecycle/explicit-destroy.md supports the `AnyType` abandon rule, the `Deinitable` bound, pass-through `return v^`, and the deinitializer lambda form.
- https://mojolang.org/docs/reference/cheat-sheets/traits.md supports conditional conformance and the `else` message style.
- https://mojolang.org/docs/reference/cheat-sheets/compile-time.md supports `where`, `conforms_to`, `materialize`, and `global_constant`.
- https://mojolang.org/docs/reference/cheat-sheets/ownership.md supports `Span` and `StringSpan` views; the `String(...)` wrap that takes ownership is stated in the skill `SKILL.md`.
- https://mojolang.org/docs/manual/errors.md supports the `Writable` recommendation for custom error types.
