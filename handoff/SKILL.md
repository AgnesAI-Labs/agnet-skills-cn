---
name: handoff
name_ar: "تسليم المهام"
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
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - handoff
examples:
  - Use handoff for this task
  - Help me apply handoff to my current project
name_zh: "会话交接文档"
description_ar: "يضغط المحادثة الحالية في مستند تسليم لوكيل آخر ليتابع، مع الإشارة إلى النتائج الموجودة (PRDs والخطط وADRs والمشكلات والـ commits والـ diffs) بالمسار أو URL بدل تكرارها. استخدمه كلما أراد المستخدم التسليم لوكيل جديد، أو أنهى الجلسة في منتصف المهمة، أو طلب مستند تسليم أو ملخصًا للحالة والقرارات والخطوات التالية للجلسة التالية، أو بدأ جلسة جديدة تتابع عملًا سابقًا."
description_zh: >-
  将当前对话压缩成一份交接文档供下一个智能体接手，已有 PRD、计划、ADR、issue、提交和差异等产物只按路径或 URL 引用而不重复。
examples_zh:
  - "把当前进度整理成交接文档，方便新会话接着做"
  - "我要结束这次会话了，帮我总结状态、决策和下一步"
examples_ar:
  - "استخدم تسليم المهام لهذه المهمة"
  - "ساعدني في تطبيق تسليم المهام على مشروعي الحالي"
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
