---
name: "visual-diff-review"
name_zh: "单页视觉评审"
description: "Use when asked to review a diff, one layer of an explicit GitHub stack (stacked PRs / PR Stack), as a 7-section visual page, a risk-first PR canvas or localhost HTML review, or a zoomable PR walkthrough map. Not for interactive CLI/chat review walks: use show-review."
description_zh: "适用于要求把 diff 或明确 GitHub stack 的某一层（stacked PRs / PR Stack）评审为 7 段视觉页面、风险优先的 PR 画布或本地 HTML 评审，或可缩放 PR 走查地图时。不适用于交互式 CLI/聊天评审走查（用 show-review）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "visual"
  - "diff"
  - "review"
  - "development"
examples:
  - "Use visual diff review for this task"
  - "Help me apply visual diff review to my current project"
examples_zh:
  - "使用单页视觉评审处理此任务"
  - "帮助我将单页视觉评审应用到当前项目中"
---

# Drawing the change on one page

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You render a branch, commit, range, PR, or working tree as a self-contained visual review artifact, touching nothing remote and keeping every write local and reversible (delete or overwrite the generated file). Interactive finding-by-finding walks belong to `show-review`.

Choose the visual artifact that matches the request:

- Default 7-section visual page (`diagrams/visual-diff-review.html`): follow the seven-section workflow below.
- Risk-first `.canvas` artifact (`<pr-identifier>.canvas`) or localhost HTML PR review (`/tmp/pr-review-<number>.html`): load `references/canvas-review.md` and follow its risk-sorting and rendering rules.
- Zoomable four-view D3 PR walkthrough map (`./pr-walkthrough-site/index.html`): load `references/walkthrough-map.md` and follow its graph, timeline, heatmap, and thread-flow rules.

## When the request names a stack

An explicit stack URL, `stack:<number>`, "PR Stack <number>", or the stack containing PR <P> expands only that stack. Stack <N> is not PR <N>. A bare PR remains a single-PR artifact. Resolve the requested member set first: a request for one named layer or member selects only that member; only a whole-stack request selects every verified member. Naming PR <P> only to locate its stack is a whole-stack request.

Verify OWNER/REPO from the request URL or remote. For the stack containing PR <P>, read all pages of `gh api --hostname github.com --paginate 'repos/OWNER/REPO/stacks?pull_request=<P>'`, require exactly one match, then read `repos/OWNER/REPO/stacks/<N>`. Otherwise read `repos/OWNER/REPO/stacks/<N>` directly. Bind the stack `.number`, trunk `.base.ref`, and each ordered `.pull_requests[]` member: number, state, draft, merged_at, direct base ref and full SHA, head ref and full SHA, and base/head repo IDs. All members must share the verified repo ID, and each member above the first must sit directly on the member below it. This shape was checked 2026-12-18 against https://docs.github.com/en/rest/pulls/stacks .

Keep one artifact for the selected member set and keep the seven sections seven; do not copy the section set per member. Build the artifact only from the selected members' direct-base diffs, expanding to all verified members only for a whole-stack request. Unselected members receive no sections, rows, or evidence entries. Attribute every Overview row, hunk, risk, coupling note, recommendation, and Evidence Log entry to its member (stack number, PR number, direct base ref/full SHA, head ref/full SHA). Review each selected layer against its direct base, never as the cumulative diff against trunk. Keep trunk separate, as context for the merge recommendation and rollback only. The canvas and walkthrough formats keep their own rules in their references, with the same selected-member attribution.

Refresh the stack binding and the selected members before building and again before opening the artifact or reporting its path. If refs, SHAs, state, or draft status changed, rebind and rebuild the affected sections (the whole page if the base chain moved). A selected member not fully read makes its affected sections `INSUFFICIENT EVIDENCE` naming that member; the Evidence Log records the requested member set, the bound identities of the selected members, the refresh point, and any uncovered selected members. A partial or mismatched response admits no unrelated PR and widens nothing. Recognizing a stack authorizes no remote write; the artifact stays local and reversible as above.

## Building the seven sections, in order

Compare the target against its base (`main` or `master` unless the user names another) (for a stack member, its direct base; see the stack section above) and build a single self-contained HTML page at `diagrams/visual-diff-review.html` carrying seven ordered sections (Overview, Before State, After State, Risk Assessment, Coupling Analysis, Merge Recommendation, Evidence Log), where every section cites its evidence or marks gaps explicitly:

1. Resolve the named target to its base and extract the full diff. If the name does not resolve, report the exact name that failed and stop rather than widening scope; if the diff is empty, say no changes were found and stop.
2. Enumerate every affected file and component and classify the change surface. This is the scope everything later cites.
3. For each hunk, describe behavior before and after in concrete terms: what the code did and what it does now.
4. Assess correctness, performance, security, and compatibility, each with evidence from the diff.
5. Name the cross-component dependencies and side-effect surfaces inside the diff.
6. Recommend merge, defer, or reject, grounded in the specific evidence from the earlier sections.
7. State the rollback (delete or re-render the page), write the page to `diagrams/visual-diff-review.html`, and open it or report the path if opening is unavailable. A filesystem error on write ends the run: report the error, roll back any partial file, and do not proceed to open.

## When evidence runs out

A section you cannot support is marked `INSUFFICIENT EVIDENCE` and the review continues; citations are never fabricated. A partially complete page is acceptable only when each incomplete section is labeled that way; silence is not a partial result.
