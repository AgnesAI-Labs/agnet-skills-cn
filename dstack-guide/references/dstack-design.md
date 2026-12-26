# DStack Design

DStack workflows for interface design, prototypes, and visual fidelity. Install it with `claude plugin install dstack-design@dstack` in Claude Code or `codex plugin add dstack-design@dstack` in Codex; Claude Code invokes its skills as `/dstack-design:<slug>`. Read a skill's SKILL.md before you recommend it.

## Routes

- Starting UI work or a design system: `/skill:ui-design`, with dated references for React, Qt, and native desktop toolkits; a cheap sketch to settle a costly question: `/skill:prototype`.
- Building: `/skill:frontend-ui-engineering`; rebuilding to match a reference: `/skill:frontend-fidelity-rebuild`; auditing existing UI for WCAG 2.2 AA conformance and remediation: `/skill:accessibility-engineering` (separates WCAG 2.2 2.4.7 Focus Visible from 2.4.11 Focus Not Obscured (full versus partial obscuration), notes 2.4.13 is AAA, and keeps 2.5.8 target-size exceptions). Polish and proof: `/skill:final-grain` (user only) for an artifact that already works, `/skill:ui-animation` (user only) for building motion but not auditing it, `/skill:fixed-view-visual-benchmark` (user only) for scoring repeated renders of one frozen view, `/skill:thumbnail-accuracy-scorecard` (user only) for scoring supplied thumbnails at real size.
