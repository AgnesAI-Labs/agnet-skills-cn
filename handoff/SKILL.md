---
name: handoff
description: >-
  Compact the current conversation into a handoff document for another agent to
  pick up, referencing existing artifacts (PRDs, plans, ADRs, issues, commits,
  diffs) by path or URL instead of duplicating them. Use whenever the user wants
  to hand off to a fresh agent, is ending a session mid-task, asks for a handoff
  doc or a summary of state, decisions and next steps for the next session, or
  starts a new session that picks up prior work.
author: alirezarezvani
version: 1.0.0
license: MIT
source_url: >-
  https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering/handoff/skills/handoff
category: development
category_name: Developer Tools
category_name_zh: 开发工具
tags:
  - handoff
examples:
  - Use handoff for this task
  - Help me apply handoff to my current project
name_zh: 会话交接文档
description_zh: 将当前会话压缩为交接文档，按路径或 URL 引用已有 PRD、计划、ADR 与提交，便于新 Agent 接手。
examples_zh:
  - 使用会话交接文档处理此任务
  - 帮我将会话交接文档应用到当前项目中
---

# Handoff

> Derived from [Matt Pocock's handoff](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) (MIT). Matt's no-duplication discipline preserved verbatim. Additions: tools + references + cs-* wrapper (see [references/companion_tooling.md](references/companion_tooling.md)).

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save it to a path produced by `mktemp -t handoff-XXXXXX.md` (read the file before you write to it).

Suggest the skills to be used, if any, by the next session.

Do not duplicate content already captured in other artifacts (PRDs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

## Sections

- **Goal of next session** (from user argument or inferred)
- **State of play** (what's done, what's blocking)
- **Open decisions** (what the next agent must decide)
- **Skills to use** (concrete list)
- **Artifacts** (paths/URLs to PRDs, plans, ADRs, issues, branches, PRs — do not duplicate)

## Tooling

See [references/companion_tooling.md](references/companion_tooling.md). Tools: template + dedup + recommender. Agent: `cs-handoff-author`. Command: `/cs-handoff`.

---

**Version:** 1.0.0
**Derived:** Matt Pocock (MIT) + this repo's wrapper

## More in this skill

Load these only when the task needs them.

- [references/deduplication_discipline.md](references/deduplication_discipline.md) — Deduplication Discipline for Handoffs
- [references/handoff_structure.md](references/handoff_structure.md) — Handoff Document Structure
- [references/next_session_skill_matching.md](references/next_session_skill_matching.md) — Skill Matching for the Next Session

- `python3 scripts/artifact_deduplicator.py --help` — Detect content in a handoff draft that should be referenced not duplicated
- `python3 scripts/handoff_template_generator.py --help` — Generate a handoff document scaffold tailored to next-session focus
- `python3 scripts/skill_recommender.py --help` — Recommend which skills the next session should use
