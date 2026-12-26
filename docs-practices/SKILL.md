---
name: "docs-practices"
name_zh: "文档实践"
description: "Use when deciding whether a durable document, ADR, plan, or spec is needed, checking its invariant quality, scope, and naming, extracting lasting contracts or ADRs from work, or checking active contracts and ADRs bidirectionally against code. Not for drafting prose or restructuring agent-consumed documents."
description_zh: "适用于判断是否需要持久文档、ADR、计划或规格，检查其不变量质量、范围与命名，从工作中提取长期契约或 ADR，或双向核对现行契约/ADR 与代码。不适用于起草文案或重组面向智能体的文档。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: productivity
category_name: "Office Productivity"
category_name_zh: "办公效率"
tags:
  - "docs"
  - "practices"
  - "productivity"
examples:
  - "Use docs practices for this task"
  - "Help me apply docs practices to my current project"
examples_zh:
  - "使用文档实践处理此任务"
  - "帮助我将文档实践应用到当前项目中"
---

# Docs practices

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Decide whether a durable record is warranted, hold kept records to invariant quality and semantic naming, extract lasting cross-boundary contracts or ADRs from work, and verify active contracts and ADRs bidirectionally against code. The default is read-only inspection and no new document. General prose drafting, ghostwriting, or restructuring agent-consumed documents is out of scope.

## What you need

For record judgment or cleanup, you need the proposed or existing document path, or the claim seeking a durable home, plus the invariant stated in one sentence and any existing sources with their enforcement and proof. For contract/ADR extraction or active docs-to-code verification, you need the active branch, pull request, or target scope plus the repository's existing doc, decision, or ADR paths.

## Keep a record only for a material invariant

Protect with a durable record only a material generalized invariant that future readers must obey or rely on. Notes about what happened, what was decided when, and what was learned once do not qualify. Lacking such an invariant means rejecting the proposal outright.

Before writing, search for a sufficient existing home and read the candidate sources. Reuse the sufficient source and add a pointer when it covers the invariant; write anew only when none suffices. Activity records, decision diaries, meeting notes, status logs, mini-learnings, and jargon never belong in durable records. Code comments never substitute for a missing record: fix the record or leave the gap explicit. Placeholders, deferred sections, follow-up promises, and excuses never ship as content.

A durable record and a reader guide do different jobs. The record binds a future editor to an invariant, its scope, its enforcement, and its proof. The guide teaches a reader how to use the thing and links to that record instead of restating it. Keep one authoritative home for each fact. A new export, symbol, or file by itself earns neither a record nor a second lesson: update the existing home that owns the invariant, or return no record.

## Scope, enforcement, and proof must be explicit

Each kept record states its scope of application, what enforces it, and what proof shows a violation. Remove material that applies once, applied in the past, or restates configuration the source of truth already owns. Accept only independent or adversarial evidence that detects a plausible material fault and survives equivalent refactors. Fixture inputs and setup are permitted; saved-output pins, literal snapshots, mock echoes, and source-text assertions are rejected. Never weaken a lint or drop proof to meet a length or percentage goal; load-bearing clause identifiers, evidence rows, and measured facts stay where their consumer still needs them.

## Name everything a stranger can understand

By default, human-facing doc names, headings, sections, phases, and labels use short semantic readable names. Never name them with opaque codes such as A0, DEL1, ENG-01, or DES-02, bare numbers, coded prefixes, random letters, hashes, date prefixes, or Roman numerals. Replace each opaque label with a short semantic name describing the work. Require a link map before mass renames to track every affected link, pointer, and reference to its new target. Useful numbered procedure steps, quoted historical evidence, legal notices, and externally fixed machine or standard identifiers stay unchanged. A genuine externally fixed clause identifier stays with a human-readable label beside it; never invent new opaque codes for organization. The tree passes when no opaque label remains and every affected link resolves; a rename that breaks a link gets restored or repaired from verified evidence, then every affected link is re-verified.

Legal notices, license text, required attribution, and quoted evidence stay intact throughout. Never generalize a time-bound fact into a timeless rule. Missing authority or prerequisites stay reported as blocked with the exact missing item; finish reachable narrowing and renaming, then stop rather than inventing coverage. Uncertain ownership or scope means changing nothing in the uncertain region and reporting the boundary question as blocked. When repeated narrowing creates new broken references or ownership conflicts, keep the last verified state and return the remaining findings.

## Extract durable decisions and check active docs against code

Default to read-only inspection across the active branch, pull request, or target scope, and obtain explicit authorization before editing any doc or code file. Return `NO-OP` when nothing durable needs recording or updating.

When extracting from work, admit only a lasting cross-boundary contract or invariant (protocol, security, source of truth, lifecycle, atomicity, recovery) or a consequential non-obvious ADR (context, tradeoff, and actual decision rather than a code walkthrough). Exclude ordinary bug fixes, regression tests, temporary implementation details, local helpers, duplicates, and changes maintainers do not need to avoid repeating a costly mistake. For each real contract, record its boundary, canonical owner, consumers, guarantee, enforcement path, and trustworthy evidence.

Honor the target repository's native documentation home and supersession rules (such as `docs/decisions/` or `docs/adr/`). Search existing records first and update, consolidate, or supersede them rather than creating new files or imposing an external schema or registry.

When verifying active docs and code in the same shared investigation, run both directions cleanly:

- Docs to code: distinguish active records from superseded ones, never treat a superseded ADR as a current requirement, and trace active guarantees to actual code ownership, callers, enforcement points, and tests.
- Code to docs: flag intentional migrations that left specs or ADRs stale, duplicate invariants, or obsolete compatibility paths and tests without rewriting a contract to excuse a defect.

Separate observed source evidence from executed checks, and never claim execution or proof from reading source alone. Run coverage both ways in that pass: an active doc entry that names no active guarantee, and an active guarantee with no doc entry, are both findings to report, not silently dropped.

For an independent contract or ADR judgment, start a new read-only reviewer. Give it only the artifact, rubric and sources; strip author rationale and earlier verdicts unless the assignment audits a verdict. Never fork or resume a reviewer. Report `parent-turn: verified` or `parent-turn: unverified` and `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. If the reviewer fails, retry once with a new worker; if the retry fails or no reviewer is available, record `not run` and keep the dependent decision blocked. Never substitute self-review.

Classify bounded findings with `VIOLATION` (code breaks an active contract or check fails), `DRIFT` (active doc disagrees with intentional code, duplicates an invariant, or retains obsolete compatibility paths), `UNVERIFIED` (source-only read, unexecuted check, or incomplete proof), `CONSISTENT` (active record and observed/executed code match), or `NO-OP` (nothing durable needs recording or updating), citing exact doc, code, consumer, and test evidence plus the smallest next step.

## What you report

For record judgment or cleanup: a verdict per record (kept with its invariant, scope, enforcement, and proof, or rejected with the sufficient existing source or reason), any authorized narrowed or renamed tree, kept/rejected/blocked counts, and every rename with its link map and link-check result. For extraction or Docs-to-Code verification: bounded findings labeled `VIOLATION`, `DRIFT`, `UNVERIFIED`, `CONSISTENT`, or `NO-OP` with observed-vs-executed evidence, extracted contract/ADR fields when authorized, and the smallest next step. Whole-document deletion needs separate explicit approval for that exact set; rollback is version control or undo, and nothing is published, installed, or committed.
