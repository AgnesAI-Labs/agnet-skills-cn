---
name: "shell-gate-authoring"
name_zh: "Shell 门禁编写"
description: "Use when writing or checking shell and just recipes for builds, tests, lint, formatting, config, generated files, corpus rejects, shards, background jobs and gate ledgers. Detect swallowed recipe names, hidden failures, skips and stale evidence. Verify producer statuses and coverage on the intended tree. Not for general shell scripting: use practice-bash. Not for CI design: use ci-cd. Not for verifying completed work: use verification-before-completion."
description_zh: "适用于编写或检查用于构建、测试、lint、格式化、配置、生成文件、语料拒绝、分片、后台任务与门禁台账的 shell/just 配方。会检测被吞掉的配方名、隐藏失败、跳过和过时证据，并在目标工作树上核验生产方状态与覆盖度。不适用于通用 shell 脚本（用 practice-bash）、CI 设计（用 ci-cd）或核验已完成工作（用 verification-before-completion）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "shell"
  - "gate"
  - "authoring"
  - "development"
examples:
  - "Use shell gate authoring for this task"
  - "Help me apply shell gate authoring to my current project"
examples_zh:
  - "使用Shell 门禁编写处理此任务"
  - "帮助我将Shell 门禁编写应用到当前项目中"
---

# Make a shell gate fail closed

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill runs in the parent. Never publish, push or change anything remote from this skill; host and repository rules apply, and every remote action needs its own authorization.

## 1. Define what must run

Classify trust before executing any build, recipe, `just`, test, or other target code for the changed behavior, including the final verification in section 6. Trusted means the source and full revision are known and reviewed, with no code from an untrusted fork or unpinned contributor head in the input set; everything else is untrusted or unknown. Trusted pinned revisions run unchanged on the normal runner. Run untrusted or unknown input only in credential-free, network-denied process isolation holding only the disposable snapshot and declared inputs and tools, with an allowlisted environment and no host sockets or unrelated mounts, from build through the final rerun. If no such isolation is available, assess statically only: read the caller, recipes and scripts, and check their syntax with parsers that execute no target code, and report execution blocked. Never move untrusted code onto the trusted runner, and never pass a claim on static assessment alone.

Read the actual caller, recipe signatures and checker. List every project-wide requirement plus each path- or claim-specific requirement the change triggers. Give each an ID, command, working directory and observable result. A passing test suite cannot prove a dependency is absent: inspect the complete dependency graph with the required edge types and lockfile. For an absence claim, first prove the producer succeeded and covered the intended set.

For a ledger, distinguish manual evidence from runnable checks. Give each parent a check over all its children and give the root its own integration predicate. Parse with the shipped verifier, not a stricter example grammar. Check that it recognizes exactly the intended IDs, including the root, and that multiline expectations match the entire relevant result. Before using a status-only mode, inspect its execution branch: stop if it can run unapproved checks. Never invent approvals, reset history or rewrite old results to fit a new grammar.

Keep live checks out of ordinary runs. Require explicit authorization, an approved nonproduction target and the check's own prerequisites. Check readiness through the configured interface without exposing private values. An empty interactive environment alone proves nothing. If any condition is unknown, leave that check blocked. A test that proves an operation was refused does not prove the operation completed.

## 2. Bind the run to one input set

Use a private snapshot of the base plus the reviewed changes. Wait for copy-back to finish, then export and run in sequence. Never swap files or use a shared stash under active writers. Set the runner's working directory explicitly and verify its root. Use absolute paths for external inputs. For machine-readable patches, disable external diff drivers and color; if a diff is unexpectedly empty, compare the actual files.

Resolve required executables, including helpers the build graph does not build, and check their versions. Fail with the setup recipe if a binary path is unset. Verify the pinned corpus against its manifest, including schema, missing and extra entries. Keep scratch output outside the corpus, isolate build and temporary directories, and keep durable logs outside build cleanup paths. Do not rebuild over a running worker.

If output must stay out of version control, enforce that in the common path resolver for defaults and overrides. Resolve the nearest existing ancestor of a missing destination. In its owning worktree, reject indexed paths or tracked descendants and require `git check-ignore` to confirm the destination is ignored. A failed Git probe does not prove a path is outside the worktree. Allow outside paths only after confirming their location. Test ignored and outside paths plus existing and missing nonignored paths.

Record the input revision, local changes, executable paths and digests, corpus, trust class and execution route, runner and relevant nonprivate settings. Start only when the run can be distinguished from a run on another tree.

## 3. Make the caller execute the recipe

