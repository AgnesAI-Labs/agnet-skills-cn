---
name: "tests-adversarial"
name_zh: "对抗式测试编写"
description: "Use when hardening error handling, validating boundary behavior, or hunting silent failures. Not for feature development: use tests-practices. Not for test deletion: use tests-purge-unneeded."
description_zh: "适用于加固错误处理、验证边界行为或追查静默失败时。不适用于功能开发（用 tests-practices），也不适用于删除测试（用 tests-purge-unneeded）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "tests"
  - "adversarial"
  - "development"
examples:
  - "Use tests adversarial for this task"
  - "Help me apply tests adversarial to my current project"
examples_zh:
  - "使用对抗式测试编写处理此任务"
  - "帮助我将对抗式测试编写应用到当前项目中"
---

# Adversarial test authoring

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Most suites prove the happy path works. This job proves the sad paths fail loudly. You write tests that attack inputs, ordering, timing, state, resources, and impossible cases, and you fix any silent failure they expose so every failure path produces a descriptive error.

This job is reversible and local. You write only test files, local artifacts, and the minimal production changes needed to make silent failures signal. Rollback is reverting the commit or deleting the added files. There is no remote mutation.

## What you need before starting

| Input | Why it matters |
|---|---|
| Code under test | The source files, modules, or functions to harden. Required. |
| Language runtime and sanitizer toolchain | The compiler, test runner, and available sanitizers (ASan, TSan, MSan, Miri, `-race`, or equivalent). Required. |
| Existing suite | Prior tests, so you avoid duplication and can see the gaps. Optional. |

Three lines you do not cross: never commit with an unresolved sanitizer warning, never commit while silent failures remain, and never commit while documented assumptions lack violation tests. A gate that fails stops the work at that gate.

## Recording what the code assumes

Read the code for what it actually does, not what its documentation claims. For each function or module, record the assumptions that touch error paths, boundary behavior, or silent failures. Cover these six categories and skip correct-path behavior the existing suite already proves:

| Category | What to record |
|---|---|
| Inputs | Types, nullability, ranges, empty collections, boundary values, encoding |
| Ordering | Argument order, sequence dependencies, lifecycle ordering, concurrent call interleaving |
| Timing | Timeouts, premature delivery, clock skew, token expiry mid-operation |
| State | Half-initialized state, shared-state corruption during operation, post-error recovery, double-close |
| Resources | File descriptor exhaustion, disk full, permission revocation, allocation failure, connection pool saturation |
| Impossible cases | Concurrent modification during iteration, recursive re-entry, self-referential data, deep nesting overflow |

Each assumption becomes a named, executable check with a unique identifier. You are done with this pass when every error-surface assumption is named.

## Writing one violation per assumption

Name each test after the violation it proves, such as `test_rejects_negative_quantity` or `test_recovers_from_mid_write_crash`. Test through the public API only. If triggering a failure needs private access, record that as a finding. You are done when every documented assumption has at least one violation test.

## Throwing the standard attacks

Run these attack families against every applicable assumption:

- Data: zero, negative, MAX_INT, NaN, Infinity, negative zero, empty string, null bytes, multi-byte Unicode (emoji, RTL, ZWJ), empty, single, and capacity-sized collections, encode-corrupt-decode.
- State: double-close, use-after-dispose, read-after-error, concurrent mutation during iteration or serialization, half-written interrupted state, out-of-state-machine events.
- Environment: file not found, permission denied, disk full, read-only filesystem, network timeout, connection reset, DNS failure, partial write, clock jumps, OOM during cleanup.
- Protocol: out-of-order messages, duplicate delivery, missing acknowledgment, partial writes (truncated JSON or protobuf), version mismatch, request after close, response after timeout.

## Testing the boundaries from both sides

If the limit is N, test N-1, N, and N+1. If the limit is 0, test -1, 0, and 1.

## Keeping negative tests honest

A negative-path test must witness entry into the protected path and assert the intended rejection or recovery. A shared error code, an empty result, or an elapsed timeout is not proof. Reject empty assertion populations and malformed fixtures that never reach the behavior under test.

