# DStack Knowledge

DStack workflows for memory, session continuity, decision records, and retrospectives. Install it with `claude plugin install dstack-knowledge@dstack` in Claude Code or `codex plugin add dstack-knowledge@dstack` in Codex; Claude Code invokes its skills as `/dstack-knowledge:<slug>`. Read a skill's SKILL.md before you recommend it.

## Routes

- After a gap or a stale claim, sync what you and the agent each believe: `/skill:mutual-sync` (verifies its required state fields at hand-back).
- Memory files: `/skill:memories` (user only) saves new entries, scans sessions, and audits or cleans stale and duplicate memories. Look back over work: `/skill:weekly-review` (user only), `/skill:work-records-summary` (user only). Turn history into workflows, preferences, or improved skills: core `/skill:retro`. Screen, voice, or notes captures: `/skill:riffrec-feedback-analysis`, which needs session tools that can read the capture, such as audio transcription or video frames, and returns a blocker without them.
