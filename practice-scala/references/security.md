# Scala security

Grounded on 2026-12-12.

Scala runs on the JVM, so JVM security rules (TLS, `SecureRandom`, XML XXE, and `ObjectInputStream` deserialization) apply. This file covers Scala-specific APIs and ecosystem hazards.

## Injection and subprocess execution

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Command injection via `scala.sys.process` string interpolation | `s"grep $userInput $path".!!` (splits on whitespace and invokes arguments unsafely) | Pass an explicit `Seq("grep", "--", userInput, path).!!` or `Process(Seq(...))` <https://www.scala-lang.org/api/3.x/scala/sys/process.html> | Code review; search for `.!` and `.!!` on `String` |
| SQL injection via `s"..."` string interpolation | `sqlQuery(s"SELECT * FROM users WHERE name = '$name'")` | Use JDBC `PreparedStatement` parameters <https://docs.oracle.com/javase/8/docs/api/java/sql/PreparedStatement.html> | Search for `s"SELECT`, `s"INSERT`, `s"UPDATE`, `s"DELETE` |
| ReDoS on untrusted regex input | Compiling or matching user-supplied regex patterns with `String.r` (`java.util.regex.Pattern`) | Use literal substring search or strict length and pattern allowlists | Code review on `.r` calls over untrusted input |

## Deserialization and XML

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Java serialization (`java.io.ObjectInputStream`) on untrusted bytes | Deserializing untrusted payloads with `ObjectInputStream` (Scala `case class` and closures are `Serializable` by default) <https://docs.oracle.com/javase/8/docs/api/java/io/ObjectInputStream.html> | Decode untrusted data with a typed JSON codec (circe is this skill's JSON pick) | Search for `ObjectInputStream` and `readObject` |
| XXE via `scala-xml` parser | `scala.xml.XML.loadString(untrusted)` with a parser that allows doctypes or external entities | Use the default `scala.xml.XML` loader, whose parser sets `disallow-doctype-decl` to `true` and disables external entities <https://github.com/scala/scala-xml/blob/main/shared/src/main/scala/scala/xml/factory/XMLLoader.scala>, or pass a hardened parser via `XML.withSAXParser` <https://github.com/scala/scala-xml/blob/main/shared/src/main/scala/scala/xml/XML.scala> | Search for `XML.load`, `XML.loadString`, `XML.loadFile` |
| Unbounded JSON nesting or size in circe | Parsing arbitrarily large request bodies with `io.circe.parser.parse` without a body size cap | Enforce a maximum request body size in the HTTP server layer before decoding | Review HTTP entity decoding limits |

## Path traversal and secrets

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Path traversal in `java.nio.file.Path.resolve` | `baseDir.resolve(userFileName)` without checking the normalized result | Resolve, call `.normalize()`, and verify `resolved.startsWith(baseDir.normalize())` before opening. That check is lexical: `normalize` does not access the file system, so a symbolic link inside `baseDir` still leads out. Where the directory can hold links, compare real paths instead, `resolved.toRealPath().startsWith(baseDir.toRealPath())`, and open with `LinkOption.NOFOLLOW_LINKS` when untrusted users can change directory entries <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Path.html> | Code review on `resolve` with request parameters |
| Secrets leaked via `case class` `toString` | `case class Config(apiKey: String)` logged directly (`logger.info(config.toString)`) | Wrap secrets in a `final class` whose `toString` returns `"<redacted>"` (example below). An `opaque type` does not hide the value: it adds no runtime wrapper, so the case class `toString` still prints the underlying `String` <https://docs.scala-lang.org/scala3/book/types-opaque-types.html> | Code review on `case class` definitions holding tokens or passwords |

## Example: redacting secrets in a Scala 3 type

```scala
final class Secret(private val raw: String):
  def expose: String = raw
  override def toString: String = "<redacted>"
```

## Supply chain

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Unverified or floating dependency versions | `"latest.integration"` or `+` dynamic versions in `build.sbt` | Pin exact stable release versions in `build.sbt` | `sbt dependencyTree` and review `build.sbt` |
| Unchecked transitive CVEs | Shipping without scanning resolved JVM artifacts | Run a dependency scan (for example OWASP Dependency-Check or Grype) on the resolved classpath (exact plugin coordinates unconfirmed on 2026-12-12) | CI dependency scan |

## Sources

- https://docs.scala-lang.org/scala3/book/types-opaque-types.html (opaque types add no runtime wrapper, so they do not hide a value in `toString`)
- https://www.scala-lang.org/api/3.x/scala/sys/process.html (`Seq(...).!!` runs whitespace-safe; `Process` builders)
- https://docs.oracle.com/javase/8/docs/api/java/sql/PreparedStatement.html (precompiled statements with bound parameters)
- https://docs.oracle.com/javase/8/docs/api/java/io/ObjectInputStream.html (deserializes `Serializable` graphs via `readObject`)
- https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Path.html (`resolve`, `normalize`, `startsWith`, `toRealPath`)
- https://github.com/scala/scala-xml/blob/main/shared/src/main/scala/scala/xml/factory/XMLLoader.scala (default parser sets `disallow-doctype-decl` to `true` and disables external entities; checked 2026-12-12)
- https://github.com/scala/scala-xml/blob/main/shared/src/main/scala/scala/xml/XML.scala (`XML.withSAXParser` and `XML.withXMLReader` hardening hooks)
