# Spring Boot versions and sources

Grounded on 2026-12-22.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Spring Boot (current stable) | 4.2.1 | 2026-12-17 (4.2.0 on 2026-11-19) | 2027-12-31 (OSS) | https://endoflife.date/api/v1/products/spring-boot/ |
| Spring Boot LTS line | none; every 4.x line has `isLts` false | n/a | n/a | https://endoflife.date/api/v1/products/spring-boot/ |
| Spring Boot 4.1 and 4.0 | 4.1.4 and 4.0.11 | 2026-12-17 | 2027-07-31 and 2026-12-31 (OSS) | https://endoflife.date/api/v1/products/spring-boot/ |
| Spring Framework and Spring Security | 7.1.1 and 7.2.1 | 2026-12-17 and 2026-12-18 | 2027-12-31 (OSS) | https://endoflife.date/api/v1/products/spring-framework/ and https://endoflife.date/api/v1/products/spring-security/ |
| Java (LTS line) | 25 LTS; Boot 4.2 supports Java 17 to 27 | 2025-09-16 | 2030-09-30 | https://endoflife.date/api/v1/products/oracle-jdk/ |
| Gradle and Maven | 9.9.4 and 3.10.3 | 2026-12-10 and 2026-12-07 | no end date listed | https://endoflife.date/api/v1/products/gradle/ and https://maven.apache.org/docs/history.html |
| Test libraries managed by Boot | JUnit Jupiter 6.1.3, Mockito 5.24.0, AssertJ 3.27.7, Testcontainers 2.0.5 | 2026-08-07, 2026-09-23, 2026-01-24, 2026-04-20 | maintained | Boot 4.2.1 BOM, GitHub releases |

## Requirements

| Requirement | Value | Source |
|---|---|---|
| Java | 17 to 27 for Spring Boot 4.2; latest LTS encouraged | endoflife.date, Boot 4.0 migration guide |
| Jakarta EE | 11, Servlet 6.1 baseline | Boot 4.0 migration guide, Framework 7.0 notes |
| Kotlin | 2.2 or later | Boot 4.0 migration guide (unconfirmed on 2026-12-12) |
| GraalVM native image | 25 or later | Boot 4.0 migration guide (unconfirmed on 2026-12-12) |
| Gradle | 9 supported, 8.14 or later of the 8.x line | Boot 4.0 release notes (unconfirmed on 2026-12-12) |
| jOOQ | 3.21.10 in Boot 4.2.1; Java 21 or later since 3.20 | Boot 4.1 release notes, Boot 4.2.1 BOM |

## Versions shipped by the Spring Boot 4.2.1 BOM

| Library | Version |
|---|---|
| Spring Framework | 7.1.1 |
| Spring Security | 7.2.1 |
| Spring Data | 2026.1.1 |
| Spring Kafka | 4.2.1 |
| Spring Batch | 6.1.1 |
| Micrometer | 1.18.1 |
| Micrometer Tracing | 1.8.1 |
| Reactor BOM | 2026.0.1 |
| Hibernate ORM | 7.4.18.Final |
| Hibernate Validator | 9.1.6.Final (Framework 7.1.1 also supports 9.2) |
| Jackson | 3.1.9 (Jackson 2 BOM: 2.21.9) |
| Flyway | 12.11.0 |
| Liquibase | 5.0.5 |
| HikariCP | 7.1.0 |
| Tomcat | 11.0.30 (11.0.27 in 4.2.0 is affected by CVE-2026-118028) |
| JUnit Jupiter | 6.1.3 |
| Mockito | 5.24.0 |
| Testcontainers | 2.0.5 |
| OpenTelemetry | 1.68.0 |
| Logback | 1.6.8 |
| AssertJ | 3.27.7 |
| JSpecify | 1.0.1 |
| jOOQ | 3.21.10 |
| Spring gRPC | 1.1.2 |
| Caffeine | 3.3.1 |

## Pick checks

The GitHub API returned rate-limit errors during this pass, so the advisory claims below were not re-read on 2026-12-12.

Checked in an earlier pass on 2026-12-12 through release pages and GitHub advisories. The Error Prone and Flyway rows were checked again on 2026-12-22. Each row is a pick in SKILL.md.

