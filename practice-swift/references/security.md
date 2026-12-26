# Swift security

Grounded on 2026-12-12.

| Unsafe form | Safe form | Tool or flag that detects it |
|---|---|---|
| Pointer arithmetic and `UnsafePointer` dereference scattered through module code | Scope the access with `withUnsafeBufferPointer` or `withTemporaryAllocation`, and mark the remaining `unsafe` expressions explicitly | `-strict-memory-safety` with the `StrictMemorySafety` diagnostic group flags every use of unsafe constructs in the module |
| A declaration that vends an unsafe type but is actually safe, with no marker | Mark it `@safe` so callers are not warned, and mark genuinely unsafe declarations `@unsafe` | Strict memory safety checking verifies the markers instead of warning at every call |
| Mutable global state silenced with `nonisolated(unsafe)` | Isolate the state in an actor or guard it with `Mutex` so the compiler still checks access | Strict memory safety lists `nonisolated(unsafe)` among the unsafe constructs; Swift 6 mode checks the isolation |
| Checking a subprocess result only through its output text | Read `ExecutionResult.terminationStatus`: a finished process with a nonzero exit is a command failure reported there, not a thrown Swift error | Review of the `run(...)` call site; untested status paths fail closed by handling the status enum |
| Shipping a product with no record of its dependency tree | Generate a bill of materials with `swift package generate-sbom --sbom-spec cyclonedx` (or `spdx`), optionally filtered by `--product` or `--sbom-filter` (the value names for `--sbom-spec` are unconfirmed on 2026-12-12) | The SBOM documents every included package and product for audit |
| Server code that touches C memory with no dynamic checking | Run the address sanitizer suite with leak detection before release | AddressSanitizer faults and LeakSanitizer summaries name the offending allocation sites |

## Sources

- `-strict-memory-safety` flag, `StrictMemorySafety` group, `@unsafe`, `@safe`, and the `unsafe` expression: <https://github.com/swiftlang/swift-evolution/blob/main/proposals/0458-strict-memory-safety.md>
- `nonisolated(unsafe)` as an unsafe construct: <https://github.com/swiftlang/swift-evolution/blob/main/proposals/0458-strict-memory-safety.md>
- `withUnsafeBufferPointer` as the `@safe` pattern: <https://github.com/swiftlang/swift-evolution/blob/main/proposals/0458-strict-memory-safety.md>
- `ExecutionResult` and `terminationStatus`: <https://github.com/swiftlang/swift-subprocess/blob/1.0.3/Sources/Subprocess/Documentation.docc/GettingStarted.md>
- SBOM formats and commands: <https://docs.swift.org/latest/documentation/packagemanagerdocs/generatingsboms/>
- Sanitizer flags and leak detection: <https://www.swift.org/documentation/server/guides/llvm-sanitizers.html> and <https://www.swift.org/documentation/server/guides/memory-leaks-and-usage.html>
