# OCaml security hazards

Grounded on 2026-12-12.

Read this when the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses. Each row names the unsafe form, the safe form, and the check.

## Hazard rows

| Hazard | Unsafe form | Safe form |
|---|---|---|
| Type confusion through `Marshal` | `Marshal.from_channel` or `Marshal.from_bytes` on bytes from the network or from another program; the result type is not transmitted, so a wrong ascription corrupts memory silently <https://ocaml.org/manual/5.5/api/Marshal.html> | Unmarshal only bytes the same program wrote with `Marshal.to_channel` or `Marshal.to_bytes`; open channels with `open_in_bin` and `open_out_bin`, since text mode causes unmarshaling errors on some platforms <https://ocaml.org/manual/5.5/api/Marshal.html> |
| Shell injection through command runners | `Sys.command` or `Unix.system` with a user string concatenated into the command; the argument is interpreted by `sh` or `cmd.exe` and honors redirections and variables <https://ocaml.org/manual/5.5/api/Sys.html> | Build the command line with `Filename.quote_command` from a separate `cmd`, `args` list, and named `stdin`, `stdout`, `stderr` redirections <https://ocaml.org/manual/5.5/api/Filename.html>. On Windows this is safe only on OCaml `5.5.2` or later, or on `4.14.5` or later within the 4.14 line. Every 5.x release before `5.5.2` leaves some characters unescaped (OSEC-2026-24) <https://github.com/ocaml/security-advisories/blob/main/advisories/2026/OSEC-2026-24.md> |
| Temporary file replacement | `Filename.temp_file` followed by opening the name later, leaving a window where the path can be swapped for a link <https://ocaml.org/manual/5.5/api/Filename.html> | `Filename.open_temp_file`, which returns the fresh name and the opened channel atomically with owner-only `0o600` permissions <https://ocaml.org/manual/5.5/api/Filename.html> |
| Trusted environment in privileged programs | `Unix.unsafe_getenv` or paths taken from `Unix.environment` in a setuid or setgid program; malicious values can redirect executables, temp files, or logs <https://ocaml.org/manual/5.5/api/Unix.html> | `Unix.getenv`, which raises `Not_found` instead of returning a value when the process has special privileges, or `Sys.getenv_opt`, which returns `None` when the variable is unbound instead of raising <https://ocaml.org/manual/5.5/api/Unix.html> |

## Sources

- https://ocaml.org/manual/5.5/api/Marshal.html - supports the not-type-safe warning, the binary mode requirement, and the `End_of_file` and `Failure` behaviors.
- https://ocaml.org/manual/5.5/api/Sys.html - supports the shell interpretation of the `Sys.command` argument.
- https://ocaml.org/manual/5.5/api/Filename.html - supports `quote_command`, `temp_file`, and `open_temp_file` semantics and permissions.
- https://ocaml.org/manual/5.5/api/Unix.html - supports `getenv` versus `unsafe_getenv` privilege behavior.
