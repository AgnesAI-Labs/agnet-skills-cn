# Diff scope rules

Load this when scoping a branch or working-tree diff and separating primary, secondary, and pre-existing findings.

## Scope discovery

Determine the diff to review in this order:

1. Caller-specified scope: if the caller passed `BASE:`, `FILES:`, or `DIFF:` markers, or explicitly named a PR or MR (explicit verified ref, URL, or bound number/IID) or a stack selector or stack member, use that scope exactly. A named PR, MR, or stack member wins over incidental staged, unstaged, or untracked worktree changes (steps 2 and 3): resolve its verified remote diff from the forge identity in reviews section 2 and never substitute checkout changes. If that remote diff cannot be verified, the scope is unresolvable or partial; do not fall back to the working copy.
2. Working copy changes: if staged or unstaged changes (`git diff HEAD`) are non-empty, review those.
3. Unpushed commits against base branch: if the working copy is clean, review `git diff $(git merge-base HEAD <base>)..HEAD` against the resolved base branch (`PR`, `upstream`, or remote default; never guess `main` or `master`).

## GitHub stack member scope

An explicit `stack:<NUMBER>`, `PR Stack <NUMBER>`, stacked-PRs-with-a-stack-number-or-containing-PR, or stack-containing-PR request resolves through the native stack read in reviews section 2 (source checked 2026-12-18: docs.github.com/en/rest/pulls/stacks). The stack number is not a PR number. An otherwise unqualified `stacked PRs` request, with neither a stack number nor a containing PR `<P>`, admits no member until the caller supplies a stack number or containing PR. Apply the stack-number and membership checks from reviews section 2 on the initial read and on every refresh. On a mismatch, stop expansion and report partial scope. This is caller-specified scope (step 1), so it takes precedence over working copy and unpushed-commit discovery for that named member. For one named member or selected layer, the diff is that member only: `base.sha..head.sha` against its direct `base.ref`. Do not use trunk (`.base.ref` on the stack) unless that member is the bottom member whose direct base is trunk. Do not use a cumulative trunk diff for a higher member: parent changes in that cumulative diff are not changes made by this member. Classify primary, secondary, and pre-existing against this direct-base diff. Code changed only in a parent member is outside this member diff. If the parent head or this member direct base moves, the old diff and its tier assignments are stale: re-read the stack and member, then reclassify. Incomplete pages, mismatched repository ids, or a broken direct-base chain make the scope partial: report only verified members, never clean, and never widen to trunk or to a prose dependency list.

## Which findings belong to the diff

Every finding belongs to one of three tiers based on its relationship to the diff:

- Primary (directly changed code): lines added or modified in the diff. Report findings against these lines at full confidence.
- Secondary (immediately surrounding code): unchanged code in the same function, method, or block as a changed line. Report bugs introduced by the interaction between new and existing code.
- Pre-existing (unrelated to this diff): issues in unchanged code that the diff neither touched nor interacts with. Mark these `pre_existing: true` and report them separately without counting them toward the blocking verdict.

Decision rule: if you would flag the exact same issue on an identical diff without changing the surrounding caller interaction, it is pre-existing; if the diff makes the issue newly reachable, it is secondary.
