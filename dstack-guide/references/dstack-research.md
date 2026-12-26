# DStack Research

DStack workflows for source-backed investigation, verification, and design rationale. Install it with `claude plugin install dstack-research@dstack` in Claude Code or `codex plugin add dstack-research@dstack` in Codex; Claude Code invokes its skills as `/dstack-research:<slug>`. Read a skill's SKILL.md before you recommend it.

## Routes

- For a named library or API, use core `/skill:research`. Use `/skill:github-solution-research` when a bug, integration failure, or API question calls for a solution from GitHub.
- A thorough sourced report: `/skill:deep-research` (user only), with one read-only subagent for each independent axis and none for a narrow question. How a code path works, gotchas included, and why it works that way: `/skill:how` traces current runtime code paths and answers why code, a design choice, a threshold, or a regression works a certain way with cited chronological commits, PRs, issues, and design records (never inferring past intent from present code). Docs or plans that may have drifted from the code, or a stalled project to restart: `/skill:drift-detect` stays read-only and separates current truth, compatibility floors, and historical claims.
