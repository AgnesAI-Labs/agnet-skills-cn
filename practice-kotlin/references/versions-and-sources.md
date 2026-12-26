# Kotlin versions and sources

Grounded on 2026-12-12.

Kotlin has no LTS line. Each release line gets 18 months of standard-library security support from its language release; language releases ship every 6 months and tooling releases sit between them.

## Versions

| Piece | Version | Released | Supported until |
|---|---|---|---|
| Kotlin | 2.5.0 | 2026-12-02 | 2028-06-02 |
| Kotlin Gradle plugin | 2.5.0, same numbering as the language | 2026-12-02 | 2028-06-02 |
| Gradle | 9.9.4 | 2026-12-10 | maintained, no published end date |
| `kotlinx.coroutines` | 1.11.0 | 2026-05-08 | maintained, no published end date |
| `kotlinx.serialization` | 1.13.0 | 2026-11-11 | maintained, no published end date |
| Kotest | 6.3.0 | 2026-12-18 | maintained, no published end date |
| Arrow | 2.4.0 | 2026-12-16 | maintained, no published end date |
| `ktlint` | 2.0.0 | 2026-12-07 | maintained, no published end date |
| `detekt` | 1.23.8 stable; 2.0.0 line still in alpha | 2025-02-21 | 1.23.8 predates Kotlin 2.4, so its reports on 2.5 code are unconfirmed on 2026-12-12 |
| KSP | 2.3.15, requires KGP 2.2.10 or later and Gradle 8.13 or later | 2026-12-03 | use under KGP 2.5.0 is unconfirmed on 2026-12-12 |
| Koin | 4.2.2 | 2026-06-15 | maintained, no published end date |
| Dagger | 2.61 | 2026-12-02 | maintained, no published end date |
| MockK | 1.14.13 | 2026-12-01 | maintained, no published end date |

## Build compatibility

| KGP | Gradle, fully supported | AGP, fully supported |
|---|---|---|
| 2.5.0 | 8.14 through 9.8.1 | 8.8.2 through 9.4.1 |
| 2.4.20 through 2.4.21 | 7.6.3 through 9.7.0 | 8.5.2 through 9.3.1 |
| 2.4.0 through 2.4.10 | 7.6.3 through 9.5.0 | 8.5.2 through 9.1.0 |

Of the open source Gradle releases inside these ranges, only 8.14.9 has the fixes for the critical advisories GHSA-586q-8676-p43g and GHSA-3cfg-jpcr-gfp3. Gradle 9.9.4 has them too, but it is past the top of each range. Newer Gradle and AGP releases past the top of each range may work but can emit deprecation warnings. The compiler targets Java 26 bytecode since 2.4.0.

## Advisories

A medium-severity baseline-file XML external-entity advisory (GHSA-x7q5-2w27-9h7m) affects `ktlint` 2.0.0-ALPHA-4 through 2.0.0-ALPHA-5 and also the older releases under the `com.pinterest` Maven groups, from 0.40.0 through 1.8.0. It is patched in 2.0.0, which is published under the new Maven group `io.github.ktlint.core`. No published security advisories were found for `detekt`, Kotest, Arrow, `kotlinx.coroutines`, `kotlinx.serialization`, KSP, Koin, Dagger, or MockK.

## Libraries and targets

- Concurrency: `org.jetbrains.kotlinx:kotlinx-coroutines-core:1.11.0`.
- Multiplatform: Kotlin/Wasm is stable since 2.5.0, Swift export is in beta, and multiplatform libraries can publish the `.kar` archive format to stay under Maven Central size limits.
- Codegen: Room, Dagger, Hilt, Moshi, and Kotest all ship KSP support. KAPT remains only for legacy processors, with a migration guide to KSP.
- Multiplatform Kotest: the `com.google.devtools.ksp` plugin goes before `io.kotest` in the plugins block, and `kotest-framework-engine` comes from `commonTest`.

## Pick checks

For each pick in SKILL.md, open its release page, confirm the repository is not archived, read its published advisories, and confirm that the version in the table is the current stable one. Record the rows that changed in the report.

## Sources

- https://kotlinlang.org/docs/releases.html
- https://kotlinlang.org/docs/gradle-configure-project.html
- https://kotlinlang.org/docs/whatsnew25.html
- https://kotlinlang.org/docs/whatsnew2420.html
- https://kotlinlang.org/docs/whatsnew24.html
- https://kotlinlang.org/docs/compatibility-guide-25.html
- https://kotlinlang.org/docs/context-parameters.html
- https://kotlinlang.org/docs/destructuring-declarations.html
- https://kotlinlang.org/docs/unused-return-value-checker.html
- https://kotlinlang.org/docs/ksp-overview.html
- https://kotlinlang.org/docs/coroutines-basics.html
- https://github.com/JetBrains/kotlin/releases/tag/v2.5.0
- https://kotest.io/docs/framework/project-setup.html
- https://kotest.io/docs/proptest/property-based-testing.html
- https://arrow-kt.io/learn/typed-errors/working-with-typed-errors/
- https://detekt.dev/docs/gettingstarted/gradle/
- https://github.com/ktlint/ktlint
- https://endoflife.date/api/v1/products/kotlin/
- https://endoflife.date/api/v1/products/gradle/
