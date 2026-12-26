# TypeScript strict-mode bootstrap (2026)

**Grounded: 2026-12-22**

## tsconfig.json

```jsonc
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "noImplicitOverride": true,
    "noFallthroughCasesInSwitch": true,
    "noPropertyAccessFromIndexSignature": true,
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "target": "ES2025",
    "lib": ["ES2025", "DOM"],
    "esModuleInterop": true,
    "forceConsistentCasingInFileNames": true,
    "skipLibCheck": false
  }
}
```

TypeScript 7.1.2 is the current stable release, a Go-native port of the compiler; `strict: true` has been the default since 6.0. The additional flags above harden array/index access, optional-property semantics, and override-keyword discipline. `skipLibCheck: false` is intentional, type-check upstream `.d.ts` files to catch upstream regressions.

## biome.json

```jsonc
{
  "$schema": "https://biomejs.dev/schemas/2.6.11/schema.json",
  "linter": {
    "enabled": true,
    "rules": {
      "preset": "recommended",
      "complexity": { "noUselessStringConcat": "error" },
      "correctness": { "noUndeclaredVariables": "error" },
      "style": { "useImportType": "error" },
      "suspicious": { "noExplicitAny": "error" }
    }
  },
  "formatter": { "enabled": true, "indentStyle": "space", "indentWidth": 2 }
}
```

Read the project's exact Biome release from its lockfile first. When no lockfile records it, invoke the already-installed project binary explicitly, such as `node_modules/.bin/biome --version`; a package-manager command is acceptable only when it is known to select that local binary without fetching a replacement. Treat a `package.json` declaration as a release only when it is an exact pin such as `2.6.11`; a range such as `^2.4.16` does not name the installed release. If no exact release is known, resolve and pin one before writing the config rather than guessing. Use that same exact release in `$schema` and for the version cutoff. When it is older than 2.5, which added `preset`, or the config already has `"recommended": true`, write `"recommended": true` instead of `"preset": "recommended"`, never both.

Biome replaces ESLint + Prettier in the 2026 idiom for new projects. `noExplicitAny: error` rejects `any` at the lint layer; `unknown` is intentionally still allowed (it is the safe escape hatch for boundary-typed input that is then narrowed), if a project wants to forbid `unknown` outright it needs a separate ast-grep rule or `tsc` plugin, since neither Biome nor `tsc` ships a built-in `noExplicitUnknown`.

## Schema validators at IO boundaries

```ts
import { z } from "zod";

const RequestSchema = z.strictObject({
  userId: z.uuid(),
  payload: z.record(z.string(), z.unknown()),
});

type Request = z.infer<typeof RequestSchema>;

export const parseRequest = (input: unknown): Request =>
  RequestSchema.parse(input);
```

Zod `z.strictObject()` rejects unknown keys at IO boundaries. Use `z.infer` to derive the TypeScript type, single source of truth.

## Notes

- React-specific strict-mode wiring (RSC error boundaries, suspense defaults) is its own framework reference; not bundled in this reference.
- Nest-specific DTO + class-validator integration is its own framework reference; not bundled in this reference.
