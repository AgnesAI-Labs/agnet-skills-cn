# Vue versions and sources

Grounded on 2026-12-12.

## Versions

Shared TypeScript family tools (`node`, `typescript`, `vitest`, `pnpm`, `valibot`, `fast-check`) are tracked in `practice-typescript`. Release dates come from the npm registry `time` field, read on `2026-12-12`; the `vue`, `vue` pre-release, and `vue-tsc` rows were read again on `2026-12-22`.

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| `vue` | `3.5.48` | `2026-12-18` | no end date published; `3.4` ended `2024-09-03`; `2.7` ended `2023-12-31`; `3.5` line since `2024-09-03` | `https://endoflife.date/api/v1/products/vue/` |
| `vue` pre-releases | `3.6.0-rc.20`, `3.6.0-beta.17`, `3.6.0-alpha.7` | `2026-12-18` (`rc.20`), `2026-06-24` (`beta.17`), `2025-12-12` (`alpha.7`) | do not pin | `https://registry.npmjs.org/-/package/vue/dist-tags` |
| `nuxt` | `4.7.1` | `2026-11-30` | `6` months after `5.x` release; `3.x` ended `2026-07-31`; Node `^22.22.3 \|\| ^24.15.0 \|\| >=26.0.0` | `https://nuxt.com/docs/4.x/community/roadmap` |
| `vue-router` | `5.7.1` | `2026-12-11` | `unconfirmed on 2026-12-12`; Nuxt `4.7.1` depends on `^5.5.3` | `https://github.com/vuejs/router` |
| `pinia` | `4.1.0` | `2026-10-14` | `unconfirmed on 2026-12-12`; Vue `2` support dropped in `2025` | `https://github.com/vuejs/pinia` |
| `vue-tsc` | `3.4.4` | `2026-12-20` | `unconfirmed on 2026-12-12`; peer `typescript >=5.0.0`; requires TypeScript `5` or `6` (or `@typescript/typescript6`), not TypeScript `7`, stable `7.1.2` included (no `typescript/lib/tsc` export) | `https://registry.npmjs.org/vue-tsc/latest` |
| `@vue/tsconfig` | `0.9.1` | `2026-03-24` | `unconfirmed on 2026-12-12` | `https://github.com/vuejs/tsconfig` |
| `vite` | `8.4.2` | `2026-12-08` | current minor gets regular fixes; previous major latest minor and previous minor get important and security fixes; second-to-last major/minor get security fixes | `https://vite.dev/releases` |
| `@vitejs/plugin-vue` | `6.1.1` | `2026-12-02` | `unconfirmed on 2026-12-12` | `https://vuejs.org/guide/scaling-up/tooling.md` |
| `@vue/test-utils` | `2.6.0` | `2026-11-15` | `unconfirmed on 2026-12-12` | `https://github.com/vuejs/test-utils` |
| `@nuxt/test-utils` | `4.5.0` | `2026-12-10` | `unconfirmed on 2026-12-12` | `https://github.com/nuxt/test-utils` |
| `happy-dom` | `21.0.4` | `2026-10-20` | supported DOM environment of the Nuxt test environment (choose `happy-dom` or `jsdom`); support window `unconfirmed on 2026-12-12` | `https://nuxt.com/docs/4.x/getting-started/testing.md` |
| `eslint` | `10.17.0` | `2026-12-11` | current line (supported until 6 months after v11 GA); `v9.x` reached EOL on `2026-08-06` despite npm `maintenance` tag on `9.39.5` | `https://eslint.org/version-support/` |
| `eslint-plugin-vue` | `10.13.0` | `2026-11-30` | `unconfirmed on 2026-12-12`; requires ESLint `^8.57.0 \|\| ^9.0.0 \|\| ^10.0.0` | `https://github.com/vuejs/eslint-plugin-vue` |
| `@nuxt/eslint` | `1.17.0` | `2026-08-06` | `unconfirmed on 2026-12-12`; supports ESLint `v9` and `v10`, flat config only | `https://github.com/nuxt/eslint` |
| `prettier` | `3.10.2` | `2026-12-03` | `unconfirmed on 2026-12-12`; formats Vue SFCs | `https://github.com/prettier/prettier` |
| `playwright` | `1.66.0` | `2026-12-10` | `unconfirmed on 2026-12-12` | `https://github.com/microsoft/playwright` |
| `@tanstack/vue-query` | `5.108.7` | `2026-12-08` | `unconfirmed on 2026-12-12` | `https://registry.npmjs.org/` |
| `@vueuse/core` | `15.1.0` | `2026-11-23` | `unconfirmed on 2026-12-12`; not a pick; reference for composable design | `https://github.com/vueuse/vueuse` |

## Maintenance checks

Checked on `2026-12-12`: GitHub repository pages show no archive banner, npm shows no `deprecated` field, and OSV lists advisories for the package name across all versions.

| Pick | Last release | Archive banner | OSV advisories | Downloads, last month |
|---|---|---|---|---|
| `nuxt` | `2026-11-30` | None | `30` | `15712793` |
| `vite` | `2026-12-08` | Not checked | Not queried | Not queried |
| `vue-tsc` | `2026-12-20` | None (`vuejs/language-tools`) | `0` | `42994074` |
| `@vue/tsconfig` | `2026-03-24` | None | Not queried | Not queried |
| `eslint-plugin-vue` | `2026-11-30` | None | `0` | `42601668` |
| `@nuxt/eslint` | `2026-08-06` | None (`nuxt/eslint`) | `0` | `5918951` |
| `prettier` | `2026-12-03` | None | `0` | `845303323` |
| `@vue/test-utils` | `2026-11-15` | None | `0` | `32925742` |
| `@nuxt/test-utils` | `2026-12-10` | None | `0` | `5773679` |
| `playwright` | `2026-12-10` | None | Not queried | `790696294` |
| `vue-router` | `2026-12-11` | None (`vuejs/router`) | `0` | `58794250` |
| `pinia` | `2026-10-14` | None | `0` | `34143664` |
| `@tanstack/vue-query` | `2026-12-08` | Not checked | Not queried | `5614349` |

