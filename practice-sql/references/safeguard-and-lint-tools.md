# Safeguard and lint tools

Grounded on 2026-12-12; the `sqlfluff` and `tsqllint` versions were rechecked on 2026-12-22.

Rule for picking: strongest static guarantee first, then first-party, then adoption. Never pick a pre-release. Cross-engine defaults stay `sqlfluff`, Atlas, and `reladiff` to match the picks in `SKILL.md`; engine rows below scope them, they do not replace them.

## Pick by job

| Job | Pick | Replaces | Why in one clause |
|---|---|---|---|
| Statement lint and format, all engines | `sqlfluff` 4.6.1 (2026-12-17) | `sqruff` | `sqlfluff` documents 28 dialects and a 0, 1, 2 exit contract, while `sqruff` is faster but its README shows only a postgres example with no dialect list. |
| Statement lint, SQL Server | `sqlfluff --dialect tsql` | `tsqllint` 1.16.0 | `tsqllint` has no release since 2024-09-19 (GitHub and NuGet; npm stops at 1.15.3), while `sqlfluff` is released monthly. |
| Migration lint, cross-engine default | Atlas CLI 1.4.0 (2026-11-17) | a migration file reviewed by eye | Built-in analyzers run by default and flag destructive, backward-incompatible, locking, and data-dependent changes. |
| Migration lint, Postgres | `squawk` 2.75.0 (2026-12-07) alongside Atlas | Atlas alone for Postgres lock rules | `squawk` ships lock-aware rules such as `require-concurrent-index-creation` that catch blocking DDL a generic planner misses. |
| Migration lint, Django | `django-migration-linter` 7.0.0 (2026-11-15) | eyeballing generated SQL | It checks each migration for backward-incompatible operations and exits 1 on errors. |
| Migration guard, Rails | `strong_migrations` 3.0.0 (2026-12-06) | unguarded `rails db:migrate` | It blocks dangerous operations by default and only runs them inside `safety_assured`. |
| Schema lint, MySQL and MariaDB | `skeema lint` 1.14.2 (2026-10-29) | ad hoc DDL review | It checks every schema object against configurable rules and verifies DDL in a workspace database. |
| Online schema change, Postgres | `pgroll` 0.16.3 (2026-09-08) | `reshape` | `pgroll` has the fresher release with multi-version schemas and instant rollback. |
| Online schema change, MySQL | `gh-ost` 1.1.11 (2026-08-17) | `pt-online-schema-change` | `gh-ost` copies with no triggers on the hot table, while `pt-online-schema-change` adds triggers and refuses tables that already have them. |
| Online schema change, Vitess only | Vitess Online DDL v24.0.6 (2026-12-02) | unmanaged Vitess schema changes | `ApplySchema` with a `ddl_strategy` runs audited online migrations with `VDiff` validation. |
| Destructive-statement guard on the server, Postgres | `safeupdate` extension, an event trigger abort for `DROP`, and a `BEFORE TRUNCATE` trigger or a revoked `TRUNCATE` privilege | code review alone | The server rejects WHERE-less writes and blocked DDL even when every client forgets. |
| Destructive-statement guard on the server, MySQL | `sql_safe_updates` | client-side discipline | First-party server setting errors on UPDATE and DELETE without a key or LIMIT. |
| Guard in the client session, Postgres | `psql` with `ON_ERROR_STOP=1` for every script, and single-transaction mode for transactional files only | default autocommit scripting | Script errors exit 3; a transactional file rolls back instead of half-applying. A file that holds `CREATE INDEX CONCURRENTLY` cannot run in single-transaction mode. |
| Guard in the client session, SQL Server | `sqlcmd -b` | default continue-on-error | Errors set ERRORLEVEL 1 so the batch stops. |
| Injection analysis of application code | `semgrep` v1.189.0 (2026-12-09) with `--config auto --error` | grepping for string-built SQL | Per-framework taint rules run in seconds and exit 1 on findings. |
| Typed-query guarantee, generated code (`sqlc`) | `sqlc vet` plus generated code | raw SQL strings in code | `sqlc vet` checks queries against CEL rules and the optional `db-prepare` rule, and generated code carries the schema types. |
| Typed-query guarantee, Rust | `sqlx` 0.9.1 (2026-11-18) | unchecked query strings | `query!` macros verify each query against a live database at compile time. |
| Schema and query tests, Postgres | `pgTAP` 1.3.4 (2025-10-04) | untested migrations | TAP assertions run by `pg_prove` in CI. |
| Schema and query tests, SQL Server | `tSQLt` 1.0.5873.27393 | untested procedures | Unit tests run inside the database. |
| Query fuzzer | `sqlsmith` v1.5 | hand-written edge cases | Random query generation finds crashes the suite never thought of. |
| Query corpus | `sqllogictest` suite via the `dolthub/sqllogictest` runner | engine-specific spot checks | Millions of shared logic assertions run against any engine with a harness. |
| Data diff before and after a backfill | `reladiff` 0.6.0 | `datafold/data-diff` | Datafold stopped developing and supporting its tool on 2024-05-17. |

