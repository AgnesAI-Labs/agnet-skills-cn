# Java security

Grounded on 2026-12-12.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| deserialization of untrusted bytes | `new ObjectInputStream(in).readObject()` with no filter | allow list filter via `ObjectInputFilter.Config.createFilter("example.*;java.base/*;!*")`, composed with `ObjectInputFilter.rejectUndecidedClass(filter)` in a filter factory <https://openjdk.org/jeps/415> | a hostile stream is rejected in a test |
| JNDI with untrusted names | `context.lookup(userInput)` | never pass untrusted input to JNDI; resolve against an allow list of known names <https://errorprone.info/bugpattern/BanJNDI> | Error Prone `BanJNDI` reports the call |
| XML entity expansion and external references | parser with defaults reading untrusted XML | `setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true)` plus `setAttribute(ACCESS_EXTERNAL_DTD, "")` and `ACCESS_EXTERNAL_SCHEMA` <https://docs.oracle.com/en/java/javase/25/docs/api/java.xml/javax/xml/XMLConstants.html> | billion laughs input fails fast instead of exhausting memory |
| path traversal on write or serve | `base.resolve(userInput)` with no check | `normalize()` the resolved path and require `startsWith(base)` <https://www.oracle.com/java/technologies/javase/seccodeguide.html>. That check is lexical; where `base` can hold symbolic links, require `resolved.toRealPath().startsWith(base.toRealPath())` and open with `LinkOption.NOFOLLOW_LINKS` when untrusted users can change directory entries <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Path.html> | a `../` probe is rejected in a test |
| hand rolled key derivation | custom stretching or hash chaining for keys | `KDF.getInstance("HKDF-SHA256")` with `HKDFParameterSpec.ofExtract()...thenExpand(info, len)` and `deriveKey("AES", params)` <https://openjdk.org/jeps/510> | RFC 5869 known answer tests pass |
| broad native access | `--enable-native-access=ALL-UNNAMED` left on, or new JNI for old code | move jars to the module path, enable per module, prefer the Foreign Function and Memory API for new interop <https://openjdk.org/jeps/472> | `jnativescan` output matches the enabled modules |
| unverified dependencies | floating versions with no hashes | commit `gradle/verification-metadata.xml` with `sha256` and `pgp` entries plus trusted keys, keep `verify-metadata` and `verify-signatures` on <https://docs.gradle.org/current/userguide/securing_dependencies.html> | `gradle build` fails on a tampered artifact |
| memory access outside the type system | `Unsafe::setMemory`, `compareAndSwap`, and friends | `VarHandle` for fields and array elements, `MemorySegment` for off heap memory <https://openjdk.org/jeps/498> | a CI run with `--sun-misc-unsafe-memory-access=deny` throws `UnsupportedOperationException` on any use |
| string built SQL with client input | `"SELECT ... " + userInput` in a `Statement` | `PreparedStatement` with `?` placeholders and `setString`, so input stays data and never becomes code <https://docs.oracle.com/javase/tutorial/jdbc/basics/prepared.html> | quoted input returns rows without changing the query |
| sensitive values in logs or exception messages | `log.info("login failed for " + user + " password " + password)` or `throw new IllegalStateException(rawSecret)` returned to the caller | keep passwords and SSNs out of log calls and out of exception messages that reach users, and sanitize exceptions before they cross a trust boundary <https://www.oracle.com/java/technologies/javase/seccodeguide.html> | a test feeds a canary password and asserts that the log sink and the response body never contain it |

## Sources

- `https://openjdk.org/jeps/415` supports the filter factory and pattern claims.
- `https://errorprone.info/bugpattern/BanJNDI` supports the JNDI row.
- `https://docs.oracle.com/en/java/javase/25/docs/api/java.xml/javax/xml/XMLConstants.html` supports the property names.
- `https://www.oracle.com/java/technologies/javase/seccodeguide.html` supports the path row.
- `https://openjdk.org/jeps/510` supports the KDF API claims.
- `https://openjdk.org/jeps/472` supports the native access and `jnativescan` claims.
- `https://docs.gradle.org/current/userguide/securing_dependencies.html` supports the verification metadata claims.
- `https://openjdk.org/jeps/498` supports the Unsafe replacement and deny flag claims.
- `https://docs.oracle.com/javase/tutorial/jdbc/basics/prepared.html` supports the SQL injection row.
- `https://www.oracle.com/java/technologies/javase/seccodeguide.html` supports the logging and exception row (Guideline 2-1 and Guideline 2-2).
