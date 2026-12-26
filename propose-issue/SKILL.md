---
name: "propose-issue"
name_zh: "创建跟踪议题"
description: "Use when the user asks to propose an issue, file or open a bug report, or turn a reported defect into a tracked issue. Not for fixing the defect, triaging existing issues, or reviewing PRs."
description_zh: "适用于用户要求提出 issue、提交或开启缺陷报告，或把报告的缺陷转为受跟踪 issue 时。不适用于修复缺陷、分诊已有 issue 或评审 PR。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "propose"
  - "issue"
  - "development"
examples:
  - "Use propose issue for this task"
  - "Help me apply propose issue to my current project"
examples_zh:
  - "使用创建跟踪议题处理此任务"
  - "帮助我将创建跟踪议题应用到当前项目中"
---

# Propose a tracked issue

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

A human asks you to turn a reported symptom into one public issue. You investigate what the code actually does, prove the defect is real and not yet tracked, draft a tight report, and create at most one GitHub issue with `gh`. Filing is the last step and always waits on an explicit approval of the exact redacted text.

Fixing the defect, triaging existing issues, and reviewing pull requests are out of scope.

## What you start from

The reported symptom or suspected defect is required. The target repository is optional and otherwise resolves from the current checkout. Source files and history needed to investigate must be readable. Authenticated `gh` access is needed only for tracker search and issue creation. Reproduction details, affected versions, and configurations are useful supporting evidence and are never invented when absent. A missing repository, unreadable source, or unavailable search input is an honest block, never something to work around with guesses.

Before any authenticated GitHub command, preview the resolved repository, the consequence of creating one public or repository visible issue, and the fact that no other remote state will change. An ambiguous repository stops the run before any remote touch.

## Work the defect in order

1. Resolve the target repository from the explicit target or the current checkout, with the preview above. Stop on ambiguity.
2. Locate the reported behavior in source opened during this run. Attach a `path:line` citation read in this run to every factual claim planned for the issue. A user reported symptom that cannot be located stays in the draft only as an explicitly attributed and unconfirmed report, never as fact. No claim may rest on a file not opened during this run.
3. Separate mechanism from symptom. Name the causal mechanism the cited source supports, set the affected callers, versions, and configurations the available evidence supports, and reproduce the defect. When reproduction is impossible, record the exact reason in one line instead of claiming a result. Unsupported observations stay as attributed and unconfirmed reports.
4. Search all issue states before drafting with `gh issue list --repo <target> --state all --search "<mechanism and symptom terms>"`. Record `no match` or the matching issue number. The same mechanism counts as a duplicate even when wording differs. The same symptom from a different mechanism does not. On a match, stop without creating anything and report the existing URL or number. A failed search never becomes an assumed `no match`; it blocks the duplicate gate and the run stops with no remote change.
5. Draft a title that states the defect rather than a proposed fix. Draft the body with exactly these headings in this order: `Summary`, `Reproduction`, `Evidence`, `Expected vs actual`, and `Scope`. Include only claims supported by the steps above.
6. Preview the final target repository, title, complete body, and creation consequence. Scan the draft for secrets, credentials, private identifiers, and any content not approved for publication, then show the redacted form with the redaction list and proceed only after explicit approval of that form. Mark each gate below explicitly as pass or fail. Any failure or any withheld redaction approval stops filing with no remote change.

| Gate | Pass means |
|---|---|
| Citations | Every factual claim carries a `path:line` citation read during this run |
| Defect | The report is a defect, not a preference or style opinion |
| Mechanism | The supported mechanism is named, not only the symptom |
| Duplicates | The duplicate search ran and found no match |
| Title | The title states the defect rather than the fix |
| Sources | No claim relies on a file not opened during this run |

7. Only when all six gates pass, write the approved redacted body to a temporary file and run `gh issue create --repo <target> --title "<title>" --body-file <file>` once. Accept success only when the command confirms creation with an issue URL. On an ambiguous create result, search the target for the exact title and body before anything else. With exactly one match report its URL. With none or more than one, do not retry and return a blocked result naming the ambiguity. With a confirmed creation failure and proof nothing was created, make no further remote change and return the error with the retained final draft.

## What to hand back

Return exactly one terminal classification. A filed result carries the target repository and the confirmed issue URL. An aborted result carries the target repository when known, the retained draft or duplicate match when available, and the specific failed or blocked criterion. Never return both. No failure path claims completion; partial evidence and drafts may be returned, but the terminal result stays an abort until the issue URL is confirmed.
