# Fuzzing obstacle bypass and patch patterns

Identify and bypass checksums, nondeterminism, or validation barriers blocking fuzzing coverage without ever changing production behavior. A better seed corpus or dictionary always comes first; cut source only after confirming seeds and dictionaries cannot clear the obstacle.

Every edit sits behind an explicit fuzzing build flag, and removing the conditional block or build flag restores exact production behavior. Keep everything local and reversible.

## Bypass one obstacle at a time

1. Find the real blocker. Run the fuzzer, inspect coverage for unreachable code, and look for checksum or hash verification ahead of deeper processing, calls to `rand()`, `time()`, or `srand()` with system seeds, validation functions that reject most inputs, or cross-run global state initialization. Confirm seeds or a dictionary cannot clear it first.
2. Wrap the obstacle behind the fuzzing build flag so production keeps enforcing it (`FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION` for C/C++ across libFuzzer, AFL++, LibAFL, and honggfuzz; `cfg!(fuzzing)` for Rust across cargo-fuzz and libFuzzer).
3. Cut narrowly. Bypass one obstacle per patch and preserve cheap guiding checks (magic bytes, size bounds).
4. Supply safe fallbacks when downstream code assumes a validated property (for example, a nonzero divisor or validated config) instead of skipping checks wholesale.
5. Prove the gain. Rebuild with instrumentation, run briefly, and compare line, basic block, and function coverage plus corpus diversity against the unpatched baseline. If no new path becomes reachable, revert the patch and hunt for the real blocker. Never stack unverified patches.
6. Price the divergence risk. Judge whether skipping the check creates unreachable production states, breaks downstream invariants, or introduces impossible crashes, and classify risk as `LOW`, `MEDIUM`, `HIGH`, or `MITIGATED` with a rationale. A `HIGH` risk means narrowing the patch or restoring validation with safe defaults rather than pressing on.
7. Document each patch so fuzz-only divergence remains visible to future maintainers.

An obstacle whose coverage fails to improve or whose risk cannot be lowered ships as unresolved with its evidence, never marked done.

## Fuzzing build flags

- C/C++: `FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`
- Rust: `cfg!(fuzzing)`

## Checksum bypass (C/C++)

```cpp
if (computed != expected_checksum) {
#ifndef FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION
    return ERROR_INVALID_HASH;
#endif
}
process_data(data, size);
```

## Checksum bypass (Rust)

```rust
if checksum != expected_hash {
    if !cfg!(fuzzing) {
        return Err(MyError::Hash);
    }
}
```

## Deterministic PRNG seeding (C/C++)

Replace a system-seeded `srand(time(NULL))` with a fixed seed under the fuzzing build flag so repeated runs on the same input behave identically.

## Safe defaults when downstream code assumes validated state (C/C++)

```cpp
#ifndef FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION
if (!validate_config(&config)) { return -1; }
#else
if (!validate_config(&config)) { config.x = 1; config.y = 1; }
#endif
```
