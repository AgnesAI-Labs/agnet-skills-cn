---
name: "tests-advanced"
name_zh: "进阶测试方法"
description: "Use when a test needs metamorphic relations, a differential comparison, seeded simulation, TLA+ or Alloy modeling, a reusable formal check, open-loop load, real fault injection, exploratory testing, a quick critical-path check, one-off CLI reproduction or profiling, or repeated LLM evals. Not for full user journeys: use e2e. Not for browser or Electron UI: use browser-testing. Not for native desktop windows: use gui-testing. Not for repeatable terminal tests: use tui-testing."
description_zh: "适用于测试需要蜕变关系、差分对比、带种子模拟、TLA+ 或 Alloy 建模、可复用形式化检查、开环负载、真实故障注入、探索式测试、快速关键路径检查、一次性 CLI 复现或性能分析，或重复 LLM 评测时。不适用于完整用户旅程（用 e2e）、浏览器/Electron UI（用 browser-testing）、原生桌面窗口（用 gui-testing）或可重复终端测试（用 tui-testing）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "tests"
  - "advanced"
  - "development"
examples:
  - "Use tests advanced for this task"
  - "Help me apply tests advanced to my current project"
examples_zh:
  - "使用进阶测试方法处理此任务"
  - "帮助我将进阶测试方法应用到当前项目中"
---

# Advanced testing

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Name the behavior, the fault the check should catch and the evidence that would settle it. Choose by that evidence, not by the language or the executable. For each requested case, load only the matching procedure. A CLI that starts a service does not make a load test a CLI reproduction.

## Choose the check

| What the check must establish | Procedure |
|---|---|
| A pure transformation, parser or ranking has no practical expected value, but its outputs on related inputs must obey a rule | [Metamorphic relations](references/metamorphic-testing.md) |
| A parser, port, build or other implementation must match a pinned reference on the same corpus | [Differential comparison](references/differential-testing.md) |
| Real stateful or concurrent code must preserve invariants under repeatable schedules and faults drawn from one seed | [Deterministic simulation](references/simulation-testing.md) |
| A protocol or design needs a bounded TLA+, Quint or Alloy model, or a TLC or Apalache trace needs interpretation | [Model checking](references/writing-tla-plus-specs.md) |
| One property of existing code needs a reusable project-local verification skill, or its check needs upkeep | [Formal verification](references/formal-verification-skill.md) |
| A running service must meet latency and error targets at a given arrival rate, ramp, spike or soak | [Open-loop load](references/load-testing.md) |
| A disposable system must keep or recover a measurable steady state under a real fault | [Fault injection](references/chaos-testing.md) |
| A charter calls for unscripted exploration and reproduced findings, not a scripted journey | [Exploratory session](references/exploratory-testing.md) |
| A change needs a quick check of the real critical path with shortcuts to setup and an explicit list of skips | [Light journey](references/e2e-light.md) |
| A single CLI run needs a reproduction transcript, a check of the observed output or a profile, even if the command is interactive | [One-off CLI reproduction](references/control-cli.md) |
| A nondeterministic model feature, prompt, skill or tool-using agent needs graded tasks and repeated trials | [Agent evals](references/agent-evals.md) |

For a direct property or example use `tests-practices`. For random parser inputs use `fuzzing`. Use `validation-first-driven` to decide whether to model a workflow and `proof-driven` to prove a single change. For durable journeys across services use `e2e`. Evidence about one browser page or Electron belongs to `browser-testing`, a native window to `gui-testing`, and repeatable PTY input, resize or paint to `tui-testing`.

CLI design belongs to `cli-for-agents`, model-wide skill retuning to `model-retuning` and past session analysis to `retro`. A project smoke target needs the user's invocation of `run-smoke-tests`. Report defects and bottlenecks. Repairs belong to `grill-core` and performance changes to `optimize` under a separate request.

## Independent assessment

Start a new read-only reviewer for each of these decisions. The parent runs the experiments and owns changes. The procedure describes the same handoff, not a second vote.

| Decision | Allowed evidence and task |
|---|---|
| Before model trials | Audit the task set, graders and rubric against the requirements and example cases, without author commentary. Identify missing cases and wrong outcomes a grader would accept. |
| Before generating related inputs | Derive relations from the requirements, input domain and public contract alone. Withhold the implementation, observed outputs and proposed relations. |
| After minimizing a difference | Classify the minimized input and paired observations against the comparison contract, specification and documented exceptions. Do not suggest which side is right. |
| Before changing a failed formal check or blaming the code | Compare the property, bounds and counterexample with the current source, covered changes and contract. Distinguish an implementation defect from an obsolete check. |

Send the artifact, rubric and sources only, limited to the row above. Strip author rationale, preferred answers, discussion and prior verdicts. Include a verdict only when the task is to audit it. Never fork or resume a conversation. Never self-review. Obtain separate authorization for external sends.

Check the launch settings and inherited instructions. Report `parent-turn: verified` or `parent-turn: unverified` separately from `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. Accept only verified turn separation and at most neutral conventions. If dispatch fails, times out, returns nothing or lacks verified isolation, retry once with a new reviewer and the same neutral input. Treat biased or unknown instructions as failed isolation. If the retry fails or no reviewer is available, record `not run`, retain partial evidence and block the dependent decision. Never retry a disagreement or count missing coverage as a pass.

## Run and report

Before acting, record the selected procedure's scope, limits, cleanup and stopping conditions. Keep stricter project and caller constraints. Do not transfer permissions or unused budget from one procedure to another. Use only authorized local or disposable targets. Run untrusted code only in a sandbox with no credentials or network access.

Return each procedure's result, evidence, budget used and gaps against the requested cases. Name any case that could not run and why. A missing case leaves coverage incomplete even if every completed check passed.
