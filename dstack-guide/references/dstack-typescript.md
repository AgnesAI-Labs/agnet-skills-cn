# DStack TypeScript

DStack workflows for modern TypeScript development. Install it with `claude plugin install dstack-typescript@dstack` in Claude Code or `codex plugin add dstack-typescript@dstack` in Codex; Claude Code invokes its skills as `/dstack-typescript:<slug>`. Read a skill's SKILL.md before you recommend it.

## Routes

- Types (narrow types, strict flags, error and inference repair): dstack-code `/skill:practice-typescript`.
- Node services (scaffolding, validation, logging, graceful shutdown): `/skill:nodejs-service-foundations`; crashes, leaks, or event-loop anomalies: `/skill:nodejs-internals-diagnosis` (user only), which traces one failure class from heap snapshots, deoptimization logs, active-resource output, or debugger backtraces.
