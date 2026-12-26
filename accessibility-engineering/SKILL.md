---
name: "accessibility-engineering"
name_zh: "无障碍工程"
description: "Use when auditing an existing web interface for WCAG 2.2 AA conformance, triaging accessibility findings, or remediating keyboard, screen-reader, contrast, and focus violations. Not for building new components from scratch: use frontend-ui-engineering."
description_zh: "适用于审计现有 Web 界面是否符合 WCAG 2.2 AA、分诊无障碍问题，或修复键盘、屏幕阅读器、对比度和焦点违规时。不适用于从零构建新组件（用 frontend-ui-engineering）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "accessibility"
  - "engineering"
  - "development"
examples:
  - "Use accessibility engineering for this task"
  - "Help me apply accessibility engineering to my current project"
examples_zh:
  - "使用无障碍工程处理此任务"
  - "帮助我将无障碍工程应用到当前项目中"
---

# Accessibility engineering

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Audit existing rendered web interfaces for WCAG 2.2 AA conformance, triage findings by user impact, and remediate verified violations in the local working tree. All edits stay local and reversible via version control; nothing runs remote installs, touches production services, or builds new components from scratch. If an interface does not exist yet or needs greenfield component construction, stop and inform the user that construction belongs outside an audit. Headless CLIs and backend-only modules with no UI output are out of scope.

Load `references/accessibility-checklist.md` when verifying semantic HTML patterns, ARIA live-region roles, contrast thresholds, or common anti-patterns during triage or remediation.

## Inspect and run available local checks

Run whatever local accessibility checks already exist in the repository (`command -v` for installed linters/runners or project test scripts, without downloading packages from the network), or inspect the rendered DOM and accessibility tree in browser developer tools (or supplied audit output).

Group candidate findings by severity:

- Critical: blocks access entirely (missing `alt` text on informative images, empty interactive buttons or links, unfocusable primary controls).
- Serious: severely impedes access (contrast failures, missing form labels, broken modal focus management).
- Moderate: creates extra navigation effort (skipped heading levels, redundant ARIA).
- Minor: progressive enhancement gaps (missing `lang` attribute on inner foreign-language spans).

Verify each automated or reported issue against the live DOM and accessibility tree to discard false positives before modifying code. Done when every candidate finding is confirmed or dismissed against rendered elements and grouped by severity.

## Complete manual keyboard, screen-reader, and visual audits

Automated checks are a smoke test, never proof of WCAG 2.2 AA conformance. Verify each surface manually across three dimensions:

- Keyboard navigation: Tab reaches every interactive control in logical visual order with a clear focus indicator; Enter and Space activate buttons and custom controls; Escape dismisses modals and popovers and returns focus to the trigger; Arrow keys move through composite widgets (menus, tabs, listboxes); zero keyboard traps exist.
- Screen-reader structure: test with an available browser and assistive-technology pair (such as VoiceOver + Safari, NVDA + Chrome/Firefox, or Orca) to confirm a single logical `<h1>` with non-skipping headings, named landmarks, link text understandable out of context, announced form labels and error messages, and `aria-live` updates. If no screen reader can run in the current environment, record screen-reader checks explicitly as `manual-untested` rather than reporting them verified.
- Visual and pointer criteria: verify >= 4.5:1 contrast for normal text, >= 3:1 for large text (18pt / 24 CSS px, or 14pt / ~18.67 CSS px bold) and UI components; zoom to 200% without overlapping or clipped content; test forced-colors / high-contrast mode and `prefers-reduced-motion`; confirm focus indicators remain visible against every background; confirm interactive pointer targets meet WCAG 2.2 SC 2.5.8 (`24x24` CSS px size-or-spacing or a normative exception; `44x44` CSS px is the enhanced AAA target); keep 2.4.7 Focus Visible distinct from 2.4.11 Focus Not Obscured (Minimum): 2.4.7 requires a visible indicator, whereas 2.4.11 fails only when author-created content such as a sticky footer/header entirely hides the focused component (partial coverage alone does not fail 2.4.11); Focus Appearance (2.4.13) is AAA and outside an AA audit; cite WCAG 2.2, W3C Recommendation 12 December 2024, checked 2026-12-18.

Done when keyboard, visual, and screen-reader checks are verified or explicitly logged as `manual-untested`.

## Remediate root causes in order

Apply fixes in strict priority order:

1. Semantic HTML first: replace clickable `<div>` or `<span>` elements with `<button>` or `<a href>`, associate `<label for>` with every input, provide `alt` text (or `alt=""` for decorative images), use native `<dialog>` or `<select>` where possible, and restrict `tabindex` to `0` or `-1`.
2. ARIA bridge second: add `role`, `aria-label`/`aria-labelledby`, `aria-describedby`, `aria-expanded`, or `aria-live` (`polite` for status, `assertive` for errors) only when native HTML cannot convey the widget state or update.
3. Re-verify after each change in a new read-only worker. Give the worker the artifact, rubric and sources only: the surface under test with its rendered DOM and accessibility tree, the re-run local check output, and the WCAG 2.2 AA rubric; strip author rationale along with prior audit verdicts, parent rationale, and the claimed fix. Record two-axis isolation (`parent-turn`: `verified` or `unverified`; `host-instructions`: `excluded` or `leaked (<carrier>)`). If the worker fails, times out, or returns nothing, retry once with a new read-only worker; a second failure records the recheck as `not run` and blocks conformance. Never recheck inline; never self-review; never fork or resume a reviewer.

Reject common rationalizations: passing an automated scan alone, claiming internal tools need no accessibility, deferring remediation after launch, adding `aria-label` on top of broken markup, or assuming a design system makes composition automatically accessible.

Watch for immediate red flags: clickable elements unreachable by Tab, color used as the only error or state cue, `outline: none` without a visible replacement, unlabeled inputs, skipped heading levels, autoplaying media without controls, un-trapped modals, and sub-`24x24` CSS px targets lacking spacing exceptions.

## Verification gate

Confirm every item before closing the audit:

- Local automated checks pass with zero Critical or Serious violations.
- Keyboard traversal covers Tab, Enter/Space, Escape, and Arrow keys in visual focus order with no traps.
- Screen-reader navigation (headings, landmarks, links, forms, live announcements) passed on a named browser + AT pair or is explicitly recorded `manual-untested`.
- Contrast ratios (>= 4.5:1 text, >= 3:1 large text and UI controls), 200% zoom, reduced motion, forced colors, `alt` attributes, form labels, and SC 2.5.8 target sizing hold.
- The rendered DOM and accessibility tree are rechecked after every remediation by the separate recheck worker, not inferred from the automated scan; the two-axis isolation fields are recorded and any unavailable recheck is recorded `not run`.

When a check still fails or a surface remains blocked, report the exact file, element, and failing criterion without claiming conformance.
