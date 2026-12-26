# Contract libraries by language

Grounded: 2026-08-31

| Language | Library/Approach | Style |
|----------|-----------------|-------|
| Python | deal / beartype (O(1) runtime) | @deal.pre, @deal.post, validator annotations |
| Rust | assert! + debug_assert! + newtypes | type-driven contracts |
| TypeScript | Zod v4 + invariant / Effect-TS | z.refine(), invariant() |
| Kotlin | Native | require(), check(), contract {} |
| Java | Guava Preconditions / Bean Validation | checkArgument(), @Valid |
| C# | FluentValidation / Guard clauses | Guard.Against.*() |
| Go | Explicit checks + fmt.Errorf | convention-based |
| C++ | GSL Expects/Ensures | Expects(x > 0) |
| Swift | precondition() / guard | precondition(x > 0) |
| Scala | require() / ensuring() | require(x > 0) |

## Notes

- C++26 contracts (P2900R14, Feb 2025): `pre(...)`, `post(...)` and `contract_assert(...)` with enforce/observe/quick-enforce/ignore semantics. GCC 16 lists P2900 support, but C++26 is not published yet, so use GSL in portable code.
- Zod v4 (4.6.x): z.templateLiteral(), @zod/mini for lightweight validation. Primary choice for TypeScript boundary contracts.
- beartype (Python): O(1) runtime type checking via random sampling. Complements deal for performance-sensitive code.
- Effect-TS: Provides branded types + Schema validation as an alternative to Zod for TypeScript contract enforcement.
- Kotlin: `contract {}` provides compiler hints (smart casts after checks). `require()` = preconditions, `check()` = invariants.
