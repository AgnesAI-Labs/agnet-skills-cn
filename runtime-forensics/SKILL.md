---
name: "runtime-forensics"
name_zh: "运行时取证"
description: "Use when a live or reproducible process misbehaves or hits a non-crashing syscall or library-call failure and the cause must be found from debugger, profiler, dump, logs, process state, or strace/ltrace call tracing. Not for repairing the fault once found: use grill-core."
description_zh: "适用于运行中或可复现的进程行为异常，出现未崩溃的 syscall 或库调用失败，需要从调试器、性能分析器、dump、日志、进程状态或 strace/ltrace 追踪中定位原因。不适用于定位后的故障修复（用 grill-core）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: professional
category_name: "Professional Domains"
category_name_zh: "专业领域"
tags:
  - "runtime"
  - "forensics"
  - "professional"
examples:
  - "Use runtime forensics for this task"
  - "Help me apply runtime forensics to my current project"
examples_zh:
  - "使用运行时取证处理此任务"
  - "帮助我将运行时取证应用到当前项目中"
---

# Runtime forensics

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Find why a running or reproducible process misbehaves by observing it with the smallest tool that shows the fault. The deliverable is a cited diagnosis, not a repair. Do not fix unless asked.

## Authority and scope

Work stays local and reversible. Capture artifacts under a temp dir and delete scratch on rollback. Never edit source to repair, never restart services, never touch remote hosts, and never attach to a process you do not own without explicit approval. Ask and wait for explicit approval before any remote act, any visible act such as restarting, signaling, or pausing a shared process, or any irreversible act such as deleting data or killing a production process. Attaching or tracing briefly pauses the target, so name that cost and get explicit approval before attaching to anything shared.

## 1. Bind the failing interval and select the tool

Record the symptom class, the target, and the failing interval before running anything. Target means binary and version, PID or core path, arguments, environment, and workload. Interval means the time window, input, or load where the fault shows, plus one passing comparison when one exists.

Select the smallest tool that can show the class:

| Symptom class | Tool to reach for |
|---|---|
| Spin or high CPU | CPU profiler on the failing workload |
| Growing memory or suspected leak | Heap recorder over the failing interval |
| Crash or abort | Debugger with the core or a live backtrace |
| Hang or deadlock | Debugger thread dump with lock owners |
| Wrong file, socket, or permission behavior | Syscall tracer filtered to the suspect class |
| Memory corruption or data race | Sanitizer instrumented rebuild run |

This step is done when symptom class, target, interval, and selected tool are recorded.

## Call-level diagnosis with strace and ltrace

Load `references/strace-patterns.md` only for local call-level diagnosis. Never auto-attach: get explicit approval before any `-p` attach. Output is trace-only diagnosis, with no repair. Evidence must name the operation, the failure, and the cause, or stay inconclusive. Use `-o` in the working directory only when explicitly requested; otherwise write trace outputs to the temp dir and never silently choose a persistent location.

## 2. Capture the live signal

Reproduce or replay the interval under the selected tool and write the artifact to the temp dir (Call-level diagnosis above gives the one strace exception). Record the exact command, environment, and workload beside the artifact path. Keep the workload identical between passing and failing runs. For large artifacts, summarize counts and top entries in place and keep the full path for drill down.

This step is done when one artifact exists that covers the failing interval with its command recorded.

## 3. Reduce the artifact to the responsible operation

Rank the artifact and follow the lead to one operation. For a CPU profile read the hot path by self time. For a heap artifact follow the retainer chain to the root that pins the growth. For a hang read thread states and lock owners to the cycle. For a syscall trace read the first failing call with its arguments, return value, and errno. Discard entries outside the failing interval. Name the function or symbol, the file and line when symbols allow, and the resource state behind it such as memory held, thread blocked, descriptor used, or lock waited on.

This step is done when one operation is named with artifact lines that place it inside the failing interval.

## 4. Prove the mechanism with a cheap probe

Confirm the operation causes the symptom with one reversible probe without editing product source. Use a conditional breakpoint hit count, a watchpoint on the suspect address, a dynamic tracepoint counter on the suspect call, or a second narrowed capture with the suspected input removed. Remove every probe after the run. Record the probe, its output, and whether it supports or refutes the operation. If the probe refutes the operation, return to step 3 for the next lead or stop as blocked and report what was ruled out.

