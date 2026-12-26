---
name: "docs-update"
name_zh: "文档同步更新"
description: "Use when documentation has drifted from code changes and the user asks to synchronize it. Delivers the fixes as local commits or, when reviewable PR delivery is requested, as a reviewable PR. Not for ADRs, architectural rationale, or writing an isolated document (use docs-writing)."
description_zh: "适用于文档因代码变更而过期，用户要求同步时。以本地提交交付修复，若要求可评审的 PR 交付则创建 PR。不适用于 ADR、架构决策依据或撰写独立文档（用 docs-writing）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: productivity
category_name: "Office Productivity"
category_name_zh: "办公效率"
tags:
  - "docs"
  - "update"
  - "productivity"
examples:
  - "Use docs update for this task"
  - "Help me apply docs update to my current project"
examples_zh:
  - "使用文档同步更新处理此任务"
  - "帮助我将文档同步更新应用到当前项目中"
---

# Docs update

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Bring documentation back in line with a bounded set of code changes, then deliver the result as local commits or as a reviewable PR. To write a single new document, use `docs-writing`. For a read-only report on how far plans and docs have drifted from code, use `drift-detect`. ADRs and architectural rationale are out of scope.

## Delivery modes and safety

Default to local commit. Only a request for reviewable PR delivery selects publication:

| Mode | Remote effect |
|------|---------------|
| Local commit | None. Commits stay local; never push, publish, or open or update a PR or MR. |
| Reviewable PR | Push to the verified feature branch and open a PR when the initial request selects this mode. |

Keep work local unless PR delivery is requested. Use version control for rollback.

In reviewable PR mode, if the original merged, apply `After a merge` in `references/routine-writes.md`. Check the latest target documentation and automatically publish or reuse a follow-up only for remaining verified drift.

Documentation commits always go on a feature branch. In local commit mode on the base branch, stop before any change and name the feature branch to create, even if repo policy would allow a base-branch commit.

## Inputs

- Delivery mode: `local commit` or `reviewable PR`.
- Change set: the commit or time range the user gives; otherwise the commits ahead of the base branch; otherwise the last 24 hours.
- Repositories: the source repo and, when docs live separately, the documentation repo and its remote.
- Documentation: everything discovered in the project, including README, ARCHITECTURE, CONTRIBUTING, AGENTS.md, CLAUDE.md, CHANGELOG, VERSION, and TODOS when present.

Resolve the base branch, current branch, and change set. In PR mode, also identify the documentation repo's remote, base branch, and proposed head branch, without creating or pushing anything yet.

## Filter the change set

Read every commit and its diff. Keep user-facing changes: features, API changes, changed behavior, removals, configuration, commands, flags, endpoints, environment variables, and feature flags. Exclude refactors, test-only changes, typo fixes, and performance or infrastructure work with no user impact. When significance is doubtful, keep the commit. Record why each commit was kept or excluded.

If nothing user-facing remains, report the excluded commits and stop without a commit or PR.

## Learn the docs and their style

Discover the documentation, skipping dependency, VCS, and build directories. Detect the platform (Mintlify, Docusaurus, GitBook, Fumadocs, or plain Markdown when no signal exists) from config and structure. Read the project style guide and a few representative files to capture voice, terminology, heading structure, frontmatter, components, and code-example conventions.

## Map changes to coverage

For each changed public surface in the kept diffs, map where it is covered across the Diataxis types (reference, how-to, tutorial, explanation). Mark surfaces with no coverage or reference-only coverage. Check maintained diagrams (ASCII, Mermaid, others) for renamed, moved, split, or removed entities and edges.

For each changed public surface, trace its owner (the entry point, parser, or config that defines it), the producer of each example showing it (source file, test, or command that produced the output), and stale callers still using the old name or form in other documents; bind each checked example to that producer, the revision it was checked at, and the actual result, run folded setup lines as part of the check, and mark an example that cannot be checked as unverified, never verified; a removed symbol or stale example is never license to invent its replacement, so when the diff shows no replacement, flag the stale claim and ask, deleting it only if the approved choice is deletion, without coining a new API, flag, or value.

Tie each gap or drift item to a specific doc change.

## Separate current truth, floors, and history