## Commands that can fail

```sh
timeout 120 sqlfluff lint --dialect <label> <path>
timeout 120 sqlfluff parse --dialect <label> <file.sql>
timeout 300 squawk migrations/*.sql
timeout 120 eugene lint --git-diff=main --format plain migrations/
timeout 300 atlas migrate lint --dir file://<migrations-dir> --dev-url "<scratch-url>"
timeout 300 python manage.py lintmigrations
timeout 120 skeema lint <environment>
timeout 120 semgrep scan --config auto --error
timeout 300 gosec ./...
timeout 120 sqlc vet
timeout 300 pg_prove -U postgres sql/*.sql
timeout 600 sqlsmith --verbose --target="<connstr>"
timeout 300 sqlcmd -b -Q "EXEC tSQLt.RunAll"
timeout 600 bundle exec rails db:migrate
out=$(timeout 600 reladiff <db1-uri> <table1> <db2-uri> <table2> -k <key> -c <column> 2>&1) && ! printf '%s\n' "$out" | grep -qE 'ERROR|^[+-] '
```

Dialect labels for `sqlfluff`: `postgres`, `mysql`, `mariadb`, `sqlite`, `tsql`. `sqlfluff lint` exits 1 on a rule violation or an unparsable file and 2 on a configuration or internal error. The `.squawk.toml` key `fail_on_violations = true` sits under `[upload_to_github]`; the docs publish no numeric exit code, so gate CI on `--reporter json` output. `eugene lint` exits with failure on any hint; `--accept-failures` disables that. `atlas migrate lint` exits non-zero when a check configured as an error fails; `<scratch-url>` is an empty scratch database, never the live one. `python manage.py lintmigrations` exits 1 when any migration has errors. `skeema lint` exits 0 only when no errors or warnings were emitted. `semgrep` exits 1 on findings with `--error` and 2 on failure. `gosec` exits 1 on an unsuppressed finding; `-no-fail` forces 0. `sqlc vet`, `pg_prove`, `sqlsmith`, `reladiff`, and `bundle exec rails db:migrate` report through their output; treat any reported error as failure. `sqlcmd -b -Q "EXEC tSQLt.RunAll"` fails when the suite raises its statistics error, which `-b` turns into a non-zero exit. `bundle exec rails db:migrate` fails when `strong_migrations` raises on a dangerous operation.

Online changes are not lint commands; run them with the same time-bound habit:

```sh
timeout 600 pgroll --postgres-url <url> init
timeout 3600 gh-ost --user=<u> --host=<replica> --database=<db> --table=<t> --alter="<ddl>" --test-on-replica
timeout 3600 vtctldclient ApplySchema --ddl-strategy "vitess" --sql "<ddl>" <keyspace>
```

## Safety rules to turn on