This step is done when one probe supports the named operation (or no remaining lead fits and the run stops as blocked), its result is recorded, and all probes are removed.

## 5. Map the finding to source and hand back

Resolve the operation to file, symbol, and the line that allocates, schedules, blocks, or issues the call, using debug info or the matching source revision. Report the captured signal with command and artifact path, the reduced finding with artifact lines, the probe and its verdict, the source location, and any gap such as missing symbols or truncated capture. Name the repair owner when known, for example a defect fix or a performance change, without applying it.

This step is done when the report holds signal, finding, proof, location, and artifact paths, and no probe or scratch remains except the listed artifacts.

## Verify a replaced Linux executable

For a read-only installation check, get the expected SHA-256 from the independently verified build, never from the installed file itself. Inspect `type -a NAME` privately in Bash and use `type -P NAME` for the PATH candidate; both `type -a` and `command -v` can print alias definitions. If the normal command uses a wrapper, inspect its executable selection and PATH changes without assuming it runs the PATH candidate. Verify executable permission and run `printf '%s  %s\n' "$expected" "$path" | sha256sum --check -`, preserving the real exit status; a matching version alone proves nothing about a backport. Separately compare `stat -Lc '%d:%i' "$path"` against the device and inode of visible `/proc/<pid>/exe` links for that executable, including targets ending in ` (deleted)` because atomic replacement leaves old images mapped until exit. Compare with the original inode recorded before replacement or hash a representative `/proc/<pid>/exe` per different image; a different inode alone does not prove different bytes. Log only non-sensitive facts and never expose process command lines, environments, alias bodies or wrapper contents. Account for inaccessible or exiting processes and report only the observed population, not system-wide absence, distinguishing installed bytes, wrapper resolution, running images and behavior; do not terminate processes during verification.

## Capacity and inode exhaustion

When a build, test, commit, hook or helper reports `ENOSPC` or cannot create temporary files despite free bytes, check the nearest existing parent of the failing path, including tool caches and `${TMPDIR:-/tmp}`, with `df -h` and `df -i` run separately and bounded on a busy host. A tmpfs can run out of inodes with free bytes remaining, so check `IFree` for zero because `IUse%` can round up to 100%, and read the limit from this mount. If both counters have headroom, do not purge caches on suspicion; check the write path, quotas and concurrent activity. Choose a different writable filesystem with spare bytes and inodes, create a private directory there before setting `TMPDIR`, and set the environment on each invocation that starts a fresh shell, including helpers that call `mktemp`. Give each worker a private root with separate temporary and cache subdirectories; set `GOCACHE` for Go, and for Cargo and Kani set both `CARGO_TARGET_DIR` and `CARGO_BUILD_BUILD_DIR` because a global build directory can keep intermediates on the full mount. Run one affected operation and check its exit status and output before sharing the settings; report a successful redirect separately from reclaimed capacity.

Rank likely directories, including hidden ones, by entry count with `find "$dir" -xdev -printf . | wc -c`, checking traversal errors because bind mounts on the same filesystem and hard links can mislead; `du -sh` measures bytes, not inode pressure. Check `rip -s` and the configured graveyard, since a same-filesystem move retains inodes, and inspect nested graveyards and partial moves without retrying failed creation. Reclaim only authorized, idle, regenerable paths created by this job after checking the exact path, owner, modification time, job records and live users, including open files and worker processes; never touch live or shared caches, unknown entries, untracked work or the graveyard's `home/` subtree. Remove only the verified directory with `rm -rf -- "$dir"` and never clear the graveyard with a wildcard; leave other sessions' files unless explicitly permitted, and use `rip --graveyard` with a private destination on a different filesystem only for identified, idle, user-owned candidates at least two days old. Permanent deletion needs separate authorization. Recheck `df -i` and confirm file creation on the original mount, and for hooks or source-only checks export inputs into a fresh private directory with an `EXIT` trap, wait for the export to finish before running the check, clean up after the last reader exits, and verify the check ran on the intended bytes with no disposable export left behind.

## When to stop instead

- Symptom does not reproduce under the tool: report the captures attempted and mutate nothing.
- Evidence fits two causes: report both with their lines and stop as blocked instead of guessing.
- Symbols are missing, permission is denied, or the tool is absent: report the blocker with its remedy and stop.
- A repair is required to proceed: stop and name it without applying it.
