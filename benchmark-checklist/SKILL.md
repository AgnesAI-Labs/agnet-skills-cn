---
name: "benchmark-checklist"
name_zh: "基准测试核查清单"
description: "Use when vetting a benchmark number, speedup, regression claim, measurement harness, or library or config comparison before reporting or acting on it. Not for editing code to fix a bottleneck or running open-loop service load tests."
description_zh: "适用于在报告或依据基准数字、加速比、回退声明、测量框架或库/配置对比行动前进行核查。不适用于修改代码修复瓶颈或运行开环服务负载测试。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: data
category_name: "Data Analysis"
category_name_zh: "数据分析"
tags:
  - "benchmark"
  - "checklist"
  - "data"
examples:
  - "Use benchmark checklist for this task"
  - "Help me apply benchmark checklist to my current project"
examples_zh:
  - "使用基准测试核查清单处理此任务"
  - "帮助我将基准测试核查清单应用到当前项目中"
---

# Benchmark checklist

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Vet a performance number before you report, trust, or act on it: a pull request before-and-after claim, a regression report, a benchmark harness, or a library or configuration comparison. Answer every question from actual run evidence, never from guessing about the code.

Product source code stays untouched. Run local benchmarks and local profilers only. You may add error or work counters to a local measurement harness only when authorized and reversible through version control. Never benchmark against production, shared environments, third-party services, or paid external endpoints. Return the evidence locally. This check does not publish or edit a PR or authorize changes outside the measurement harness. A separate publication request does not require another confirmation of the benchmark.

When the user explicitly asks for a quick ballpark, one run is enough. Even for a ballpark, still check questions 4 and 7 and label the result `one-run ballpark`. Skip the remaining questions unless that single run looks wrong. A choice between competing libraries, implementations, or configurations is never a ballpark.

## Before you run anything

1. Write down the exact claim you expect to report, in the words you would ship (for example, "export is 30 percent faster at p50 on the 60k-row dataset"). Every check below tests that sentence.
2. Read the measurement script or harness in full. Record what it times, what it counts, and what it ignores.
3. Check the machine load average (`uptime`) and core count (`nproc`). If the host is busy, find out what else is running. When you cannot stop competing load, interleave the compared sides so both see the same noise, and note the contention in the report.
4. For a comparison, build the baseline from the pinned clean revision and the candidate separately with matching release settings. Resolve the actual executable each runner selects and match its digest to the build, because a target-directory override can nest a fresh release under a path the runner never reads; do not trust an existing binary labeled old. Use an explicit working directory and absolute paths, check actual file counts, output volume and configuration against the intended corpus, never edit hard-linked inputs in place, check the source inventory after scratch cleanup, give each binary its own result cache, distinguish disabled, cold-fill and warm runs, populate once before timing warm hits, and account separately for setup, fetch, decode and output costs paid by only one side.
5. Calibrate noise for every workload and engine combination using the comparison options and resource profile. If the host is too noisy, retry the same matrix during a quieter period and require calibration to pass before comparing results. Apply any filters afterward to both runs, do not drop failing cells, and record load, interference and spread alongside the baseline.

This setup step is done once the claim sentence, harness behavior, and host load are recorded.

## The seven checks

1. Why not double? Name the limiter. Profile in a separate run that you do not report as a timed result, because profilers and tracers add overhead. Check per-process CPU (`top`, `pidstat`), a runtime profiler (`node --cpu-prof`, `py-spy`, `perf`), I/O wait, and syscall counts (`strace -c` on Linux), then map the hotspot to source. Watch the load generator or driver too: if the driver saturates first, you measured the driver. When a change did not move the number, the limiter explains why; find it before calling the change useless.
2. Was it tuned? Run every side the way production runs it: release builds, production flags and environment, batching and transaction settings, connection pools, realistic cache warmth, and the same versions and input data. If one side runs on defaults, you compared configurations rather than implementations. A limiter caused by a setting (a commit per row, a debug build, a missing index) means that side is untuned. Tune it and measure again before picking a winner. If you cannot tune it, do not pick a winner from that run. When the user is choosing what to adopt, narrowing the claim to the code as it ships today does not fix an untuned comparison, because the user adopts the option rather than today's default flag.
3. Did it break limits? Do the arithmetic. Compare bytes per second against disk and network bandwidth, operations per second times cost per operation against available cores, and time saved against the time the changed piece actually took. Removing a component that accounts for 10 percent of total runtime can make the run at most about 11 percent faster. A result past a physical or Amdahl limit measured something other than the intended work, such as a cache hit, a no-op, or a bug.
4. Did it error? Count failures and non-success responses, and verify that outputs are correct rather than merely present. Rejections are often fast, and timeouts or retries are slow. If the harness does not count errors or verify output correctness, add those checks (when authorized) or record the gap.
5. Does it reproduce? Run each side at least 5 times, alternating sides (`A, B, A, B, ...`) so warmup, lazy initialization, caches, and drift favor neither side. Report the median and the full range. A gap smaller than run-to-run variation is `no measurable difference`. When the result is close, run a rank-sum test or use the harness statistics rather than guessing from medians. Compare outputs byte for byte across supported formats, cold and warm, and compare normal exit statuses separately from reporting-only modes while keeping validation and error behavior intact. Make at least five of the alternating pairs warm, and also report absolute values, ratios and per-cell rejections, including tail latency where requested. Never substitute the fastest run. If standard deviation exceeds about 20% of the median, address noise first; treat a speedup that clears the noise but stays below about 1.05x as inconclusive by default, and even a larger gain must clear measured noise and the agreed target.
6. Does it matter? Next to any microbenchmark result, measure the end-to-end path a user waits on, with realistic data sizes and concurrency, and report the microbenchmark target as a share of the whole. A helper taking 1 percent of a request can speed up that request by at most 1 percent, however fast the helper gets.
7. Did it even happen? Confirm the intended work ran inside the timed region: the request reached the server, the rows were written, the bytes were read, and the code consumed the result. Lazy code (generators nobody iterates, promises nobody awaits, results a compiler or JIT discards as dead code) and silent timeouts produce clean timings for work that never executed.

