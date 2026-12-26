# Review evidence mechanics

Load this reference when a pull request or merge request includes, generates, or uploads a recording, screenshot, terminal capture, or D2 diagram. All tool versions, flags, limits, and upload behaviors below were verified against official documentation and CLI builds on 2026-12-12.

## Diagrams with D2 to SVG

Never embed a Mermaid fenced block in a PR or MR body, and never leave raw `.d2` source as the only artifact. Render D2 source to SVG with D2 (`v0.11.0` or later, the first release with the `--title` and `--description` flags mentioned below) and prove the SVG compiled cleanly before linking it.

1. Validate and check formatting on the source file:

```shell
d2 validate --max-warnings 0 diagram.d2
d2 fmt --check diagram.d2
```

2. Render with one deterministic command (`elk` handles nested containers and layered flows cleanly; `dagre` and `tala` are also built in; `--theme=0` is Neutral Default and `--dark-theme=200` is Dark Mauve; `--pad=24` trims default 100px whitespace; `--sketch=false` keeps lines crisp; add `--title` and `--description` when accessible SVG metadata is helpful):

```shell
d2 --layout=elk --theme=0 --dark-theme=200 --pad=24 --sketch=false diagram.d2 diagram.svg
```

3. Prove the SVG rendered cleanly (command exited 0, file is non-empty, and XML parses with `<svg` as the root element):

```shell
test -s diagram.svg && python3 -c "import sys, xml.etree.ElementTree as ET; tag = ET.parse(sys.argv[1]).getroot().tag; assert tag == 'svg' or tag.endswith('}svg'), tag" diagram.svg
```

Light and dark themes:

- Default single-SVG path: `--theme=0 --dark-theme=200` embeds `prefers-color-scheme: dark` CSS inside one SVG file. This works with standard Markdown `![Flow diagram](./diagram.svg)` and with `gh --attach`.
- Separate light and dark SVGs on GitHub: GitHub Markdown supports `<picture>` with `<source media="(prefers-color-scheme: dark)" srcset="...">`, `<source media="(prefers-color-scheme: light)" srcset="...">`, and a fallback `<img alt="..." src="...">`. Render two files (`--theme=0` for light and `--theme=200` for dark, omitting `--dark-theme`). Because `gh --attach` rewrites Markdown references only and does not rewrite raw HTML `<picture>` attributes, commit both SVGs on the PR branch under an explicit directory (for example `docs/pr-evidence/`) and point `srcset` and `src` at their commit-SHA relative URLs (`../blob/<commit-sha>/docs/pr-evidence/diagram-dark.svg?raw=true`).
- Separate light and dark SVGs via `<picture>` on GitLab: `unconfirmed on 2026-12-12` in official GitLab Markdown docs; use the single `--theme=0 --dark-theme=200` SVG there.

## Capturing recordings and static views

Use one maintained tool per surface, keep recordings short (focused on the single behavior changed), and verify each output file is non-empty before referencing it.

- Terminal recordings and captures: Charmbracelet `vhs` (`v2.0.0`, released 2026-12-04). VHS v2 drives the shell directly on its built-in terminal emulator (CVT) with no `ttyd` or headless Chrome dependency, runs from a reproducible `.tape` script, and writes `.mp4`, `.webm`, `.gif`, or `.png` screenshots directly so the output attaches to GitHub or GitLab without a separate conversion step.
- Browser recordings and screenshots: Playwright (`v1.66.0`, released 2026-12-10). Capture short clips headlessly with `await page.screencast.start({ path: 'clip.mp4' })` and `await page.screencast.stop()` on Chromium (built-in AV1 MP4 encoder, no external FFmpeg) or `path: 'clip.webm'` (VP9, all browsers), or configure `browser.newContext({ recordVideo: { dir: 'videos/' } })` (saves `.webm` on context close). Capture static UI states with `await page.screenshot({ path: 'state.png' })`. GitHub notes that H.264 `.mp4` has the widest cross-browser video playback support; `.webm` (VP9) plays across Chromium and Firefox on both GitHub and GitLab.

## Uploading to GitHub pull requests

GitHub CLI `gh` (`v2.99.0`+; verified on `gh` `v2.107.0`) supports uploading local images and videos directly with `--attach` on `gh pr create`, `gh pr edit`, and `gh pr comment`.

Capabilities and limits:

- Accepted extensions (9 total): images `.png`, `.jpg`, `.jpeg`, `.gif`, `.webp`, `.svg` (10 MB max each); videos `.mp4`, `.mov`, `.webm` (10 MB max on free plans; 100 MB max on paid plans for organization members, outside collaborators, or paid-plan users). Up to 50 `--attach` files per command.
- Inline rewriting: write normal Markdown references in `"$BODY_FILE"` pointing at local paths (`![Auth flow](./diagram.svg)` for images and SVGs; standalone `![](./clip.mp4)` as the sole content of its paragraph for an inline video player). Pass the same local path via `--attach ./diagram.svg` or `--attach ./clip.mp4`. `gh` uploads each file to `github.com/user-attachments/assets/...` and rewrites the Markdown destination in place while keeping image alt text. Any attached file not referenced in the body is appended at the end.
- Video syntax rules: videos take no alt text (`#alt` is rejected). A standalone `![](./clip.mp4)` paragraph becomes a bare URL that renders as a player; an inline reference inside a sentence becomes a link; reference-style video images (`![][clip]` with `[clip]: ./clip.mp4`) are rejected.
- Path resolution: relative destinations in `--body-file` resolve against the body file directory first, then the working directory where `gh` runs.
- SVG rendering and sanitization on GitHub: `.svg` uploads through `--attach` and also renders from repository URLs, with inline scripting and animation disabled; Firefox may have rendering issues on some SVGs. On private repositories, `raw.githubusercontent.com` URLs fail through GitHub's Camo proxy; use `gh --attach` (`user-attachments`) or PR-relative blob URLs (`../blob/<commit-sha>/<path>?raw=true`), which authenticate with the viewer's session.

