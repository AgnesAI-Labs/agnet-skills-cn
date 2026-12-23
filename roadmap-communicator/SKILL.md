---
name: roadmap-communicator
name_ar: "تواصل خريطة الطريق"
description: >-
  Write roadmap narratives, release notes, changelogs, stakeholder updates. Use
  whenever the user explains plans to execs, engineers or customers.
author: alirezarezvani
version: 1.0.0
license: MIT
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
tags:
  - roadmap
  - communicator
examples:
  - Use roadmap communicator for this task
  - Help me apply roadmap communicator to my current project
name_zh: "路线图沟通写作"
description_ar: "اكتب سرديات خريطة الطريق، وملاحظات الإصدار، وسجلات التغيير، وتحديثات أصحاب المصلحة. استخدمه كلما شرح المستخدم خططًا للمديرين أو المهندسين أو العملاء."
description_zh: >-
  撰写路线图叙事、发布说明、变更日志和利益相关者更新，面向高管、工程师或客户清晰传达产品计划与进展，也支持从 git 历史生成变更日志。
examples_zh:
  - "根据这份季度计划写一份给高管看的路线图说明"
  - "把最近的 git 提交整理成面向用户的发布说明"
examples_ar:
  - "استخدم تواصل خريطة الطريق لهذه المهمة"
  - "ساعدني في تطبيق تواصل خريطة الطريق على مشروعي الحالي"
---

# Roadmap Communicator

Create clear roadmap communication artifacts for internal and external stakeholders.

## When To Use

Use this skill for:
- Building roadmap presentations in different formats
- Writing stakeholder updates (board, engineering, customers)
- Producing release notes (user-facing and internal)
- Generating changelogs from git history
- Structuring feature announcements

## Roadmap Formats

1. Now / Next / Later
- Best for uncertainty and strategic flexibility.
- Communicate direction without false precision.

2. Timeline roadmap
- Best for fixed-date commitments and launch coordination.
- Requires active risk and dependency management.

3. Theme-based roadmap
- Best for outcome-led planning and cross-team alignment.
- Groups initiatives by problem space or strategic objective.

See `references/roadmap-templates.md` for templates.

## Stakeholder Update Patterns

### Board / Executive
- Outcome and risk oriented
- Focus on progress against strategic goals
- Highlight trade-offs and required decisions

### Engineering
- Scope, dependencies, and sequencing clarity
- Status, blockers, and resourcing implications

### Customers
- Value narrative and timing window
- What is available now vs upcoming
- Clear expectation setting

See `references/communication-templates.md` for reusable templates.

## Release Notes Guidance

### User-Facing Release Notes
- Lead with user value, not internal implementation details.
- Group by workflows or user jobs.
- Include migration/behavior changes explicitly.

### Internal Release Notes
- Include technical details, operational impact, and known issues.
- Capture rollout plan, rollback criteria, and monitoring notes.

## Changelog Generation

Use:
```bash
python3 scripts/changelog_generator.py --from v1.0.0 --to HEAD
```

Features:
- Reads git log range
- Parses conventional commit prefixes
- Groups entries by type (`feat`, `fix`, `chore`, etc.)
- Outputs markdown or plain text

## Feature Announcement Framework

1. Problem context
2. What changed
3. Why it matters
4. Who benefits most
5. How to get started
6. Call to action and feedback channel

## Communication Quality Checklist

- [ ] Audience-specific framing is explicit.
- [ ] Outcomes and trade-offs are clear.
- [ ] Terminology is consistent across artifacts.
- [ ] Risks and dependencies are not hidden.
- [ ] Next actions and owners are specified.
