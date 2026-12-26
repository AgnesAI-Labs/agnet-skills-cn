# Dart build and test failures

Grounded on 2026-12-12.

This file owns the failure signature and the confirmation. Cause and fix live in the owning file named in each row.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `Got socket error trying to find package ... at https://pub.dev.` followed by `pub get failed (server unavailable) -- attempting retry 1 in 1 second...` | No internet access, the ISP blocks `pub.dev`, or security software blocks internet access from `dart`. | Check the connection and firewall; from behind a proxy set the `http_proxy` and `https_proxy` environment variables, with credentials inline when the proxy needs them. | `dart pub get` completes and writes the lockfile. |
| Analyzer errors naming a language feature the package SDK constraint does not allow. | See the constraint rule in `SKILL.md` (`Before you write`). | See `SKILL.md`; never raise a constraint unless the task asks. | `dart analyze` is clean. |
| `dart compile exe` or `dart compile aot-snapshot` fails in a package that has build hooks. | Those subcommands do not run build hooks. | Use `dart build cli` for packages with hooks. | The `Generated:` line appears and the binary runs. |
| `dart pub publish` fails with `HTTP error 403: Forbidden` and `You aren't an uploader for package '<foo>'`. | The pub client authenticated as an account that may not publish that package. | Delete the pub credentials file for the OS and sign in again: `$XDG_CONFIG_HOME/dart/pub-credentials.json` when `XDG_CONFIG_HOME` is set, otherwise `$HOME/.config/dart/pub-credentials.json`, on Linux; `$HOME/Library/Application Support/dart/pub-credentials.json` on macOS; `%APPDATA%\dart\pub-credentials.json` on Windows. | Publishing proceeds past authentication. |

## Sources

- Socket error text, retry line, proxy variables, firewall cause: <https://dart.dev/tools/pub/troubleshoot>
- Dependency commands `get`, `upgrade`, `downgrade`, `outdated`: <https://dart.dev/tools/pub/cmd>
- `exe` and `aot-snapshot` versus build hooks: <https://dart.dev/tools/dart-compile>
- Publish `403` cause and credential-file fix: <https://dart.dev/tools/pub/troubleshoot#pub-publish-403>
