---
name: "triage-security-finding"
name_zh: "安全发现分诊"
description: "Use when one concrete security finding with a source anchor needs a verdict before PoC work, or when a vulnerability report, CVE, bug-bounty submission, or scanner alert needs pre-verification triage. Not for projecting batches of findings onto a graph: use project-findings-onto-graph."
description_zh: "适用于单个带源码锚点的具体安全发现在 PoC 前需要结论，或漏洞报告、CVE、赏金提交、扫描告警需要预验证分诊时。不适用于把批量发现投射到图上（用 project-findings-onto-graph）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "triage"
  - "security"
  - "finding"
  - "development"
examples:
  - "Use triage security finding for this task"
  - "Help me apply triage security finding to my current project"
examples_zh:
  - "使用安全发现分诊处理此任务"
  - "帮助我将安全发现分诊应用到当前项目中"
---

# Triage a security finding

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Triage one finding at a time before deep verification or PoC work. Two paths cover the intake: source-anchored triage writes only a local single-candidate evidence packet (with optional graph annotations on the target, reversible by deleting the packet and removing annotations), and report/brocard triage runs read-only in chat over a CVE, bug-bounty submission, or unanchored alert. Neither path mutates anything remote.

Load `references/brocard-triage.md` when triaging a vulnerability report, CVE, bug-bounty submission, or unanchored scanner alert before deep verification; stay on the source-anchored path below when a finding resolves to a file and line range in the working tree.

## Isolated triage pass

Run the source-anchored triage assessment in a new read-only reviewer pass, before the verdict or evidence packet is written; the report/brocard path likewise runs in a new read-only reviewer pass following `references/brocard-triage.md`. Never fork or resume an earlier reviewer and never self-review. Give the reviewer the artifact, rubric and sources only: on the source-anchored path a neutral brief holding the bindable source anchor, the source paths, the triage rubric, and any graph evidence, with the reporter's narrative account, attribution, and claimed impact withheld; strip author rationale and any claimed impact or severity. Report `parent-turn: verified` or `parent-turn: unverified` separately from `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. The reviewer returns the evidence packet and proposed verdict; the parent writes the packet only after confirming the reporter's account and claimed impact never entered the brief. If the reviewer fails, times out, or returns nothing, retry once with a new read-only worker; if the retry fails or no worker can run, record `not run` and emit `Blocked` with the missing reviewer named, instead of any Promote or Deprioritize verdict.

## Source-anchored triage

You are done when exactly one verdict (`Promote`, `Needs manual review`, `Deprioritize`, or `Blocked`) goes out with its binding, reachability, boundaries, blast radius, manual review targets, and limitations. Every field is derived from the anchored source and graph evidence only: the reporter's narrative account, attribution, and claimed impact are withheld and never enter the evidence packet or verdict.

### What you hand it

- Required: one finding with a bindable source anchor (SARIF result, reviewer annotation, suspicious function name, or report excerpt resolving to a file and line range in the working tree).
- Optional: existing graph annotations on the target function or file, and graph evidence from prior runs.

### Refusals that protect the verdict

- Never triage more than one finding per invocation.
- Never guess or widen the search when the anchor will not resolve; emit `Blocked`.
- Never pick one anchor from several candidates without human input; emit `Blocked`.
- Never promote a finding beyond its source status.
- Never carry the reporter's account or claimed impact into a triage brief, reachability call, blast-radius estimate, or verdict; derive each from the source.

### How the triage runs

1. Normalize the input. Pull the source anchor (file path, line range, function name) from the finding. When the anchor will not resolve to a concrete location in the working tree, emit `Blocked` with reason `unresolvable-anchor` and stop.
2. Bound the scope. Identify the single function, method, or code block holding the anchor. Expand past it only when the finding itself references cross-boundary behavior such as taint flow or a call chain.
3. Collect binding evidence. Read the anchored source and record the exact code, the function signature, the containing module or class, and any direct callers or callees visible in the same file.
4. Assess reachability. Decide whether external input (public API, request handler, CLI entry, exported function) reaches the anchored code, and record the path; otherwise mark it `internal-only`.
5. Identify boundaries. List the trust boundaries the finding touches (input validation, authentication, authorization, serialization, file I/O, network I/O, privilege transitions) and record whether the finding's path crosses each one.
6. Estimate blast radius. Classify it as `function`, `module`, `service`, or `system` by the scope of code affected if the finding confirms, and record why.
7. Identify manual review targets. List every code path, configuration, or dependency needing human judgment, each with the exact question the reviewer must answer.
8. Record limitations. List the assumptions, unread code, unobserved dynamic behavior, and untraced dependencies that bound the verdict.
9. Emit the verdict. Choose exactly one: `Promote` for strong binding, clear reachability, defined boundaries, and a plausible attack surface (proceed to PoC work); `Needs manual review` where partial evidence needs a human ruling on one or more review targets first; `Deprioritize` for weak binding, unreachable code, or negligible blast radius (record the reasoning and stop); `Blocked` where unresolvable anchors, missing context, or analysis limits prevent triage (record the blocker and stop).

### When something gives

- Unresolvable anchor: emit `Blocked` with reason `unresolvable-anchor`. Do not guess or widen the search.
- Ambiguous finding: emit `Blocked` with reason `ambiguous-anchor` and list all candidates. Do not choose one without human input.
- Missing evidence: record the gap under limitations. When the gap prevents a verdict, emit `Blocked` with reason `insufficient-evidence`.
- Partial result: when interrupted after the binding-evidence step, emit what was collected with verdict `Needs manual review` and reason `incomplete-analysis`.

The evidence packet reads in this order: verdict, binding (source anchor, file, line range, function), reachability, boundaries, blast radius, review targets, limitations. Include the reviewer isolation fields (`parent-turn`, `host-instructions`) and any `not run` record in the packet.
