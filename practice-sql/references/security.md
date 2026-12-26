# Security across engines

Grounded on 2026-12-12.

Read this file when the task handles untrusted input, authentication, secrets, or result logging. It extends `SKILL.md` safeguards 1, 9, and 12 with the per-engine forms. Where a row says nothing about an engine, that engine keeps the `SKILL.md` rule with no extra form.

## Dynamic SQL stays split into code and data

| Engine | Unsafe form | Safe form |
|---|---|---|
| PostgreSQL | `'SELECT * FROM ' \|\| tbl \|\| ' WHERE id = ' \|\| user_input` | values as bound parameters; identifiers through `format('... %I ...', ident)` or `quote_ident(ident)` |
| MySQL, MariaDB | unquoted or double-quoted dynamic identifiers under default `sql_mode` | values as bound parameters; identifiers in backticks; note `ANSI_QUOTES` in `sql_mode` turns `"..."` into identifiers |
| SQL Server | `'...' + @name + '...'` run with `EXEC (` | values as bound parameters; identifiers through `QUOTENAME(@name)` |
| SQLite | host-language string building for table or column names | values as bound parameters; names against a fixed allowlist in the host language; the SQLite pages opened today name no server-side quoting function |

```sql
SELECT quote_ident('Foo bar');
-- quote_ident returns "Foo bar", quoted only because the space needs it
```

```sql
SELECT QUOTENAME('orders; DROP TABLE users--');
-- SQL Server returns the input wrapped so it parses as one identifier
```

## Second-order injection re-quotes on every use

A value that arrived safely through a bound parameter turns unsafe when later code concatenates it into dynamic SQL. Quote on every use, not only on entry.

| Engine | Unsafe shape | Safe shape |
|---|---|---|
| PostgreSQL | stored `tbl` later spliced into `EXECUTE 'SELECT * FROM ' \|\| tbl` | `EXECUTE format('SELECT * FROM %I', tbl)` or `quote_ident(tbl)` at the splice site |
| MySQL, MariaDB | stored name spliced into `CONCAT('SELECT * FROM ', name)` | backtick-quote at the splice site, or reject names outside the allowlist |
| SQL Server | stored name spliced into dynamic SQL | `QUOTENAME(@stored)` at the splice site |
| SQLite | stored name spliced into host-built SQL | allowlist check at the splice site |

## Roles stay narrow, owners stay subject where the engine says so

See `SKILL.md` safeguard 9 for the role rule. These rows add the engine checks.

| Engine | Unsafe form | Safe form |
|---|---|---|
| PostgreSQL | table owner assumed exempt from every policy | table owners bypass row security by default, but `ALTER TABLE ... FORCE ROW LEVEL SECURITY` makes the owner subject too; roles with `BYPASSRLS` always bypass, so grant it to almost nobody |
| PostgreSQL | `SECURITY DEFINER` function with the caller's `search_path` | set a fixed `search_path` with `pg_temp` last (for example `SET search_path = admin, pg_temp`, since `pg_temp` is searched first by default), and revoke `EXECUTE` from `PUBLIC` in the same transaction |
| SQL Server | `db_datareader` treated as a narrow reader | `db_datareader` reads every user table and view; grant `SELECT` on named schemas instead |
| SQL Server | `dbo` or `db_owner` assumed to see all rows | filter and block predicates apply to `dbo` and `db_owner` too; write the policy to allow troubleshooting rows explicitly |
| MySQL, MariaDB | one account for app, migration, and dump | separate reporting (`SELECT` only), application, and migration accounts; the engine file names each grant |

## Row-level security only where the engine has it

| Engine | Form |
|---|---|
| PostgreSQL | `CREATE POLICY name ON t FOR SELECT TO analyst USING (owner = current_user)` with `WITH CHECK` on writes; `PERMISSIVE` policies add up, `RESTRICTIVE` policies all must pass; with no policy after `ENABLE ROW LEVEL SECURITY`, the default-deny policy hides every row; set `row_security = off` for backups or dumps so PostgreSQL errors instead of silently omitting filtered rows |
| SQL Server | `CREATE SECURITY POLICY` over an inline table-valued function; `FILTER` predicates hide rows from reads, `BLOCK` predicates fail writes; policies are created with `SCHEMABINDING = ON` by default; predicates on a temporal current table do not automatically apply to its history table (bind both), and avoid error-based side channels or session-`SET`-dependent predicates |
| MySQL, MariaDB | MySQL 8.4 and MariaDB Server list no `CREATE POLICY` statement in their SQL DDL references; enforce row scoping with views plus grants instead |
| SQLite | SQLite has no `CREATE POLICY` and does not implement `GRANT` or `REVOKE`, so a view does not stop a caller from reading the table under it. Put the row predicate in the application query, or install an authorizer that allows reads only from the approved views (see `references/sqlite.md`) |

## Secrets never sit in committed text

| Engine | Unsafe form | Safe form |
|---|---|---|
| PostgreSQL | password in the connection string or in `psql` history | `~/.pgpass` lines of `hostname:port:database:username:password` with `chmod 0600`, or the `PGPASSFILE` variable pointing at such a file |
| MySQL, MariaDB | password on the `mysql` or `mysqldump` command line | user and password under an option-file group such as `[mariadb-backup]`; the engine file shows the shape |
| SQL Server, SQLite | password or key committed in config or scripts | on SQL Server prefer Windows Authentication (`sqlcmd -E`), Microsoft Entra ID (`-G`), or `SQLCMDPASSWORD` over passing `-P` on the command line; SQLite has no built-in password file, so read keys from the project's secret store at runtime |

## Logs carry counts and keys, never row values

`log_min_duration_statement` writes each slow completed statement to the PostgreSQL server log, so a literal secret in SQL text lands in the log. The same holds for any statement log on the other engines.

```sql
SELECT count(*) AS loaded, max(id) AS max_id FROM staging_customers;
-- proves the load size without printing any personal column
```

## Sources

- https://www.postgresql.org/docs/19/functions-string.html
- https://www.postgresql.org/docs/19/ddl-rowsecurity.html
- https://www.postgresql.org/docs/19/sql-createpolicy.html
- https://www.postgresql.org/docs/19/sql-createfunction.html
- https://www.postgresql.org/docs/19/libpq-pgpass.html
- https://www.postgresql.org/docs/19/runtime-config-logging.html
- https://dev.mysql.com/doc/refman/8.4/en/identifiers.html
- https://learn.microsoft.com/en-us/sql/t-sql/functions/quotename-transact-sql
- https://learn.microsoft.com/en-us/sql/relational-databases/security/row-level-security
- `references/postgresql.md`, `references/mysql-mariadb.md`, `references/sql-server.md` in this skill
- https://dev.mysql.com/doc/refman/8.4/en/sql-data-definition-statements.html
- https://www.sqlite.org/lang.html
- https://learn.microsoft.com/en-us/sql/relational-databases/security/authentication-access/database-level-roles
- https://learn.microsoft.com/en-us/sql/tools/sqlcmd/sqlcmd-utility
