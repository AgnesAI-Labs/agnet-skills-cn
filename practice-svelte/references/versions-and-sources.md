# Svelte versions and sources

Grounded on 2026-12-12. The `svelte`, `@sveltejs/kit`, `typescript`, `svelte-check`, and `@sveltejs/package` rows were checked again on 2026-12-22.

## Versions

Shared TypeScript family tools (`node`, `vitest`, `pnpm`, `valibot`, `fast-check`) are tracked in `practice-typescript`. `typescript` stays here because `svelte-check` overrides the TypeScript pin to `6.0.3`.

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| `svelte` | `5.63.0` | `2026-12-20` | none published; Svelte `4` ended `2024-10-19`, Svelte `3` ended `2023-06-22` | `https://endoflife.date/api/v1/products/svelte/` |
| `@sveltejs/kit` | `3.6.0` | `2026-12-22` | none published; `3.0.0` shipped `2026-10-01`; needs Node `>= 22.17`, TypeScript `6` or `7.1+` (not `7.0`), Vite `>= 8.0.12`, Svelte `>= 5.57.1`, `@sveltejs/vite-plugin-svelte` `7` | `https://registry.npmjs.org/@sveltejs/kit` |
| `@sveltejs/vite-plugin-svelte` | `7.3.3` | `2026-12-03` | none published; peers Vite `8` and Svelte `>= 5.46.4` | `https://registry.npmjs.org/@sveltejs/vite-plugin-svelte` |
| `vite` | `8.4.2` | `2026-12-08` | none published; SvelteKit `3` needs `>= 8.0.12`; bundles stable `rolldown` `v1` | `https://registry.npmjs.org/vite` |
| `typescript` | `6.0.3` | `2026-04-16` | kept override of TypeScript `7.1.2`: the TS `7.1+` mode of `svelte-check` `4.8.2` is experimental and does not type SvelteKit route files implicitly | `https://registry.npmjs.org/typescript` |
| `svelte-check` | `4.8.2` | `2026-12-21` | none published; needs Node `>= 18`; TypeScript `7.1` mode is experimental | `https://registry.npmjs.org/svelte-check` |
| `prettier` with `prettier-plugin-svelte` | `3.10.2` with `4.2.0` | `2026-12-03` and `2026-11-17` | none published; plugin `4` needs Prettier `3` and Svelte `5`; `4.1.0` added declaration-tag support | `https://registry.npmjs.org/prettier-plugin-svelte` |
| `eslint-plugin-svelte` | `3.24.1` | `2026-11-07` | none published; needs ESLint `8.57.1` or `9+` | `https://registry.npmjs.org/eslint-plugin-svelte` |
| `jsdom` with `@testing-library/svelte` and `@testing-library/user-event` | `31.2.0`, `5.4.2`, `14.6.15` | `2026-12-11`, `2026-06-23`, `2026-12-10` | none published | `https://registry.npmjs.org/@testing-library/svelte` |
| `@playwright/test` | `1.66.0` | `2026-12-10` | none published; needs Node `>= 20` | `https://registry.npmjs.org/@playwright/test` |
| `sv` | `1.10.0` | `2026-12-12` | none published; add-ons include `eslint`, `prettier`, `vitest`, `playwright`, `tailwindcss`, `drizzle`, `paraglide`, `storybook`, adapters | `https://registry.npmjs.org/sv` |
| `@sveltejs/adapter-auto` | `10.0.0` | `2026-12-08` | none published; default for supported platforms | `https://registry.npmjs.org/@sveltejs/adapter-auto` |
| `@sveltejs/adapter-node` | `6.0.7` | `2026-12-07` | none published; serves static assets from a build-time list with content-hash ETags | `https://registry.npmjs.org/@sveltejs/adapter-node` |
| `@sveltejs/adapter-static` | `4.0.1` | `2026-10-29` | none published; full prerender with the `prerender` page option | `https://registry.npmjs.org/@sveltejs/adapter-static` |
| `@sveltejs/package` | `4.0.1` | `2026-12-22` | none published; needs Node `^24.22.0 \|\| >= 26.9.0` and Svelte `5`; writes `dist/src` and `dist/types` | `https://registry.npmjs.org/@sveltejs/package` |
| `@sveltejs/enhanced-img` | `1.0.1` | `2026-11-10` | none published; responsive image preprocessing | `https://registry.npmjs.org/@sveltejs/enhanced-img` |

