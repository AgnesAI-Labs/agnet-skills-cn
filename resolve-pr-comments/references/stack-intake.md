# Bind a native GitHub PR Stack

Load only for an explicit stack request: `PR Stack N`, `stack:N`, a stack URL such as `https://github.com/OWNER/REPO/stack/7`, or the stack containing PR P. Verify `OWNER/REPO` on GitHub first. Stack N is not PR N. A lone PR, MR or comment URL never expands. Words such as "new" and "parallel" change the work, not the membership. A selector alone grants no write.

## Verify the ordered members

1. For a containing-PR request only, read every page with `gh api --hostname github.com --paginate 'repos/OWNER/REPO/stacks?pull_request=P'`. Require exactly one match. Use its stack number as N.
2. Read `gh api --hostname github.com repos/OWNER/REPO/stacks/N`. Require `.number == N`, a trunk `.base.ref` and the ordered `.pull_requests[]` list. Require P exactly once when lookup started from P. Use the returned order only. [GitHub REST stacks](https://docs.github.com/en/rest/pulls/stacks), checked 2026-12-18.
3. Record each member's number, state, draft flag, `merged_at`, base and head refs, full SHAs and repository IDs. Both IDs must match the verified repository. The first base ref must name the trunk. Use the trunk for merge policy, each direct base for the parent link.
4. Validate every link before filtering. After an open parent the child's base ref and SHA must equal the parent's head ref and SHA. After a closed parent, merged or not, require the parent's confirmed base ref and SHA instead. Observe the retarget, never perform it. Reject any other link.

A partial page, missing field, ambiguous result, wrong repository or broken link stops this stack. Report the gap. Never fall back to repository-wide discovery.

## Select eligible work

Enumerate comments at each pinned member head. Membership bounds discovery only. A closed, unmerged parent blocks all descendants, even after a valid retarget. Keep closed, merged, blocked and excluded members in the accounting. Preserve draft status. Apply the active mode, scope filters and trust checks to each open member. Pin the full head SHA and sandbox untrusted code before running it. Work parent first, one eligible member per batch. Refresh the stack detail, parent links and every member head before presenting any write preview and again immediately before the write. On drift, invalidate affected evidence and bind again.

Reject `parallel:merged` with a stack selector. A stack census alone grants no repair of historical merged members. If an assigned open repair target merges, stop stack writes for that member. Apply `After a merge` in `routine-writes.md` to surviving in-scope work as an ordinary follow-up outside the stack. Never update the merged head or enroll a successor as a stack member.