| Pick | Latest release checked | Archive and advisory status | Rival |
|---|---|---|---|
| Gradle 9.9.4 with Kotlin DSL | 2026-12-10, GitHub releases and endoflife.date | not archived; `GHSA-586q-8676-p43g` and `GHSA-882j-w269-vr32` fixed in 9.9.4 | Groovy DSL build scripts, Maven 3.10.3 |
| Spotless 8.12.0 (Gradle) and 3.12.0 (Maven) with palantir-java-format 2.103.0 | Spotless 2026-11-21, palantir-java-format tag 2026-10-27 | neither archived; 0 published GitHub advisories | google-java-format run directly |
| Error Prone 2.54.0 | 2026-12-14, GitHub releases | not archived; 0 published GitHub advisories | Checkstyle |
| NullAway 0.14.4 | 2026-11-16, apache/nullaway releases | not archived; 0 published GitHub advisories | Checker Framework |
| JSpecify 1.0.1 | 2026-07-29, GitHub releases | not archived; 0 published GitHub advisories | org.springframework.lang, JSR-305 |
| JUnit Jupiter 6.1.3 | 2026-08-07, GitHub releases | not archived; 1 prior advisory (`GHSA-m43g-m425-p68x`, 2025-07-01) | JUnit 4 |
| Mockito 5.24.0 (Boot 4.2 BOM) | 2026-09-23, GitHub releases | not archived; 0 published GitHub advisories | hand-written stubs |
| AssertJ 3.27.7 | 2026-01-24, GitHub releases | not archived; `GHSA-rqfh-9r24-8c9r` (`CVE-2026-24400`) fixed in 3.27.7 | Hamcrest |
| Testcontainers 2.0.5 | 2026-04-20, GitHub releases | not archived; 0 published GitHub advisories | H2 for integration tests |
| Flyway 12.11.0 (Boot 4.2 BOM; upstream 13.15.0 on 2026-12-16) | 2026-12-16, Maven Central | not archived; 0 published GitHub advisories; the Boot 4.2.1 BOM ships Liquibase 5.0.5, which has the fix for `GHSA-gwgq-2w5j-4vrf`; 4.2.0 ships 5.0.4, which does not | Liquibase |

## Sources

- https://endoflife.date/api/v1/products/spring-boot/
- https://endoflife.date/api/v1/products/spring-framework/
- https://endoflife.date/api/v1/products/spring-security/
- https://endoflife.date/api/v1/products/oracle-jdk/
- https://endoflife.date/api/v1/products/gradle/
- https://endoflife.date/api/v1/products/apache-maven/
- https://spring.io/blog/2026/11/19/spring-boot-4-2-0-available-now/
- https://spring.io/projects/spring-boot
- https://spring.io/security
- https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes
- https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide
- https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.1-Release-Notes
- https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.0-Release-Notes
- https://docs.spring.io/spring-security/reference/7.0/migration/index.html
- https://docs.spring.io/spring-security/reference/7.0/migration/servlet/authorization.html
- https://docs.spring.io/spring-security/reference/features/authentication/password-storage.html
- https://docs.spring.io/spring-boot/reference/io/rest-client.html
- https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html
- https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html
- https://docs.spring.io/spring-boot/reference/testing/testcontainers.html
- https://docs.spring.io/spring-boot/appendix/test-auto-configuration/slices.html
- https://docs.spring.io/spring-boot/reference/using/build-systems.html
- https://docs.spring.io/spring-boot/gradle-plugin/managing-dependencies.html
- https://docs.spring.io/spring-boot/gradle-plugin/aot.html
- https://docs.spring.io/spring-boot/build-tool-plugin/index.html
- https://docs.spring.io/spring-framework/reference/core/resilience.html
- https://raw.githubusercontent.com/spring-projects/spring-boot/v4.2.1/platform/spring-boot-dependencies/build.gradle
- https://raw.githubusercontent.com/spring-projects/spring-boot/v4.2.1/gradle.properties
- https://spring.io/blog/2026/12/17/spring-boot-4-2-1-available-now/
- https://tomcat.apache.org/security-11.html
- https://maven.apache.org/docs/history.html
- https://github.com/gradle/gradle/releases/tag/v9.9.4
- https://github.com/gradle/gradle/security/advisories/GHSA-586q-8676-p43g
- https://github.com/google/error-prone/releases
- https://github.com/apache/nullaway/releases
- https://github.com/diffplug/spotless/releases
- https://github.com/palantir/palantir-java-format/tags
- https://github.com/junit-team/junit-framework/releases/tag/r6.1.3
- https://github.com/mockito/mockito/releases/tag/v5.24.0
- https://github.com/assertj/assertj/releases/tag/assertj-build-3.27.7
- https://github.com/testcontainers/testcontainers-java/releases
- https://github.com/phax/ph-commons/releases
- https://repo1.maven.org/maven2/com/helger/commons/ph-unittest-property/
- https://github.com/jspecify/jspecify/releases
- https://github.com/flyway/flyway/releases
- https://github.com/liquibase/liquibase/releases
