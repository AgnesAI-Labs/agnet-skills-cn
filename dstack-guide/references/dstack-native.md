# DStack Native

DStack workflows for native systems, toolchains, and performance. Install it with `claude plugin install dstack-native@dstack` in Claude Code or `codex plugin add dstack-native@dstack` in Codex; Claude Code invokes its skills as `/dstack-native:<slug>`. Read a skill's SKILL.md before you recommend it.

## Routes

- Debugging: `/skill:gdb` for debugger sessions and backtraces, `/skill:concurrency-debugging` for a reported race or deadlock, `/skill:memory-model` for choosing memory orderings or writing lock-free code, `/skill:sanitizers` for the other sanitizers and sanitizer CI, `/skill:kernel-internals`.
- Finding why a live or reproducible process misbehaves from debugger, profiler, dump, logs, or process state, and local call-level syscall/library-call tracing (`strace`/`ltrace` via `references/strace-patterns.md`, trace-only, explicit attach permission, working-directory output only when requested): `/skill:runtime-forensics`.
- Binaries and linking: `/skill:elf-inspection` (hands back a hardening flag set and never changes the binary), `/skill:dynamic-linking`, `/skill:abi-and-calling-conventions`, `/skill:assembly-x86`, `/skill:assembly-arm`. Building: `/skill:make`, `/skill:zig-cross` (cross-builds in a scratch directory to prove the target format, then hands over the commands). Compilers: `/skill:compiler-frontend`, `/skill:code-generation-and-backends`.
- Hardening and languages: `/skill:c-hardening-baseline` (user only), dstack-code `/skill:practice-go`. Unknown binaries: `/skill:reverse-engineering`, which needs Ghidra 12.2 or later for scripted decompilation.