Whether an advisory touches the picked version was not checked for `nuxt`. Run `pnpm audit` on the project before release.

## Rivals and why they lost

| Rival | State on `2026-12-12` | Why it lost |
|---|---|---|
| `oxlint` `1.97.0` | Maintained | Its `vue` plugin covers script tags only |
| `biome` `2.6.10` | Maintained | Vue support requires `html.experimentalFullSupportEnabled`, marked experimental and off by default |
| `Vue CLI` | Maintenance mode | Webpack-based; Vue docs point to `Vite` |
| `@testing-library/vue` `8.1.0` | Last release `2024-05-18` | Vue docs warn about `Suspense` |
| `Vuex` | Superseded | `Pinia` is the stated recommendation |
| `nitro` `3.0.261211-rc` | Release candidate | Pre-release; Nuxt `4.7` defaults to `nitropack` `v2` |

## Sources

- https://registry.npmjs.org/vue/latest
- https://registry.npmjs.org/nuxt/latest
- https://registry.npmjs.org/-/package/vue/dist-tags
- https://registry.npmjs.org/-/package/nuxt/dist-tags
- https://registry.npmjs.org/vue-tsc/latest
- https://registry.npmjs.org/eslint/latest
- https://registry.npmjs.org/
- https://api.osv.dev/v1/query
- https://api.npmjs.org/downloads/point/last-month/
- https://github.com/vuejs/core
- https://github.com/nuxt/nuxt
- https://github.com/vuejs/language-tools
- https://github.com/vuejs/router
- https://github.com/vuejs/pinia
- https://github.com/vuejs/test-utils
- https://github.com/vuejs/eslint-plugin-vue
- https://github.com/vuejs/create-vue
- https://github.com/vuejs/tsconfig
- https://github.com/nuxt/test-utils
- https://github.com/nuxt/eslint
- https://github.com/prettier/prettier
- https://github.com/microsoft/playwright
- https://github.com/vueuse/vueuse
- https://github.com/eslint/eslint
- https://vuejs.org/about/releases.html
- https://vuejs.org/guide/scaling-up/tooling.md
- https://vuejs.org/guide/scaling-up/testing.md
- https://vuejs.org/guide/typescript/overview.md
- https://vuejs.org/guide/components/props.md
- https://vuejs.org/guide/components/v-model.md
- https://vuejs.org/api/sfc-script-setup.md
- https://vuejs.org/api/composition-api-helpers.md
- https://vuejs.org/api/reactivity-advanced.md
- https://vuejs.org/guide/essentials/watchers.md
- https://vuejs.org/guide/essentials/template-refs.md
- https://vuejs.org/guide/reusability/composables.md
- https://vuejs.org/guide/scaling-up/ssr.md
- https://raw.githubusercontent.com/vuejs/core/main/CHANGELOG.md
- https://raw.githubusercontent.com/vuejs/language-tools/master/packages/tsc/README.md
- https://raw.githubusercontent.com/vuejs/eslint-plugin-vue/master/docs/user-guide/index.md
- https://raw.githubusercontent.com/vuejs/create-vue/main/README.md
- https://raw.githubusercontent.com/vuejs/test-utils/main/README.md
- https://raw.githubusercontent.com/nuxt/test-utils/main/README.md
- https://pinia.vuejs.org/introduction.md
- https://pinia.vuejs.org/core-concepts.md
- https://nuxt.com/modules/eslint.md
- https://nuxt.com/docs/4.x/community/roadmap
- https://nuxt.com/docs/4.x/getting-started/upgrade.md
- https://nuxt.com/docs/4.x/getting-started/data-fetching.md
- https://nuxt.com/docs/4.x/getting-started/introduction.md
- https://nuxt.com/docs/4.x/getting-started/testing.md
- https://nuxt.com/docs/4.x/directory-structure/nuxt-config.md
- https://nuxt.com/sitemap.md
- https://biomejs.dev/introduction/language-support/
- https://oxc.rs/docs/guide/usage/linter/plugins.md
- https://endoflife.date/api/v1/products/vue/
- https://endoflife.date/api/v1/products/nuxt/
- https://github.com/vuejs/core/releases/tag/v3.5.47
- https://github.com/nuxt/nuxt/releases/tag/v4.7.1
- https://raw.githubusercontent.com/nuxt/nuxt/main/packages/nitro-server/src/runtime/server.ts
- https://raw.githubusercontent.com/nuxt/nuxt/main/packages/nitro-server/src/runtime/diagnostics.ts
- https://github.com/nuxt/nuxt/releases/tag/v4.6.0
- https://eslint.org/version-support/
- https://vite.dev/releases
- https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/
- https://github.com/vuejs/language-tools/blob/v3.4.4/packages/tsc/index.ts
- https://blog.vuejs.org/posts/vue-3-2
- https://blog.vuejs.org/posts/vue-3-3
- https://nuxt.com/docs/4.x/api/utils/call-once
- https://nuxt.com/docs/4.x/directory-structure/server
- https://eslint.vuejs.org/rules/no-mutating-props.html
- https://eslint.vuejs.org/rules/html-self-closing.html
- https://eslint.vuejs.org/rules/require-default-prop.html
