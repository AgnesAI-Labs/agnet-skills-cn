---
name: "optimize"
name_zh: "单点性能优化"
description: "Use when one named path or performance symptom needs a single measured fix. Not for applying work-removing, complexity-neutral changes without a benchmark campaign: use fastopt. Not for a full measured-floor campaign: use optimize-extremely."
description_zh: "适用于某个具名路径或性能症状需要单次可测量修复时。不适用于无需基准测试活动的去工作、复杂度中性改动（用 fastopt）或完整实测下限优化活动（用 optimize-extremely）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "optimize"
  - "development"
examples:
  - "Use optimize for this task"
  - "Help me apply optimize to my current project"
examples_zh:
  - "使用单点性能优化处理此任务"
  - "帮助我将单点性能优化应用到当前项目中"
---

# Optimize

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill fixes one named path or one performance symptom with a single measured change: latency, allocations, bundle weight, query cost, or a frontend performance metric. A supplied benchmark does not turn the job into a campaign. A SIMD, allocation, or concurrency keyword alone does not turn it into one either: a single measured SIMD fix on one named path belongs here, with `references/simd-vectorization.md` loaded for the fix and no full campaign implied. Everything stays local and reversible: the named target, necessary in-scope correctness coverage, one explicitly bounded local measurement instrument, and one authorized regression guard. Nothing remote, no credentials, no deployment, no paid services, no inferred infrastructure changes, and no automatic optimization commit. The work is done when the named bottleneck is measurably improved past noise, required behavior and repository checks pass, a regression guard holds the metric, and every kept or reverted attempt has a ledger entry.

Discover facts from the tree before asking the user for missing information. You need a resolvable target and symptom or metric, representative measurement conditions, and discoverable repository-native verification. If the request is a full campaign, name `optimize-extremely` as the owner instead of widening this workflow.

## Settle the target and the yardstick

1. Resolve the target, the measurement method, and the exact write surface before editing. Record existing user changes on the target so this run never discards them. Move on once the target, the method, and the write surface are stated and user changes are preserved.
2. Establish a measured baseline: the metric, its units, the tool, the input, the conditions, the result, the run count, the limiter, the predeclared noise floor, and the baseline spread (max minus min over repeated runs under identical conditions). A symptom is not proof of its cause. Move on once all baseline facts are recorded, or stop as blocked.
3. Name the specific bottleneck from relevant evidence: a query plan, CPU trace, heap profile, bundle analysis, or frontend measurement. Move on once the bottleneck is named with the evidence that selects it.

When the full workload or the full validation run is too big or heavy to repeat for each measurement, measure on a small set: a scaled-down input or a subset that still exercises the named bottleneck. Use the same small set for the baseline and the re-measurement, label every number from it `small-set`, and say what it leaves unproven, such as behavior at full size. Run the full case once at the end as a separate check, when it can run inside the budget; otherwise record that it did not run. That one run proves no full-size speedup and replaces no required repository check.

When instrumentation cannot separate a stage's useful work from dispatch overhead, first estimate whether removing that stage entirely could meet the target. If mutation is authorized, disable only that stage in an isolated, temporary experiment under the same workload and measurement protocol. Label the result an attribution bound, never a correct implementation or a shippable speedup, and restore the experiment without overwriting unrelated changes. Before rebuilding a reverted design, measure the dominant operation across input sizes and distinguish write-only staging that can be deleted from state coupled to live behavior. For synchronous regex prescreens, measure adversarial inputs at the supported size limit and check both complexity and match semantics after a rewrite. A timeout on the same blocked execution thread is not an interruption mechanism. Oversized input must follow the documented safety posture. Never truncate away a risky suffix.

Load each shared reference whose condition the named bottleneck evidence meets, including more than one when the evidence combines topics, such as a hot arithmetic loop that allocates or copies on every iteration and has a missed-vectorization report:

- Allocation, copying, cloning, pointer chasing, or data layout: `references/zero-copy-and-allocation.md`.
- A hot arithmetic loop the compiler did not vectorize, or a proposed intrinsic kernel: `references/simd-vectorization.md`.
- Threads, locks, shards, queues, false sharing, or structured concurrency: `references/concurrency-design.md`; route atomic ordering proofs to `memory-model`.

A reference supplies principles and failure modes. The one-change rule, the same-protocol re-measurement, and the noise check still govern what lands.

## Make one change and measure it twice

4. Apply one complete targeted change. A cache, an index, a pagination strategy, or a memoization layer are examples only: each needs its own evidence and preserved semantics. Move on once the one change is fully coded.
5. Re-measure with the same metric, method, workload, and conditions. One change at a time. Move on once the after-measurement under identical conditions is recorded.
6. Claim a speedup only when the median gain exceeds `max(baseline spread, candidate spread, predeclared noise floor)`, where each spread is max minus min over repeated runs under identical conditions; smaller or equal gain is inconclusive; the ordinary measured path reverts neutral and inconclusive changes; rule out skipped, cached, or failed work before comparing, and keep run count and limiter evidence in the ledger. Keep the change only with required behavior and repository checks passing. Revert regressions and wins obtained by dropping required work. Correctness gates the metric. Move on once the change is kept past noise and green, or reverted with its reason.

## Hold the gain and write the ledger

7. Hold the metric with a guard inside authority. Use an existing effective guard, or add an authorized synthetic CI performance budget or field-monitor definition for the primary metric. Never deploy a monitor or add CI outside authority. Move on once a guard holds the metric, or report the missing guard as the completion blocker without declaring success.
8. Write a ledger entry for each kept or reverted attempt: hypothesis, baseline, result, metric, tool, noise assessment, correctness result, and verdict. Move on once every attempt has its entry.

## What this pass never does

Do not use the campaign rules of `optimize-extremely` here: five candidates, floor arithmetic, a 5 percent hotspot threshold, a universal 1.05x win rule, cold-list grading, or atomic campaign commits. Applying work-removing, complexity-neutral changes without a benchmark campaign belongs to `fastopt`. Naming a peer never executes its procedure.

## If it stalls

- Baseline unavailable: measurement tools or the codebase cannot produce the metric. The result is blocked. Never proceed without baseline evidence.
- No bottleneck found: profiling shows no measurable code-level cause. Report the uncertainty and whether environmental or statistical noise is suspected.
- Fix inside noise: the gain does not clear the threshold in step 6. Report it as inconclusive and revert the change.
- Correctness regression: tests fail or behavior changes. Revert immediately.
- Beyond authority: the fix needs unavailable credentials, remote mutation, deployment, paid services, or infrastructure changes. Document the requirement and stop without widening authority.

Reverted code leaves no trace. Kept ledger entries remain so discarded ideas are not re-profiled.

## What you hand back

The code change with before and after measurements under identical conditions, plus one ledger entry per attempt stating hypothesis, baseline value, result value, metric name, tool, noise assessment, correctness result, and verdict. On failure, return the exact blocked or reverted state, the measurements obtained, and the precise blocker.
