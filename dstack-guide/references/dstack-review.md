# DStack Review

DStack workflows for reviewing diffs, branches, and implementations against their specs. Install it with `claude plugin install dstack-review@dstack` in Claude Code or `codex plugin add dstack-review@dstack` in Codex; Claude Code invokes its skills as `/dstack-review:<slug>`. Read a skill's SKILL.md before you recommend it.

## Routes

- One diff, branch, pull request, or merge request review (standard and depth modes): core `/skill:reviews`. One review across all members of an explicitly requested GitHub PR Stack (`stack:N` or a native `/stack/N` URL, docs checked 2026-12-18): core `/skill:parallel-reviews`. Stack `N` is not PR `N`.
- To see the findings: `/skill:show-review` walks through them one by one; `/skill:visual-diff-review` builds a seven-section visual page, risk-first PR canvas, or zoomable PR map, also for a PR without review comments.
- Adversarial passes: `/skill:interrogate` (user only) across models, `/skill:perspective-complete-review` (user only) for one viewpoint until a fresh reviewer finds nothing, stopping as non-converged when a verified fix does not hold, `/skill:no-hide` for clever concealment. `/skill:pr-impact-quiz` (user only) checks that the author understands the change.
