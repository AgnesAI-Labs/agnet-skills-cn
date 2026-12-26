---
name: "git-branchless"
name_zh: "《git-branchless》无分支栈编辑"
description: "Use when asked for multi-commit stack edits, rebases, fixups, or stacked-PR publishing with branchless git idioms. Not for plain-git workflows in repos without branchless."
description_zh: "适用于要求用无分支 git 习惯做法完成多提交栈编辑、rebase、fixup 或发布 stacked PR 时。不适用于未安装 branchless 的仓库中的普通 git 工作流。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "git"
  - "branchless"
  - "development"
examples:
  - "Use git branchless for this task"
  - "Help me apply git branchless to my current project"
examples_zh:
  - "使用《git-branchless》无分支栈编辑处理此任务"
  - "帮助我将《git-branchless》无分支栈编辑应用到当前项目中"
---

# Edit stacks without branches

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Branchless git treats the commit stack as the unit of work. Commits move, fixups absorb, and restacks propagate, all without juggling branch names. Plain-git commands stay fine wherever they fall outside the classes below.

In repositories where branchless is absent, this skill emits one inert line and yields to plain git. Interactive rebase, hard resets, and force flags are never used here.

## Confirm branchless is active or stand down

Resolve the git common directory so linked worktrees are handled, then run:

```
test -d "$(git rev-parse --git-common-dir)/branchless" && git config --get branchless.core.mainBranch
```

Both checks passing means the skill is active. Acknowledge with one line: `git-branchless active: main=<value>`. Either check failing means the skill is inert. Emit one line: `git-branchless not initialized; skill inactive`. Make no mutation and yield to plain git. Never suggest `git branchless init` unless the user explicitly asks how to enable.

## Sort the work into its operation class

| Class | Always | Never |
|---|---|---|
| Stack edits (reorder, fixup, squash, split) | `git move`, `git move -F`, `git reword`, `git split`. | `git rebase -i` to drive stack edits. |
| Base updates (rebase a stack onto fresh main) | `git sync --pull` (or `git move -b 'stack()' -d origin/main`). Read the skip summary. | `git pull --rebase` against a stack. |
| Undoing committed history | `git undo -i`. | `git reset --hard <SHA>` against any commit already made. |
| Discarding local work in progress | `git hide -r <tip>` (recoverable). | `git branch -D` or `git reset --hard` purely to wipe. |
| Branch creation for ephemeral work | Detached HEAD until publish; commit immediately, branch later. | `git checkout -b feature/X` before the first commit exists. |
| Publishing (feature stacks) | Verify each named feature ref, then push its pinned commit with a plain, non-forcing refspec. | `git submit`, which force-pushes. `git push` targeting `main`, `master`, `release/*`, or the configured default branch, even when requested. Writing `--force` or `--force-with-lease` in recipes. Any history rewrite to publish. |
| Publishing (default branches) | Local `git sync --pull` and stacking a stack onto `origin/main` only. | `git push` or `git submit` to `main`, `master`, or the configured default branch, even when requested or when HEAD is on local `main`/`master` or detached at the default branch. Any force flag or history rewrite to publish. |

Three plain-git edge cases stay legitimate and unblocked: `git reset --soft HEAD~` against staging when nothing is committed yet; `git rebase --onto` for a one-off non-interactive upstream sync in a repo where branchless is not initialized (the skill is inert there anyway); `git checkout -b` when the work is genuinely about to be pushed.

## Pick the command sequence for the goal

| Goal | Command sequence |
|---|---|
| Insert a fixup mid-stack | `git commit --fixup <target>` then `git move -s HEAD -d <target> --fixup` |
| Reorder commits | `git move -s <src> -d <dest>` |
| Squash two commits | `git move -s <child> -d <parent> --fixup` |
| Split a commit | `git split <commit> <files>...` |
| Rebase stack onto main | `git sync --pull` |
| Find first failing commit | `git test run --search binary --exec '<cmd>' 'stack()'` |
| Recover lost work | `git undo -i` |
| Discard a local experiment | `git hide -r <tip>` |
| Publish feature stack | Use the feature path below for each requested ref, bottom to top. |
| Sync local default branch (no publish) | `git sync --pull` only; never push the default branch |
| Post-merge hygiene | `git sync --pull` then `git hide -r <merged-tips>`; optional `git gc` |

For worked multi-step stack command sequences, bisecting with `git test`, feature publish flows (subject to the publish gate below), and edit-old-commit trade-offs, load `references/recipes.md`.

## Pass the publish gate before anything leaves the machine

