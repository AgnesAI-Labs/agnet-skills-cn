---
name: "purge-slop-docs"
name_zh: "陈旧文档清理"
description: "Use when a human asks to purge stale docs, clean Markdown, or reorder the documentation hierarchy. Not for code debris. This skill edits Markdown prose only."
description_zh: "适用于用户要求清除陈旧文档、清理 Markdown 或重排文档层级时。不适用于代码残留；本技能只修改 Markdown 文案。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: productivity
category_name: "Office Productivity"
category_name_zh: "办公效率"
tags:
  - "purge"
  - "slop"
  - "docs"
  - "productivity"
examples:
  - "Use purge slop docs for this task"
  - "Help me apply purge slop docs to my current project"
examples_zh:
  - "使用陈旧文档清理处理此任务"
  - "帮助我将陈旧文档清理应用到当前项目中"
---

# Purge slop docs

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You clean up a documentation tree that has gone stale, wordy, or tangled, and you leave it smaller, truthful, and easy to enter. You edit Markdown prose only, inside the documentation tree the request bounds. Vendored trees, dependency directories, generated API output, and files or regions marked generated or do not modify are excluded. When authorship, generation status, or scope cannot be established for a target, you leave that target alone.

## What this touches and what it refuses

Whole file deletion is human gated. Preview every whole file deletion with its consequence and wait for a separate explicit approval before cutting. One explicit approval may cover one exact previewed set of documents; when the set or its consequences change, a new approval is required. Every other write is reversible local work with version control as the rollback.

Refuse the rest outright:

- Code debris and dead code belong elsewhere. This skill never touches code.
- New strategy documents, channel marketing copy, and outward publication are not this skill. Never draft, send, post, or publish on the user's behalf.
- Unbounded or uncertain scope means no changes. Return `BLOCKED` naming the unresolved boundary or authorship question.
- Deletion without a separate explicit approval covering that exact set leaves the file unchanged. Never combine approvals across different sets.
- Never touch code blocks, quoted text, frontmatter, link targets, identifiers, or any token the caller's own contract requires, unless the user names that content as the thing to fix. Two exceptions apply outside code blocks, quoted text, and frontmatter: update a link target when a move, rename, or approved deletion in this run changes it or when it no longer resolves, and correct an outdated path, symbol, flag, command, or version as the Outdated test allows. Preserve externally fixed machine or standard identifiers, legal notices, and numbered procedure steps.
- Never state whether text was written by a model.
- Never delete unverified or protected material by assumption. Investigate uncertain candidates and complete the authorized cleanup.

## Start with a bounded file list

Your inputs are the repository or directory that bounds the Markdown tree plus an explicit human cleanup request, with an optional narrower path or stated exclusions. Work out which Markdown files are project authored and which entry document anchors the tree. Enumerate the files inside the scope, apply the exclusions, and report the resulting file count before changing anything. Never widen the scope to chase a finding. This step is done when the bounded file list and entry document are recorded and the file count is reported.

## Map before you cut

Before any cut, rename, heading change, or pointer rewrite, map the affected pages, their heading anchors and published fragments, every inbound link from inside and outside the tree, and the unique obligations each page or section solely carries. Keep that map with the findings. A valid new heading that would strand a published fragment blocks the unapproved move: leave the heading in place, report the stranded fragment, and wait for approval for that exact move. An obligation with no other home is never removed on the strength of the map alone.

## Name each finding by its evidence test

Inspect the included files and classify each finding by a concrete test:

