# Dart compile output

Grounded on 2026-12-12.

Pick the output by measurement, not by habit. Compare cold-start wall time and artifact size for the same input across the modes below, then ship the winner.

| Signal | Change | How to measure |
|---|---|---|
| Slow startup or a need for a single distributable file. | `dart compile exe bin/myapp.dart -o /tmp/myapp`: a standalone, architecture-specific executable with the source compiled to machine code plus a small runtime. | Cold-start wall time and file size before and after; the command prints a `Generated:` line on success. |
| Peak throughput matters more than startup, with a representative workload. | `dart compile jit-snapshot` after a training run: an intermediate plus optimized representation of the code that ran; with good training data peak performance can beat AOT code. | Request latency or job time on the trained workload versus the `exe` build. |
| The target is the web. | `dart compile js` for a deployable JavaScript file and source map, or `dart compile wasm` for a WebAssembly module with its companion runtime and map. | Page load and interaction time in the target browser. |
| One build machine must serve other Linux machines. | Cross-compile with `--target-os=linux` plus `--target-arch=` one of `arm`, `arm64`, `riscv64`, `x64`; Linux is the only cross-compilation target OS. | Run the produced binary on the target machine. |

`dart compile exe` has no support for `dart:mirrors` and `dart:developer`. The build-hooks failure mode lives in `common-failures.md`.

## Sources

- Subcommand outputs, `exe` shape, `aot-snapshot` runner, `jit-snapshot` training runs, cross-compilation flags and limits, `mirrors` and `developer` exclusion: <https://dart.dev/tools/dart-compile>
