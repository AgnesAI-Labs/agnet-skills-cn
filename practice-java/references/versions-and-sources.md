# Java versions and sources

Grounded on 2026-12-12. The Error Prone and OSV-Scanner entries were checked on 2026-12-22.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| JDK, stable | 27 | 2026-09-15 | March 2027 (premier support) | `openjdk.org/projects/jdk/27`, Oracle Java SE Support Roadmap |
| JDK, LTS | 25 | 2025-09-16 | September 2030 (premier support) | `openjdk.org/projects/jdk/25`, Oracle Java SE Support Roadmap |
| JDK 21, LTS | 21 | not recorded | September 2028 (premier support) | Oracle Java SE Support Roadmap |
| JDK 26 | 26 | not recorded | premier support ended September 2026 | Oracle Java SE Support Roadmap |
| JDK 17, LTS | 17 | not recorded | premier support ended September 2026; extended support to September 2029 | Oracle Java SE Support Roadmap |
| Gradle | 9.9.4 | 2026-12-10 | maintained, no fixed end date | endoflife.date `gradle`, `docs.gradle.org` compatibility |
| Maven | 3.10.3 | 2026-12-07 | maintained, no fixed end date | `maven.apache.org` history |
| Maven 4 | 4.0.0-rc-7 | 2026-09-24 | release candidate; reject for new projects | `maven.apache.org` |
| JUnit | 6.1.3 | 2026-08-07 | maintained | `junit.org`, `junit-framework` releases |
| JUnit, latest 5.x patch | 5.14.5 | not recorded | maintained | `junit-framework` releases |
| Mockito | 5.25.0 | 2026-11-26 | maintained | `mockito` releases |
| AssertJ | 3.27.7 | 2026-01-24 | maintained | `assertj` releases |
| Error Prone | 2.54.0 | 2026-12-14 | maintained | `error-prone` releases |
| NullAway | 0.14.4 | 2026-11-16 | maintained | `apache/nullaway` releases |
| JSpecify | 1.0.1 | 2026-07-29 | maintained | `jspecify` releases |
| Spotless | 8.12.0 Gradle, 3.12.0 Maven | 2026-11-21 | maintained | `spotless` releases |
| palantir-java-format | 2.103.0 | tag 2026-10-27 | maintained | Spotless default Java engine |
| google-java-format | 2.0.0 | not recorded | maintained | alternative Spotless engine, cleanup pass on by default |
| ph-unittest-property | 12.9.1 | 2026-12-07 | maintained | `ph-commons` releases, `repo1.maven.org/maven2/com/helger/commons/ph-unittest-property/` |
| Jackson | 3.3.0 and 2.23.0 | 2026-11-07 | 3.1 and 2.21 are LTS | FasterXML `jackson` releases |

## Build and format notes

- Gradle 9.9.4 needs a JVM from 17 to 27, and JVM 28 and later are not yet supported; tests run on JVM 8 and above; Kotlin Gradle is tested with Kotlin 2.0.0 through 2.5.0-Beta1.
- Maven 3.10.3 needs Java 8. The team maintains the 3.10.x and 3.9.x series.
- NullAway is developed under `apache/nullaway`. JSpecify ships as `org.jspecify:jspecify`.

## Test and library notes

- JUnit 6.1.3 needs Java 17 or newer, and 5.14.5 is the latest 5.x patch.
- `mockito-junit-jupiter` resolves with JUnit 6, including OSGi.
- AssertJ 3.27.7 fixes CVE-2026-24400 in XML assertions.
- ph-unittest-property 12.9.1 is framework-independent, with shrinking, and needs Java 17 or newer.
- Jackson 3.3.0 is the current branch. 2.23.0 is the current 2.x branch. 3.1 and 2.21 are the LTS lines for projects that pin older majors.
- `java.net.http.HttpClient` gained HTTP/3 support in JDK 26 (JEP 517).
- Dependency scanning: OSV-Scanner v2.8.1 (google/osv-scanner) is the latest release, and the repository is not archived, as of 2026-12-22.

## Pick checks

For each pick in SKILL.md, open its release page, confirm the repository is not archived, read its published advisories, and confirm that the version in the table is the current stable one. Record the rows that changed in the report.

## Sources

- https://openjdk.org/projects/jdk/
- https://openjdk.org/projects/jdk/27/
- https://openjdk.org/projects/jdk/26/
- https://openjdk.org/projects/jdk/25/
- https://openjdk.org/projects/jdk/24/
- https://openjdk.org/jeps/444
- https://openjdk.org/jeps/491
- https://openjdk.org/jeps/506
- https://openjdk.org/jeps/484
- https://openjdk.org/jeps/485
- https://openjdk.org/jeps/500
- https://docs.oracle.com/en/java/javase/26/language/java-language-changes-release.html
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html
- https://endoflife.date/api/v1/products/eclipse-temurin/
- https://endoflife.date/api/v1/products/oracle-jdk/
- https://endoflife.date/api/v1/products/gradle/
- https://endoflife.date/api/v1/products/apache-maven/
- https://maven.apache.org/docs/history.html
- https://docs.gradle.org/current/userguide/compatibility.html
- https://junit.org/
- https://github.com/junit-team/junit-framework/releases
- https://github.com/mockito/mockito/releases
- https://github.com/assertj/assertj/releases
- https://github.com/phax/ph-commons/releases
- https://repo1.maven.org/maven2/com/helger/commons/ph-unittest-property/
- https://github.com/google/error-prone/releases
- https://github.com/apache/nullaway/releases
- https://github.com/jspecify/jspecify/releases
- https://github.com/diffplug/spotless/releases
- https://github.com/google/google-java-format/releases
- https://github.com/FasterXML/jackson/wiki/Jackson-Releases
- https://repo1.maven.org/maven2/
- https://www.oracle.com/java/technologies/java-se-support-roadmap.html
- https://github.com/google/osv-scanner/releases/tag/v2.8.1