Execute recipes only by the route the trust classification selected for this input set. Run one recipe per `just` invocation, stopping on failure. In `just a b c`, even a defaulted parameter of `a` can consume `b`; a variadic parameter can consume the rest. Preserve intentional argument forwarding. A recipe name appearing as a package or filter is a dispatch error. Check the actual workflow command, not just equivalent local calls. Keep labels separate from commands: `echo OK command` runs only `echo`.

For generated files, render before mirroring, then check every destination for drift and repeat the render to verify idempotence. For configuration, validate effective values and cross-references, not syntax alone. Distinguish declared sources from discovered entries: an empty discovery result does not invalidate a declared source. Keep verdict logic testable offline. Scope local hooks to inputs and the checker itself; pass filenames only if supported. Pair changed-only checks with a full CI invocation. Preserve required workflow names, lint the workflow and verify the final invocation selects every intended check.

## 4. Preserve status across shell boundaries

Redirect the complete run to a fresh log. In a shell script or a single script-style recipe, capture failure inside `if` so `errexit` cannot interrupt the capture:

```sh
if just verify >"$log" 2>&1; then
    rc=0
else
    rc=$?
fi
printf 'VERIFY_RC=%s\n' "$rc"
exit "$rc"
```

Never infer success from `tail`, `head`, `grep`, a completion notice or the last `echo`. For a background job, wait for the actual wrapper and collect its status. A separate log check must also reject missing or unreadable logs and incomplete results. For `grep`, distinguish matches (0), no matches (1) and errors (>1), even with `-c`. Never append `|| true` to make a zero count pass.

For corpus checks, branch on the documented status in the per-file worker. Record acceptance on zero, skip **only** the documented rejection code, and fail every other status with the input ID and code. Missing commands (127), crashes and timeouts are not rejections.

Do not use `test "$(a)" = "$(b)"` or `cmp <(a) <(b)`: two failed producers can compare equal. `pipefail` cannot see process substitutions. For text, check each standalone assignment before comparing. For bytes, redirect each producer to its own file because command substitution strips trailing newlines. Record both statuses separately, require success on accepted input, then distinguish `cmp` differences (1) from comparison errors (>1). Identical failures never establish parity.

## 5. Account for parallel work

Count distinct obligations by full case, configuration, mode and observable, not by filename. Derive each shard's expected IDs from the actual partition rule; a strided partition is not a contiguous slice. Check a pilot shard's header against the expected digests. Size the timeout from startup plus steady throughput under the same build profiles and concurrency as CI. A buffered temporary file may start empty and appear at its final name only on completion.

Check that the selected `xargs` implements the requested parallelism. Use unambiguous input delimiters. Capture the producer and `xargs -P` statuses independently, or use a bounded pool and collect every child status. Report input count and dispatcher status. After interruption, account for surviving workers before resuming. Reuse only complete, successful receipts with the same run ID and matching corpus, binary, tree and runner digests.

Require the dispatcher and every worker to succeed. Require one valid completion record per shard, no failure records and exactly one result per expected ID. Reject duplicates, omissions, unexpected IDs and mixed headers. Report accepted, rejected, compared and differing counts separately. Zero comparisons cannot prove parity. For a baseline diff, require zero transitions on a self-comparison before reporting both sides of each changed ID over the measured revision range.

## 6. Prove failure and issue the verdict

In a disposable snapshot, run a known accepted case with a missing executable, then with one implementation changed to produce a wrong result. Require nonzero exits for both, with the affected ID in the second report. Restore the original bytes and require success. Record commands, statuses and difference counts. Exercise the final caller after the last edit, including the exact workflow command if that is the claim. Run that final exercise by the same trust route, and reclassify before rerunning when an edit changed the input set, since a classification made for earlier bytes does not carry over.

Read the full log. Verify selected test names and positive execution counts; a cache hit is not evidence of fresh execution. Classify actual diagnostics rather than counting words: a test title can contain `error`, a failed transcript can show only a diff header, and a formatter can fail while saying `ignoring`. If the diff renderer failed, restore its availability and rerun before diagnosing the underlying result. Require the expected terminal state for integration tests, not just process exit.

Reconcile root and child counts against current evidence. Status mode may exit zero with unmet checks, and `ALL MET` can exclude abandoned checks. Require zero unmet and abandoned obligations for completion. Report each ID with command, status, decisive output and verdict: pass or fail for measured results, blocked for required work not run, unmeasured with reason where the contract allows it. Keep known failures visible even if policy allows proceeding. Verify the tested bytes match the claimed revision, and the remote revision too if claiming a published result. Any mismatch invalidates that claim.
