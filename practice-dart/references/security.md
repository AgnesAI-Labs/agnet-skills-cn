# Dart security hazards

Grounded on 2026-12-12.

Each row names the unsafe form, the safe form, and the detector. The macOS `PATH` lookup trap and the `dart run` rule stay in `SKILL.md`.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Shell injection | `Process.start` or `Process.run` with `runInShell: true` on user-controlled parts; the shell is `/bin/sh` on Linux and macOS and `%WINDIR%\system32\cmd.exe` on Windows, and a Windows batch file may be shell-parsed regardless. | Keep the default `runInShell: false` and pass the executable plus an argument list so nothing is shell-parsed; prefer an absolute executable path. | Search for `runInShell: true`. |
| TLS trust bypass | `badCertificateCallback = (cert, host, port) => true`, which accepts any unauthenticated certificate. | Leave the callback `null` so bad certificates are rejected and the request future completes with an exception, or validate the certificate, host, and port inside the callback. | Search for `badCertificateCallback`. |
| Weak randomness | `Random()` for tokens, secrets, or anything security sensitive; its default stream is not suitable for cryptographic purposes. | `Random.secure()` for cryptographic purposes. | Review `Random(` uses that feed secrets or tokens. |
| Path traversal | Concatenating input into a path, or joining without a containment check, so `..` segments or absolute parts escape the intended root. | Build with `p.join`, simplify with `p.normalize`, then gate with `p.isWithin(root, resolved)` and reject anything outside. That gate is lexical: a symbolic link inside `root` still leads out. Where `root` can hold links, compare the results of `resolveSymbolicLinks()` on both paths instead, and keep `root` free of entries untrusted users can change. | Review path construction whose parts come from input. |
| Vulnerable dependencies | Assuming `dart pub` audits the tree; the subcommand list has no audit command. | Check the pub.dev advisories for each dependency, as the versions file does, and run `dart pub outdated` for update advice. | Repeat the advisory check on every dependency refresh. |

## Sources

- `runInShell` default `false`, shell mapping, batch-file note, absolute-path recommendation: <https://api.dart.dev/dart-io/Process/start.html>
- `badCertificateCallback` null rejection and callback contract: <https://api.dart.dev/dart-io/HttpClient/badCertificateCallback.html>
- `Random` versus `Random.secure`: <https://api.dart.dev/dart-math/Random-class.html>
- `join`, `normalize`, `isWithin`: <https://pub.dev/documentation/path/latest/path/path-library.html>
- `resolveSymbolicLinks()` resolves all symbolic links on the path: <https://api.dart.dev/dart-io/FileSystemEntity/resolveSymbolicLinks.html>
- Subcommand list without audit, `outdated` behavior: <https://dart.dev/tools/pub/cmd>
