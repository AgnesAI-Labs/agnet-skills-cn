---
name: "good-readme"
name_zh: "优秀 README 编写"
description: "Use when the user asks to create, rewrite, review, or polish an open-source README. Produces one evidence-backed README.md in a fixed section order and checks it with five gates. Not for remote, credential, publish, deploy, or irreversible changes."
description_zh: "适用于用户要求创建、重写、评审或润色开源 README 时。会按固定章节顺序生成一份有证据支撑的 README.md，并用五项门禁检查。不适用于远程、凭据、发布、部署或不可逆变更。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "good"
  - "readme"
  - "development"
examples:
  - "Use good readme for this task"
  - "Help me apply good readme to my current project"
examples_zh:
  - "使用优秀 README 编写处理此任务"
  - "帮助我将优秀 README 编写应用到当前项目中"
---

# Good README

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

A README decides in seconds whether a stranger keeps reading. This skill writes one that says what the project does and why it differs, shows a runnable example, and gets the reader from a clean machine to a working result. Every claim in it comes from the repo, the user, or a measurement.

## Scope and safety

- Writes: only `README.md` in the local working copy, plus disposable previews and screenshots kept outside the working copy. Create `README.md` if it does not exist. Version control or editor history is the rollback.
- Reads: any project file, read-only HTTP GET or HEAD requests to check external links and badge URLs, and read-only views of the project's GitHub page and repository metadata.
- Never: push, publish, deploy, touch credentials, or mutate anything remote.
- Commands from the README run only locally. A command that would need credentials, a network write, or a system-wide change is not run; its gate result is blocked with the reason.

If a write partially fails, restore the file to its pre-write state before reporting the failure.

## Gather evidence first

Read the existing README if there is one, the package manifest (`package.json`, `go.mod`, `Cargo.toml`, `Package.swift`, `pyproject.toml`, `*.xcodeproj`, or the equivalent), the source entry points, the license file, and any benchmark or size data. List which facts are present (differentiators, numbers, sizes, supported platforms) and which are missing.

A fact the repo lacks and the user cannot supply stays out of the file. Never estimate a number or invent a differentiator. When a differentiator or number is missing, ask the user for it or for how to measure it.

Resolve intent before drafting. When the primary audience, project phase, or emphasized section is unclear, ask one question. If intent stays unresolvable, stop with `blocked: unresolvable-intent`.

## Pick the archetype

Infer the project archetype from its structure or from user-supplied metadata: library or package, CLI tool, web application or service, or desktop app. The archetype decides which core sections appear; `references/section-templates.md` lists them. If the structure matches no archetype and the user supplies none, ask; without an answer, stop with `blocked: unknown-archetype`.

## Follow one section order

Every README uses this order. Archetypes change only the core sections.

| Position | Section | Contents |
|----------|---------|----------|
| 1 | Title block (no heading of its own) | Project name, one-line tagline, optional badge row, opening paragraph, facts list, short example |
| 2 | Install | Copy-pasteable commands to add the project to a machine or an existing project |
| 3 | Quick start | The shortest path from installed to a working result |
| 4 | Core sections | Features and Usage first, then the archetype-specific sections from `references/section-templates.md` |
| 5 | Development | Local setup, test, and build, with a Contributing subsection (or a link to `CONTRIBUTING.md`) |
| 6 | License | License name and a link to its full text |

No top-level section goes before Install or after License. Install, Quick start, Features, Usage, Contributing, and License are never omitted. Features lists what the reader can do, beyond the few facts in the title block; Usage shows real use. When the project takes no outside contributions, the Contributing subsection says so in one line. Add a table of contents after the title block when the file runs past about two screens.

## Write the title block

The title block answers "what is this" before any heading, in four short parts:

1. Tagline: one line under the project name.
2. Opening paragraph: what the project does, how the reader benefits, and what differs from the alternatives. Source differentiators from the repo or the user.
3. Facts list: a few bullets, each led by one or two bold keywords and backed by concrete evidence such as a benchmark number, an exact size, a comparison with the closest alternative, or a screenshot or diagram that replaces a paragraph.
4. Example: 4 to 10 lines of usage with the output shown in a comment, so the reader sees the result without running anything. It illustrates; Install and Quick start do the real setup.

Put the badge row between the name and tagline line and the opening paragraph, following `references/badges.md`. Keep a badge only when project files prove its repository, workflow, registry package, license, or coverage integration, and prefer a plain statement of fact over a badge that says the same thing.

## Write Install and Quick start

Derive installation from project files: manifests, release configuration, build scripts. If no install path can be derived, stop and report `no-install-path` with the files checked.

Write every step as a copy-pasteable command; leave none implied. Then the author follows the path from scratch as if the project were unfamiliar, and fixes every gap. When a missing step or failing command cannot be resolved, mark the guide incomplete and stop.

Give each supported mode its own first verified outcome, where a mode is a distinct way to use the project (CLI, library API, or each supported framework binding). Show one primary example per mode in Quick start and link to alternatives instead of repeating them. Evidence for one mode does not establish another, so a CLI transcript cannot prove the library API works and a library snippet cannot prove the CLI parses its flags. Where a mode has no verified example, record that in the gate report instead of borrowing another mode's result.

Fill the core sections and Development from project files. Summarize and link to source locations rather than copying large blocks of code.

## Format for skimmers

