# Risk-first PR canvas and HTML review

Render a pull request locally with risky hunks up front and harmless ones after, either as a `.canvas` artifact in the working directory (`format: canvas`, default) or as a standalone HTML page served on loopback (`format: html`). Everything stays local and reversible by deleting the output file. GitHub `gh` calls in `html` mode are read-only.

## Inputs needed

- `format`: `canvas` (default) or `html`.
- For `canvas`: the PR's unified diff as a file path or piped content (required), plus optional title, description, and linked issue text.
- For `html`: a GitHub PR web URL or `owner/repo#<number>` (required), plus an authenticated `gh` CLI.

## Parse and sort hunks by risk

For `canvas`, parse the unified diff into hunks grouped by file. For `html`, extract `{owner}`, `{repo}`, `{number}` and run these three read-only queries concurrently:

```bash
gh api repos/{owner}/{repo}/pulls/{number} --jq '{title, body, user: .user.login, state, additions, deletions, changed_files, base: .base.ref, head: .head.ref}'
gh api repos/{owner}/{repo}/pulls/{number}/files --paginate --jq '.[] | {filename, status, additions, deletions, patch}'
gh api repos/{owner}/{repo}/pulls/{number}/comments --jq '.[] | {user: .user.login, body, path, line}'
```

If extraction fails, any query fails, or the metadata or files query returns empty, stop with nothing written. An empty comments result means the PR has no review comments; continue without them.

Classify every hunk: risky hunks touch control flow, error handling, concurrency, public API boundaries, security-sensitive paths, or data-integrity logic; safe hunks are documentation-only, import reordering, formatting, or trivial renames with no behavioral change. In `html` mode, incorporate review comments into the risk judgment. Classify ambiguous hunks as risky, explain why in the annotation, and drop none. Mark moved code blocks (3 or more consecutive lines deleted in one place and added identically elsewhere) as moved rather than as a delete plus an add, and mark near-matches (moved with a small edit) distinctly. Preserve file order from the diff, placing risky hunks first inside each file. Give every hunk a block carrying file path, line range, diff text, and risk annotation.

## Assemble, write, and serve

- Canvas: open with a PR metadata summary header, then risky hunk sections, then safe hunk sections, written to `<pr-identifier>.canvas` in the working directory (overwriting any prior canvas for the same PR).
- HTML: write one self-contained HTML5 document to `/tmp/pr-review-<number>.html` with no scratch files or external templates: header (title, PR number, author, stats), plain-English summary box, core file sections with annotations and diffs, boilerplate files collapsed by default, verbose code led by a plain-English or short-pseudocode summary of the algorithm with the full diff collapsed below it, and a review checklist. Embed CSS and JavaScript mapping `<div data-diff="<target>">` placeholders to an in-memory JSON patch map with `<`, `>`, and `&` escaped so patch text cannot close the script element. Serve via `python3 -m http.server 8432 --bind 127.0.0.1` in `/tmp` (trying `8433`, then `8434` if occupied) and report the URL.

## Stop conditions

- Empty or unparseable diff: report zero hunks found; write nothing.
- More than 500 hunks: report the count and recommend splitting the PR; write no partial canvas.
- Permission denied: report path and error.
- `gh` missing, unauthenticated, PR missing, network error, or rate limit (`html`): report the error verbatim and stop.
- Ports 8432 through 8434 all occupied: report the failure and last port tried.
