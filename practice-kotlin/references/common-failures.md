# Kotlin common failures

Grounded on 2026-12-12.

Load this file when a Kotlin build, test, or run fails and the cause is not yet known.

## Compiler and Kotlin 2.5 migration errors

| Symptom | Cause | Fix | How to confirm |
|---|---|---|---|
| `UPPER_BOUND_VIOLATED` on `as`, `is`, or `where` bounds after upgrading to 2.5.0 | Kotlin 2.5.0 raised KTLC-358 from a warning to an error because invalid casts like `Impl() as Consumer<Any>` can fail with `ClassCastException` <https://kotlinlang.org/docs/compatibility-guide-25.html> | Fix the type argument to satisfy the declared upper bound or project with `*` | `./gradlew compileKotlin` succeeds without `UPPER_BOUND_VIOLATED` |
| Type mismatch expecting `Class<T>` but found `Class<T & Any>` on `T::class.java` | Kotlin 2.5.0 changed class literals of unbounded `reified T` to `KClass<T & Any>` and `KClass<T & Any>.java` to `Class<T>` (KTLC-360) <https://kotlinlang.org/docs/compatibility-guide-25.html> | Add an explicit type (`val c: Class<T> = T::class.java`) or bound the type parameter with `T : Any` | Recompile affected call sites and verify overload resolution |
| Constructor call fails with an inaccessible type error in 2.5.0 | A called class extends a supertype from an indirect dependency absent from the module classpath (KTLC-398) <https://kotlinlang.org/docs/compatibility-guide-25.html> | Add an explicit dependency on the module declaring the missing supertype | `./gradlew compileKotlin` resolves the constructor cleanly |
| `REPEATED_ANNOTATION` on an expression in a multiplatform project | An `expect annotation class` actualized via `typealias` resolves to a non-repeatable annotation already present on that expression (KTLC-409) <https://kotlinlang.org/docs/compatibility-guide-25.html> | Remove the duplicate annotation or replace the `typealias` with a distinct annotation class | Compile the affected platform target (for example `./gradlew compileKotlinJvm`) |
| Variance conflict error inside `T & Any` or a Java flexible type `T!` | Kotlin 2.5.0 checks variance inside definitely non-nullable and flexible types (KTLC-392) <https://kotlinlang.org/docs/compatibility-guide-25.html> | Annotate the Java declaration or adjust the declaration-site or use-site variance | `./gradlew compileKotlin` reports no variance conflict |
| Conflicting inherited implementations for `toString`, `equals`, or `hashCode` with receiver or context parameters | Kotlin 2.5.0 no longer treats extension or context-parameter methods with those names as `Any` methods across delegated interfaces (KTLC-415) <https://kotlinlang.org/docs/compatibility-guide-25.html> | Override the conflicting member explicitly in the implementing class | Recompile the delegating class |

## Runtime, interop, and serialization errors

| Symptom | Cause | Fix | How to confirm |
|---|---|---|---|
| `kotlin.UninitializedPropertyAccessException: lateinit property <name> has not been initialized` | A `lateinit var` was read before any assignment ran (common in tests, DI lifecycles, or callbacks) <https://kotlinlang.org/docs/properties.html> | Initialize via constructor injection or `lazy`, or guard reads with `this::<name>.isInitialized` | Run the failing test or entry point and verify no uninitialized read |
| `NullPointerException` on a non-nullable Kotlin variable populated from Java | Java return values without nullability annotations arrive as platform types (`T!`), so Kotlin inserts a runtime null check on assignment <https://kotlinlang.org/docs/java-interop.html> | Declare the Kotlin target type nullable (`T?`), or annotate Java with JSpecify `@NullMarked`/`@Nullable` (strict by default) or `-Xnullability-annotations=@<pkg>:strict` | Compile with strict nullability flags and check that the nullable branch is enforced at compile time |
| `kotlinx.serialization.SerializationException: Serializer for class '<Name>' is not found` | Missing `@Serializable`, missing `kotlin("plugin.serialization")` plugin, or open polymorphic base type without registered `SerializersModule` or `PolymorphicSerializer` <https://kotlinlang.org/docs/serialization-polymorphism.html> | Apply the serialization plugin, mark concrete classes `@Serializable`, and register open subtypes in `SerializersModule` (passing `PolymorphicSerializer` explicitly on JS/Native) | Round-trip `format.decodeFromString(format.encodeToString(value))` in a test |
| `java.lang.NoSuchMethodError` at runtime against a dependency that compiled cleanly | Compile and runtime classpaths resolve different versions of a Kotlin library or stdlib, or a transitive dependency upgrades past a binary break <https://kotlinlang.org/docs/api-guidelines-backward-compatibility.html> | Inspect resolved versions across configurations, align them with a Gradle platform/BOM or version constraints, and verify bytecode signatures with `javap` | Run `./gradlew dependencies --configuration runtimeClasspath` to confirm aligned versions and re-run the failing entry point |

