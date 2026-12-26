# Engine operations, dictionaries, and crash triage

Build, run, and triage a coverage-guided C/C++ campaign on libFuzzer or AFL++, or extract and validate a token dictionary when a parser, protocol, or file-format fuzzer stalls at fixed-token gates.

In AFL++ mode, ask the user before any package installation or Docker image pull. Kernel tuning that requires a reboot or degrades OS security is out of scope. Rollback for libFuzzer is deleting the compiled binary, `<corpus_dir>/`, dictionary files, and `crash-*` artifacts; for AFL++, run `kill $(jobs -p)` and remove `out/` or `state/`, logs, and the compiled binary.

## Set up the engine

Use `libfuzzer` by default, or `afl` when the user names AFL++, needs multi-core `afl-fuzz` campaigns, or lacks a Clang libFuzzer runtime.

Verify the toolchain before building:

- libFuzzer: run `clang++ --version` and stop if Clang is absent.
- AFL++: verify `afl-fuzz --version` on the host or `docker run --rm aflplusplus/aflplusplus:stable afl-fuzz --version`, requesting explicit approval before `apt install afl++ lld` or `docker pull aflplusplus/aflplusplus:stable`.

## Build the harness binary

For libFuzzer (`-fsanitize=fuzzer` supplies `main`):

```bash
clang++ -fsanitize=fuzzer[,address,undefined] -g -O2 -U_FORTIFY_SOURCE <harness>.cc <target>.cc -o <binary>
```

Add `,address` for heap/stack buffer overflow, use-after-free, and double-free detection, `,undefined` for signed-integer overflow and null dereference, and `-U_FORTIFY_SOURCE` with ASan to avoid fortification interference.

For AFL++, pick the recipe matching the target shape:

- `LLVMFuzzerTestOneInput` harness (no `main`): compile with `afl-clang-fast++ -fsanitize=fuzzer -O2 harness.cc -o fuzz` (intercepts `-fsanitize=fuzzer` and links `libAFLDriver.a`), or link `libAFLDriver.a` directly. Never add a second `main.cc` or `-DNO_MAIN=1`; `-fsanitize=fuzzer-no-link` instruments objects without supplying a driver. Set `AFL_USE_ASAN=1` or `AFL_USE_UBSAN=1` as needed; never pass `-m` with ASan (ASan reserves 20 TB virtual memory), and run at most one ASan job per 4 to 8 non-ASan jobs.
- Standalone stdin/file program (keeps its own `main`): try `afl-clang-lto++` first, fall back to `afl-clang-fast++` if LTO fails to link, and use `afl-g++-fast` only when GCC is required (matching the AFL++ GCC plugin version).

The harness contract for both engines:

```cpp
extern "C" int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
    const size_t kMinInputSize = 4;
    if (size < kMinInputSize) return 0;
    // parse or pass data to target
    return 0;
}
```

Never call `exit()`, join all threads before returning, keep execution fast and deterministic (no `rand()`, no `/dev/random`), and reset global state between calls.

## Extract and wire a coverage dictionary

When a fuzzer stalls at magic bytes, keywords, protocol commands, chunk types, or delimiters:

1. Name the single dictionary file path and configuration flag, touching no source, harness, or corpus files.
2. Mine fixed tokens directly from target source, headers, specs, `strings ./binary`, or man pages (never guess tokens):
   - From headers: `grep -o '"[^"]*"' <header.h>`
   - From binary strings: `strings ./binary | sed 's/^/"/; s/$/"/'`
   - From man pages: `man <cmd> | grep -oP '^\s*(--|-)\K\S+' | sed 's/[,.]//g' | sed 's/^/"/; s/$/"/' | sort -u`
3. Format one entry per line (`"token"` or `kw="value"`, `#` for comments, `\\`, `\"`, `\xXX` hex escapes for non-printable bytes):

```
"\x89PNG"
"GET"
"Content-Type"
```

4. Deduplicate with `sort -u`, drop prose and full sentences, prune to entries mapping to real gates, and keep every entry within `-max_len` (or raise `-max_len`).
5. Wire via `-dict=./dictionary.dict` (libFuzzer), `-x ./dictionary.dict` (AFL++), or `-- -dict=./dictionary.dict` (cargo-fuzz) and confirm clean loading. Fix any unescaped quotes, bad `\xXX` escapes, or broken paths before keeping the file; on failure, delete the dictionary and revert the flag.
6. Verify with a short before/after run that tokens reach target validation gates rather than being filtered earlier.

## Seed and run the campaign

For libFuzzer, create `<corpus_dir>/` and run:

```bash
<binary> [-max_len=<N>] [-timeout=<S>] [-dict=<dict_file>] [-close_fd_mask=3] [-fork=1 -ignore_crashes=1] [-jobs=<N> -workers=<N>] <corpus_dir>/
```

