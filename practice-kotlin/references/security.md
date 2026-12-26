# Kotlin security

Grounded on 2026-12-12.

Load this file when the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses.

## Hazards and mitigations

| Hazard | Unsafe form | Safe form | Detector or control |
|---|---|---|---|
| Arbitrary object deserialization | Reading untrusted bytes with `ObjectInputStream(bytes).readObject()` | Parse untrusted payloads with `kotlinx.serialization` over closed `@Serializable sealed` types; if Java serialization is unavoidable, install an allowlist `ObjectInputFilter` (`-Djdk.serialFilter="example.*;java.base/*;!*"`) wrapped with `ObjectInputFilter.rejectUndecidedClass` <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/io/ObjectInputFilter.html> | Jazzer deserialization sanitizer; code review for `ObjectInputStream` <https://github.com/CodeIntelligenceTesting/jazzer/blob/main/README.md> |
| Permissive polymorphic JSON decoding | Registering `PolymorphicSerializer(Any::class)` or enabling `isLenient = true` and `coerceInputValues = true` on untrusted endpoints | Use closed `@Serializable sealed` hierarchies with explicit `@SerialName` and strict `Json` defaults (`isLenient = false`, unknown keys rejected) <https://kotlinlang.org/docs/serialization-polymorphism.html> <https://kotlinlang.org/docs/serialization-json-configuration.html> | Integration tests with malformed and unregistered discriminator values |
| Predictable tokens or keys from non-cryptographic RNG | Generating tokens, nonces, salts, or keys with `kotlin.random.Random` (seeded instances use Marsaglia's `XorWowRandom` algorithm; neither seeded instances nor `Random.Default` are cryptographically secure) <https://github.com/JetBrains/kotlin/blob/2.5.0/libraries/stdlib/src/kotlin/random/Random.kt> <https://github.com/JetBrains/kotlin/blob/2.5.0/libraries/stdlib/src/kotlin/random/XorWowRandom.kt> | Generate secret bytes with `java.security.SecureRandom().nextBytes(buf)` on JVM <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/security/SecureRandom.html> | Search for `kotlin.random.Random` in auth and crypto packages |
| SQL injection | Interpolating input into SQL strings (`"SELECT * FROM users WHERE name = '$name'"`) | Bind every value via `java.sql.PreparedStatement` placeholders (`?`, `setString`, `setInt`) or parameterized query builders <https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/PreparedStatement.html> | Jazzer SQL injection sanitizer <https://github.com/CodeIntelligenceTesting/jazzer/blob/main/README.md> |
| OS command injection | Invoking a shell with concatenated input (`ProcessBuilder("sh", "-c", "convert $input")`) | Pass the executable and each argument as separate list elements (`ProcessBuilder(listOf("convert", input))`), clearing inherited env with `environment().clear()` if secrets are present <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/ProcessBuilder.html> | Jazzer OS command injection sanitizer (`OsCommandInjection`) <https://github.com/CodeIntelligenceTesting/jazzer/blob/main/README.md> |
| Path traversal | Joining untrusted relative names with `base.resolve(name)` without checking containment (an absolute `name` discards `base`, and `..` escapes it) | Normalize and check prefix containment: `val p = base.resolve(name).normalize(); require(p.startsWith(base.normalize()))`. That check is lexical; where `base` can hold symbolic links, require `p.toRealPath().startsWith(base.toRealPath())` and open with `LinkOption.NOFOLLOW_LINKS` when untrusted users can change directory entries <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Path.html> | Jazzer `FilePathTraversal` sanitizer <https://github.com/CodeIntelligenceTesting/jazzer/blob/main/README.md> |
| XML external entity (XXE) injection | Parsing untrusted XML with default `DocumentBuilderFactory` or `SAXParserFactory` settings | Enable `XMLConstants.FEATURE_SECURE_PROCESSING` and set `XMLConstants.ACCESS_EXTERNAL_DTD` and `XMLConstants.ACCESS_EXTERNAL_SCHEMA` to `""` to deny all external protocols <https://docs.oracle.com/en/java/javase/21/docs/api/java.xml/javax/xml/XMLConstants.html> | Regression test with a `<!DOCTYPE>` external entity payload |
| XML entity expansion denial of service | Parsing untrusted XML without entity expansion limits | Cap expansion with `jdk.xml.entityExpansionLimit`, `jdk.xml.totalEntitySizeLimit`, and `jdk.xml.maxElementDepth` factory attributes alongside `FEATURE_SECURE_PROCESSING` <https://docs.oracle.com/en/java/javase/21/security/java-api-xml-processing-jaxp-security-guide.html> | Feed an oversized entity payload and confirm the parser rejects it |
| Secrets leaked in error messages or `data class` logs | Including passwords or tokens in `require` messages, or storing secrets in a `data class` whose generated `toString()` prints every field | Omit sensitive input values from `require` messages and wrap secrets in a regular `class` with a redacted `toString()` <https://kotlinlang.org/docs/api-guidelines-predictability.html> <https://kotlinlang.org/docs/data-classes.html> | Unit test asserting `secret.toString()` does not contain the raw value |
| Tampered or vulnerable Gradle dependencies | Consuming Maven artifacts and plugins with no integrity checks or vulnerability screening | Commit `gradle/verification-metadata.xml` with `sha256` checksums and full 40-character PGP fingerprints, and run vulnerability screening (Dependabot, `dependency-review`, Gradle Dependency Submission) on every build <https://docs.gradle.org/current/userguide/securing_dependencies.html> | Gradle automatically fails any build whose downloaded artifact mismatches `verification-metadata.xml` |
| Secrets leaked in HTTP Kotlin build reports | Setting `kotlin.build.report.http.verbose_environment=true` alongside `kotlin.build.report.output=http` | Keep `kotlin.build.report.http.verbose_environment=false` (the default) in `gradle.properties` so project and system properties are not posted <https://kotlinlang.org/docs/gradle-compilation-and-caches.html> | Inspect `gradle.properties` whenever HTTP build reports are configured |

```kotlin
import java.nio.file.Path

fun resolveInside(root: Path, untrusted: String): Path {
    val canonicalRoot = root.toAbsolutePath().normalize()
    val target = canonicalRoot.resolve(untrusted).normalize()
    require(target.startsWith(canonicalRoot)) { "Path escapes root directory" }
    return target
}
```

```kotlin
class ApiToken(private val raw: String) {
    fun expose(): String = raw
    override fun toString(): String = "ApiToken(REDACTED)"
}
```

## Sources

- https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/io/ObjectInputFilter.html (`ObjectInputFilter`, `jdk.serialFilter`, `rejectUndecidedClass`)
- https://kotlinlang.org/docs/serialization-polymorphism.html (closed `sealed` polymorphism, `@SerialName`, `PolymorphicSerializer`)
- https://kotlinlang.org/docs/serialization-json-configuration.html (strict `Json` defaults, `isLenient`, `coerceInputValues`)
- https://github.com/JetBrains/kotlin/blob/2.5.0/libraries/stdlib/src/kotlin/random/Random.kt (seeded `Random(seed)` uses `XorWowRandom`; `Random.Default` delegates to the platform generator)
- https://github.com/JetBrains/kotlin/blob/2.5.0/libraries/stdlib/src/kotlin/random/XorWowRandom.kt (Marsaglia xorwow algorithm)
- https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/security/SecureRandom.html (`SecureRandom.nextBytes`)
- https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/PreparedStatement.html (`PreparedStatement` parameter binding)
- https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/ProcessBuilder.html (`ProcessBuilder` list command and `environment().clear()`)
- https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Path.html (`Path.resolve`, `normalize`, `startsWith`, `toRealPath`)
- https://docs.oracle.com/en/java/javase/21/docs/api/java.xml/javax/xml/XMLConstants.html (`FEATURE_SECURE_PROCESSING`, `ACCESS_EXTERNAL_DTD`, `ACCESS_EXTERNAL_SCHEMA`)
- https://docs.oracle.com/en/java/javase/21/security/java-api-xml-processing-jaxp-security-guide.html (FSP resource limits, `jdk.xml.entityExpansionLimit`, external access properties)
- https://kotlinlang.org/docs/api-guidelines-predictability.html (omitting secret values from `require` messages)
- https://kotlinlang.org/docs/data-classes.html (auto-generated `toString()` on `data class`)
- https://docs.gradle.org/current/userguide/securing_dependencies.html (`gradle/verification-metadata.xml`, `sha256`, 40-char PGP fingerprints, vulnerability screening)
- https://kotlinlang.org/docs/gradle-compilation-and-caches.html (`kotlin.build.report.http.verbose_environment`)
- https://github.com/CodeIntelligenceTesting/jazzer/blob/main/README.md (Jazzer JVM security sanitizers)