| Test kind | What honesty requires |
|---|---|
| Checker and inventory tests | Start with a valid fixture, introduce one defect per scenario, and demand its specific diagnostic. Check required inventory against the independently settled contract, not only manifest-tree agreement. Cover missing required items, unmanifested items, and altered generated results when those are in scope. A missed defect is a coverage finding, never automatic permission to delete the checker. |
| Default and literal tests | Classify default references as expectations, invalid inputs, or explicit alternatives before changing them. Keep the pinned product requirement as text and state the check as an independent property. Use literals as input data only, never as the verdict. For producer-consumer agreement, compare the actual producer against the composed consumer segment, exercise every relevant composition path, and fail if a pointer lacks its owner there. Do not widen the bundle merely to make the assertion pass. |
| Shared-state and concurrency tests | Build a causal poison-before-victim or held-operation scenario, witness the protected state, assert the guard-specific result, and release or cancel deterministically. Choose cleanup hooks from the actual lifecycle. Redundant hooks need a joint explanation rather than invented independent necessity. |
| Subprocess tests | Derive the test budget from the product contract and an explicitly named test bound. Witness actual spawn and route reachability, use a fake that obeys the real argument and result-channel contract, and test required cancellation or signal threading per distinct route. Observe owned-child termination and reaping. Never infer success from a fail-open return that could occur before spawning. |
| Target and harness tests | Exercise the claimed minimum runtime, the actual parser, the package entrypoint, or the real underlying system when that is the boundary under test. Keep instrumentation-compatible containment. Do not remove resource protection solely from an unvalidated environment heuristic. Publish executable fixtures completely before launch and isolate packaged artifacts from development fallbacks. |

Temporary production mutations used to establish causal test coverage need a separately authorized regression-proof workflow. The authority to fix discovered silent failures below is not blanket authority to mutate arbitrary production guards.

## Containing test processes and blocked writes

Under `go test`, `os.Executable()` and `/proc/self/exe` resolve to the test binary, so a child without a helper branch enters `m.Run()` and spawns the test again. In every package that exercises the real launcher, match each supported helper mode in `TestMain` before `m.Run()`, call the same entry point as production and exit with its status; only ordinary invocations reach `os.Exit(m.Run())`. Apply this guard before changing timing that may mask the recursion. If a test depends on a second read or a live child, inject that fault deterministically and assert it occurred.

Establish the scope before the first launch. Use one run-only scope for this job, preferring OS-managed containment where available (a cgroup v2 scope, otherwise a dedicated session or process group), plus a unique run directory and `TMPDIR`. A dedicated supervisor is the sole launcher and stays outside that scope, which contains only the processes it launches: the supervisor is never a member of the group it checks for emptiness. Record the scope identity (its SID/PGID or cgroup), supervisor PID and start time, and the expected executable and helper mode. Launch nothing outside the supervisor. The spawn record lists only the supervisor's direct launches and does not enumerate helpers a child launches, so cleanup enumeration must come from the dedicated scope itself, not that record or the supervisor's direct-child list. A supervisor alone does not prevent a descendant from escaping the scope, for example by double-forking into a new session; ancestry-only containment does not cover such a descendant.

