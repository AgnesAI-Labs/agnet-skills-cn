# Next.js versions and sources

Grounded on 2026-12-22.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Next.js (Active LTS line 16) | 16.5.3 | 2026-12-17 | 2027-10-22 (maintenance end) | https://endoflife.date/api/v1/products/nextjs/, https://nextjs.org/support-policy |
| Next.js 15 (Maintenance LTS) | 15.5.31 | 2026-12-15 | 2027-01-31 | https://nextjs.org/support-policy |
| `eslint-config-next` | 16.5.3 | 2026-12-17 | n/a | https://registry.npmjs.org/eslint-config-next |
| React and React DOM | 19.3.1 | 2026-10-14 | not tracked | https://registry.npmjs.org/react |
| Playwright (`@playwright/test`) | 1.66.1 | 2026-12-17 | n/a | https://registry.npmjs.org/@playwright/test |
| Drizzle ORM | 0.45.4 | 2026-10-08 | n/a | https://registry.npmjs.org/drizzle-orm |
| Prisma (rival) | `latest` 8.0.0-rc.45; `prev` stable 7.10.1 | 2026-12-17 | n/a | https://registry.npmjs.org/prisma |

Node.js, TypeScript, Vitest, and the Biome and oxlint lint pick belong to practice-typescript. React belongs to practice-react.

## Requirements

| Requirement | Value |
|---|---|
| Node.js minimum for Next.js 16 | 20.9 |
| TypeScript minimum | 5.1.3 or higher for async Server Components; `eslint-config-next` 16.5.3 declares `typescript` `>=4.8.4 <6.1.0` as an optional peer |
| React | `^18.2.0` or `^19.0.0` |
| Browsers | Chrome 111+, Edge 111+, Firefox 111+, Safari 16.4+ |
| Vitest 5 with jsdom 31 (for Next.js testing guide) | Node.js 24.15 or later, with `@types/node@24` |

## Maintenance checks for picks

| Pick | Archive status on 2026-12-12 | Advisory check |
|---|---|---|
| Next.js and Turbopack (`vercel/next.js`) | Not archived; pushed 2026-12-12 | 0 OSV vulns at 16.5.3 on 2026-12-22; five high advisories, `GHSA-4f2j-f7g9-g3gf`, `GHSA-7v27-pfr2-q832`, `GHSA-8887-pcm3-cj28`, `GHSA-88fg-wmqf-r2vf`, and `GHSA-rq6j-fh97-5944`, affect 16.0.0 to 16.5.1 and line 15 up to 15.5.29, and are fixed in 16.5.2 and 15.5.31 (OSV did not list them for 16.5.1 on that date, so read the GitHub advisory page too); `GHSA-pc58-hwjq-p385`, `GHSA-rhh4-g77r-r9qj`, `GHSA-vvgp-ww4w-46vf` fixed in 16.4.5; `GHSA-f82v-jwr5-mffw` fixed in 15.2.3 |
| Playwright (`microsoft/playwright`) | Not archived; pushed 2026-12-12 | 0 GitHub repo advisories, 0 OSV vulns at 1.66.1 |
| Drizzle ORM (`drizzle-team/drizzle-orm`) | Not archived; pushed 2026-12-12 | 0 OSV vulns at 0.45.4; `GHSA-gpj5-g38j-94v9` fixed in 0.45.2 |

## Scaffold and upgrade

`create-next-app` defaults: TypeScript, ESLint, no React Compiler, Tailwind CSS, no `src/`, Cache Components, `AGENTS.md`, agent feedback, import alias `@/*`. The linter prompt offers ESLint, Biome, or none.

```bash
pnpm create next-app@latest my-app --yes
npx next@canary upgrade --agent=latest
npx @next/codemod@canary next-async-request-api .
```

Cache Components is planned as the default in Next.js 17.

## Sources

- https://nextjs.org/support-policy
- https://endoflife.date/api/v1/products/nextjs/
- https://nextjs.org/blog/next-16
- https://nextjs.org/blog/next-16-2
- https://nextjs.org/blog/next-16-3
- https://nextjs.org/blog/next-16-4
- https://nextjs.org/blog/next-16-5
- https://nextjs.org/blog/next-15-5
- https://nextjs.org/docs/app/guides/upgrading/version-16
- https://nextjs.org/docs/app/getting-started/installation
- https://nextjs.org/docs/app/getting-started/proxy
- https://nextjs.org/docs/app/getting-started/caching
- https://nextjs.org/docs/app/getting-started/revalidating
- https://nextjs.org/docs/app/guides/authentication
- https://nextjs.org/docs/app/guides/testing
- https://nextjs.org/docs/app/guides/testing/vitest
- https://nextjs.org/docs/app/guides/testing/playwright
- https://nextjs.org/docs/app/api-reference/functions/catchError
- https://nextjs.org/docs/app/api-reference/functions/next-root-params
- https://nextjs.org/docs/app/api-reference/functions/cacheLife
- https://nextjs.org/docs/app/api-reference/config/next-config-js/partialPrefetching
- https://nextjs.org/docs/app/api-reference/config/next-config-js/reactCompiler
- https://nextjs.org/docs/app/api-reference/config/typescript
- https://nextjs.org/docs/app/api-reference/file-conventions/default
- https://nextjs.org/docs/app/api-reference/cli/next
- https://registry.npmjs.org/next
- https://registry.npmjs.org/eslint-config-next
- https://registry.npmjs.org/@playwright/test
- https://registry.npmjs.org/drizzle-orm
- https://registry.npmjs.org/prisma
- https://github.com/vercel/next.js/security/advisories
- https://github.com/microsoft/playwright/security/advisories
- https://github.com/drizzle-team/drizzle-orm/security/advisories
