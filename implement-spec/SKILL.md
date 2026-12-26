---
name: "implement-spec"
name_zh: "按规格实施"
description: "Use when a ticket DAG from a complete specification needs parallel execution into a verified integration branch, with an optional green draft pull request or merge request when the initial request explicitly asks for publication. Not for a settled ticket with no spec and not for ticket decomposition."
description_zh: "适用于完整规格产出的工单 DAG 需要并行执行并汇入已验证的集成分支，且仅在初始请求明确要求发布时产出通过的 draft PR/MR。不适用于没有规格的已定工单，也不适用于工单拆分。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "implement"
  - "spec"
  - "development"
examples:
  - "Use implement spec for this task"
  - "Help me apply implement spec to my current project"
examples_zh:
  - "使用按规格实施处理此任务"
  - "帮助我将按规格实施应用到当前项目中"
---

# Implement spec

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You take a complete specification with a finite ticket DAG and execute it into a verified integration branch using parallel workers in isolated worktrees. The default terminal state is local-only: a verified branch with passing checks and a clear review. Publication as a green draft pull request or merge request happens only when the initial request explicitly asks for it with an exact destination.

This skill runs only on explicit human invocation. Load `references/routine-writes.md` once before any requested publication, follow the initial request's exact destination, and publish then without a second approval prompt; on drift discard the stale payload, rebind and reverify in scope, reading back an ambiguous result before any retry; cleanup deletions and any new credential use still need explicit approval bound to the exact target and consequence; every other write is reversible local work with version control as the rollback.

If a requested draft PR or MR merges with acceptance criteria still unmet, apply `After a merge` in `references/routine-writes.md`. Automatically carry verified residuals to one follow-up, preserving the requested draft state. A local handoff publishes nothing.

## What you need before starting

The complete specification; a finite ticket DAG with stable identifiers, dependencies, acceptance criteria, and owned file scopes; named TDD seams per ticket; the repository and integration base; the required check commands; and the review-clear criterion.

Publication inputs apply only when the human requests publication: the remote repository, target branch, and draft pull-request destination, or for GitLab the target project (`GROUP/PROJECT`), source and target branches, host, and draft merge-request destination, plus cleanup approval, obtained at the cleanup phase. Pick GitHub or GitLab from the verified request URL or repository remote; an ambiguous destination blocks publication, never the local implementation path. Use only already-configured credentials for a requested publication; if new credentials are needed, stop and ask before using them. The local path is complete on its own and needs no tracker, no remote, no credentials, and no cloud service.

Optional extras: ticket-specific verification commands, a pull-request or merge-request title or body, and an outside-repo path for exploration notes (default `<repo-parent>/spec-notes-<slug>/`).

## Validate first, without touching anything

Confirm every ticket traces to the specification, carries measurable acceptance criteria and a unique owned file scope, names its TDD seams, and references only existing ticket identifiers. Reject cycles, missing dependencies, overlapping ownership, and an unclean or wrong repository, all without mutation. Validate the publication destination only when publication is requested. If validation fails, make no mutation and stop as `invalid-input`.

Then record the bounded execution set, the integration base, the initial ready frontier (tickets whose dependencies are all complete), the required checks, the review-clear criterion, the publication scope (local-only by default), and the cleanup targets. Add no work outside this set and invent no missing evidence.

## Set up the branch and brief the workers

Create the integration branch from the base. Give every worker only what its ticket needs: the ticket itself, the exact specification sections and repository paths, its acceptance criteria, dependencies, owned files, named seams, and verification command. Pass results by artifact paths or commit identifiers plus context pointers to the spec, tickets, research notes, and prior commits; never duplicate unrelated context into worker packets.

When tickets need codebase or external research, run one exploration subagent first. It saves markdown notes in the outside-repo notes path, never inside the repository, so implementers share findings without polluting the tree.

## Execute the frontier in parallel

Each implementer works in its own worktree on its own branch: confirm the worktree is based on the integration branch tip and reset onto it when drifted, write the failing behavioral test first at each named seam, implement only its owned files, run its ticket verification, merge the integration branch tip into its own branch before reporting, and return the commit identifier, changed paths, verification result, and any blocker. A ticket without a passing acceptance proof stays incomplete.

Merge completed ticket commits onto the integration branch in dependency order with a merger pass. Resolve a conflict only when the specification and ownership make the intended result unambiguous; otherwise stop the affected path as blocked and preserve both commits plus the integration branch at the last verified state. After each integration, mark the ticket complete and release newly ready tickets. Keep going until every ticket is integrated or no incomplete ticket is ready; when the frontier is empty while tickets remain, return `blocked` with the unmet dependency or failed-ticket evidence. Never bypass the DAG, and preserve failed ticket worktrees with their commit evidence while blocking dependents.

## Check, review, and correct to green

Run all required checks on the integrated branch: the TDD cadence evidence (failing-first seam tests) and the required check commands. When the destination is a GitLab MR, the pipeline used as proof must match the MR head SHA; a missing, skipped, or unrelated successful pipeline is not proof, and a head change invalidates prior check evidence.

