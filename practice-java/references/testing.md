# Java testing

Grounded on 2026-12-12.

## Tools with exact commands

- Enable JUnit parallel execution in `junit-platform.properties` with `junit.jupiter.execution.parallel.enabled=true` plus `junit.jupiter.execution.parallel.mode.default=concurrent`. <https://docs.junit.org/6.1.3/overview.html> <https://docs.junit.org/6.1.3/writing-tests/parallel-execution.html>
- Mockito ships as `org.mockito:mockito-core`. <https://github.com/mockito/mockito/blob/main/mockito-core/src/main/java/org/mockito/Mockito.java>
- AssertJ provides the fluent assertion API as `org.assertj:assertj-core`.
- Property tests call `new PropertyChecker().forAll(Generators.ints(0, 100), value -> { ... })` inside a JUnit test; `Generators` is in `com.helger.unittest.property`. Defaults are 200 tries; tune with `-Dph.property.tries=...`, `-Dph.property.tries.factor=...`, and `-Dph.property.seed=...` for reproduction. <https://github.com/phax/ph-commons/blob/master/ph-unittest-property/src/main/java/com/helger/unittest/property/PropertyChecker.java>
- Fuzz tests annotate methods with `@FuzzTest` from `com.code-intelligence:jazzer-junit`. Without `JAZZER_FUZZ=1` the test replays the inputs directory as regression tests; with `JAZZER_FUZZ=1` it mutates inputs and stores new coverage under `.cifuzz-corpus/`. <https://github.com/CodeIntelligenceTesting/jazzer>

## Test smells

| Smell | Signal | Fix |
|---|---|---|
| missing `verify` call | Error Prone `MockitoUsage` flags `verify(mock)` with no method call <https://errorprone.info/bugpattern/MockitoUsage> | verify the actual interaction, for example `verify(mock).save(item)` |
| `doReturn` setup where types changed silently | Error Prone `MockitoDoSetup` prefers `when` and `thenReturn` for type safety <https://errorprone.info/bugpattern/MockitoDoSetup> | use `when(mock.load(id)).thenReturn(item)` |
| mocks of value types | Error Prone `DoNotMock` or `DoNotMockAutoValue` flags the mock <https://errorprone.info/bugpattern/DoNotMock> | construct a real instance instead |
| `static` mock fields | Error Prone `StaticMockMember` flags shared state between tests <https://errorprone.info/bugpattern/StaticMockMember> | make the `@Mock` field an instance field |
| stubs no test uses | `UnnecessaryStubbingException` under strict stubs | delete the stub or mark it `lenient()` when shared setup needs it |
| parallel tests interfere | green alone, red together, touching `SYSTEM_PROPERTIES`, `LOCALE`, files, or ports <https://docs.junit.org/6.1.3/writing-tests/parallel-execution.html> | declare `@ResourceLock` on the shared resource or `@Isolated` on the class |

## Sources

- `https://docs.junit.org/6.1.3/overview.html` supports the Java 17 requirement.
- `https://docs.junit.org/6.1.3/writing-tests/parallel-execution.html` supports the parallel flags and the interference row.
- `https://github.com/mockito/mockito/blob/main/mockito-core/src/main/java/org/mockito/Mockito.java` supports the Mockito coordinate claim; the `-javaagent` setup lives in `references/common-failures.md`.
- `https://github.com/phax/ph-commons/blob/master/ph-unittest-property/src/main/java/com/helger/unittest/property/PropertyChecker.java` supports the property test claims.
- `https://github.com/CodeIntelligenceTesting/jazzer` supports the fuzz mode and directory claims.
- The `errorprone.info` pages support the Mockito smell rows.
