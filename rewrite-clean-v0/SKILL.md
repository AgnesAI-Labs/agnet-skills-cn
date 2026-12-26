---
name: "rewrite-clean-v0"
name_zh: "文档洁净重写"
description: "Use when a document or file has been edited piecemeal and needs rewriting as a clean first version, without leftover scaffolding, stale changes, or duplicate notes. Not for re-deriving a code subsystem contract: use breaking-driven."
description_zh: "适用于文档或文件经过零散编辑后需要重写为干净的首版，去除残留脚手架、过时修改或重复笔记时。不适用于重新推导代码子系统契约（用 breaking-driven）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: content
category_name: "Content Creation"
category_name_zh: "内容创作"
tags:
  - "rewrite"
  - "clean"
  - "v0"
  - "content"
examples:
  - "Use rewrite clean v0 for this task"
  - "Help me apply rewrite clean v0 to my current project"
examples_zh:
  - "使用文档洁净重写处理此任务"
  - "帮助我将文档洁净重写应用到当前项目中"
---

# Rewriting a sedimented document as a clean first version

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Piecemeal edits leave sediment: scaffolding residue, stale deltas, duplicated process noise, and history that belongs in a changelog. This skill rewrites the artifact from what is true now so it reads as a clean v0 to fresh eyes. Re-deriving a code subsystem contract belongs in `breaking-driven` instead.

The skill writes only the named local artifact, removes no files, and relies on version control as the rollback path.

## Pin the target and snapshot it

The target is the one file or document named by the request or the active context. It must exist on disk: when it does not, stop, report `MISS`, and never create a replacement. Cannot pin the target means blocked.

Read the target end to end and hold its full content as the rollback snapshot. Name any nearby artifacts that must stay aligned with it.

## Map before any cut

Trace the affected pages or headings, the anchors other documents link to, inbound links, and any unique obligations found only in the part being cut (a warning, condition, prohibition, defined term, or required step), and list where each obligation survives in the rewrite. A valid new or renamed heading that strands a published fragment because an inbound anchor no longer resolves blocks that move unless the move is approved, so keep the heading or report the move as out of scope.

Keep the single-file write boundary: report repairs needed in linked pages or other files instead of making them. Deleting the whole document needs file-specific approval outside this skill, so without that approval the document stays and the deletion proposal is only reported.

## Strip the sediment

Remove scaffolding residue, stale deltas, duplicated process noise, deprecated information, and over-specific history. A record of what changed stays out unless the artifact is itself a changelog. Move durable lessons to where they should have lived from the start instead of appending them as notes. When an external reference cannot be reached, stop rather than keep an unverified pointer.

## Rewrite from what is true now

Write the artifact fresh, keeping its useful voice and structure and cutting the rest. Fold an interrupting parenthetical into its own clause or cut it, and state a repeated point once. Then the author re-reads the result cold, examines it for patch traces, changelog scars, source noise and any claim, structure or scope the original lacked, and tightens what remains.

Source formatting follows the content. Put each paragraph and each list item on one source line, unwrapping hard breaks that split a sentence, and keep plain-text pointers to sections or files followable. Make text replacements per occurrence with unicode-safe edits, not as one blanket find-and-replace. Script large structural moves as explicit steps, and repair from the source of truth when in doubt.

## Verify before writing

The rewrite passes only when it reads as a clean v0 with no patch traces, changelog scars, or source noise, introduces no claim, structure, or scope the original lacked, every mapped obligation survives exactly once in the rewrite, and every unapproved anchor still resolves. The author performs this examination alone. On any failure, including a mapped obligation that is missing or repeated, do not write the rewrite: discard it and report what drifted. If any part of the file has already changed, restore it from the snapshot. A pass that finds nothing genuinely worth improving changes nothing.

An interruption leaves the file in whatever state the last completed step produced; version-control history is the way back.

## Output

The rewritten artifact on disk, with a report of what was removed and what was kept.
