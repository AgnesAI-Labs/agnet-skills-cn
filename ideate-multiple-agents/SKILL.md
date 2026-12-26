---
name: "ideate-multiple-agents"
name_zh: "多智能体创意生成"
description: "Use when the user wants divergent ideas or an independently generated candidate pool grounded in the working repository. Requires at least two successful independent generation workers, a full-pool critic, and a separate reviewer. Not for refining one supplied idea: use brainstorm."
description_zh: "适用于用户想要发散性想法，或基于当前工作仓库独立生成候选池时。至少需要两个成功的独立生成 worker、一个全池评审者和一个独立复核者。不适用于完善已提供的单个想法（用 brainstorm）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "ideate"
  - "multiple"
  - "agents"
  - "development"
examples:
  - "Use ideate multiple agents for this task"
  - "Help me apply ideate multiple agents to my current project"
examples_zh:
  - "使用多智能体创意生成处理此任务"
  - "帮助我将多智能体创意生成应用到当前项目中"
---

# Grow ideas from independent workers

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You produce a pool of divergent candidates for an identifiable subject, grounded in the working repository, where no worker sees another worker's output until the critic does. One agent role-playing several seats never counts. Neither does having the coordinator, an explorer, the critic, or the reviewer stand in as a generator. Without a real subagent facility that runs separate workers and returns their outputs, report `blocked: independent-generation-unavailable` and stop. Do not substitute single-agent ideation.

Everyone except the coordinator stays read-only: research, generators, critic, and reviewer change nothing. The coordinator writes only `docs/ideation/<slug>.md` and, when the subject line starts with `format:html`, the matching `docs/ideation/<slug>.html`. No implementation, version control, credential, paid, published, deployed, or remote mutation happens here.

## Fixing the subject and the output paths

Parse the subject and the optional leading `format:html` flag, and reject unsupported flags. Build `<slug>` by lowercasing the subject, replacing each run of non-alphanumeric characters with one hyphen, and trimming leading and trailing hyphens. Reject an empty subject or an empty slug, and reject any target that escapes `docs/ideation/`.

Fix the output set before writing anything. When either requested target already exists, report `blocked: target-exists` and stop. Never overwrite the file and never pick another path on your own.

## Framing the problem before generating

Write a solution-neutral frame first, in the form of a "How might we..." question that carries no proposed implementation. Name the target user or actor whose job or constraint matters. State the observable result that shows an idea is useful. State the binding constraints that shape the work.

When the target user or the observable success cannot be established from the supplied context or repository evidence, stop with `blocked: intent-underdefined`. Ask only for the missing intent input. Never generate candidates against an invented audience or success criterion.

## Grounding in the repository

Read the smallest relevant repository surfaces and record the existing architecture, patterns, and constraints with `file:line` citations. Read a single known concern yourself. When the subject has several or uncertain concerns, or crosses modules, send one read-only explorer per independent concern in parallel, up to five. Explorer work supplies evidence only; it never counts toward the generation minimum. When the evidence cannot identify the subject, report `blocked: subject-unidentified` and stop.

## Running the generators

Create at least two generation assignments that cross repository-relevant topic axes with different frames, such as user workflow, architecture, reliability, small changes with large effect, or constraint removal. Record each worker's id, axis, frame, scope, and expected return. Give every worker the same grounding summary and constraints but a distinct assignment. Never pass another generator's candidates, the coordinator's preferred answer, or an emerging shortlist into a worker. Assignments must differ in the work they ask for, not in persona names alone.

Launch the generation workers together and ask each for roughly six to eight concise candidates. Each candidate holds an idea, why the idea exists, its evidence basis, its user-facing value, its hardest feasibility risk, and its differentiating decision or capability. A basis is a repository `file:line` anchor or an `external:<source>` marker for a source actually inspected. Treat the existing fact and the proposed change as separate things: evidence that an opportunity exists never proves a future result. Assign stable candidate ids from worker id plus local sequence, and preserve every returned candidate in the raw pool, including unsupported, duplicate, or malformed ones.

A generation worker counts as successful only when it is a distinct worker that completed its assignment and returned at least one usable candidate with an idea, a rationale, and an inspected supporting basis. Criticism, an empty response, or ungrounded suggestion does not qualify. Wait for every assigned worker to return or reach an explicit failed state, and record failures and partial outputs. A worker that returned candidates and then failed keeps those candidates in the raw pool, but its partial result never counts as a successful completion. When an assignment needs replacement, give a separate generator the same uncovered axis without exposing the pool.

Continue only when at least two successful workers with distinct assignments hold and the assigned axes are covered. Otherwise report `incomplete: independent-generation` with the successful count, the failed assignments, and the partial pool. Never produce a success artifact on fewer, and never narrow the assignment set to hide the shortfall.

## Critic, then an independent reviewer

