# DStack Testing

DStack workflows for tests, properties, mutation, and behavioral verification. Install it with `claude plugin install dstack-testing@dstack` in Claude Code or `codex plugin add dstack-testing@dstack` in Codex; Claude Code invokes its skills as `/dstack-testing:<slug>`. Read a skill's SKILL.md before you recommend it.

## Routes

- Cross-service user journeys through the running stack: `/skill:e2e`.
- A specific test method or proof: `/skill:tests-advanced` selects only the reference needed. Name whether the work needs a fast critical-path check, exploratory session, real fault, open-loop load, seeded simulation, metamorphic relation, second implementation, evaluated model, one-off CLI reproduction or profile, TLA+, Quint, or Alloy model, or reusable verification skill. `/skill:tests-advanced` routes repairs to core `/skill:grill-core` under a separate request.
- Browser and Electron: `/skill:browser-testing` verifies observed outputs at hand-back. Native desktop: `/skill:gui-testing`. Repeatable terminal input, resize, or display checks in a PTY: `/skill:tui-testing`.
- A project smoke target: `/skill:run-smoke-tests` (user only) runs it and keeps its one unblocking fix only when the re-run passes. Read-only selection when checks repeat unchanged work: core `/skill:reduce-testing-time` with `select-only`.