- `squawk` in `.squawk.toml`: `require-concurrent-index-creation`, `require-concurrent-index-deletion`, `ban-drop-column`, `ban-drop-database`, `require-table-schema`, `adding-field-with-default`, `constraint-missing-not-valid`; set `assume_in_transaction = true` and `[upload_to_github] fail_on_violations = true`.
- Atlas: destructive `DS101` to `DS103`, backward-incompatible `BC101` to `BC104`, the concurrent index analyzer with the `atlas:txmode none` directive on concurrent index files, data-dependent `MF101` to `MF104`, transaction safety `TX101`, MySQL `MY101` and up, and injection screening `SA101`.
- `django-migration-linter`: codes `NOT_NULL`, `DROP_COLUMN`, `DROP_TABLE`, `RENAME_COLUMN`, `RENAME_TABLE`, `ALTER_COLUMN`, `ADD_UNIQUE`; ignore with `--exclude-migration-tests` only with a recorded reason.
- `strong_migrations`: default blocks on removing a column, changing a column type, renaming, adding an index non-concurrently, adding unique and exclusion constraints, enforcing constraints on existing rows, and MySQL copy and locking operations; permit single steps with `safety_assured`.
- `skeema lint`: `lint-pk`, `lint-pk-type`, `lint-reserved-word`, `lint-zero-date`, `lint-auto-inc`, `lint-charset` with explicit `allow-*` lists.
- `eugene`: hints such as `E1` (validating a new constraint blocks all table access; add it `NOT VALID`, then `VALIDATE CONSTRAINT`); run `eugene trace` to watch real lock behavior in a rolled-back transaction.
- Postgres server: load `safeupdate` via `shared_preload_libraries`, plus `CREATE EVENT TRIGGER ... ON ddl_command_start` with a `WHEN TAG IN (...)` filter and `RAISE EXCEPTION` to forbid `DROP`. Event triggers do not fire for `TRUNCATE`, so guard it per table with `REVOKE TRUNCATE` or a statement-level `BEFORE TRUNCATE` trigger that raises.
- MySQL server: `SET SESSION sql_safe_updates = 1`, or `mysql --safe-updates` for interactive work.
- Postgres client: `psql -v ON_ERROR_STOP=1 -1 -f migration.sql` for transactional files (drop `-1` for a file that holds `CREATE INDEX CONCURRENTLY` or another command barred from a transaction block), and `\set AUTOCOMMIT off` for manual sessions.
- SQL Server client: `sqlcmd -b -i script.sql`, plus `-V` to set the severity floor.
- `semgrep`: `python.django.security.injection.sql.sql-injection-using-rawsql`, `python.lang.security.audit.sqli.psycopg-sqli`, `go.lang.security.audit.sqli.gosql-sqli`, `go.lang.security.audit.sqli.pgx-sqli`, `java.lang.security.audit.sqli.jdbc-sqli`, `ruby.rails.security.audit.sqli.ruby-pg-sqli`, `cpp.lang.security.sql.sql-injection`, and the `csharp.*.sqli.*` family.
- `gosec`: `G201` SQL string formatting and `G202` risky string concatenation; both run by default.
- `bandit`: `B608` hardcoded SQL expressions; runs in default profiles.
- CodeQL: the `<language>/sql-injection` queries for Python, JavaScript, Go, Java, C#, C++, and Ruby as the deeper taint pass where `semgrep` is not enough.
- `sqlc`: the `sqlc/db-prepare` rule with `strict_function_checks` and `strict_order_by`.
- `sqlx`: `query!` macros with `DATABASE_URL` at build time or checked-in metadata for offline mode.
- `pgTAP`: `plan` with `ok`, `is`, and `throws_ok` assertions around every migration under test.
- `sqlsmith`: run as an underprivileged user; it can terminate back ends.

## Limits

- `sqlfluff`, `shandy-sqlfmt`, `sql-formatter`, and `pg_format` format text or check style. None of them knows about locks, blocking DDL, or missing `WHERE`. `shandy-sqlfmt` covers only `select`, `delete`, `grant`, `revoke`, and `create function`.
- `squawk` and `eugene` are Postgres only. `squawk` reads migration files, so it can false-positive on tables it cannot see; `eugene lint` has the same blind spot, which `eugene trace` closes by executing in a transaction.
- Atlas needs a scratch database via `--dev-url` and Docker for the `docker://` forms. Custom rules, `force`, and the declarative review policy need Atlas Pro.
- `strong_migrations` and `django-migration-linter` only cover their frameworks. `django-migration-linter` generates SQL per configured database, so lint each back end you ship.
- `skeema lint` needs a workspace database server and covers MySQL and MariaDB only.
- `safeupdate` has no tagged release and one maintainer; pin and mirror it before trusting it.
- Event triggers catch DDL, not DML and not `TRUNCATE`. `sql_safe_updates` catches keyless UPDATE and DELETE, not keyless SELECT or heavy joins.
- `psql` and `sqlcmd` guards only work when every invocation carries the flags; one bare call silently drops the protection.
- `semgrep`, CodeQL, `bandit`, and `gosec` read application code, not migrations. `semgrep` rules are pattern and taint based and can false-positive on safe builders; CodeQL needs a built database per language.
- `sqlc` and `sqlx` guarantee query shape, not migration safety. `sqlx` needs a live development database at build time or checked-in offline metadata.
- `pgTAP` and `tSQLt` test what you assert; they do not find missing assertions. `tSQLt` is licensed under Apache 2.0 (tSQLt README).
- `sqlsmith` finds crashes, not wrong-but-plausible results. `sqllogictest` checks shared logic; expected results are engine specific and need regeneration per engine.
- Bytebase SQL review runs inside change plans, not as a local CLI, so it cannot gate a pull request without Bytebase in the loop.
- `SQLCheck`, `tsqllint`, `reshape`, and `pt-online-schema-change` are not picks above.

