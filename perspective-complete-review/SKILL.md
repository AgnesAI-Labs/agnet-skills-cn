---
name: "perspective-complete-review"
name_zh: "单视角评审闭环"
description: "Use when one named review viewpoint must run fix cycles until a fresh reviewer finds nothing. Not for multi-viewpoint review or remote, credential, publish, deploy, or irreversible changes."
description_zh: "适用于某个具名评审视角需要持续执行修复循环，直到全新评审者再无发现时。不适用于多视角评审或远程、凭据、发布、部署、不可逆变更。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "perspective"
  - "complete"
  - "review"
  - "development"
examples:
  - "Use perspective complete review for this task"
  - "Help me apply perspective complete review to my current project"
examples_zh:
  - "使用单视角评审闭环处理此任务"
  - "帮助我将单视角评审闭环应用到当前项目中"
---

# Reviewing one viewpoint until it goes quiet

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

A review that lists findings and stops leaves the author guessing whether the fixes worked. This skill picks one viewpoint (logic, races, panics, vulnerability, or another single perspective the user names), then runs review and fix cycles until a fresh reviewer looking at the current code finds nothing from that seat. This skill writes only the reviewed artifact, its fix patches, a baseline snapshot, and one review report for this viewpoint. Rollback is restoring the recorded baseline. Nothing remote, no VCS history rewrite, no credential, paid, published, or deployed mutation. No file outside the declared review scope is touched, and you never edit an out-of-scope file to make a fix fit.

## Set the run up

You need:

- Reviewed artifact (required): one local file, diff, or directory. It must exist and be writable before the run starts.
- Viewpoint (required): exactly one named seat. A run covering two viewpoints is invalid.
- Acceptance checks (optional): commands or test invocations proving the artifact still works. When none are supplied, every verdict is reported as reviewer-verified only, which is a weaker claim than check-verified. Say which one each result is.
- Cycle budget (optional): caller-supplied maximum review cycles before the run stops as `non-converged`. No default; convergence, not exhaustion, ends a healthy run.
- Baseline (optional as a supplied input, mandatory as a step): version control state or a file copy from before the first fix. When the user supplies neither, the run creates a file copy.

Bound the scope before mutating anything. Confirm the artifact is local and writable and exactly one viewpoint is named. When the artifact is missing, not local, or zero or several viewpoints were named, stop before any write and return `blocked`, naming the missing or conflicting input.

Then record the baseline (version control state or file copy) and run the acceptance checks once to capture the starting result. Record `no checks supplied` when none were given.

## State what this seat sees

Write the viewpoint charter at the top of the review report: the viewpoint name, what it examines, what it ignores, and the ownership split. Findings about logic, races, panics, and vulnerabilities are machine-owned and fixable here. Findings about taste, architecture, and problem choice are human-owned: record them as questions only, never fix them.

## Run the cycle

1. Review with a fresh reviewer. Each cycle starts from an isolated context: the reviewer sees only the current artifact, the viewpoint charter serving as rubric, and the cited source paths; strip author rationale, earlier cycle reports, fix justifications, and debate history. When more than one model family is available, run the reviewer on a different family than the one applying fixes. With only one family, keep the isolation and mark the cycle `same-family`. Record which family each cycle used. Record two-axis isolation per cycle as `parent-turn: verified` or `parent-turn: unverified` separately from `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`, never a bare fresh reviewer. If a reviewer fails, times out, or returns empty, retry once with a new read-only worker; if the retry fails or no worker can run, stop the run as `blocked`, record `not run` for that cycle, keep applied check-verified fixes, and never fork or resume a reviewer, never self-review, and never substitute same-context review.
2. Return each finding as location, concrete defect, evidence, and a minimal fix proposal. Drop findings outside the viewpoint charter or outside the artifact; list the out-of-scope ones under human questions instead of fixing them.
3. Apply fixes one at a time. For each machine-owned finding inside scope, apply the minimal patch, re-run the acceptance checks, and record the patch (file, location, change, check result) in the report. Revert any fix whose checks fail or whose completion would need edits outside the artifact, and record it as unresolved with the evidence.
4. Repeat from step 1. The viewpoint is quiet only when a complete fresh-reviewer cycle returns zero findings. Stop with `non-converged` when a supplied cycle budget runs out without a zero-finding cycle, or earlier when the same defect is re-reported after its fix was applied and check-verified. Fingerprint each reported defect by a normalized failure description (defect kind, affected function or component, and triggering condition, with line numbers, timestamps, and incidental line shifts excluded), and record beside it the tree OID or patch ID of the reviewed state. When defect kind and trigger match a defect whose fix was applied and check-verified, compare the new finding against that verified patch: if the patch moved or renamed the faulty code, preserve the original site identity and count the finding as a recurrence rather than a new independent defect. Do not merge independent sites based on kind and trigger alone. A repeated fingerprint after its fix was applied and check-verified stops the run as `non-converged` even when wording differs. A quiet claim comes only from a zero-finding cycle, never from exhausting the budget.

## When the run breaks down

- A review cycle errors out or no reviewer is available: stop the campaign, keep fixes already applied and check-verified, and return `blocked` with the report showing the last completed cycle. Never substitute an unrun cycle with an assumption of quiet.
- A fix fails its acceptance checks or needs out-of-scope edits: revert that patch immediately, record it as unresolved with evidence, and continue with the remaining findings.
- The user rejects the result: restore the baseline so the artifact returns to its pre-run state and mark the report reverted.
- Nothing is swallowed: every error, revert, and unresolved finding appears in the report, and the terminal classification reflects the state that actually held at stop time.

## What you hand back

One review report next to the reviewed artifact (`<artifact-basename>.<viewpoint>-review.md`, or a user-supplied path) holding the viewpoint charter, the per-cycle log with model family, every applied fix patch with its check result, human-owned questions, unresolved findings, and the terminal classification. The artifact itself carries the check-verified fixes, or the restored baseline when the user rejected the result.
