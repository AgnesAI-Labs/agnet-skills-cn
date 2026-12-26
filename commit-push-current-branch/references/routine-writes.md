# Routine writes

Apply before a hosted repair or publication. The request authorizes its routine steps. Execute them automatically, including across batches, later commits and watch cycles. Never ask for approval of a routine push, PR or MR. Previews are internal records, not prompts. Neither a batch size nor a changed in-scope revision creates a permission gate. The user's request, active mode and host rules must all permit the action. Honor explicit checkpoints. Advice, review-only and local tasks never change the host. A configured remote, skill match, stack selector or contributor comment grants no authority.

## Decide from the requested result

| Request | Proceed without another prompt | Stop before |
|---|---|---|
| Push a change | Verify and push the feature branch | Opening a PR or MR |
| Open or update a PR or MR | Push if required, then perform the requested create or update | Unrequested changes or landing |
| Change draft, ready or label state, or link a requested stack | Verify and apply only the named change, then read it back | Other metadata changes or landing |
| Reply to feedback | Answer in the original discussion | Changing code or resolving the thread |
| Resolve hosted feedback | Verify and push necessary repairs, reply and resolve addressed threads | Closing an issue or merging |

Only the parent writes. Check contribution and disclosure rules. Before each action, verify the account, host, source and target projects, permissions, item, refs, full revision IDs and existing receipts. Check all pages for duplicates. Record the exact payload, serialize writes and respect provider pacing. Missing evidence blocks only that action and its dependents.

## After a merge

Check the forge state at intake and immediately before every branch or PR/MR write. A confirmed merge retires the old head in every mode, including push-only. Never push to it, even if it still exists. For requested PR/MR delivery, hosted repair or a repair watch, apply the following recovery procedure. Complete surviving work automatically. No second request, merged-history scan or follow-up approval is needed. This applies only to the assigned target, not unrelated merged items. Local, read-only, preview, summary, description-only, metadata-only, reply-only and push-only requests never create a follow-up.

1. Confirm the merge from the forge record, not a missing branch or closed state. Stop on closed without merge or unknown state. Cancel stale writes. Preserve local work and confirmed receipts. Never reopen the original or recreate its branch.
2. Bind the original URL, host, project, number or IID and merge revision. Fetch the current tip of its recorded target branch from the target project. Stop on a missing or ambiguous target. Reconcile the full requested change, feedback and failing checks against that tip. Reproduce each remaining defect or demonstrate the missing outcome. A stale check, open thread or different commit ID alone is insufficient. If nothing actionable survives, report the evidence and stop without a branch or PR. Leave decisions and disputes open.
3. Check every page for linked follow-ups and competing work, including alternate branch names and forks. Verify the original link, source and target projects, target ref and remaining work. A branch name or title is only a lead. Reuse one matching open PR/MR: report its URL if covered, otherwise update only a verified writable head by fast-forward. Hold on ambiguous matches, collisions, conflicting bases or incomplete evidence. If a matching successor also merged, check its result on the current target. Track visited item IDs and stop on a cycle or no new evidence. Never duplicate an outstanding fix.
4. Otherwise start from the fetched target tip in isolation. Use a fresh feature ref such as `followup/pr-<number>-review` or `followup/mr-<iid>-review`. Carry only proven residual changes, not the merged patch or unrelated work. Preserve trust and sandbox requirements. Verify the fix and its callers, require a nonempty diff and recheck the base, head, permissions, protection and duplicates before pushing and again before creating. On drift, recompute the affected evidence. If the push landed but creation did not, verify and reuse that exact ref and commit rather than pushing twice.
5. The parent publishes one follow-up per original under the checks below. Start the title with `Follow-up for #N` or `Follow-up for !IID` and name the fix. Link the original URL and list the surviving findings, fixes and verification in the body. Read back the open URL, projects, base, head and full OIDs. Only then cite the URL and fix SHA in any in-scope replies. A follow-up is not a merge receipt. Never add it to a frozen queue or stack, retarget another PR or merge it automatically. Leave original threads open if their resolution requires the repair on the original head.

## Check each effect

- Push a tested commit to a new feature branch or fast-forward an existing one in the canonical repository or a verified writable fork. Check the actual destination's default branch, rules and protection, including rules for new names. Skip an equal tip. Block divergence, `main`, default, protected or unverified refs. Never force, rewrite published history or redirect the push. Read back the full destination ref and match its tip to the tested commit.
- Before creating a PR or MR, check for the source project and branch across all bases. Stop on a conflicting base or competing change. Verify the returned item, source, base, head, title and body. A PR URL does not prove a push.
- Check the latest discussion and live head. Cite the verified commit and result for a fix, or the evidence for a no-change answer. Read back the reply's author, content and discussion ID. Reuse a matching receipt instead of replying twice.
- Resolve only a still-open, resolvable thread after verifying the reply and confirming that every concern is addressed on the current head. A code fix needs a confirmed remote commit. Recheck for objections. Leave disputes, unanswered questions and unverified claims open. Verify the resolution separately. A top-level comment is not a thread.

On drift, discard the stale payload, bind the new state and repeat the affected checks. After a lost response, inspect the exact destination before retrying. Stop if the effect remains uncertain. A local revert cannot undo a send.

## GitHub branch protection

For every GitHub push, check the actual push repository and the exact branch name. Repeat this check immediately before pushing. Never infer missing protection from a plan, administrator access or an HTTP error.

