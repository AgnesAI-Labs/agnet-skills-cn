# Host materialization

Reference for `fan-out` phased workflow waves. Dispatch through the native subagent capability of the active host. Do not decide from a host name, a packaging manifest or a default assumption.

## Scope

The rule covers Claude Code, Codex, Gemini CLI, OMP, Cursor, Antigravity CLI (`agy`), Devin, Grok Build and Kimi Code. Gemini CLI and Antigravity CLI (`agy`) are distinct hosts: verify the active one and never carry a capability observation from one to the other.

Support here means native host subagent capability. Plugin packaging and installation do not establish it, and Hermes Agent is outside this rule. No installer is part of it.

## Capability test

A host passes only when the parent can use a native worker facility to meet all four conditions at the time of dispatch:

- Start a new worker with no inherited turns from the parent conversation.
- Bound the worker's input to its scoped assignment: the brief, named input paths and result path.
- Hold an assessment worker read-only, and restrict a write lane to its named writable paths.
- Collect the worker's result separately from the parent result.

Use the active host's own native subagent interface; this reference assumes no host-specific syntax. Inspect the launch settings the host actually exposes before dispatch. Do not trust a setting name or default value. Check every instruction the host supplies to the worker as well.

A separate checkout, a model switch or an inline persona does not create a worker and cannot provide this isolation. Never substitute an external service or another host.

## Verify isolation

Report the two isolation axes separately after launch, including on failure:

- `parent-turn: verified` when the worker started without inherited parent turns, otherwise `parent-turn: unverified`.
- `host-instructions: excluded` when no host-supplied instructions reached the worker, otherwise `host-instructions: leaked (<carrier>)`.

Carrier-injected `AGENTS.md` or `CLAUDE.md` counts as leaked when the host cannot exclude it. Accept only verified turn separation and neutral inherited instructions. A preferred answer, earlier verdict, author rationale or unknown influence invalidates the pass.

## Review handoff

Run a final integration review, and any other judgment pass that requires isolation, with a new read-only reviewer: a separate read-only worker started on the active host. Never fork or resume an earlier worker or reuse one between passes. Give the reviewer the artifact, rubric and sources only (a neutral brief, criteria and referenced paths only); exclude author reasoning, earlier verdicts and preferred answers unless the assignment audits a verdict. Never self-review, and do not substitute same-context review for a failed worker. The reviewer's result records `parent-turn: verified` or `parent-turn: unverified` and `host-instructions: excluded` or `host-instructions: leaked (<carrier>)` separately.

Retry once with a new worker and the same neutral task when the reviewer fails, times out, returns nothing or receives biased context. If the retry fails or no worker can run, record `not run`, keep partial results and block only the decisions that depend on the pass; do not report zero findings.

## Execution and fallback

- If workers cannot start children on the host, the parent starts those workers directly.
- Run workers in sequence only when concurrency is optional for the wave, and give each worker a separate context. A wave that requires concurrent lanes fails the test when the host offers no concurrent worker capability.
- If a required capability is missing or cannot be observed, report the dispatch or judgment as `not run` and block only dependent work.
- Report execution only for the host and revision actually exercised. Do not claim that a host ran a wave when it was not tested.