## Maintenance checks

- `prettier-plugin-svelte` `4.2.0` vs `biome`: `prettier-plugin-svelte` `4` is the official plugin supporting Svelte `5` syntax and is bundled in the Svelte VS Code extension; Biome's language-support page states some rules report false positives on `.svelte` files.
- `eslint-plugin-svelte` `3.24.1` vs `biome`: official plugin wired by `npx sv add eslint` with Svelte, a11y, and `typescript-eslint` checks; Biome leaves some Svelte rules off or reports false positives.
- `svelte-check` `4.8.2` vs `tsc` on TypeScript `7`: `svelte-check` README marks `--tsgo` (TypeScript `7.1+`) experimental and notes SvelteKit route files are not typed implicitly in that mode and need explicit annotations.
- Archive status (checked 2026-12-12 on GitHub): none of `sveltejs/svelte`, `sveltejs/kit`, `sveltejs/vite-plugin-svelte`, `sveltejs/language-tools`, `sveltejs/prettier-plugin-svelte`, `sveltejs/eslint-plugin-svelte`, or `sveltejs/cli` is archived.
- OSV advisories (checked 2026-12-22 via `api.osv.dev/v1/querybatch`): 0 advisories for `svelte` `5.63.0`, `@sveltejs/kit` `3.6.0`, `@sveltejs/vite-plugin-svelte` `7.3.3`, `svelte-check` `4.8.2`, `prettier-plugin-svelte` `4.2.0`, `eslint-plugin-svelte` `3.24.1`, and `sv` `1.10.0`.
- Monthly npm downloads (2026-11-12 to 2026-12-11 via `api.npmjs.org/downloads/point/last-month`): `svelte` 45.8M, `@sveltejs/vite-plugin-svelte` 29.3M, `svelte-check` 22.5M, `@sveltejs/kit` 21.9M, `prettier-plugin-svelte` 11.2M, `eslint-plugin-svelte` 10.6M, `sv` 694K.

## Sources

- https://svelte.dev/docs/svelte/llms.txt
- https://svelte.dev/docs/kit/llms.txt
- https://svelte.dev/docs/cli/llms.txt
- https://raw.githubusercontent.com/sveltejs/svelte/main/packages/svelte/CHANGELOG.md
- https://raw.githubusercontent.com/sveltejs/kit/main/packages/kit/CHANGELOG.md
- https://raw.githubusercontent.com/sveltejs/language-tools/master/packages/svelte-check/README.md
- https://raw.githubusercontent.com/sveltejs/eslint-plugin-svelte/main/README.md
- https://raw.githubusercontent.com/sveltejs/prettier-plugin-svelte/main/README.md
- https://raw.githubusercontent.com/sveltejs/prettier-plugin-svelte/master/CHANGELOG.md
- https://registry.npmjs.org/svelte
- https://registry.npmjs.org/@sveltejs/kit
- https://registry.npmjs.org/@sveltejs/vite-plugin-svelte
- https://registry.npmjs.org/svelte-check
- https://registry.npmjs.org/prettier-plugin-svelte
- https://registry.npmjs.org/eslint-plugin-svelte
- https://registry.npmjs.org/vite
- https://registry.npmjs.org/jsdom
- https://registry.npmjs.org/@testing-library/svelte
- https://registry.npmjs.org/@testing-library/user-event
- https://registry.npmjs.org/@playwright/test
- https://registry.npmjs.org/typescript
- https://registry.npmjs.org/prettier
- https://registry.npmjs.org/sv
- https://registry.npmjs.org/@sveltejs/adapter-auto
- https://registry.npmjs.org/@sveltejs/adapter-node
- https://registry.npmjs.org/@sveltejs/adapter-static
- https://registry.npmjs.org/@sveltejs/package
- https://registry.npmjs.org/@sveltejs/enhanced-img
- https://endoflife.date/api/v1/products/svelte/
- https://biomejs.dev/introduction/language-support/
- https://api.osv.dev/v1/querybatch
- https://api.npmjs.org/downloads/point/last-month/svelte
