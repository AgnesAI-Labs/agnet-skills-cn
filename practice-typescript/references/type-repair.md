# Concrete TypeScript type and inference repair

Grounded on 2026-12-12.

Repair a concrete TypeScript type problem: a `tsc` error, an `any` to eliminate, a generic that will not constrain, a branded type, or a broken inference chain. Keep `tsconfig.json` unchanged in repair mode; if `tsconfig.json` does not exist, stop and report it. Edit only the named TypeScript source and type-test files, reversible through version control.

## Record the baseline first

Run `tsc --noEmit` and capture the full error output before any edit. If unrelated errors already exist, filter the `tsc --noEmit` output to the target files (rather than passing file paths to `tsc`) and record both the full and target-file counts. Measure "no new errors" against the target-file baseline when the tree is dirty, and report pre-existing errors separately.

## Apply the narrowest mechanism per item

Classify each error or requested repair and apply the narrowest fix without widening types (never fall back to `object` or `{}` or loosen constraints):

- Missing annotation or `any` elimination: add explicit annotations; replace `any` with `unknown`, then narrow via guards, discriminated unions, or assertion functions.
- Incorrect narrowing: fix tags, `typeof` / `in` / `instanceof` guards, assertion functions, or control flow, adding `never` exhaustiveness checks in `switch` or default branches.
- Generic design: add type parameters with explicit `extends` constraints, defaulting only when consumers should omit them, and preferring `const` type parameters (TS 5.0+) for literal inference.
- Conditional or `infer` extraction: branch with `T extends U ? X : Y` and extract with `infer R` inside `extends` clauses (arrays, promises, return types, tuple positions), chaining `infer` for nested extraction.
- Mapped or template-literal transform: reshape with `{ [K in keyof T]: ... }` and remap string keys via template literals with `Uppercase`, `Lowercase`, `Capitalize`, or `Uncapitalize`.
- Branded or opaque types: define `declare const __brand: unique symbol` and `type Branded<T, B> = T & { readonly [__brand]: B }` with constructor and guard helpers, never exposing the raw intersection.
- Utility-type derivation: compose `Partial`, `Required`, `Pick`, `Omit`, `Record`, `Readonly`, `ReturnType`, `Parameters`, `InstanceType`, and `Awaited`, using recursive conditional types with `infer` for nested shapes.
- Function overloads: write one signature per call pattern with a union implementation signature last, ensuring every overload is assignable to the implementation.
- Builder-pattern typing: chain generics (such as `Builder<Step>`) with branded step types or literal parameters so each method returns a builder restricted to valid next steps.
- Array or index access: take element types with `T[number]`, using `as const` or `satisfies` for readonly tuple inference and variadic tuples (`[...T, U]`) for push or prepend.
- Deep inference: recurse with conditional types bounded by a depth counter generic to avoid instantiation-depth errors.

After each edit, re-run `tsc --noEmit` and filter diagnostics to the changed files; revert and try a narrower fix if new errors appear outside the baseline.

## Cover each mechanism with type tests

For every mechanism applied, add or update type tests with a positive case (valid narrowed/constrained/branded/derived shape compiles) and a negative `// @ts-expect-error` case proving the rejected shape fails.

## Full-project verification and failure handling

Run `tsc --noEmit` across the full project. Confirm zero new errors against baseline, all consuming call sites compile (update callers to the stronger contract rather than weakening the type), and zero new `any` using compiler diagnostics (`noImplicitAny`) or an AST scan rather than plain text grep.

TS 7 adopts the 6.0 defaults and turns removed options into hard errors, so repair reads the project `tsconfig.json` as is and never re-adds a removed flag to make an error go away.

- Failed mechanism: revert the edit and report the exact error, attempted fix, and blocker.
- Out-of-scope call-site breakage: revert, list broken call sites and required contract changes, and wait for scope approval.
- Instantiation depth exceeded: bound recursion with a counter generic, or report the limit and propose a runtime fallback if unbounded depth is genuinely required.

Report in order: baseline count, final count, `any` eliminated, mechanisms applied, per-edit filtered run status, and full-project run status.

## Sources

- https://registry.npmjs.org/typescript/latest
- https://github.com/microsoft/TypeScript/releases
- https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/
- https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/
