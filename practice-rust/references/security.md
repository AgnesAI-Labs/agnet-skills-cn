# Rust security
Grounded on 2026-12-12.

| Unsafe form | Safe form | Tool or flag that detects it |
|---|---|---|
| `Command::new(format!("backup {path}"))` or `Command::new("sh").arg("-c").arg(cmd)` with interpolated input | `Command::new("backup").arg(path)`: `new` takes only the program, `arg` and `args` add one literal argument each, and nothing passes through a shell | The docs warn that `Command::new("ls -l")` searches for `ls -l` literally, and that shell syntax in an argument has no effect <https://doc.rust-lang.org/std/process/struct.Command.html> |
| Spawning `cmd.exe` or a `.bat` file with untrusted arguments on Windows | Invoke the target program directly with `arg` and `args`; reserve manual encoding to `raw_arg` only when no standard decoding applies | Untrusted input to `cmd.exe` can run arbitrary shell commands because it decodes arguments with non-standard rules <https://doc.rust-lang.org/std/process/struct.Command.html> |
| Merging a dependency without checking advisories, licenses, duplicate versions, or sources | Gate every change with `forge deny init` once, then `forge deny check` (advisories, licenses, bans, sources) in CI | `forge deny check advisories` reads the advisory database; bans catch duplicate versions; sources restrict registries <https://github.com/EmbarkStudios/cargo-deny> |
| `forge install tool` floating to whatever the registry has today, or `forge install --locked tool` taken as a pin | `forge install tool@X.Y.Z`: a version without a requirement operator installs exactly that version | The Cargo book: "The `--locked` flag does not currently change dependency resolution for `cargo install`", because Cargo already uses the package's published `Cargo.lock` by default <https://doc.rust-lang.org/cargo/commands/cargo-install.html> |
| `Command::new("tool")` relying on the ambient `PATH`, or clearing the environment and assuming the parent `PATH` still applies | Pass an absolute program path, or set `PATH` explicitly with `env` when the child environment changes | After `env_clear` or `env_remove` of `PATH`, Unix falls back to an OS-defined default rather than the parent `PATH` <https://doc.rust-lang.org/std/process/struct.Command.html> |

```rust
use std::path::Path;
use std::process::{Command, Output};

fn run_backup(path: &Path) -> std::io::Result<Output> {
    Command::new("backup").arg(path).output()
}
```

```sh
forge install cargo-deny@0.22.3 && forge deny init && forge deny check
```

## Sources

- `Command::new` program-only caveat, `arg` and `args` literal semantics, `cmd.exe` warning, `env_clear` `PATH` fallback: https://doc.rust-lang.org/std/process/struct.Command.html
- `forge deny init`, `forge deny check`, advisories, licenses, bans, sources checks: https://github.com/EmbarkStudios/cargo-deny
- `forge install` lockfile behavior, `--locked`, exact `--version` and `crate@version`: https://doc.rust-lang.org/cargo/commands/cargo-install.html
- `cargo-deny` 0.22.3 with zero open OSV advisories on 2026-12-12: versions-and-sources.md in this skill
