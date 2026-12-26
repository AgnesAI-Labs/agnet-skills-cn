# Lean security

Grounded on 2026-12-12.

Load this file when the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses.

## Hazards and mitigations

| Hazard | Unsafe form | Safe form | Detector or control |
|---|---|---|---|
| Arbitrary code execution when building untrusted Lean packages or checking raw `.olean` files | Running `lake build` or `lean4checker` directly on an untrusted repository (tactics, macros, and `init` meta-code execute arbitrary actions during elaboration, and `lean4checker` does not validate `.olean` binary integrity) | Judge untrusted code inside `lake comparator` (Linux `bubblewrap` sandbox: read-only root, hidden home directories, writes confined to `.lake`, no network during build or export), or build a `leanexport` NDJSON file inside an isolated VM and verify outside with `--solution-from-export=FILE` <https://lean-lang.org/doc/reference/4.36.0/ValidatingProofs/> <https://lean-lang.org/doc/reference/4.36.0/Build-Tools-and-Distribution/Lake/> | `lake comparator --paranoid` (never pass `--inadvisably-no-sandbox` on untrusted input) |
| Unsound runtime substitution bypassing proof equivalence | Replacing a definition with `@[implemented_by impl]` without auditing equivalence (the compiler does not check equivalence, so an incorrect `impl` can prove `False` under `native_decide` or `decide +native`) | Use `@[csimp]` (which requires a formal equality proof) for safe Lean replacements; audit every `@[implemented_by]` and `@[extern]` as part of the trusted computing base <https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Compiler/ImplementedByAttr.lean> <https://lean-lang.org/doc/reference/4.36.0/ValidatingProofs/> | `lake check --paranoid` rejects native-evaluation axioms; grep for `@[implemented_by` and `@[extern` |
| Non-cryptographic randomness for secrets, tokens, or keys | Calling `IO.rand` (pseudorandom `StdGen`) or `IO.getRandomBytes` (documented as "not guaranteed to be cryptographically secure") for cryptographic material | Bind an audited OS CSPRNG or vetted crypto library over FFI for secret generation instead of `IO.rand` or `IO.getRandomBytes` <https://lean-lang.org/doc/reference/4.36.0/IO/Random-Numbers/> | Code review and grep for `IO.rand` and `IO.getRandomBytes` in auth or crypto modules |
| Path traversal via `FilePath.join` or `normalize` | Joining untrusted input with `root / sub` or comparing `FilePath.normalize` results (`join` discards `root` if `sub` is absolute, and `normalize` gives no guarantee that equivalent paths normalize equal) | Reject `sub.isAbsolute`, canonicalize both root and target with `IO.FS.realPath` (which resolves `.`, `..`, and symlinks), check component-prefix containment, and open new files with `IO.FS.Mode.writeNew` (`O_EXCL`) to prevent symlink or clobber races <https://lean-lang.org/doc/reference/4.36.0/IO/Files___-File-Handles___-and-Streams/> | Unit tests with absolute paths, `..` segments, and symlinks pointing outside root |
| Subprocess command injection and secret env leakage | Invoking `sh -c` with interpolated user strings in `IO.Process.run`, or leaving `inheritEnv := true` when spawning tools from a process holding secrets | Pass the binary in `cmd` and each argument as an element of `args : Array String`, and clear sensitive variables via `env := #[("SECRET_KEY", none)]` or `inheritEnv := false` <https://lean-lang.org/doc/reference/4.36.0/IO/Processes/> | Grep for `cmd := "sh"` or `cmd := "/bin/sh"` and inspect `SpawnArgs.inheritEnv` |
| HTML injection (XSS) when generating markup | Interpolating untrusted strings directly into raw HTML strings | Build HTML with `Lean.Data.Html` and `html%{ ... }` (`4.36.0`), which escapes interpolated `String` text on `.render` and rejects malformed tags at elaboration time <https://lean-lang.org/doc/reference/4.36.0/releases/v4.36.0/> | Unit test verifying `<script>` and `&` render escaped |
| Unhandled invalid UTF-8 from untrusted files or network bytes | Calling `IO.FS.readFile` on untrusted binary inputs without catching UTF-8 decoding exceptions | Read raw bytes with `IO.FS.readBinFile` and decode explicitly via `String.fromUTF8?` (strict) or `String.fromUTF8Lossy` (`4.36.0`, replaces invalid bytes with `U+FFFD`) <https://lean-lang.org/doc/reference/4.36.0/IO/Files___-File-Handles___-and-Streams/> <https://lean-lang.org/doc/reference/4.36.0/releases/v4.36.0/> | Tests feeding invalid UTF-8 byte sequences (`#[0xFF]`) |
| FFI memory corruption, leaks, or thread races in `@[extern]` C code | Treating owned `lean_obj_arg` params as borrowed (leaking), calling `lean_dec` on `@&` `b_lean_obj_arg` params (use-after-free), running module initializers from multiple threads (not thread-safe), or calling Lean from a foreign thread without `lean_initialize_thread()` | Mark non-consuming C params `@&` (`b_lean_obj_arg`), call `lean_setup_args(argc, argv)` and `initialize_<pkg>_<Mod>` once on startup, and bracket foreign threads with `lean_initialize_thread()` and `lean_finalize_thread()` <https://lean-lang.org/doc/reference/4.36.0/Run-Time-Code/Foreign-Function-Interface/> | Build C glue with AddressSanitizer/UBSan and audit every `lean_inc`/`lean_dec` pair |

```lean
def runSafeGrep (pattern : String) (file : System.FilePath) : IO IO.Process.Output :=
  IO.Process.output {
    cmd := "grep"
    args := #["--", pattern, file.toString]
    env := #[("API_TOKEN", none)]
  }
```

## Sources

- https://lean-lang.org/doc/reference/4.36.0/ValidatingProofs/ (malicious tactics and meta-code, `.olean` validation limit of `lean4checker`, `comparator` sandbox model, native evaluation TCB)
- https://lean-lang.org/doc/reference/4.36.0/Build-Tools-and-Distribution/Lake/ (`lake comparator` `bubblewrap` sandbox guarantees, `--solution-from-export`, `--inadvisably-no-sandbox`)
- https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Compiler/ImplementedByAttr.lean (`@[implemented_by]` unchecked equivalence vs `@[csimp]`)
- https://lean-lang.org/doc/reference/4.36.0/IO/Random-Numbers/ (`IO.rand`, `StdGen`, `IO.getRandomBytes` not guaranteed cryptographically secure)
- https://lean-lang.org/doc/reference/4.36.0/IO/Files___-File-Handles___-and-Streams/ (`FilePath.join` absolute discard, `normalize` non-uniqueness, `IO.FS.realPath`, `IO.FS.Mode.writeNew`, `readFile` UTF-8 exception)
- https://lean-lang.org/doc/reference/4.36.0/IO/Processes/ (`IO.Process.output`, `SpawnArgs.args`, `env` removal with `none`, `inheritEnv`)
- https://lean-lang.org/doc/reference/4.36.0/releases/v4.36.0/ (`Lean.Data.Html` / `html%{ ... }` escaping, `String.fromUTF8Lossy`)
- https://lean-lang.org/doc/reference/4.36.0/Run-Time-Code/Foreign-Function-Interface/ (owned vs `@&` borrowed `lean_object *`, `lean_setup_args`, non-thread-safe module initializers, `lean_initialize_thread` / `lean_finalize_thread`)