This step is done when all seven checks have recorded run evidence or a named gap (or, for a `one-run ballpark`, one run plus checks 4 and 7 are recorded and the single run did not look wrong).

For a disposable measurement probe, change one mechanism at a time, compare serial and parallel execution or remove one unit of work without changing behavior, measure both stage and total at least three times per variant, and restore the exact pre-probe bytes even on failure. Proceed only with a measured cause and a plausible saving. Reject a local saving that leaves the total flat; keep the measurements, remove losing experiments, verify each retained change independently in its final build, and report remaining costs and unmatched conditions. Historical results under unknown load do not establish a speedup, and no temporary instrumentation or partial rebuild may remain. For a reverted change, read the original behavior and review findings, record each rejected alternative with the source location and invariant it broke, and stop before editing if a new critical or major correctness finding needs a user decision.

## Independent review of the claim

Dispatch the seven-check audit of a speedup or regression claim to a new read-only reviewer; keep a `one-run ballpark` estimate with the parent. Give the reviewer the artifact, rubric and sources only: the claim, harness, run captures and the referenced source paths. Strip author rationale and exclude author reasoning. Report `parent-turn: verified` or `unverified` separately from `host-instructions: excluded` or `leaked (<carrier>)`. Retry once with a new read-only reviewer when the first fails, times out, returns nothing, or receives biased context; if the retry fails or no reviewer can run, record `not run` and do not issue a verdict. Never self-review and never fork or resume an earlier reviewer. The reviewer reports the audit evidence and gaps; the parent assigns the final verdict and reports the result.

## Verdict rules

Assign exactly one verdict: `faster`, `slower`, `no measurable difference`, `supported` (for a single-side benchmark number or harness claim with no comparison), `one-run ballpark` (only when the user explicitly asked for a quick ballpark and checks 4 and 7 passed), or `inconclusive`.

Return `inconclusive` and name the exact gap whenever any of these hold:

- You claim a difference (`faster` or `slower`) outside a `one-run ballpark` without naming the limiter from profiling evidence.
- Any compared side ran untuned and could not be tuned.
- Question 3 broke a physical or Amdahl limit.
- Question 4 (errors and output correctness) or question 7 (work actually happened) failed or could not be verified.
- Host contention prevented fair measurement and interleaving was not possible.

## Stop conditions

- No claim, measurement script, or runnable benchmark command supplied: ask for the claim and command instead of inventing numbers from source code.
- Running the benchmark would hit production, a shared environment, or a paid service: stop without running and ask for a local or disposable target.
- Instrumenting the harness to count errors or verify work is outside authorization: leave the harness untouched, record the missing check, and return `inconclusive`.

## What you hand back

- Lead with the one verdict assigned under "Verdict rules".
- State the primary number with its unit, run count per side, median, range, and named limiter (for example: `p50 41 ms -> 33 ms, median of 7 alternating runs per side, range 32 to 35 ms after, limited by JSON parsing on one core`).
- Include the evidence for each checked question, any `one-run ballpark` or host-contention caveat, and every gap that caused or qualified the verdict.
- When drafting a pull request summary, keep the PR body to one primary number and put per-run tables, ranges, and profiler output in a separate notes file or linked artifact if requested.