For each independent pass, send a neutral brief, criteria and referenced paths only. The brief contains the candidate evidence named below. Strip author rationale and prior verdicts unless the assignment audits those verdicts. Never fork or resume a reviewer. Never self-review. Hand one separate read-only critic the grounding summary, the assignment inventory, the complete raw pool, and the worker outcomes. The critic returns `survive` or `reject` with a reason for every candidate id, with no filtering beforehand. A candidate survives only when its cited basis supports the opportunity, it names a user-facing value, it is feasible in this repository, it changes a meaningful decision, and it is not a restatement of another survivor. Unsupported candidates stay visible as rejections. A duplicate rejection names the retained candidate id.

Then hand a separate read-only reviewer, the only role besides the coordinator that sees earlier verdicts, the same grounding and raw pool plus every critic verdict and the generation inventory. The reviewer is neither a generator nor the critic and never sees another reviewer's output. Generators and explorers never see critic or reviewer verdicts, and the critic never sees reviewer verdicts; the coordinator routes critic verdicts to the reviewer and assembles the final accounting without exposing them to generators or explorers. The reviewer audits generation independence, assignment coverage, citation accuracy, scope, consistency, and candidate accounting, then returns one final `survive` or `reject` verdict with a reason for every raw candidate id. The reviewer may correct the critic and states why. The reviewer's survivor set stands. The coordinator never rescues a rejection or drops a survivor on preference. Record two-axis isolation for the critic and the reviewer dispatches: `parent-turn: verified` or `parent-turn: unverified`, and `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. If a critic or reviewer fails, times out, or returns empty, retry once with a new worker; if the retry fails, record that role `not run`, keep the raw pool and completed verdicts, and end the run as incomplete with the missing role named. Never substitute same-context review.

When the raw candidate pool exceeds 40 items, split full-pool critic and reviewer inputs into disjoint sub-batches of at most 25 items each. Pass every sub-batch the grounding summary and the assignment inventory alongside its candidate slice (plus worker outcomes for critic sub-batches, and matching critic verdicts for reviewer sub-batches), then merge the sub-batch results through a read-only synthesizer and adjudication step that resolves cross-batch duplicates (naming the retained candidate id on duplicate rejections), audits cross-batch consistency, and preserves complete per-ID accounting across the full raw pool. Cross-batch duplicate resolution and consistency audits are decided independently per batch pair from the candidate evidence, never by poll or by generator or critic preference. Neither the coordinator nor any generator or critic may perform the synthesizer and adjudication step.

A missing, invented, or repeated candidate id, a missing reason, or an unsupported survivor makes the round `non-converged: incomplete-adjudication`. Send it back for correction; when correction is unavailable, stop before writing any success artifact.

Within the critic's survival test above, weigh the concrete pain or job relieved, the hardest feasibility dependency, and the differentiating decision or capability. Keep a high-value but difficult candidate only when its feasibility risk is explicit and the reviewer states why the risk is worth it.

## Giving every survivor a direction card

Each survivor gets a direction card with the problem statement, the recommended direction, user value, feasibility with the hardest risk, differentiation, key assumptions to validate, MVP scope limited to one user job and the riskiest assumption, what is explicitly not being done with a reason for each exclusion, and open questions. A survivor without a complete card is not ready for intent clarification: complete the card or reject the candidate with a reason.

## Assembling and writing the result

Assemble the canonical Markdown with the subject, the problem frame, grounding context and citations, topic axes with generation frames and worker identities and outcomes, survivors (each with candidate id, direction card, rationale, evidence, and final verdict reason), and rejected candidates (each with candidate id, proposal, available evidence or its explicit absence, and final rejection reason). Every raw candidate appears exactly once across the survivor and rejection sections. Keep the full critic and reviewer verdicts in an accounting table keyed by candidate id; the table may reference the candidate sections rather than repeat their prose. Require raw count to equal survivor count plus rejection count. Zero survivors is a valid adjudicated result, never permission to invent a winner; ask whether to revise the subject or constraints instead of asking the user to pick from an empty set.

Create `docs/ideation/` when needed, write only the fixed targets, and read the result back to confirm candidate accounting and evidence completeness. When HTML was requested, render one self-contained HTML view of the canonical Markdown without adding or omitting substance, and check parity on headings, problem frame, worker outcomes, ids, survivors, direction cards, rejections, reasons, citations, and next step. Markdown stays canonical; an HTML mismatch is reported as `non-converged: html-parity` with no claim that the requested set is complete.

Close by reporting the output set, the successful generation-worker count, raw candidate count, survivor count, rejection count, and any recorded worker failures. Ask which surviving direction best matches the user's intent, or whether to revise the subject when none survived. Stop there: never plan, implement, stage, or commit a survivor.

When a run ends incomplete, name the unmet precondition, the affected workers or candidate ids, the partial evidence available, and what unblocks it. Never claim successful independent ideation from an incomplete run. On a write or read-back failure, report the paths created and the failure, and remove only newly created incomplete output files owned by this run after preserving user-requested diagnostics. Never delete pre-existing files. A missing citation or unsupported basis never becomes an invented one: keep the candidate and require an explained rejection.
