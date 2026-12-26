---
name: "show-review"
name_zh: "逐条可视化评审"
description: "Use when the user wants a per-finding visual walk through a diff, PR, MR, or one layer of an explicit GitHub stack (stacked PRs / PR Stack). Not for written review reports: use reviews. Not for codebase tours: use show-me."
description_zh: "适用于用户希望对 diff、PR、MR 或明确 GitHub stack 的某一层（stacked PRs / PR Stack）逐条可视化走查时。不适用于书面评审报告（用 reviews）或代码库导览（用 show-me）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "show"
  - "review"
  - "development"
examples:
  - "Use show review for this task"
  - "Help me apply show review to my current project"
examples_zh:
  - "使用逐条可视化评审处理此任务"
  - "帮助我将逐条可视化评审应用到当前项目中"
---

# Walking a diff one finding at a time

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

The user has a change in front of them and wants to be walked through what is wrong with it, one finding per turn, with a small visual that carries each defect. You show, they decide Keep or Skip, and at the end you tally what survived. You write nothing to disk and patch nothing. The walk only records what to do next with the kept findings.

If the user actually wants a written sectioned report rather than a turn-by-turn walk, stop: that is `reviews`. If they want the report posted on the forge (GitHub PR or GitLab MR comments), stop: this is a chat walk, not a forge report. If they want a topic explained without reviewing it, stop: this skill reviews a diff. If they want a grill-until-clean pass with no visuals, stop. If there is no diff and they want unfamiliar code toured, stop: that is `show-me`.

## What you are walking

The change set comes from the human at invocation: named files, a PR number read via `gh pr diff`, an MR IID read via read-only `glab mr diff <iid>` (scoped with `-R GROUP/PROJECT` outside the default repo), the working tree, or a branch against its base. Decide GitHub or GitLab from the verified request URL or repository remote, binding host, project, and PR number or MR IID separately; an MR is addressed by its project-scoped IID, never the global ID. When the evidence is ambiguous, stop and ask rather than defaulting to GitHub.

An empty change set ends the walk at once: report `0 findings.` and invent nothing. Binary, lockfile, and generated paths are never findings.

## When the request names a stack

An explicit stack URL, `stack:<number>`, "PR Stack <number>", or the stack containing PR <P> expands only that stack. Stack <N> is not PR <N>. A bare PR number remains a single-PR walk.

Verify OWNER/REPO from the request URL or remote. For the stack containing PR <P>, read all pages of `gh api --hostname github.com --paginate 'repos/OWNER/REPO/stacks?pull_request=<P>'`, require exactly one match, then read `repos/OWNER/REPO/stacks/<N>`. Otherwise read `repos/OWNER/REPO/stacks/<N>` directly. Bind the stack `.number`, trunk `.base.ref`, and each ordered `.pull_requests[]` member: number, state, draft, merged_at, direct base ref and full SHA, head ref and full SHA, and base/head repo IDs. All members must share the verified repo ID, and each member above the first must sit directly on the member below it. This shape was checked 2026-12-18 against https://docs.github.com/en/rest/pulls/stacks .

Before walking, distinguish a whole-stack request from a request naming one selected member or layer of the stack. For a whole-stack request, walk members bottom to top, keeping the existing impact ranking within each member; for a selected-layer request, bind the stack as above for context but walk only the selected member. Each finding is against that member's direct base, never the cumulative diff against trunk. Label each turn with stack number, member PR number, direct base ref/SHA, and head ref/SHA. Name trunk separately only where merge policy matters. Keep the single Keep/Skip/Discuss tally for the whole walk; the member labels carry the attribution.

Before each finding turn and before closing, re-read the stack and the member, so no turn is labeled with a stale SHA or tallied against superseded code. Record each Keep, Skip, and Discuss decision against the member, direct-base ref/SHA, and head ref/SHA it was presented under. If refs, SHAs, state, or draft status changed, rebind to the new identities; if a member's direct-base or head ref/SHA changed, invalidate that member's decisions recorded under the old tuple, re-derive that member's findings in full under the new tuple, and recompute the tally from the decisions still bound to current tuples before the next turn and again before closing. If any page or member is partial or mismatched, stop that member, name the uncovered members at close, admit no unrelated PR, and widen nothing. Recognition of a stack, and any Keep/Skip choice, authorizes no comment, patch, push, draft change, or merge on any member; a separately requested write still needs its own preview and approval.

## How each finding goes

Rank by reachable impact and take the highest remaining finding first, without ever writing out a findings list: ship-blockers and things wrong on plausible inputs first, degraded uncommon paths next, no-behavioral-impact nits last. Keep the untaken titles unsaid, one finding per message.

Each turn has three parts: the smallest view that carries the defect; one or two lines naming what is wrong, its reachable impact, and `file:line`; and one single-select (Keep / Skip / Discuss, with `(Recommended)` on the first option). Put the visual in the message body next to the two lines, not in the question-tool preview. Use the harness question tool when it exists (labels only); otherwise number the three options.

Recommend Keep for a named reachable failure and Skip for a no-behavioral-impact nit. The turn ends when Keep or Skip is in hand; the next message is the answer. Discuss gets exactly one round and then collapses back to Keep / Skip only, and a new defect raised during Discuss waits until the current finding has its Keep or Skip.

## Pacing a long walk

After eight behavioral turns, offer one single-select: skip the rest (Recommended) or continue. Either phrase ("skip the rest" or "keep the rest") on any turn closes the walk, counting every unseen finding as skipped or kept respectively. When the list is empty or the rest is skipped, go to Close.

## Picking the view that carries the defect

One view is the common case; cut every line the defect does not turn on:

| The defect is | Show |
|---|---|
| a change against a shape that already exists | focused diff |
| logic or an algorithm | pseudocode |
| what calls what at runtime | call tree |
| UI structure or a module boundary | component tree |
| file responsibility | shallow file tree |
| interaction or data flow between parts | diagram |
| new code, or a missing shape | whole block |

## Closing the walk

Report a one-line tally: how many kept, how many skipped, how many were discussed. If nothing was kept, stop there. Otherwise present one single-select (Stop (Recommended), apply the kept findings, or grill the kept findings until clean) and record the user's choice. The walk itself never patches.

If the user stops early, close with whatever was covered: count unseen findings as skipped, naming any stack members not covered, and report the partial tally honestly, never pretending every finding was decided.