- Overstatement: a benchmark lacks a number, a guarantee lacks an enforcing check, a superlative is unproved, or the repository cannot demonstrate the claimed property. Rewrite to the supported claim or remove.
- Jargon: a plainer word preserves the meaning, or a metaphorical noun obscures the mechanism. Substitute the plain term and keep established project vocabulary.
- Outdated: a named path, symbol, flag, command, or version no longer resolves. Check the reference or a safe read only form, then update to verified evidence or remove.
- Redundant: the same meaning has another owner, or prose repeats authoritative configuration. Keep one owner and replace the other with a pointer or remove it.
- Empty ceremony: puffery, trailing significance clauses, promotional adjectives, vague attribution, formulaic outlooks, chatbot openers and closers, sycophancy, process narration, manufactured thoroughness. Delete the ceremony and keep the fact.
- Tautology: a heading restated in its first sentence, a bold label restating its line, a summary repeating the piece. Delete the restatement and end on the last concrete point.
- Stale claim: a guarantee, status, date, or instruction the tree no longer supports. Verify against the repository and correct or remove.
- Duplicated ownership: two documents own the same meaning. Keep the authoritative owner and point.
- Noise: filler, forced triads, synonym cycling, dense sentences, rhythm crutch dashes, decorative emoji, bullets where two sentences read better, headers over two sentence sections. Rewrite for first read comprehension.
- Opaque label: a human-facing filename, heading, section, phase, task label, or finding label uses an opaque code or scheme such as `A0`, `DEL1`, `ENG-01`, `DES-02`, `T3`, or an invented letter-number code instead of a short semantic readable name describing the work. Detect these labels by scanning human-facing names and labels for single letters plus digits, capitalized acronym prefixes with sequence counters or hyphens, and synthetic alphanumeric codes lacking descriptive words. Preserve externally fixed machine or standard identifiers (RFCs, CVEs, protocol constants, commit hashes, API symbols), legal notices, and numbered procedure steps. On a hit, replace the opaque code with the semantic name describing the work. When semantic intent cannot be recovered from context or repository evidence, leave the label unchanged, mark the candidate as an unrecovered finding with MEDIUM certainty, and report it without guessing.

For wording-level checks, load `references/slop-patterns.md` when inspecting passages for AI tells, filler, or formatting noise. This step is done when every file in scope has all findings classified by evidence test and certainty.

## Edit only what you are sure about

Grade certainty independently from severity. Apply an edit only when a deterministic check makes the finding HIGH certainty. Report MEDIUM and LOW findings without changing them. Where deterministic evidence is missing, leave the candidate unchanged, downgrade it to MEDIUM or LOW, and mention it only in the report. This step is done when every HIGH-certainty edit is applied and all MEDIUM and LOW findings remain unedited in the report list.

## Deleting a whole document takes a separate yes

Treat a whole document as a deletion candidate only when no pointer references it and every section fails at least one evidence test. For each candidate or exact set, preview the exact files, state that no references were found and how that was established, describe the loss including required meaning and links, and ask for a separate explicit yes. A refusal or a missing answer leaves those files unchanged. A changed set or changed consequences need a new approval.

## Put each idea in one place

Within a file, co-locate the definition, rules, and caveats of each concept under one heading. Inline material every reader path needs and put branch-specific reference detail behind a direct pointer. Every human-facing filename, heading, section, phase, task label, and finding label must use a short semantic readable name (replacing opaque labels per the Opaque label test above). Before any mass rename, build a link map of every inbound and outbound reference, heading anchor, and filename occurrence across the tree and update them together. Across the tree, let the entry document say what the project is and where to start while detail stays reachable through pointers. Every non-entry document needs an inbound pointer; a document with none must be the entry document or an individually reviewed deletion candidate. This step is done when each concept has one owner, semantic names are consistent, and every non-entry document has a verified inbound pointer.

## Prove the pointers still work

After each move, deletion, or pointer rewrite, verify every affected Markdown link and repository path resolves. When a pointer breaks, restore the pre-change arrangement for that operation or repair it from verified repository evidence. If verified cleanup keeps creating new broken references or conflicting ownership, stop, leave the last verified state intact, and return `NON-CONVERGED` with the remaining findings. This step is done when every affected link and repository path resolves cleanly.

## What you hand back

The cleaned documentation tree plus a terminal report with the scope, the file count, per-class finding counts using short semantic names for every finding label, applied edits versus reported-only findings, unrecovered opaque label candidates left unchanged, deletions with their approvals, pointer check results, the move and link map, and one of `DONE`, `BLOCKED`, or `NON-CONVERGED`. When a mutation is interrupted, report exactly which files changed, moved, were deleted, or remain pending. Never infer approval, hide an error, or claim completion. A broken pointer that cannot be repaired returns `BLOCKED` with the unresolved pointer, keeping unrelated already-verified edits as an explicit partial result.

## Reach for more only when

| File | Load when |
|---|---|
| `references/slop-patterns.md` | Checking wording-level slop rules, AI vocabulary, formatting noise, or opaque-label terminology during inspection |
