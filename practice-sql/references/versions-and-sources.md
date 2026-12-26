# SQL versions and sources

Grounded on 2026-12-12; the `sqlfluff` facts were rechecked on 2026-12-22.

This file covers tools and standards that span more than one engine. Engine versions, support windows, and their sources live in each engine file under `references/`.

## Standard

| Item | Edition | Published | Source |
|---|---|---|---|
| ISO/IEC 9075-1, SQL/Framework (SQL:2023) | Edition 6 | 2023-06 | https://www.iso.org/standard/76583.html |
| ISO/IEC 9075-15, SQL/MDA (multidimensional arrays) | Edition 2 | 2023-06 | https://www.iso.org/standard/84807.html |
| ISO/IEC 9075-16, SQL/PGQ (property graph queries) | Edition 1 | 2023-06 | https://www.iso.org/standard/79473.html |

SQL:2023 added the `JSON` data type (feature T801). Source: http://peter.eisentraut.org/blog/2023/04/04/sql-2023-is-finished-here-is-whats-new

## Tools

| Tool | Version | Released | Supported until | Source |
|---|---|---|---|---|
| sqlfluff | 4.6.1 | 2026-12-17 | monthly releases | https://pypi.org/project/sqlfluff/ |
| Atlas CLI | 1.4.0 | 2026-11-17 | two most recent minors | https://github.com/ariga/atlas/releases |
| sqruff | 0.44.0 | 2026-10-30 | none published | https://github.com/quarylabs/sqruff/releases |
| reladiff | 0.6.0 | 2025-03-04 (GitHub API `published_at`) | no later release found on 2026-12-12 | https://github.com/erezsh/reladiff/releases |

## Pick maintenance

Before each refresh, check each pick for archive status, open advisories, and release cadence, then record the date of the check. The cross-engine picks are `sqlfluff`, Atlas, and `reladiff`.

- `sqlfluff` 4.6.1: use this version or newer. GHSA-g4w3-ff5h-3c7q (high) lets a project's `.sqlfluff` run Python through `library_path` even with `--library-path none`, and the 4.6.0 source still has the flaw. OSV did not list this advisory on 2026-12-22, so read the repository's security page too. When you lint an untrusted project, pass `--library-path none` and still run the linter in a credential-free sandbox. It needs Python 3.10 or newer and ships under MIT. Install with `pip install sqlfluff`; add the `[rs]` extra for the Rust-backed parser and lexer. Its docs list 28 dialects; the labels used in this skill are `postgres`, `mysql`, `mariadb`, `sqlite`, and `tsql`.
- `sqruff` 0.44.0: Apache-2.0, written in Rust, distributed by Homebrew and as binaries. Its README gives `sqruff lint . --dialect postgres` as an example and lists no dialects, so its dialect coverage is not compared here. The pick stays `sqlfluff` for its documented dialect list and exit-code contract.
- Atlas 1.4.0: the community binaries carry Apache 2.0, while the default binaries ship under the Atlas MSA. The project supports only the two most recent CLI minors. The built-in analyzers run by default. Custom rules, `force` on a check, and the declarative review policy require Atlas Pro and `atlas login`. A `docker://` dev URL needs Docker.
- `reladiff`: MIT according to its GitHub metadata. Newest release v0.6.0, published 2025-03-04 per the GitHub API. Last commit on master was 2025-08-18, with no later release found on 2026-12-12.
- `datafold/data-diff`: MIT. Its README states that Datafold stopped developing and supporting it on 2024-05-17. Do not pick it for new code.

## Sources

- https://www.iso.org/standard/76583.html
- https://www.iso.org/standard/84807.html
- https://www.iso.org/standard/79473.html
- http://peter.eisentraut.org/blog/2023/04/04/sql-2023-is-finished-here-is-whats-new
- https://pypi.org/project/sqlfluff/
- https://pypi.org/pypi/sqlfluff/json
- https://docs.sqlfluff.com/en/stable/reference/dialects/
- https://docs.sqlfluff.com/en/stable/reference/cli/
- https://docs.sqlfluff.com/en/stable/usage/cli
- https://github.com/sqlfluff/sqlfluff/blob/main/CHANGELOG.md
- https://api.osv.dev/v1/querybatch
- https://atlasgo.io/lint/analyzers
- https://atlasgo.io/versioned/lint
- https://atlasgo.io/concepts/dev-database
- https://github.com/ariga/atlas/releases
- https://github.com/quarylabs/sqruff
- https://raw.githubusercontent.com/quarylabs/sqruff/main/README.md
- https://github.com/quarylabs/sqruff/releases
- https://github.com/erezsh/reladiff
- https://github.com/erezsh/reladiff/releases
- https://api.github.com/repos/erezsh/reladiff/releases/latest
- https://github.com/datafold/data-diff
- https://www.sqlite.org/lang.html
- https://www.sqlite.org/lang_returning.html
- https://www.sqlite.org/gencol.html
- https://www.sqlite.org/windowfunctions.html
- https://www.sqlite.org/json1.html
- https://learn.microsoft.com/en-us/sql/t-sql/statements/merge-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/queries/output-clause-transact-sql
- https://mariadb.com/docs/server/reference/sql-statements/data-manipulation/inserting-loading-data/insert.md
- https://dev.mysql.com/doc/refman/8.4/en/insert.html
- https://dev.mysql.com/doc/refman/8.4/en/create-table-generated-columns.html
- https://dev.mysql.com/doc/refman/8.4/en/window-functions-frames.html
- https://atlasgo.io/skills/atlas/references/lint.md
- https://github.com/erezsh/reladiff/commits/master
