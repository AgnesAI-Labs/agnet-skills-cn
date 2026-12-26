# Java common failures

Grounded on 2026-12-12.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `WARNING: A Java agent has been loaded dynamically (<agent jar path>)` followed by `WARNING: Dynamic loading of agents will be disallowed by default in a future release`, naming the agent jar (for Mockito, the mockito core jar) | the mock library attaches an agent to its own JVM; JDK 21 and later print this warning, and a future release disallows dynamic agent loading by default <https://openjdk.org/jeps/451> | add `-javaagent:` with the mockito core jar to the test JVM arguments, or start the JVM with `-XX:+EnableDynamicAgentLoading`, which Mockito notes is not standardized <https://github.com/mockito/mockito/blob/main/mockito-core/src/main/java/org/mockito/Mockito.java> | rerun the tests; the `Dynamic loading of agents` line is gone, and the JVM's own hint names `-XX:+EnableDynamicAgentLoading` as the way to hide the warning |
| `WARNING: A terminally deprecated method in sun.misc.Unsafe has been called`, naming the caller and method | a dependency calls memory access methods, which warn by default since 24 <https://openjdk.org/jeps/498> | upgrade the dependency to a build that uses `VarHandle` or the Foreign Function and Memory API | rerun with `--sun-misc-unsafe-memory-access=debug` to name the caller, then confirm the warning is gone |
| `WARNING: A restricted method in java.lang.System has been called`, or `WARNING: A native method in ... has been bound` | JNI library load or native method binding without enabled native access, warned since 24 <https://openjdk.org/jeps/472> | add `--enable-native-access=` for the owning modules, narrowest first | run `jnativescan` on the classpath and confirm no unexpected users |
| JSON fields missing after the Jackson 3 upgrade, with no error | `com.fasterxml.jackson.databind` annotations left on the classpath are silently ignored by the `tools.jackson` mapper <https://github.com/FasterXML/jackson/blob/main/jackson3/MIGRATING_TO_JACKSON_3.md> | rewrite annotation imports to `tools.jackson.databind.annotation` and remove the 2.x databind dependency | `mvn dependency:tree` shows no `com.fasterxml.jackson.core:jackson-databind`, and output fields are populated |
| `DO NOT report an issue to Error Prone for this crash! NullAway configuration is incorrect...` | neither or both of `AnnotatedPackages` and `OnlyNullMarked` were passed <https://github.com/apache/nullaway/wiki/Configuration> | pass exactly one of `-XepOpt:NullAway:AnnotatedPackages=...` and `-XepOpt:NullAway:OnlyNullMarked` | the build proceeds past the check |
| `IllegalStateException` with `Running NullAway in JSpecify mode requires either JDK 22+ or ...` | the running `javac` does not read type use annotations from bytecode <https://github.com/apache/nullaway/wiki/JSpecify-Support> | build with JDK 22 or newer, or pass `-XDaddTypeAnnotationsToSymbol=true` on a supporting OpenJDK 17 or 21 release | the check runs without the exception |

## Sources

- `https://openjdk.org/jeps/451` supports the agent warning row.
- `https://github.com/mockito/mockito/blob/main/mockito-core/src/main/java/org/mockito/Mockito.java` supports the `-javaagent` setup claim.
- `https://openjdk.org/jeps/498` supports the Unsafe warning row.
- `https://openjdk.org/jeps/472` supports the native access warning row.
- `https://github.com/FasterXML/jackson/blob/main/jackson3/MIGRATING_TO_JACKSON_3.md` supports the silent annotation row.
- `https://github.com/apache/nullaway/wiki/Configuration` supports the configuration crash row.
- `https://github.com/apache/nullaway/wiki/JSpecify-Support` supports the JDK version row.