What `gh` and the GitHub API cannot upload:

- No standalone public REST or GraphQL API exists to upload `user-attachments` without `gh --attach`. `gh pr create --attach` cannot be combined with `--web` or `--dry-run`.
- Permission and host limits (`cli/cli#14302`, open): `--attach` works only on GitHub.com and GHE.com data-residency tenants and requires `WRITE`, `MAINTAIN`, or `ADMIN` permission on the target repository (`READ` and `TRIAGE` get HTTP 404). Fork PRs targeting an upstream repository where the author has only `READ` access, GitHub Enterprise Server, and unsupported GitHub App tokens cannot use `--attach`.
- Non-media file types (`cli/cli#15025`, open): PDFs, logs, archives, audio, and code files are rejected both locally and by the upload endpoint (HTTP 422).
- Raw HTML tags: `gh --attach` rewrites Markdown links and images only; it does not rewrite local paths inside raw HTML `<picture>`, `<source srcset>`, or `<img src>` elements.
- Partial failures and persistence: uploads stop at the first failure; earlier uploaded files are still written to the PR, the PR URL prints, and `gh` exits non-zero. Removing a link from a PR description does not delete an uploaded `user-attachments` asset.

True fallbacks when `gh --attach` cannot run:

- For D2 SVGs: commit the rendered `.svg` (and `.d2` source if the repo keeps diagram sources) on the PR branch under an explicit directory (for example `docs/pr-evidence/<name>.svg`), list those files in the commit and the step 9 record, and reference them in the PR body by full commit SHA (`../blob/<commit-sha>/docs/pr-evidence/<name>.svg?raw=true`, or inside `<picture>` for light/dark variants).
- For recordings or screenshots that do not belong in git history: leave an explicit placeholder in the PR body (for example `<!-- attach ./clip.mp4 in the GitHub PR editor -->`) and tell the user the exact local file path to drag and drop into the PR description box in the browser. Never commit video binaries to the branch unless the repository already tracks them, and never report an upload that did not run.

## Uploading to GitLab merge requests

Use the stable Project Markdown Uploads REST API through `glab api`:

```shell
glab api --method POST "projects/<url-encoded-target-project>/uploads" --form "file=@./diagram.svg"
```

The endpoint returns JSON with `id`, `alt`, `url` (`/uploads/<secret>/<filename>`), `full_path` (`/-/project/<id>/uploads/<secret>/<filename>`), and `markdown` (`![alt](/uploads/<secret>/<filename>)`).

Rules and limits:

- Placement: paste the returned `markdown` string directly into `"$BODY_FILE"` at the intended section before running `glab mr create --description-file "$BODY_FILE"` or `glab mr update --description-file "$BODY_FILE"`.
- Fork MRs: upload to the target project (not the fork) so the relative `/uploads/...` reference resolves inside the MR on the target project. Across different projects, replace `url` with `https://<host><full_path>`.
- Size, rate limits, and state: default max attachment size is 100 MB (instance-configurable via `max_attachment_size`). GitLab 19.6+ enforces a default 10,240 MB per 24-hour upload limit on GitLab.com (`429 Too Many Requests` when exceeded). Archived projects and projects pending deletion return `403 Forbidden`.
- Videos: GitLab Flavored Markdown turns `![alt](url)` into an inline video player for `.mp4`, `.m4v`, `.mov`, `.webm`, and `.ogv`.
- SVG caveat: GitLab classifies `.svg` as a non-media upload rather than inline media (unlike PNG or MP4), enforces project-viewer authentication on non-media uploads in private and internal projects, and strips unsafe HTML and scripts via its Banzai pipeline. Upload via `POST /projects/:id/uploads` or commit the rendered `.svg` on the MR branch referenced by commit SHA, then verify the link in read-back.
- Experimental `glab --attach` flag: `glab mr create --attach` and `glab mr update --attach` exist (observed in `glab` `1.138.0`) and upload to the target project, but GitLab marks `--attach` as Experimental ("might be unstable or removed at any time") and it only appends at the end of the description. Prefer `glab api` `/uploads` for stable inline placement.
- Fallback when API upload is blocked (for example insufficient project role or instance policy): commit rendered SVGs on the branch under an explicit path referenced by commit SHA, or leave a named placeholder and ask the user to attach the video or screenshot in the GitLab MR editor.

## Media preview checklist

Include one line per media file in the step 9 record, next to the byte length and SHA-256 digest that step 9 requires:

```text
Media:
- diagram.svg (18 KB) -> GitHub user-attachments via gh --attach (referenced in ## Architecture)
- demo.mp4 (2.4 MB) -> user drag-and-drop placeholder in ## Demo (fork PR has READ access on upstream)
```