An initial request that asks to publish determines the scope. When it explicitly names the feature stack or feature ref, and every proof below passes, publish without a second permission prompt, opt-in token, or wait for a human preview. A local stack edit, restack, cleanup, recovery, or check-only request grants no publication, and neither do HEAD being on local `main` or `master` nor HEAD being detached at the default branch. Load `references/routine-writes.md` before any feature-ref push, or MR creation. Re-verify the named tip, destination, and (for MR creation or update) source branch, target branch, title, and description record immediately before publishing; on drift discard the stale record, rebind to the current verified tip and destination, and rebuild the record in scope, publishing the rebound set without asking again only when the branch set, destination, and scope are unchanged and every proof passes again. Ask first on a scope change or consequential ambiguity, and stop on any unknown, default-branch, protected, non-fast-forward, or force- or rewrite-requiring state.

Default branches: never publish. No `git push` or `git submit` targets `main`, `master`, or the configured default branch (`branchless.core.mainBranch`, also check `origin/HEAD`), even when the request names main, HEAD is on local `main` or `master`, or HEAD is detached at the default branch; none of those states grants permission. Local synchronization stays allowed: `git sync --pull`, stacking or moving a stack onto `origin/main`, and post-merge `git hide`. On a default-branch publish request, stop and report that the default branch is not published from here; do not redefine the destination to bypass this rule.

Feature path: publish only under explicit scope naming the feature stack or feature ref. Verify immediately before publishing that the destination is a feature ref and not `main`, `master`, `release/*`, or the configured default branch, that the ref is unprotected, that the push is new or fast-forward only, and that no force flag or history rewrite is required. Stop, publish nothing, and report the failed proof on any default-branch, protected, non-fast-forward, force- or rewrite-requiring, or unknown destination. Bind `<verified-remote>` to the named destination and its single verified push URL. Stop on ambiguity or drift. For each requested branch, bottom to top, run `git push --no-follow-tags <verified-remote> <verified-full-oid>:refs/heads/<feature>` without force. Never use `git submit` for publication. Stop on rejection or a mismatched remote tip. Verify each pushed OID before advancing.

GitLab feature path: apply the same feature push to each named branch. A push-only request stops after push read-back without creating or updating any MR. Local restack mechanics are unchanged. Apply every feature-path proof to each branch before pushing: explicit scope, verified non-default and unprotected ref, new or fast-forward only, no force, no history rewrite. Only when MR creation is requested, after verifying each branch push bottom to top, check for an existing MR and create a missing MR against the recorded preview (source branch, target branch, title, and description), re-verifying the branch, target branch, and head SHA immediately before each create and applying the drift rule above, with `glab mr create --source-branch <branch> --target-branch <parent-or-main> --title <title> --description-file <file> -y` (forks add `-H <head-repo> -R <target-repo>`; each stacked MR targets its parent branch). Select the provider from the verified remote, never by guessing the host. `glab mr create` has no `--dry-run`, so the recorded command, title, description, and branch pair stand as the preview record. Never push to `main`, `master`, `release/*`, or the configured default branch, and never use one as an MR source branch, even when requested; an MR target branch may be the parent branch, including the default branch. Never write `--force` or `--force-with-lease`.

## Restack, clean up, and read the skip line

After `git amend`, `git reword`, `git move`, or `git split`, descendants restack automatically in memory. Run `git restack` manually only when the smartlog warns about abandoned subtrees (`✕` ancestors). After a land or merge, run `git sync --pull` then `git hide -r <merged-tips>`; `git gc` stays optional. Read the skip summary line after every `git sync` and `git move`.

## When branchless says no

- Version-gated flag rejected: fall back to the closest documented alternative and tell the user which feature was unavailable. Unverified flags are never invented.
- The event log is per-repository and per-clone: `git undo` cannot reach state from a different clone or machine. Say so when cross-clone recovery is requested.
- Speculative-merge skips during `git sync` and `git move` stay silent unless the summary line is read. A missed skip means re-run and read the summary before assuming success.
- A failed command gets its exact failure reported, then the skill stops rather than widening scope. Never report an unfinished step as done.

For abandoned (`✕`) or hidden commit recovery, silent speculative-merge skip diagnosis in `git sync`/`git move`, `git undo`, working-copy snapshots, and `git branchless bug-report`, load `references/recovery.md`.

## References

| File | Load when |
|---|---|
| `references/recipes.md` | Walking step-by-step stack command sequences, test bisecting, feature publish flows (subject to the publish gate), or edit-old-commit trade-offs |
| `references/routine-writes.md` | Publishing a feature stack or GitLab MR creation |
| `references/recovery.md` | Recovering abandoned (`✕`) or hidden commits, diagnosing speculative-merge skips in `git sync`/`git move`, or using `git undo`, `git branchless snapshot`, and `git branchless bug-report` |

## What you hand back

The applied branchless command sequence and resulting smartlog state; or a publish result (feature stack pushed under the feature-path proofs, or a stopped default-branch publish naming the failed proof); or the explicit inert line `git-branchless not initialized; skill inactive`.
