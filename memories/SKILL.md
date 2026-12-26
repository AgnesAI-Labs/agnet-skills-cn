---
name: "memories"
name_zh: "持久记忆管理"
description: "Save durable memories from user statements or session history, and audit or clean stale, orphaned, or duplicate memories. Human-only."
description_zh: "从用户陈述或会话历史中保存持久记忆，并审计或清理陈旧、孤立或重复的记忆。仅限人工调用。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "memories"
  - "development"
examples:
  - "Use memories for this task"
  - "Help me apply memories to my current project"
examples_zh:
  - "使用持久记忆管理处理此任务"
  - "帮助我将持久记忆管理应用到当前项目中"
---

# Memories

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Save durable memories and audit or repair the memory store without losing confirmed entries or writing ungrounded claims. Every file under `$MEMORY_DIR` lives outside version control by default; if git would track `$MEMORY_DIR`, stop without mutating anything.

Choose the mode from the user's request: `save` writes new `<type>_<slug>.md` entries and `MEMORY.md` index lines from an explicit statement or session history; `audit` scans `$MEMORY_DIR` for orphans, dangling links, schema issues, suspected credentials, near-duplicates, and stale entries.

## Resolve the store and script paths

Locate this skill's `scripts/` directory into `SCRIPTS_DIR`, honoring `MEMORIES_SKILL_SCRIPTS` when set; validate that `SCRIPTS_DIR` contains no control characters, shell metacharacters, or unsafe whitespace before running it.

Stay in the target project's working directory (`pwd`) and invoke `"$SCRIPTS_DIR/resolve-paths.sh" memory_dir` and `"$SCRIPTS_DIR/resolve-paths.sh" session_history_glob` by absolute path (never `cd` into `$SCRIPTS_DIR`, so `encode-memory-path.sh` encodes the target project's working directory when env overrides are unset). Reject resolver errors, control characters, forbidden shell metacharacters, and unsafe whitespace rather than interpreting them. If git would track `$MEMORY_DIR`, stop and return `blocked: MEMORY_DIR is inside version control`.

This step is done when `$MEMORY_DIR` resolves to an existing untracked directory (plus `$SESSION_HISTORY_GLOB`, or recorded unavailable for `audit`).

## Save memories

You need an explicit user statement of what to remember or readable session-history JSONL files.

1. Find candidates: if the user stated what to remember, draft one proposal from that statement. Otherwise run `"$SCRIPTS_DIR/scan-session.py" "$SESSION_HISTORY_GLOB"` and take its `type`, `slug`, `evidence_turn_ids`, `draft_body`, and `draft_index_entry` fields; if no history matches or the scanner fails, stop and return `blocked` with the scan result.
2. Keep only evidence-backed proposals: confirm each cited turn supports the claim, and discard code patterns, fix recipes, git history, ephemeral task state, path-pinned rules, and ungrounded claims. If none remain, write nothing and return `blocked: no evidence-backed memory candidate`.
3. Normalize each proposal against `references/MEMORY-FRONTMATTER.md`: `type` in `feedback`, `project`, `user`, or `reference`; filename `<type>_<slug>.md` (lowercase letters, digits, hyphens, max 40 chars); nonempty `name`, `description`, `type`; `**Why:**` and `**How to apply:**` on `feedback` and `project`; single-line `MEMORY.md` entry max 150 chars.
4. Search `$MEMORY_DIR` for near-duplicates. If a match exists, show it and obtain an explicit choice to revise the existing file or create a new one; without that choice, return `blocked: duplicate choice required`.
5. Show the evidence, complete draft, target path, and exact `MEMORY.md` change, and write only after explicit user confirmation. Read back every written file, parse its YAML frontmatter, verify the schema and index line, and on partial failure restore modified files to pre-write bytes and delete newly created files before returning `blocked`.

This mode is done when every confirmed write passes read-back verification (`done`), leaving unconfirmed proposals unwritten.

## Audit and repair the store

Every repair is human-gated by repair group before changing data at rest in `$MEMORY_DIR`.

1. State the scope boundary (`$MEMORY_DIR` only) and take a timestamped recursive snapshot of `$MEMORY_DIR` in `/tmp`, recording its path before any write.
2. Run `"$SCRIPTS_DIR/audit-memory.py" "$MEMORY_DIR" "$SESSION_HISTORY_GLOB"` and preserve its JSON output regardless of exit status.
3. Render every finding under one severity (`critical`, `warning`, `informational`) with its evidence, session IDs, and contradiction context; label unavailable session evidence rather than inventing it.
4. Group proposed repairs by mechanism and show an exact preview for each: add orphan to `MEMORY.md`, remove dangling index line, merge near-duplicate pair naming the superseded file and index update, edit structure, or update, archive, or delete a stale memory (showing full file content before proposing deletion). For suspected credentials, report the critical finding and make no redaction.
5. Obtain separate explicit confirmation per repair group, apply only confirmed groups inside `$MEMORY_DIR`, and on partial failure stop and restore that group's touched files from the snapshot.
6. Rerun `"$SCRIPTS_DIR/audit-memory.py"` against the same inputs and return the snapshot path, resolved scope, findings, confirmation decisions, applied/restored lists, fresh audit result, and terminal status (`complete` only on zero critical findings, else `blocked` or `non-converged`).

## When to stop instead

- Missing or invalid path, git-tracked `$MEMORY_DIR`, snapshot failure, or malformed audit output: stop without mutating `$MEMORY_DIR` and return `blocked`.
- Missing session evidence during `audit`: complete structural checks, mark session-based staleness unavailable, and return `blocked` rather than claiming freshness.
- Missing or ambiguous user confirmation: leave the affected proposals or repair groups unwritten.

## Reach for more only when

| File | Load when |
|---|---|
| `references/MEMORY-FRONTMATTER.md` | Drafting or validating memory frontmatter, filenames, body sections, or `MEMORY.md` index entries |
| `references/SIGNAL-HEURISTICS.md` | Interpreting session JSONL signals or deciding whether a transcript turn merits a proposal |
| `references/STALENESS-RULES.md` | Evaluating session contradictions, past-date commitments, or reference target existence during `audit` |