Classify each claim before editing it as current truth (describes the kept change set and is updated to match it), a compatibility floor (minimum supported version, retained deprecated option, or supported platform range, changed only when the floor itself changes in the diff), or a historical claim (past release note or dated decision, left as history); never update a floor or a historical claim to match current behavior, and never cite a historical claim as current truth.

## Audit and classify edits

Check each document against the kept diffs: setup, examples, troubleshooting, commands, project structure, workflows, component descriptions, cross-references, and navigation. Sort every needed edit:

| Class | Covers | Handling |
|-------|--------|----------|
| Auto | A bounded factual correction proved by the diff: a path, count, table row, command, flag, structure tree, or stale link | Apply directly |
| Ask | Positioning or narrative, design rationale, security model, removing or adding a section, rewriting more than about ten lines of one section, or any ambiguous claim, or deleting a stale claim that has no shown replacement | Present one recommendation plus a skip option; apply only the approved choice |

Skipped text stays unchanged.

## Apply edits in the local voice

Match the detected platform and style, keep accurate content, and update diagrams together with the claims around them. Keep terminology, examples, navigation, and repeated facts consistent across documents. Write a one-line factual summary for each changed file.

## Protect the changelog

Leave CHANGELOG alone unless the kept changes need an entry. Before editing, read the whole file. When an affected entry lacks at least two of the changed fact, the effect on the user, and a usage command, flag, or link, reword it toward user impact and split out contributor-only detail when the existing structure allows it.

Keep every existing entry and its order. Use narrow exact-match edits; never regenerate or overwrite the file. If an edit risks clobbering entries, drop that edit. Ask when an entry looks wrong or incomplete.

## Reconcile the set

- Feature lists, commands, components, project structure, versions, and cross-references agree across documents. Auto-fix proven factual mismatches; route narrative contradictions through the ask class.
- Every document is reachable from README, AGENTS.md, or CLAUDE.md. Report any that are not.
- TODOS: move only clearly completed items to the completed section with version and date. Keep unresolved items open. Report meaningful new TODO, FIXME, HACK and XXX comments without adding unrequested backlog entries.
- VERSION: check it against its branch diff and against CHANGELOG. Never bump without explicit approval; offer patch, minor, or skip, and recommend skip for documentation-only changes.

## Scan for secrets

Scan every modified file for API keys, tokens, passwords, private URLs, internal hostnames, and PII, including email addresses outside legitimate attribution. Remove or mask findings without leaving secret-shaped placeholders. If redaction would distort the doc, leave that file uncommitted and ask.

## Commit

If no documentation changed, report that the docs are current and stop. Otherwise stage modified documentation files by explicit path and write descriptive commits. In a multi-repo setup, commit only each repo's own files, and link every documentation update to its triggering source commit by URL or repository-qualified hash.

## Deliver

- Local commit: leave the commits in place. Done.
- Reviewable PR (only when the initial request selects this mode): load `references/routine-writes.md` before publication, then verify locally the documentation repo, remote, base branch, head branch, files, commit summary, and source-commit links, with the head branch a verified feature branch (not main, the default branch, or protected; on drift discard the stale plan, rebind and reverify in scope, and read back an ambiguous result before retry); without a second prompt, create or reuse the head branch, push it, and open one PR per documentation repo, then read back the PR (base, head, files, title, body) to confirm it matches. Request human review and do not merge. When reviewable PR delivery was not requested or the destination cannot be verified, keep everything local.

## Stop conditions

| Condition | Action |
|-----------|--------|
| Delivery mode missing | Use local commit. Do not publish. |
| Local mode on the base branch | Stop before any change and name the feature branch needed |
| Documentation repo missing or mismatched | Report the expected repo or path; do not guess or edit another repo |
| No user-facing change | Report the excluded commits; no commit or PR |
| Ask-class edit without approval | Leave the text unchanged; skipping is valid |
| CHANGELOG clobber risk | Drop that edit; keep existing entries and order |
| Secret or PII remains | Exclude the file from delivery and name the redaction decision needed |
| Partial result | Deliver only files that passed audit, approval, consistency, changelog protection, and redaction; list every unchanged or blocked file |

## What you hand back

- A coverage map with Diataxis gaps and diagram drift.
- A per-file status (Updated, Current, Polished, Skipped, or Blocked) with one factual line each.
- Either the local commits, unpushed, or the PR URLs, whose descriptions link each update to its repository-qualified source commit.
