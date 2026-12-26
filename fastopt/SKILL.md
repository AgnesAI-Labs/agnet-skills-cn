---
name: "fastopt"
name_zh: "快速优化"
description: "Use when a suspected hot path or named code region should get cheaper now, without a benchmark campaign. Applies the changes that remove work and add no complexity, proves behavior unchanged, and measures on a short or small-set workload. Not for a single measured fix that may add complexity: use optimize. Not for measured-floor campaigns: use optimize-extremely."
description_zh: "适用于疑似热路径或具名代码区域需要立即变快，且无需完整基准测试活动时：应用只减少工作、不增加复杂度的改动，证明行为不变，并在短时或小数据集负载上测量。不适用于可能增加复杂度的单点实测修复（用 optimize）或实测下限优化活动（用 optimize-extremely）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "fastopt"
  - "development"
examples:
  - "Use fastopt for this task"
  - "Help me apply fastopt to my current project"
examples_zh:
  - "使用快速优化处理此任务"
  - "帮助我将快速优化应用到当前项目中"
---

# Fastopt

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Your job is to make a named path cheaper now. Read it, find the work it does that it need not do, remove that work, and prove the behavior did not change. Fastopt applies only changes that pass two tests together: the path does less work by construction, and the code is no more complex than before. Such a change needs no benchmark campaign, because it is cheap to check and leaves the code no worse. Every optimization that buys speed with complexity (a cache, an index, a new layer, a concurrency scheme) stays a labeled hypothesis with the benchmark design that would settle it; that trade needs a measurement first, and the measured fix belongs to `optimize`.

You edit source inside the named path or region and nothing else. The work is local and reversible, rollback is reverting the edits, and nothing is committed, published, or changed remotely. Changes the user already made to the target stay as they are.

## Name and bound the paths

Work only on the paths, file, function, call site, or region the user names, plus the workload or input shape that makes a path hot. Do not widen to unrelated code or drift into a repository-wide survey. Prior measurements and profiles are welcome when offered; a path with no measurement is unmeasured, never proven slow. If the target is missing or ambiguous, ask the user to name it and stop.

## Read each path before changing it

Read the source and the surrounding call graph. Record what plausibly dominates cost: call frequency, loop depth, allocation density, branches, and blocking I/O or system calls.

Find the checks that assert the path's results, and run them once before any edit so a later failure is yours to explain. A check that only reaches the path, or that compares it with a saved output, does not cover it. A path whose checks are red before any edit, or that has no such check, gets no edit: report it, leave its changes as proposals, and go on with the other paths. This step is done when every named path is read, its cost elements are recorded, and its covering checks are green or the path is set aside.

## Apply the changes that remove work

A change is admitted only when all three hold, and you state each in one line:

- Less work by construction: name the passes, allocations, calls, copies, or complexity class that go away. Count the work the change adds as well, on every input shape the path takes, the empty one included.
- No added complexity: no new abstraction, wrapper, flag, cache layer, indirection, or shared state.
- Same behavior: results, ordering, error semantics, and side effects are unchanged.

A change whose balance of work is unclear is a hypothesis, not an edit. Changes of the admitted kind:

| Change | Work removed |
|---|---|
| Merge passes over the same data into one | A full traversal per merged pass |
| Hoist a loop-invariant computation out of the loop | The repeated computation on every later iteration |
| Drop an intermediate collection, or size it once | Allocations and copies |
| Reuse a value already computed in scope | A repeated lookup or call |
| Return or break as soon as the answer is known | The iterations after the answer |
| Use the standard operation with the lower complexity class when the data already fits it | The difference between the classes |
| Send one batched call where the interface already offers it | The extra round trips |
| Delete work whose result nothing reads | All of it |

Make one change at a time. Before each change, take the baseline measurement the next section describes on the code as it stands, or record why no workload fits. Apply the change, rerun the covering checks, take the matching after-measurement when they are green, and keep or revert the change before you start the next one. A change that fails a check is reverted at once. This step is done when every admitted change is kept and green, or reverted with its reason.

When the named path's cost evidence meets a reference condition, read each matching shared reference for the principle and failure modes, including more than one when the evidence combines topics, such as a hot arithmetic loop that allocates on every iteration and has a missed-vectorization report:

- Allocation, copying, cloning, or layout: `references/zero-copy-and-allocation.md`.
- A hot arithmetic loop the compiler did not vectorize: `references/simd-vectorization.md`.
- Existing synchronization, shards, queues, or shared state: `references/concurrency-design.md`, with atomic ordering proofs routed to `memory-model`.

The admission test above still decides what may be edited: fastopt never adds a cache, a new concurrency scheme, shared state, or a new layer; a trade that needs one stays a hypothesis for `optimize`.

## Measure on a short workload or a small set

A short workload exercises the path and finishes in under ten seconds, enforced by a timeout on every run. When the baseline times out, shrink the input or treat the change as unmeasured. When only the changed code times out, revert the change and report the timeout. A small set counts: when the full workload or the full validation run is too big or heavy, use a scaled-down input or a subset that still exercises the path, and label its numbers `small-set`.

Measure before and after with the same command and the same input, at least five runs each, and report the medians with their spreads. Each spread is the slowest run minus the fastest run on its own side. Before the runs, predeclare the noise floor from prior runs or the measurement setting; with no floor to predeclare, record `noise floor undeclared` and treat the floor as 0. The threshold is `max(baseline spread, candidate spread, predeclared noise floor)`. Revert a change whose median is slower than the before median by more than that threshold. Claim a speedup only when the median gain exceeds that threshold. A median inside that threshold in either direction stays, labeled `no measurable difference`, because it removed work and added nothing.

Before trusting or reporting a measured number, rule out with run evidence that it measured something other than the target work: errors, skipped or cached work, code that never ran, or fixed overhead that swamps the path. Check what limits the result from a profile, timing breakdown, or counters taken during the run; a guess from reading the code is an assumption, not an observed limiter. If the run cannot rule out confounding work, fix the workload or label the change `unmeasured`; if no profile or counter was collected, record the limiter as unmeasured rather than guessing.

With no short workload and no small set, label the change `unmeasured` and say what it removes by construction. Make no speed claim for an unmeasured change.

## Leave the trades as hypotheses

An optimization that fails the admission test is not applied. Record it as a hypothesis with its assumed workload, its assumed dominant operation, its basis, its assumed magnitude rank, and the complexity it would add. Give it a benchmark design: the metric, the baseline (marked unmeasured when absent, never invented), the variant, the workload generator, warm-up, repetitions, noise controls, and the condition under which the hypothesis is rejected.

A candidate that would change behavior is rejected, and listed with the behavior it would change.

## Simplify the cold paths in the region

When the named region holds cold paths, give them the same admission test, the same checks, and the same measurement. A cold path you cannot classify from the evidence is labeled unclassified and left alone.

## What you hand back

The changes kept, each with the work it removed and its label: measured with before and after medians, run count, before and after spreads, predeclared noise floor (or `noise floor undeclared`), and observed limiter (or `limiter unmeasured`, plus `small-set` where that applies), `no measurable difference`, or `unmeasured`. The changes reverted, each with its reason. The hypotheses not applied, each with its added complexity and its benchmark design. The candidates rejected for changing behavior. The unclassified paths and the paths set aside for lack of a covering check. The check commands and their results after the last edit. A path that stays blocked is reported as blocked with its reason.
