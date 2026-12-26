# Performance across engines

Grounded on 2026-12-12.

Read this file when the task optimizes a measured hot path. Profile first with the engine plan form, change one thing, and measure again. It extends `SKILL.md` safeguard 10 with the per-engine plan commands.

## Read the plan on each engine before changing anything

| Engine | Command | What proves the index was used |
|---|---|---|
| PostgreSQL | `EXPLAIN (ANALYZE, BUFFERS) SELECT ...` | `Index Scan` or `Index Only Scan` instead of `Seq Scan`; `BUFFERS` shows `shared hit` versus `read` |
| MySQL | `EXPLAIN ANALYZE SELECT ...` or `EXPLAIN FORMAT=TREE SELECT ...` | the tree names the index access instead of a table scan (`FORMAT=TREE` is the only format that shows hash join use per MySQL 8.4 `EXPLAIN` docs) |
| MariaDB | `EXPLAIN [FORMAT=JSON] SELECT ...` or `ANALYZE SELECT ...` | `key` names the index and `type` is not `ALL`; `ANALYZE` runs the query and adds actual `r_rows` and `r_filtered` (MariaDB has no `FORMAT=TREE`) |
| SQLite | `EXPLAIN QUERY PLAN SELECT ...` | `SEARCH ... USING INDEX i (a=?)`; `SCAN` without an index name is a full scan |
| SQL Server | `SET STATISTICS XML ON` before the query, then read the returned plan | the plan names a seek on the expected index; `SET LOCK_TIMEOUT` does not bound plan reading, only lock waits |

```sql
EXPLAIN QUERY PLAN SELECT a, b FROM t1 WHERE a = 1;
-- want: SEARCH t1 USING COVERING INDEX i2 (a=?)
-- fear: SCAN t1 with no index name
```

## Keep predicates sargable so the index can serve them

A function wrapped around a column hides its order from the planner on every engine. Rewrite the predicate, then re-read the plan.

| Engine | Unsargable shape | Sargable rewrite |
|---|---|---|
| All four | `WHERE DATE(created_at) = '2026-12-01'` | `WHERE created_at >= '2026-12-01' AND created_at < '2026-12-02'` |
| All four | `WHERE LOWER(email) = 'a@x.com'` | keep the predicate and index the same expression, `LOWER(email)`, or compare a column declared case-insensitive (see `references/common-failures.md` for the per-engine forms). Write `WHERE email = 'a@x.com'` only when the stored values are proven lowercase, because on a case-sensitive column it stops matching `A@X.com` |
| SQLite | `WHERE name LIKE '%don'` | a usable `LIKE` needs a literal prefix (`'Mc%'`); see `references/common-failures.md` for the `BINARY`/`NOCASE` index rule |

## Page by keyset, not by offset

`OFFSET n` makes the engine walk and discard `n` rows on every page. A keyset predicate resumes after the last seen key.

| Engine | Shape |
|---|---|
| All four | `WHERE (created_at, id) > (?, ?)` needs row-value support; the expanded form below runs everywhere |
| All four, expanded | `WHERE created_at > ? OR (created_at = ? AND id > ?) ORDER BY created_at, id` with a unique tiebreaker column plus `LIMIT 50` (or `TOP (50)` / `OFFSET 0 ROWS FETCH NEXT 50 ROWS ONLY` on SQL Server) |
| SQLite | row-value syntax is available since 3.15.0, so `(created_at, id) > (?, ?)` also runs there |

```sql
SELECT id, created_at FROM events
WHERE created_at > '2026-12-01' OR (created_at = '2026-12-01' AND id > 9000)
ORDER BY created_at, id
LIMIT 50;
-- each page reuses the same index range instead of re-walking skipped rows; on SQL Server replace LIMIT 50 with TOP (50) or OFFSET 0 ROWS FETCH NEXT 50 ROWS ONLY
```

## Covering indexes skip the table read

| Engine | How to confirm the cover |
|---|---|
| PostgreSQL | `Index Only Scan` with `Heap Fetches: 0`; heap fetches rise again after many writes until `VACUUM` refreshes visibility |
| SQLite | plan line `SEARCH ... USING COVERING INDEX i2 (a=?)` |
| MySQL, MariaDB | tabular `EXPLAIN` shows `Using index` in `Extra`; MySQL `EXPLAIN FORMAT=TREE` and `EXPLAIN ANALYZE` show `Covering index scan` |
| SQL Server | `CREATE NONCLUSTERED INDEX ... INCLUDE (...)` covers the query so the `SET STATISTICS XML` plan seeks or scans the index with no Key Lookup or RID Lookup |

## N plus one shows up as call counts

One query per row of a list multiplies round trips by the list length. Fix with one join or one batched `WHERE id IN (...)`, then recount.

| Engine | How to spot it | Fix shape |
|---|---|---|
| PostgreSQL | group `pg_stat_statements` by normalized query and order by `calls`; one shape with calls near the list length is the suspect | one join, or one `WHERE id = ANY(?)` over the collected ids |
| MySQL, MariaDB | the same select text repeats once per parent row in the slow log or app trace | one join, or one `WHERE id IN (...)` over the collected ids |
| SQL Server | the same parameterized shape repeats per parent in the trace | one join, or one `WHERE id IN (...)` over the collected ids |
| SQLite | the host loop issues one statement per row | one join, or one `WHERE id IN (...)` over the collected ids |

```sql
SELECT query, calls FROM pg_stat_statements ORDER BY calls DESC LIMIT 20;
-- calls near the parent row count marks the per-row query; needs the extension
```

## An index goes unused for a short list of reasons

Check in this order, re-reading the plan after each fix.

| Check | Engine detail |
|---|---|
| Stale or missing statistics | PostgreSQL: `ANALYZE` the table after bulk loads; MySQL InnoDB: `innodb_stats_persistent` and `innodb_stats_auto_recalc` are on by default (background refresh after >10% row changes); run `ANALYZE TABLE` for immediate synchronous recalculation |
| Leading wildcard | `LIKE '%x'` cannot use a B-tree range scan on any engine; use a literal prefix or a full-text/trigram index |
| Type mismatch | cross-index to `references/common-failures.md`: a converted column is not the indexed column |
| Tiny table | the planner may correctly pick a scan; measure before forcing anything |
| Forced hints | hints from a previous tuning round (`FORCE INDEX`, plan guides) outlive the problem; remove and re-measure |

## Sources

- https://www.postgresql.org/docs/19/using-explain.html
- https://www.postgresql.org/docs/19/pgstatstatements.html
- https://dev.mysql.com/doc/refman/8.4/en/explain.html
- https://www.sqlite.org/eqp.html
- https://www.sqlite.org/optoverview.html
- https://www.sqlite.org/rowvalue.html
- https://learn.microsoft.com/en-us/sql/relational-databases/performance/display-an-actual-execution-plan
- https://dev.mysql.com/doc/refman/8.4/en/explain-output.html
- https://dev.mysql.com/doc/refman/8.4/en/innodb-persistent-stats.html
- https://mariadb.com/docs/server/reference/sql-statements/administrative-sql-statements/analyze-and-explain-statements/explain
- https://mariadb.com/docs/server/reference/sql-statements/administrative-sql-statements/analyze-and-explain-statements/analyze-statement
- https://learn.microsoft.com/en-us/sql/relational-databases/indexes/create-indexes-with-included-columns
- `references/postgresql.md` in this skill