For AFL++, create `seeds/` with at least one non-empty file and set `AFL_TMPDIR=/dev/shm`, `AFL_TESTCACHE_SIZE=100`, `AFL_FAST_CAL=1` for slow targets (>10 ms/exec), `AFL_FINAL_SYNC=1` on `-M` only, `AFL_EXIT_ON_TIME=3600` or `AFL_EXIT_WHEN_DONE=1` for bounded runs, and `AFL_NO_UI=1` when headless:

```bash
AFL_TMPDIR=/dev/shm afl-fuzz -i seeds -o out -- ./fuzz
```

Multi-core runs share `-o state` across one `-M primary` and `-S secondaryNN` workers, redirecting output and closing stdin (`</dev/null` prevents `SIGTTIN` stopping background jobs):

```bash
AFL_TMPDIR=/dev/shm AFL_FINAL_SYNC=1 AFL_TESTCACHE_SIZE=100 afl-fuzz -M primary -i seeds -o state -- ./fuzz 1>primary.log 2>primary.error </dev/null &
AFL_TMPDIR=/dev/shm AFL_TESTCACHE_SIZE=100 afl-fuzz -S secondary01 -i seeds -o state -- ./fuzz 1>secondary01.log 2>secondary01.error </dev/null &
```

For CMPLOG/RedQueen constraint solving, build with `AFL_LLVM_CMPLOG=1` and run one secondary with `-c0`. Stop background workers with `kill $(jobs -p)`.

## Read output, reproduce, and minimize

libFuzzer signals progress with `INITED`, `NEW cov: N`, `stat::cov: N`, and `exec/s: N`, and failures with `libFuzzer: deadly signal`, `AddressSanitizer: <type>`, or `UndefinedBehaviorSanitizer: <type>`. Artifacts write to `./crash-<sha1>`.

AFL++ status comes from `afl-whatsup state/` and `fuzzer_stats` (`execs/sec`, `cycles done`, `corpus count`, `saved crashes`, `stability`, where below 85 percent indicates non-determinism). Coverage graphs use `afl-plot state/default out_graph/`. Crashes land in `state/default/crashes/` and hangs in `state/default/hangs/`.

Reproduce every crash directly (`<binary> ./crash-<hash>` or `./fuzz state/default/crashes/<id>`). A crash counts as reproduced only when the exact sanitizer violation or signal recurs, or non-determinism is identified as the cause. Minimize AFL++ corpora with `afl-cmin -i state/default/queue -o minimized_corpus -- ./fuzz @@` (explicitly passing `-` for stdin or `@@` for file targets) and stop campaign processes with `kill $(jobs -p)`.

## Failure diagnosis

| Failure class | Diagnosis | Recovery |
|---|---|---|
| `no-clang` | `clang++ --version` fails or resolves to GCC | Install LLVM/Clang and rebuild |
| `link-error` | Undefined target symbols | Pass all required source and library objects |
| `sanitizer-violation` | Deadly signal or sanitizer report | Reproduce `./crash-*` and report type plus path |
| `hang` | Exceeds per-case timeout | Raise `-timeout` or inspect infinite loops / blocking I/O |
| `no-coverage` | `stat::cov` stays flat | Add seeds, supply a dictionary, verify harness reaches target, run `-runs=0 <corpus_dir>/` |
| `non-reproducible` | Crash does not recur | Remove RNG/uninitialized reads; rebuild without `-fsanitize=fuzzer-no-link` |
| `corpus-exhausted` | Coverage plateaus | Extend corpus, add dictionary, or bypass blocking gates via `references/patch-patterns.md` |
| `afl-build-failure` | LTO link error | Fall back to `afl-clang-fast++` (or `afl-g++-fast` for GCC-only code); never fuzz uninstrumented binaries |
| `afl-gcc-plugin-mismatch` | GCC version mismatches AFL++ plugin | Match GCC version and install `gcc-<version>-plugin-dev` |
| `afl-low-stability` | `stability` below 85 percent | Fix non-determinism or switch to stdin/file mode before reporting done |
| `afl-low-throughput` | `execs/sec` under 1k | Use persistent `LLVMFuzzerTestOneInput` harness or `AFL_TMPDIR=/dev/shm` |
| `afl-no-crashes` | No crashes observed | Rebuild with `AFL_USE_ASAN=1` or `AFL_USE_UBSAN=1` |
| `afl-asan-m-flag` | Memory limit exceeded under ASan | Remove `-m` (ASan reserves 20 TB virtual address space) |
| `afl-job-stopped` | Background job stopped on `SIGTTIN` | Add `</dev/null` redirect and restart |
| `afl-docker-tty` | Docker lacks a TTY | Omit `-t` for non-interactive runs |

A bounded campaign finding no crashes returns `non-converged` with its final coverage count (and preserved `queue/`, `crashes/`, and `fuzzer_stats` in AFL++ mode). Terminal classification is `non-converged`, crash found (artifact path, sanitizer violation or signal, reproduction status), compilation failure, or failure class with diagnostic message.
