# Zoomable PR walkthrough map

Build a zoomable four-view HTML map of a pull request showing how changed files connect, when commits landed, where edits concentrate, and how review threads flow. Write one self-contained `index.html` with all assets bundled locally and no external network dependency. Everything stays local and reversible by deleting or overwriting the output directory.

## Inputs needed

- PR diff or branch diff (required): unified diff file, git range (`base..head`), or GitHub PR URL.
- API credentials (required only for a GitHub PR URL): `GITHUB_TOKEN` or an authenticated `gh` session, used read-only.
- Repository root (optional, defaults to working directory): used to resolve file paths.
- Output directory (optional, defaults to `./pr-walkthrough-site/`).

## Parse the diff into four views

Parse a supplied diff file or git range directly. For a GitHub PR URL, fetch diffs and review threads via `gh` or `GITHUB_TOKEN`, following `Link` pagination headers across every page and stopping on HTTP 403/429 rate limits. Extract every changed file path, hunk range, insertion count, and deletion count.

Build four views:

- File dependency graph: adjacency list connecting changed files that share an import or include relationship found in diff context lines.
- Commit timeline: commit hash, author, date, and subject for each commit in the range (or one synthetic commit for a standalone unified diff).
- Change heatmap: map each hunk to its file path and line range, bucket lines into 50-line blocks, and count insertions and deletions per block.
- Review thread flow: for a PR URL, group fetched review comments by file and position (empty when no URL is supplied).

## Generate and verify the self-contained site

Generate one `index.html` in the output directory containing all four views: an SVG file dependency graph with zoom/pan (`d3-zoom`), change-magnitude node colors, and edge bundling; a horizontal commit timeline with zoom, click-to-inspect, and tooltips; a heatmap grid of files by 50-line blocks colored by edit density; and a thread flow diagram along a vertical file axis. Give each view a guided tour as a JSON array of highlight steps inside a `<script>` tag. Inline CSS, inline JavaScript, and bundle D3 v7 locally inside a `<script>` tag with zero external `src` attributes or CDN links.

Open the written `index.html` and verify: no `src` points to an external URL, all four SVG containers exist, and every tour JSON array contains at least one step. If verification fails, fix the HTML and re-verify (up to three attempts before returning `non-converged`).

## Stop conditions

Return `blocked` with zero output on: unparseable diff, empty diff with zero changed files, GitHub auth failure (report HTTP status), rate limit (report limit and reset time), or pagination failure (report failing page and partial data).