## Sources

- https://pypi.org/project/sqlfluff/
- https://docs.sqlfluff.com/en/stable/reference/dialects/
- https://docs.sqlfluff.com/en/stable/usage/cli
- https://github.com/quarylabs/sqruff
- https://pypi.org/pypi/shandy-sqlfmt/json
- https://github.com/tconbeer/sqlfmt
- https://github.com/darold/pgformatter
- https://registry.npmjs.org/sql-formatter
- https://github.com/sql-formatter-org/sql-formatter
- https://registry.npmjs.org/tsqllint
- https://github.com/tsqllint/tsqllint
- https://github.com/jarulraj/sqlcheck
- https://github.com/sbdchd/squawk
- https://squawkhq.com/docs/
- https://squawkhq.com/docs/rules
- https://github.com/ariga/atlas/releases
- https://atlasgo.io/lint/analyzers
- https://atlasgo.io/versioned/lint
- https://rubygems.org/api/v1/versions/strong_migrations.json
- https://github.com/ankane/strong_migrations
- https://pypi.org/pypi/django-migration-linter/json
- https://github.com/David-Wobrock/django-migration-linter
- https://registry.npmjs.org/schemalint
- https://github.com/kristiandupont/schemalint
- https://www.bytebase.com/docs/sql-review/
- https://www.bytebase.com/docs/sql-review/review-rules
- https://github.com/skeema/skeema
- https://www.skeema.io/docs/commands/lint/
- https://github.com/kaaveland/eugene
- https://kaveland.no/eugene/
- https://github.com/github/gh-ost
- https://docs.percona.com/percona-toolkit/pt-online-schema-change.html
- https://github.com/xataio/pgroll
- https://github.com/fabianlindfors/reshape
- https://github.com/vitessio/vitess/releases
- https://vitess.io/docs/user-guides/schema-changes/managed-online-schema-changes/
- https://endoflife.date/api/v1/products/vitess/
- https://dev.mysql.com/doc/refman/8.4/en/server-system-variables.html
- https://github.com/eradman/pg-safeupdate
- https://www.postgresql.org/docs/current/sql-createeventtrigger.html
- https://www.postgresql.org/docs/current/app-psql.html
- https://learn.microsoft.com/en-us/sql/tools/sqlcmd/sqlcmd-utility
- https://github.com/semgrep/semgrep
- https://semgrep.dev/docs/cli-reference
- https://codeql.github.com/codeql-query-help/
- https://pypi.org/pypi/bandit/json
- https://bandit.readthedocs.io/en/latest/plugins/b608_hardcoded_sql_expressions.html
- https://github.com/securego/gosec
- https://github.com/sqlc-dev/sqlc
- https://docs.sqlc.dev/en/v1.31.1/reference/cli.html
- https://docs.sqlc.dev/en/v1.31.1/reference/config.html
- https://crates.io/api/v1/crates/sqlx
- https://github.com/launchbadge/sqlx
- https://github.com/theory/pgtap
- https://pgtap.org/documentation.html
- https://tsqlt.org/download/
- https://github.com/anse1/sqlsmith
- https://duckdb.org/docs/1.4/dev/sqllogictest/intro
- https://github.com/dolthub/sqllogictest
- https://api.osv.dev/v1/querybatch
- https://endoflife.date/api/v1/products/
- https://raw.githubusercontent.com/tSQLt-org/tSQLt/master/README.md
- https://squawkhq.com/docs/cli
