# DStack Learn

DStack workflows for teaching, explaining, and onboarding. Install it with `claude plugin install dstack-learn@dstack` in Claude Code or `codex plugin add dstack-learn@dstack` in Codex; Claude Code invokes its skills as `/dstack-learn:<slug>`. Read a skill's SKILL.md before you recommend it.

## Routes

`/skill:onboard`, `/skill:explain-concept`, `/skill:map-corpus`, `/skill:teach` (user only), and `/skill:explainer-artifact` (user only) explain each concept once in prerequisite order and expose true cycles (forward links are harmless), while keeping their distinct chat, lesson, mapping, and artifact outputs.

- A new repository: `/skill:onboard` for orientation and where to start, in chat. It changes nothing, except that a requested setup check may write build output.
- A concept: `/skill:explain-concept` explains one concept in one chat reply. It needs only the concept; the angle is optional, and it cites a `CORPUS.md` from `/skill:map-corpus` when one exists, otherwise it asks once which source to ground in. `/skill:wait-what` restates the last answer in plain words, and asks which part only when the user points at one it cannot identify.
- A course from study material: `/skill:map-corpus` makes a folder teachable as a mapping, `/skill:teach` (user only) runs the sessions as lessons, `/skill:capstone` (user only) applies cleared concepts in a project, core `/skill:retro` reviews learning progress, and `/skill:explainer-artifact` (user only) writes an explainer document as an artifact.
- Finding the established expert terms for what you are building, analogies from neighboring fields that solved the same shape of problem, and rewriting your description with verified citations: `/skill:reframe`.
