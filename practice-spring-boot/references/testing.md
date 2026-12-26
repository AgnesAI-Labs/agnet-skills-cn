# Spring Boot testing

Grounded on 2026-12-12.

Tools: JUnit Jupiter with AssertJ (versions from the Boot BOM, see `references/versions-and-sources.md`), `@SpringBootTest` for full context tests, test slices (`@WebMvcTest`, `@DataJpaTest`) for one layer at a time <https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html>. No Boot specific property test or fuzz starter applies; table driven cases use JUnit 5 `@ParameterizedTest` (unconfirmed on 2026-12-12).

```sh
timeout 15m ./gradlew test
timeout 15m ./gradlew test --tests "com.example.Order*"
timeout 15m ./gradlew processTestAot
```

| Smell | Why it fails | Fix |
|---|---|---|
| `@SpringBootTest` for a pure mapper or validator | Starts the whole application context for seconds on every run <https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html> | Test the class directly, or use a slice such as `@WebMvcTest` or `@DataJpaTest` |
| `@DataJpaTest` green locally, red against real Postgres | The slice replaces the data source with an embedded database by default <https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html> | Set `@AutoConfigureTestDatabase(replace = Replace.NONE)` and point the test at a container database |
| `MockMvc` injected in a `@SpringBootTest` with no setup | The `MockMvc` bean exists only with MVC test auto-configuration <https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html> | Add `@AutoConfigureMockMvc` to the test class |
| `Thread.sleep` waiting for `@Async` work | Sleeps are either too short under CI load or waste minutes when generous <https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html> | Return a `Future` from the async method and wait on it with a timeout |
| Area-specific settings on the main application class | Slice tests load the main class's configuration, and the guide advises against area-specific settings there | Move the setting to a `@Configuration` class that component scanning does not pick up; the guide says to avoid 'configuration settings that are specific to a particular area on the main method's application class' <https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html> |

## Sources

- Testing Boot applications and slices: https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html
- Async execution in tests: https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html
- Pinned test library versions: references/versions-and-sources.md