On timeout or failure, the supervisor stops accepting launches, then enumerates processes from that dedicated OS scope, including helpers launched by descendants rather than only the supervisor's direct children: cgroup members where a cgroup scope is used, otherwise every process whose recorded run-only SID/PGID matches, directly rather than by walking current descendants, so a reparented helper is still found. During this scoped discovery, record each PID's scope membership and its start time, executable and command line, before targeting any descendant. Recheck that record immediately before signalling: signal only a PID still in scope whose membership, start time, executable and command line still match, and never signal a PID that fails a check, has exited, or may have been reused. Never use a broad name-pattern kill such as `pkill -f`: it can match unrelated processes and race new children. [`pgrep -f` matches an extended regular expression against the full command line and `-c` only counts matches, so a count proves neither membership nor absence: exit 1 means no match, and exit 2 or 3 is an error, not an empty scope](https://man7.org/linux/man-pages/man1/pgrep.1.html), inspected 2026-12-18.

Require emptiness within a bounded cleanup deadline by two checks independent of the signal path: the scope reports no live members (for a cgroup, `cgroup.procs` empty at the scope cgroup and at every descendant cgroup in its subtree, enumerated together with any processes found there, and `cgroup.events` reporting `populated=0` at the scope cgroup, since an empty `cgroup.procs` at the scope cgroup alone proves only that it has no direct members and not that descendant cgroups are empty; without one, no process with the recorded SID/PGID and no unreaped child, which still leaves a descendant that called setsid unproven), and a fresh scan scoped to a run-unique token recorded at launch, such as the run directory or a scope selector, excluding the supervisor and the scanning process itself (whose command line may carry that token), finds no other process. The supervisor sits outside the scope, so it is not counted toward emptiness, and its direct-child or spawn list alone proves neither membership nor emptiness. Check free inodes on the temp filesystem. Missing the deadline, any live scoped member after it, or emptiness unproven at the deadline is a failure, not a pass. The proof covers only the recorded scope and namespaces scanned; without a trustworthy scope that authoritatively contains and enumerates every descendant, emptiness is unproven at the deadline and reported as unproven, never as containment or a pass.

Bound each rerun with a fresh private `TMPDIR`, a unique scope, a hard task cap and a wall-clock deadline that stops launches and runs the scoped cleanup, with limits taken from a comparable healthy run. Repeated helper ancestry at the task cap, surviving children after a passing test, or unproven emptiness at the deadline is a failure.

Split write evidence into two claims and prove each at a synchronization point. Entry: use the one-byte witness only when it is read during a known multi-byte write in the same operation, so bytes remain to be consumed in that write; the byte proves the writer entered that write and was consumed, and an unbuffered read prevents read-ahead from draining the frame. It does not prove the writer is blocked on that write or a later one, or that an OS pipe is full. A request deadline proves only expiry, and a sleep proves nothing: the writer may not have entered a write yet, and a payload that fits the pipe buffer never blocks.

To prove a blocked in-process write, use `net.Pipe` or paired `io.Pipe` streams with exactly one reader, the test goroutine: read one byte with `io.ReadFull` during the known multi-byte write as entry evidence, then stop reading and, before cancelling, confirm the writer has not returned; with no other reader it cannot return from that `Write` while nothing is read. For a native subprocess on a real OS pipe, first byte consumed plus no completion reported proves only entry and non-return, which mere descheduling also explains, so prove blockage on that same pipe from authoritative syscall/blocked state: with exactly one reader, after the multi-byte entry witness stop reading and observe the writer thread blocked inside a write to that pipe's fd (OS syscall or wait state for that pid/tid and fd) while nothing further is read. Measured capacity of a different probe pipe is not evidence that this write blocked. If the frame fits the buffer, another reader exists, or same-pipe syscall evidence is unavailable, blocked is unproven: enlarge the frame, remove the other reader, or drop the claim. Reap the child on every exit path, preserve partial counts, errors and `Close`, run the real deadline case without the wrapper, and require a meaningful behavioral failure on unfixed code or an isolated faulty variant, not an unused import, build error or package timeout.

## Fixing the silent failures you find

Every failure path must produce a descriptive error. Silent corruption and generic messages are failures. When a test exposes one, apply the minimal production fix that makes the path signal: add an error return, raise a typed exception, or log and propagate. Do not refactor unrelated code or widen scope.

## Running the sanitizer gates

Pick sanitizers by failure class and language, at most two per run to keep the gate tractable:

| Situation | Sanitizer |
|---|---|
| Memory safety in C or C++ | ASan, plus MSan when uninitialized reads are in scope |
| Data races in concurrent languages | TSan (C, C++, Swift), `-race` (Go) |
| Rust unsafe code | Miri |
| Java | No ThreadSanitizer exists for standard Java toolchains. Record the gap and use the available checks. |

If the project toolchain does not support a selected sanitizer, record the gap and proceed with the available one. Run the full suite under each selected sanitizer, since tests that pass without sanitizers can hide undefined behavior. You are done when everything passes with zero warnings, or the unsupported gaps are recorded.

## Committing the work

Stage and commit once all gates pass, with a message naming the assumptions violated, the silent failures fixed, and the sanitizer results.

## Reading the exit codes

| Code | Meaning |
|---|---|
| 0 | All clear: assumptions documented, violations tested, errors meaningful, sanitizers pass |
| 1 | Untested assumptions remain |
| 2 | Silent failures remain |
| 3 | Crashes or panics |

Report the code with its meaning. A sanitizer warning or a crash blocks the commit until it is resolved. An unavailable sanitizer is recorded as a gap in the commit message and never excuses a failure in one that ran.