## Build, cache, and test environment failures

| Symptom | Cause | Fix | How to confirm |
|---|---|---|---|
| `DuplicateRelativeFileException: More than one file was found with OS independent path 'META-INF/AL2.0'` (or `LGPL2.1`, `attach_hotspot_windows.dll`) on Android test tasks | `kotlinx-coroutines-test` transitively brings in `kotlinx-coroutines-debug`, whose JNA and ByteBuddy dependencies conflict during Android resource merging <https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-debug/README.md> | Exclude `kotlinx-coroutines-debug` from `androidTestImplementation` (Android does not support the Instrumentation API anyway) or add packaging excludes | Run the failing `:app:mergeDebugAndroidTestJavaResource` task |
| `java.lang.NoClassDefFoundError: Failed resolution of: Ljava/lang/management/ManagementFactory` on Android | `DebugProbes.install()` from `kotlinx-coroutines-debug` invoked on Android runtime <https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-debug/README.md> | Restrict `kotlinx-coroutines-debug` to JVM host tests and exclude it from Android device tests | Run host and instrumented test tasks separately |
| Unexplained compile errors after switching branches or renaming files | Corrupted incremental compilation classpath snapshot or stale build cache entry <https://kotlinlang.org/docs/gradle-compilation-and-caches.html> | Reproduce once with `-Pkotlin.incremental=false -Dkotlin.caching.enabled=false`; enable `kotlin.build.report.output=file` in `gradle.properties` to inspect why incremental builds fell back | Clean compile succeeds and build report in `build/reports/kotlin-build/` shows clean incremental runs afterward |
| Multiple Kotlin daemons exhausting RAM or `OutOfMemoryError` during compilation | Different subprojects or tasks specify different `kotlinDaemonJvmArgs`, spawning separate daemon JVMs (default `ReservedCodeCacheSize` is `320m`) <https://kotlinlang.org/docs/gradle-compilation-and-caches.html> | Set one shared `kotlin.daemon.jvmargs` in `gradle.properties` or let it inherit `-Xmx` and `-XX:MaxMetaspaceSize` from `org.gradle.jvmargs` | Check active JVM processes with `jcmd -l` during a build |
| `InaccessibleObjectException` or `IllegalAccessException` in MockK spies or `mockkStatic` on JDK 16+, or JEP 451 dynamic agent warning on JDK 21+ | Strong JDK module encapsulation blocks reflective mocking, and JDK 21 warns on dynamic self-attachment; inline functions also cannot be mocked <https://github.com/mockk/mockk/blob/master/README.md> | Add the required `--add-opens` / `-XX:+EnableDynamicAgentLoading` JVM args in `tasks.withType<Test>()`, or replace static mocks with constructor-injected fakes | `./gradlew test` passes without access errors |

```kotlin
// Explicit dependency on JSpecify strict checking in build.gradle.kts
tasks.withType<org.jetbrains.kotlin.gradle.tasks.KotlinCompile>().configureEach {
    compilerOptions.freeCompilerArgs.add("-Xjspecify-annotations=strict")
}
```

## Sources

- https://kotlinlang.org/docs/compatibility-guide-25.html (KTLC-358, KTLC-360, KTLC-392, KTLC-398, KTLC-409, KTLC-415)
- https://kotlinlang.org/docs/properties.html (`UninitializedPropertyAccessException` and `isInitialized`)
- https://kotlinlang.org/docs/java-interop.html (platform types `T!`, JSpecify `strict` default, `-Xnullability-annotations`, `-Xjspecify-annotations`)
- https://kotlinlang.org/docs/serialization-polymorphism.html (`SerializationException`, `SerializersModule`, `PolymorphicSerializer`)
- https://kotlinlang.org/docs/api-guidelines-backward-compatibility.html (`NoSuchMethodError` causes)
- https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-debug/README.md (Android `DuplicateRelativeFileException` and `ManagementFactory` failure)
- https://kotlinlang.org/docs/gradle-compilation-and-caches.html (`kotlin.incremental=false`, `kotlin.caching.enabled=false`, `kotlin.build.report.output`, Kotlin daemon JVM arguments and `320m` code cache default)
- https://github.com/mockk/mockk/blob/master/README.md (JDK 16+ `InaccessibleObjectException`, JDK 21+ JEP 451 warning, inline function mocking limit)
