---
name: "security-finding-verification"
name_zh: "安全发现验证"
description: "Use when a named security allegation needs a true-positive or false-positive verdict. Not for discovering bugs: use security-review. Not for adding controls."
description_zh: "适用于某个具名安全指控需要给出真阳性或假阳性结论时。不适用于发现缺陷（用 security-review）或添加控制措施。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "security"
  - "finding"
  - "verification"
  - "development"
examples:
  - "Use security finding verification for this task"
  - "Help me apply security finding verification to my current project"
examples_zh:
  - "使用安全发现验证处理此任务"
  - "帮助我将安全发现验证应用到当前项目中"
---

# Security finding verification

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You test one named allegation and return a verdict with evidence. Each supplied finding gets an independent trace, tested or proved at the right depth and challenged before you label it. This skill produces chat output only and makes no file mutation, so rollback does not apply. No remote mutation.

This skill does not discover new vulnerabilities in a change set (use security review) and does not add security controls during construction.

## What to take in

* Required: the finding claim (vulnerability type, affected component, and any asset or call site description) and the relevant source code or artifact under evaluation.
* Optional: the existing threat model for the affected component. Prior triage notes and any reported severity or impact rating are withheld from verification: record the independent verdict first, and compare against them only afterward.

## Isolated verification

Run the verification in a new read-only reviewer pass. Start the reviewer fresh (never fork or resume an earlier reviewer) and never self-review. Give it the artifact, rubric and sources only: a neutral brief restating the allegation's type, affected component, and attacker position, the affected source paths, the threat model, and the class-check rubric; strip author rationale, prior triage notes, a reporter's severity rating, and any earlier impact claim. Report `parent-turn: verified` or `parent-turn: unverified` separately from `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. The reviewer returns the trace, check results, gates, and proposed verdict; the parent records the verdict with its isolation fields only after confirming the reviewer saw none of the withheld prior triage. If the reviewer fails, times out, or returns nothing, retry once with a new read-only worker; if the retry fails or no worker can run, record `not run` and return no verdict for that finding.

## Restate the finding

Summarize the alleged vulnerability: type, affected component, and attacker position from the supplied claim. State whether the finding sits in scope. Do not carry a reporter's severity rating, impact claim, or prior triage verdict into the restatement.

## Build the threat model

Record attacker position, required capabilities, and the complete attack path from entry point to asset.

## Trace the data flow

Locate the source entry, list each intermediate step, find the sink, and confirm each step by reading the code. Mark any step you cannot confirm as `unresolved`. A verdict waits on unresolved steps.

## Run class specific checks

Apply the OWASP Top 10 and relevant CWE checks for the alleged class. Record pass or fail for each check. Compare the observation with known false positive shapes for that class, and record the exact shape and whether it applies.

Class checks by vulnerability type:

* Injection (SQL, command, XSS, LDAP, XML, Xpath, SMTP header, OS command): confirm unsanitized user controlled input reaches a sensitive sink without context appropriate escaping or validation.
* Path traversal: confirm user controlled input reaches a filesystem operation without path sanitization or canonicalization.
* Authentication or authorization bypass: confirm a protection mechanism is absent or bypassed at the named call site.
* Sensitive data exposure: confirm secrets, keys, tokens, or credentials appear in plaintext in source code, logs, or network payloads.
* Cryptographic failure: confirm weak, broken, or misused crypto primitives at the named call site.
* Insecure design: confirm a missing architectural guard such as rate limiting, CSRF tokens, or session invalidation.
* Security misconfiguration: confirm a default, outdated, or permissive configuration at the named component.
* Integrity failure: confirm code or data is used without a cryptographic integrity check.
* Logging and monitoring failure: confirm an attack sequence reaches the named step without triggering an observable log event.
* Any other class: define the relevant check explicitly before running it.

## Assess exploitability

Decide three things: (a) the finding is reachable from the named attacker position, (b) it suffices to cause harm under the threat model, (c) it reproduces in the available environment. When all three hold and a demonstration is safe, construct a proof of concept. When demonstration is unsafe or reproduction fails, give structured reasoning instead of a live exploit.

## Hold the gates

At each step, check that the evidence supports the next step. Stop at the first gate that fails and report the specific gap. Never proceed past a gate on an unverified assumption.

## Issue the verdict

For each finding state `true positive` when the data flow is confirmed, class checks fail as described, and exploitability is established. State `false positive` when the data flow is broken, the pattern matches a known false positive shape, the class checks pass, or sufficient evidence shows the finding is not exploitable. Include the full trace, threat model, check results, and the adversarial challenge with its response. A true positive also carries the severity and exploitability rating the verifier derives from the threat model (never a reporter-supplied severity) and recommended remediation.

## When evidence runs short

* Claim too thin: stop and return `inconclusive` with the specific missing element.
* Source code missing: stop and return `inconclusive, source code not available` for the affected component.
* Data flow step unconfirmed: mark it `unresolved` and return `inconclusive, unresolved data flow step`. The verdict waits.
* Class mismatch: return `out of scope, vulnerability class does not match the supplied finding`.
* Gate failure: stop, name the gate, and report the specific gap.
* Partial results: when several findings arrive together and some cannot resolve, issue verdicts only for findings with complete evidence and name the inconclusive ones explicitly.

## What you hand back

A structured verdict in chat for each finding: classification (`true positive` or `false positive`), the complete source to sink trace, class specific check results, threat model, exploitability assessment and proof of concept when built, adversarial challenge with response, and for true positives the severity, exploitability rating, and remediation steps. Include the reviewer isolation fields (`parent-turn`, `host-instructions`) and any `not run` record.
