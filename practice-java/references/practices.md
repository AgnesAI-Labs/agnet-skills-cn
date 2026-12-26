# Java practices

Grounded on 2026-12-12.

Load this file when the task reviews existing code or designs a public API. Everyday edits follow `SKILL.md`; the rows below catch API and type misuse that reviews should reject.

| Bad practice | Best practice | Failure the bad one causes |
|---|---|---|
| `record Point(int[] coords)` | `record Point(List<Integer> coords)` or a defensive copy, since record components should not be arrays <https://errorprone.info/bugpattern/ArrayRecordComponent> | callers mutate the shared array and corrupt every holder of the record |
| `a.equals(b)` on `BigDecimal` | `a.compareTo(b) == 0` <https://errorprone.info/bugpattern/BigDecimalEquals> | `1.0` and `1.00` compare unequal and totals mismatch |
| `new BigDecimal(0.1)` | `new BigDecimal("0.1")` or `BigDecimal.valueOf(0.1)` <https://errorprone.info/bugpattern/BigDecimalLiteralDouble> | the binary expansion error contaminates decimal math |
| `s.toLowerCase()` with no locale | `s.toLowerCase(Locale.ROOT)` or an explicit locale <https://errorprone.info/bugpattern/StringCaseLocaleUsage> | under Turkish locale `TITLE` becomes `tıtle` and map keys miss |
| `Files.readString(path)` or `new String(bytes)` with no charset | pass `StandardCharsets.UTF_8` explicitly <https://errorprone.info/bugpattern/DefaultCharset> | behavior differs between JVMs with different default charsets |
| streams or files closed by hand on the happy path | `try (var in = Files.newInputStream(path))` so every path releases the resource <https://www.oracle.com/java/technologies/javase/seccodeguide.html> | an exception leaks file handles until the process hits its limit |
| `import module java.base;` plus `import module java.sql;` then bare `Date` | add `import java.sql.Date;`, since a single type import shadows module imports <https://openjdk.org/jeps/511> | the compiler reports `reference to Date is ambiguous` |

## Sources

- `https://errorprone.info/bugpattern/ArrayRecordComponent` supports the record array row.
- `https://errorprone.info/bugpattern/BigDecimalEquals` supports the `compareTo` row.
- `https://errorprone.info/bugpattern/BigDecimalLiteralDouble` supports the constructor row.
- `https://errorprone.info/bugpattern/StringCaseLocaleUsage` supports the locale row.
- `https://errorprone.info/bugpattern/DefaultCharset` supports the charset row.
- `https://www.oracle.com/java/technologies/javase/seccodeguide.html` supports the resource release row.
- `https://openjdk.org/jeps/511` supports the module import shadowing row.