Review the integrated change against the specification, acceptance criteria, ownership boundaries, and repository safety only through an isolated reviewer pass on each integrated revision. Start a new read-only reviewer for the revision (never the implementers or mergers, and never fork or resume a reviewer or reuse one across revisions). Never self-review. Give it the artifact, rubric and sources only: the integrated diff at the pinned revision, the specification and acceptance criteria, the ownership boundaries, and the objective check outputs; strip author rationale, implementer narrative, and earlier review conclusions. Report `parent-turn: verified` or `parent-turn: unverified` separately from `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. Only that reviewer's verdict establishes review-clear on the revision. If the reviewer fails, times out, or returns nothing, retry once with a new read-only worker; if the retry fails or no worker can run, record `not run` and stop that path as `review-blocked`.

Turn each actionable finding into a bounded correction on the owning ticket branch, verify it, and reintegrate it; the new integrated revision then gets its own reviewer pass before review-clear is claimed. Continue while each correction shows verified progress against a distinct finding. Stop as `non-converged` when a finding repeats without progress, results oscillate, checks are unavailable, or correction would widen the bounded scope. Never apply a fixed cycle count as the stopping rule, and never widen scope to unrelated code.

## Publish when requested, then clean up only with approval

Local-only is the default: stop with the verified integration branch, report its name, head commit, checks, review-clear evidence with the reviewer isolation fields (`parent-turn`, `host-instructions`) and any `not run` record, and never touch a remote.

For GitHub publication: verify locally the integration branch, commits, remote, target branch, and draft pull-request title and body, with the head ref verified non-main, non-default, and unprotected; publish with already-configured credentials, then verify the remote pull request points to the reviewed commit and reports the required checks. For GitLab MR publication: verify locally the source project and branch, target project and branch, host, title, body file, and draft state, with the head ref verified non-main, non-default, and unprotected where applicable; no MR creation command has a general dry-run, so this verification is computed locally and nothing is submitted until it passes. When it passes, create with body-file and non-interactive flags (`glab mr create --repo <target GROUP/PROJECT> --head <source GROUP/PROJECT> --source-branch <branch> --target-branch <branch> --title <title> --description-file <body-file> --draft -y`), then verify by read-back that the MR IID exists with `state` opened, `draft` true, and `sha` equal to the reviewed integration head commit, plus `detailed_merge_status`, `blocking_discussions_resolved`, approval state, and a head pipeline matching the MR SHA with required checks green (GitLab check evidence via the bundled helper `python3 "<path-to-skill>/scripts/inspect_mr_checks.py" --host <host> --project <GROUP/PROJECT> --mr <iid> --json`). Fork MRs bind source and target projects separately. A failed or blocked publication (unverified destination, main/default/protected ref, or ambiguous target) stops as `publication-failed` with the local branch preserved; a declined still-required ask (new credentials or a consequential ambiguity) stops as `publication-declined` with the local-complete result standing.

Preview the exact temporary worktrees and branches eligible for cleanup. After explicit human approval, remove only those whose commits are reachable from the verified integration branch. Preserve any target holding unintegrated or uncommitted work and report it; if anything is uncertain, stop as `cleanup-blocked` with every uncertain target preserved.

## One approved feature instead of a DAG

When the specification is a single approved feature described by a product spec and a tech spec (for example `PRODUCT.md` and `TECH.md`), the DAG holds exactly one ticket. Run the same flow with that single ticket: validate it traces to both specs, execute it in one worktree, and integrate. Two extra rules apply only here: when implementation reveals that intended behavior or design should change, update the checked-in spec in the same change (product spec for user-facing behavior and success criteria, tech spec for architecture and validation strategy), keeping staged spec updates, code, and tests together so specs and code never diverge. When either spec file is absent, stop and report the missing file before writing code. The draft pull request or merge request still follows the publication rule above: local integration is the default terminal state.

## Closing the run: work, review loop, simplify

Complete this skill's own implementation path before any closing pass. Then run its native gate (required checks plus review-clear on the integrated branch) to green under the correction and stop rules above. Finally simplify offensively: re-derive the general case from contracts, delete old structure with no shims, aliases, or flags, collapse special cases, migrate every caller in the same change, one concern per atomic commit. Stay inside this skill's authority (the bounded execution set and each ticket's owned file scope), ask first before removing any live consumer surface, run the native gate after each increment and revert the increment on red, and close with a compression pass over dead branches, duplicated logic, and one-use wrappers with behavior preserved and the gate green.

## What you return

On success: the ticket-to-commit ledger, the empty frontier, the integrated branch name and commit identifier, passing check evidence, review-clear evidence, the cleanup result, and either the draft pull-request or merge-request URL and head commit (publication requested and verified) or the local-complete statement (no remote touched). On failure, exactly one terminal classification (`invalid-input`, `blocked`, `ticket-failed`, `integration-conflict`, `check-failed`, `review-blocked`, `non-converged`, `publication-declined`, `publication-failed`, or `cleanup-blocked`) with the partial-result ledger (completed tickets, remaining frontier, commits, checks, findings, publication scope and remote state, retained worktrees) and the next human-resolvable blocker. Never discard unintegrated work, swallow an error, or claim done while findings or tickets remain open.