- Headings carry the hierarchy, with consistent levels.
- Lists replace dense paragraphs.
- Bold appears in two places only: the keywords leading each facts bullet, and at most one or two must-not-miss lines elsewhere (a blockquote also works for those).
- Every code block names its language.

Reading only the headings and the bold text should still tell the story.

## Verify the rendered GitHub page

For GitHub-hosted Markdown, especially SDK selectors, badge links, diagram comparisons and quick starts, work read-only on GitHub and never change user display preferences or make a live page look fixed by injecting styles. Open the public repository page at the section fragment in a dedicated Chromium tab, wait for `article.markdown-body` and the relevant link because GitHub may scroll to the fragment after hydration, inspect the settled screenshot rather than the first frame, and keep the revision and URL with the evidence.

At 320 CSS pixels measure `innerWidth`, `document.documentElement.scrollWidth`, and the article, table and `<pre>` elements' `clientWidth` and `scrollWidth`, since matching document widths do not prove an inner table fits; check every actionable link's rectangles and the accessible names in `tab.ariaSnapshot('article.markdown-body')`. If users need a row and column header to tell identical archives apart, prefer a wrapping list of links individually naming OS, CPU and format, and verify the labels against the actual release assets, including macOS to darwin and x86-64 to amd64. For unpublished changes use a disposable local HTML preview rendered with `pandoc --fail-if-warnings -f gfm -t html5`, matching the live article class, available width, GitHub stylesheet URLs and the public root's actual `data-color-mode`, `data-light-theme`, `data-dark-theme` and `data-a11y-link-underlines` values; do not copy session material or scripts and label local screenshots as previews, not hosted evidence.

Check light and dark, reduced motion and keyboard focus. Run axe-core only in the local preview; an approximation such as github-markdown-css can report `link-in-text-block` in dark mode because it omits GitHub's link underline setting, so verify `getComputedStyle(link).textDecorationLine` on the actual hosted page and the preview and reproduce the observed GitHub setting on the local fixture rather than an arbitrary override. If it still fails on the host, report it, and scope any clean verdict to the preferences tested. For axe's incomplete `scrollable-region-focusable` result, Tab from the preceding link, check the focused element and outline, then press ArrowRight and verify `scrollLeft` changes; code blocks may scroll independently. Test disclosure expansion and collapse with Enter and Space, and report native screen reader use and actual browser zoom separately from an accessibility tree and CSS zoom.

After an authorized push, verify the exact published branch or commit on GitHub at the same width. For PR screenshots use `tab.screenshot({format:'png'})`, which returns a path; any crop needs the measured device pixel ratio, not just the CSS dimensions, and inspect the final PNG for partial lines. A screenshot attachment and a committed social card do not set the repository's live social preview; verify that separately with `gh repo view OWNER/REPO --json usesCustomOpenGraphImage,openGraphImageUrl`. For paired SVG renderers, a table can fit the article while shrinking one renderer to the width of its column heading: check for a fixed-width SVG paired with one that specifies `width="100%"` and a `viewBox`, and measure both displayed widths with `getBoundingClientRect()` after decoding; `naturalWidth` and the absence of horizontal scroll do not establish comparable scale. When equal display widths are called for, try one Markdown table per pair with a common source link in the header and one labeled image per row in a single column, because plain stacked paragraphs can stretch a tall percentage-sized SVG to the article while its fixed-width peer stays narrow; compare a portrait and a landscape pair before choosing and keep links to the original files. Open each disclosure, scroll lazy images into view and await `img.decode()`; at phone and desktop sizes check each pair has two nonempty images from the same source, widths agree within rounding when required, and no table overflows. Inspect labels at reading size, expand source disclosures too because GitHub renders a `mermaid` fence as a diagram, use a literal text fence when readers need the copyable syntax, and check that relative links in generated package READMEs still resolve to the same files.

## Check quality, then run the gates

Work through `references/quality-checklist.md` and fix every failure. Skip an item only when the README claims no such surface.

Then run the five gates. Each gets pass, fail, or blocked, with a concrete finding for every non-pass.

1. Commands: every command in Install and Quick start runs against the current project, including any folded or hidden setup lines the reader must run before the visible steps. A command that cannot run (missing binary, no network, needs credentials) is blocked with the reason.
2. Code: every runnable code sample typechecks or compiles against the current API and is checked against a named producer and revision, with the actual result recorded. Illustrative output and pseudocode are labeled as such and never reported as run; an example that cannot be checked is blocked, never verified.
3. Links: every relative link and heading fragment resolves in the repo. Every external link answers a read-only GET with a non-error status. Every badge URL returns HTTP 200 and not the shields "invalid" card.
4. Versions: no hardcoded package version, stale minimum, or "coming soon" for a shipped feature contradicts the manifest.
5. Order: the sections follow the fixed order, with nothing before Install or after License.

Claiming done while any gate fails or stays blocked is rejected. When only some gates pass, report which passed and which did not.

## What you hand back

- The edited `README.md`.
- The gate table with a finding for each non-pass.
- A terminal classification: `done` (passed on first check), `done-with-fixes` (passed after fixes), or `non-converged` (a gate still fails or is blocked), or one of the stop codes `no-install-path`, `blocked: unresolvable-intent`, `blocked: unknown-archetype`.
- When not done, the list of unsourced claims and the unresolved setup gaps.