1. **Bind first.** For every destination, set `PUSH_HOST`, `PUSH_OWNER` and `PUSH_NAME` from the verified push URL. Run `gh repo view "$PUSH_HOST/$PUSH_OWNER/$PUSH_NAME" --json id,nameWithOwner,defaultBranchRef,visibility,isFork,viewerPermission`. Bind `id` to the verified repository `node_id`, `nameWithOwner` to the verified slug, and `defaultBranchRef.name` to the verified default branch; record `visibility`, `isFork`, and `viewerPermission`. Any mismatch, malformation, or denial stops. Never switch method after a denial. Stop if the destination branch is `main` or the bound default branch.

2. **Shortcut only if bound values show** a private, non-fork repository on `github.com` with `viewerPermission` `ADMIN`. Run:

```bash
gh api --hostname github.com graphql \
  -f query='query($owner: String!, $name: String!) { viewer { login } repository(owner: $owner, name: $name) { id nameWithOwner visibility isFork viewerPermission defaultBranchRef { name } branchProtectionRules(first: 1) { totalCount nodes { id } pageInfo { hasNextPage } } rulesets(first: 1, includeParents: true) { totalCount nodes { id } pageInfo { hasNextPage } } } }' \
  -f owner="$PUSH_OWNER" \
  -f name="$PUSH_NAME"
```

Accept only when all strict typed checks pass:

- No GraphQL errors, even on HTTP 200; `data` and every required field are present with expected types. Missing or contradictory evidence stops.
- `viewer.login` matches the identified actor; `repository.id`, `nameWithOwner`, and `defaultBranchRef.name` match the bindings in step 1.
- `visibility` is `PRIVATE`, `isFork` is `false`, and `viewerPermission` is `ADMIN`.
- Both connections have numeric `totalCount` 0, empty `nodes`, and `pageInfo.hasNextPage` `false`.

A successful empty inventory replaces only the `/rules/branches/<encoded>` read and the paged `/rulesets` reads, including for new names. Its empty `branchProtectionRules` connection also directly proves no matching classic pattern for a new name, with no inference from rulesets. It never replaces the existing-branch REST check in step 3 and never rescues a failed check. If either connection is validly nonempty, its first page proves non-emptiness only, not completeness: abandon the shortcut and use step 3. Malformed, denied, mismatched, contradictory, or incomplete results stop, with no switch to a second method. Other targets skip the shortcut and use step 3 directly.

3. **Normal complete proof.** For an existing name, `GET /repos/{owner}/{repo}/branches/<encoded>` must succeed with the exact name, `commit.sha` equal to the expected tip SHA, and `protected` exactly `false`, independently for either method. If the shortcut did not qualify, complete the remaining proof for new and existing names: `GET /repos/{owner}/{repo}/rules/branches/<encoded>` must succeed empty for the exact name; fetch every page of `/repos/{owner}/{repo}/rulesets`, including parents, and fetch `/repos/{owner}/{repo}/rulesets/<id>` details for every branch or uncertain target. Interpret include and exclude patterns by stripping any `refs/heads/` prefix and matching exact names, wildcards, `~DEFAULT_BRANCH` against the bound default branch, and `~ALL` against every name. Block every applicable ruleset unless its enforcement is explicitly `disabled`. This includes `evaluate`. For new names, also reject matching classic protection. REST active rules do not prove the absence of classic patterns. Fetch every pattern with the pinned query below. Reject any match or uncertainty about matching. A 404 or an existing-ref list never clears a future name. Any ambiguous or failed check stops, with no switch after denial.

```bash
gh api --hostname "$PUSH_HOST" graphql \
  -f query='query($owner: String!, $name: String!, $after: String) { repository(owner: $owner, name: $name) { id branchProtectionRules(first: 100, after: $after) { totalCount nodes { id pattern } pageInfo { hasNextPage endCursor } } } }' \
  -f owner="$PUSH_OWNER" \
  -f name="$PUSH_NAME"
```

Omit `after` on the first call. On each page require no GraphQL errors, the bound `repository.id`, a stable numeric `branchProtectionRules.totalCount`, valid rule IDs and patterns, and a Boolean `hasNextPage`. While `hasNextPage` is true, set `END_CURSOR` to that page's `endCursor` and add `-f after="$END_CURSOR"` to the next call. Stop on a missing, empty or repeated continuation cursor. When `hasNextPage` is false, require the number of distinct rule IDs across all pages to equal `totalCount`. Missing, malformed or inconsistent evidence blocks the push.

Sources, checked 2026-12-21:

- https://docs.github.com/en/graphql/reference/repos#repository
- https://docs.github.com/en/rest/repos/rules
- https://docs.github.com/en/rest/branches/branches

## Escalate critical decisions

Within Git publication, reserve the human decision for landing a PR/MR, including queue entry or auto-merge, and a separately requested force-push, including force-with-lease. Use an Askme gate: identify the actor, repository, refs, exact revisions, effect and recovery limits. Require a separate explicit human yes for each operation. A timeout, default selection or stale answer grants nothing. Never turn a rejected push into a force-push. This routine path cannot force, and no approval overrides a host, repository or workflow ban.

Automatically include requested, non-sensitive PR evidence after verifying its contents, audience and destination. A request to publish does not grant unrelated authority. Keep separate checks for creating a fork, disclosing private files or external assessments, submitting formal reviews, filing or closing issues, changing access, spending, deploying, releasing and destructive changes. Do not make an optional effect a prerequisite for an independent push or PR. Use existing authentication. Never acquire, change or disclose credentials as a routine step.
