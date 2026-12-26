---
name: "practice-spring-boot"
name_zh: "《Spring Boot》开发实践"
description: "Use when writing, reviewing, or refactoring Spring Boot code, configuration, tests, and build files in Java. Not for plain Java outside Spring, for Kotlin, or for other JVM frameworks."
description_zh: "适用于用 Java 编写、审查或重构 Spring Boot 代码、配置、测试与构建文件。不适用于 Spring 之外的普通 Java、Kotlin 或其他 JVM 框架。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "spring"
  - "boot"
  - "development"
examples:
  - "Use practice spring boot for this task"
  - "Help me apply practice spring boot to my current project"
examples_zh:
  - "使用《Spring Boot》开发实践处理此任务"
  - "帮助我将《Spring Boot》开发实践应用到当前项目中"
---

# Spring Boot practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill moves Spring Boot 4 code off the Boot 3 and Boot 4.0 forms that no longer compile or no longer take effect, and it changes only the code the task names inside the project.

## Before you write

Read the project pins and configuration first: `build.gradle.kts`, `build.gradle`, or `pom.xml`, the Boot version or `spring-boot-starter-parent`, `gradle/libs.versions.toml` or the BOM, `application.properties` or `application.yaml` with its per-profile files, and the files under `src/test`. The project version wins over this skill; never raise a pin unasked. Language tooling (format, static analysis, nullness, test libraries, and property tests) follows the project's language setup, as practice-java describes. Versions that the Boot BOM manages, such as Mockito, Jackson, JUnit, AssertJ, and Flyway, take the BOM's version when the project imports it, so never pin them over it. Grounded on 2026-12-22 against Spring Boot 4.2.1. Use 4.2.1 or later for new projects: the 4.2.0 BOM pins Tomcat 11.0.27, which CVE-2026-118028 (critical) affects.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Web stack | Spring MVC on `spring-boot-starter-webmvc` with Tomcat | WebFlux for blocking code, Undertow | Undertow was removed in 4.0 |
| HTTP client | `RestClient` from the auto-configured builder; `RestTestClient` in tests | `RestTemplate`, `TestRestTemplate` | both old forms are deprecated since Framework 7.1 and Boot 4.2 |
| SQL access and migrations | Spring Data JPA on Hibernate ORM; `JdbcClient` for plain SQL; Flyway with plain SQL migrations | `JdbcTemplate` in new code, Liquibase | `JdbcClient` batches, and Boot 4.2 manages Flyway |
| Security | Spring Security 7.2 lambda `SecurityFilterChain`, `Argon2PasswordEncoder`, first-party OAuth2 starters | the Access API, bcrypt | the Access API is legacy in Security 7 |
| Errors | RFC 9457 `ProblemDetail` | hand-built error maps | one error shape for every endpoint |
| Observability and resilience | `spring-boot-starter-opentelemetry` with Actuator; Framework `@Retryable` | hand-wired exporters, Spring Retry | Boot 4.0 dropped Spring Retry dependency management |
| Integration tests | Testcontainers with `@ServiceConnection` and `spring-boot-testcontainers` | H2 in memory | the real engine behind the same code |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Area | Stale form | Current form | Since |
|---|---|---|---|
| Starters | `spring-boot-starter-web`, `spring-boot-starter-web-services` | `spring-boot-starter-webmvc`, `spring-boot-starter-webservices` | 4.0 |
| Starters | `spring-boot-starter-oauth2-client`, `-resource-server`, `-authorization-server` | `spring-boot-starter-security-oauth2-client`, `-security-oauth2-resource-server`, `-security-oauth2-authorization-server` | 4.0 |
| Starters | `spring-boot-starter-aop` | `spring-boot-starter-aspectj`, only when AspectJ annotations are used | 4.0 |
| Starters | `spring-boot-starter-test` declared directly; `spring-boot-starter-test` alone for `@WithMockUser` | the technology test starter, such as `spring-boot-starter-data-jpa-test` or `spring-boot-starter-security-test`, which brings it | 4.0 |
| Starters | a bare Flyway or Liquibase dependency | `spring-boot-starter-flyway` or `spring-boot-starter-liquibase` | 4.0 |
| Starters | `spring-boot-starter` for everything | `spring-boot-starter-classic`, as a migration step only | 4.0 |
| Starters | `spring-boot-starter-amqp` for RabbitMQ (AMQP 0.9) | `spring-boot-starter-rabbitmq`; `spring-boot-starter-amqp-rabbitmq` for AMQP 1.0; the package is `org.springframework.boot.rabbitmq` | 4.2 |
| Starters | `spring-boot-starter-pulsar`, including the reactive form | the reactive form is removed; the starter is deprecated | 4.0 (removed), 4.2 (deprecated) |
| Starters | Undertow starter | removed; the Servlet 6.1 baseline is the floor | 4.0 |
| Jackson | `com.fasterxml.jackson.databind.ObjectMapper` | `tools.jackson.databind.json.JsonMapper`; `jackson-annotations` keeps `com.fasterxml.jackson.annotation` | 4.0 |
| Jackson | an `ObjectMapper` bean meant to override auto-configuration (silently ignored) | a `JsonMapper` or `XmlMapper` bean | 4.0 |
| Jackson | `@JsonComponent`, `@JsonMixin`, `Jackson2ObjectMapperBuilderCustomizer` | `@JacksonComponent`, `@JacksonMixin`, `JsonMapperBuilderCustomizer` | 4.0 |
| Jackson | a JSON-only setting used for a feature that CBOR, JSON, and XML share | `spring.jackson.read.*` and `spring.jackson.write.*` for features common to CBOR, JSON, and XML; `spring.jackson.json.read.*` and `spring.jackson.json.write.*` stay for JSON-only features | 4.1 |
| Jackson | only well-known modules registered | every Jackson module on the classpath is registered; disable with `spring.jackson.find-and-add-modules=false` | 4.0 |
| Jackson | `com.fasterxml.jackson.core:jackson-databind` in Security | `tools.jackson.core:jackson-databind` | Security 7.0 |
| Jackson | `SecurityJackson2Modules` | `SecurityJacksonModules` on a `JsonMapper.Builder` | Security 7.0 |
| HTTP | `RestTemplate` | `RestClient`; `RestTemplate` is deprecated | Framework 7.1, Boot 4.2 |
| HTTP | `TestRestTemplate` | `RestTestClient` with `@AutoConfigureRestTestClient` | Boot 4.2 |
| HTTP | `RestTemplateBuilder`, `RestTemplateCustomizer` | `RestClient.Builder`, `RestClientCustomizer` | Boot 4.2 |
| HTTP | `@RestClientTest` with `MockRestServiceServer` on a `RestTemplateBuilder` | `RestClient.Builder` | Boot 4.2 |
| HTTP | a builder changed for one client and then shared | call `builder.clone()` before changing it, because builders are stateful; inject the auto-configured `RestClient.Builder` | current docs |
| HTTP | `configureMessageConverters` expected to keep the defaults | defaults stay; call `disableDefaults()` to drop them | Framework 7.1 |
| HTTP | `AllEncompassingFormHttpMessageConverter` | `MultipartHttpMessageConverter` | Framework 7.1 |
| HTTP | read timeout `0` rejected on some clients | `0` means no timeout; negative values are rejected; set a timeout on every outbound call | Framework 7.1 |
| HTTP | `WebClient` ignoring JVM proxy properties | `WebClient` on Reactor Netty applies `https.proxyHost` | Framework 7.1 |
| HTTP | cookies handled by hand for auto-configured clients | `spring.http.clients.cookie-handling` | 4.1 |
| Web | `server.forward-headers-strategy: native` | `server.request.header.forwarded.strategy` with `web-server` (formerly `native`), `framework`, or `none` | Boot 4.2 |
| Web | `X-Forwarded-Prefix` honored by default | ignored unless `server.request.header.forwarded.use-prefix: true` | Boot 4.2 |
| Web | the `Forwarded` header as the default | `X-Forwarded-*` is the default; `server.request.header.forwarded.naming: rfc-7239` switches to `Forwarded` | Boot 4.2 |
| Web | `server.tomcat.use-relative-redirects` (default false), `server.tomcat.additional-tld-skip-patterns`, `server.tomcat.redirect-context-root` | `server.tomcat.servlet.use-relative-redirects` (default true), and the other two under `server.tomcat.servlet.` | Boot 4.2 |
| Web | `spring.mvc.pathmatch.matching-strategy` | removed; path matching is not configurable | Boot 4.2 |
| Web | unlimited WebFlux multipart | `1MB` per part and `50` parts | Boot 4.2, Framework 7.1 |
| Web | `classpath:` or `classpath:/` as a static resource location | rejected at startup; use `classpath:/static/` | Framework 7.1 |
| Web | `ProblemDetail.instance` set by the framework to the request path | not set; set `instance` yourself | Framework 7.1 |
| Web | unhandled exceptions rendered only by `ResponseEntityExceptionHandler` | `configurer.renderUnhandledExceptions(true)` in `WebMvcConfigurer` | Framework 7.1 |
| Web | `HandlerMappingIntrospector` as a `CorsConfigurationSource` | removed, with no replacement | Framework 7.1 |
| Web | unlimited nesting depth in property paths | a default nesting depth limit of 5 for request parameter names through `WebDataBinder`, and 100 for a plain `DataBinder` and for constructor binding; deeper request parameter paths return 400 Bad Request | Framework 7.1; the web limit was 100 before 7.1.1 |
| Web | duplicate or valueless MIME parameters accepted | rejected with `InvalidMediaTypeException` | Framework 7.1 |
| Web | `spring.session.redis.*` | `spring.session.data.redis.*` | Boot 4.0 |
| Web | `spring.dao.exceptiontranslation.enabled` | `spring.persistence.exceptiontranslation.enabled` | Boot 4.0 |
| Web | `@DefaultValue` with a literal placeholder | `@DefaultValue` may hold `${...}` placeholders, resolved at binding | Boot 4.2 |
| Observability | `management.tracing.enabled` | `management.tracing.export.enabled` | Boot 4.0 (old name unconfirmed on 2026-12-12; the new name is in the Boot 4.2 property appendix) |
| Observability | `http.server.requests` error `none` for a handled 5xx | the error tag holds the exception name | Framework 7.1 |
| Observability | default observation names | `management.observations.conventions=open-telemetry` opts into OpenTelemetry semantic conventions | Boot 4.2 |
| Observability | health probe groups as the only health setup | liveness and readiness groups are on by default; disable with `management.endpoint.health.probes.enabled=false` | Boot 4.0 |
| Logging | console logging on by default | `logging.console.enabled=false` disables it | Boot 4.0 |
| Config | `spring.config.import=classpath:file.properties` with the default encoding | `spring.config.import=classpath:file.properties[encoding=utf-8]` | Boot 4.1 |
| Data | `JdbcTemplate.batchUpdate` | `JdbcClient` with `.batch().entry(...).update()` | Framework 7.1 |
| Data | Derby as the embedded database | deprecated; the project is retired | Boot 4.1 |
| Data | jOOQ 3.20 on Java 17 | jOOQ 3.20 or newer needs Java 21 or later (Boot 4.2.1 ships 3.21.10) | Boot 4.1, 4.2 |
| Data | `spring.data.jpa.repositories.bootstrap-mode: deferred` without an executor | throws when no suitable executor bean exists | Boot 4.1 |
| Data | eager pooled connection fetch | `spring.datasource.connection-fetch=lazy` takes a pooled connection only when a statement runs | Boot 4.1 |
| Tasks | custom `ThreadPoolTaskExecutor` tuning | `spring.threads.virtual.enabled=true` on Java 21 or later | Boot 3.2 line; still current in 4.2 |
| Tasks | one `TaskDecorator` bean | several, composed in `@Order` | Boot 4.0 |
| Tasks | an executor with an arbitrary bean name | name a custom executor `applicationTaskExecutor` when Spring MVC, WebFlux, GraphQL, WebSocket, or JPA should use it | current docs |
| Resilience | Spring Retry `@Retryable` | `org.springframework.resilience.annotation` (`@Retryable`, `@ConcurrencyLimit`, `@EnableResilientMethods`) and `org.springframework.core.retry` (`RetryTemplate`) | Boot 4.0, Framework 7.0 |
| Tests | `@Transactional` test expected to roll back with `RANDOM_PORT` or `DEFINED_PORT` | the server runs the transaction in another thread and commits, so the test does not roll back the server's work | current docs |
| Tests | `@MockBean`, `@SpyBean` | `@MockitoBean`, `@MockitoSpyBean`, and `@TestBean` on test-class fields, not `@Configuration`; they also work on non-singleton beans | removed in Boot 4.0; Framework 7.0 |
| Tests | JUnit 4 `SpringRunner` | JUnit Jupiter; `@SpringBootTest` brings `SpringExtension` | Framework 7.0 |
| Tests | `WebTestClient` for blocking tests | `RestTestClient` | Framework 7.0, Boot 4.0 |
| Tests | JSONassert | JsonUnit, detected at runtime from `net.javacrumbs.json-unit:json-unit-core` | Framework 7.1 |
| Tests | HtmlUnit 4.x with MockMvc | HtmlUnit 5.4 or later | Framework 7.1 |
| Tests | nested `@Configuration` classes ignored in some hierarchies | detected; remove `@Configuration` or add `@ContextConfiguration` where it is meant | Framework 7.1 |
| Tests | `@SpringBootTest` ignoring `main` | `useMainMethod = UseMainMethod.ALWAYS` runs it | current docs |
| Tests | metrics test registries joining the global registry | not by default; opt in with `@AutoConfigureMetrics(useGlobalRegistry = true)` | Boot 4.2 |
| Nullability | `org.springframework.lang.Nullable`, with JSR-305 semantics | `org.jspecify.annotations.Nullable` and `NonNull`, which also cover generic types, array elements, and vararg elements | Framework 7.0, Boot 4.0 |
| Nullability | `org.springframework.lang.Nullable` on actuator endpoint parameters | `org.jspecify.annotations.Nullable` | Boot 4.0 |
| Nullability | `javax.annotation.Resource`, `javax.annotation.PostConstruct`, `javax.inject.Inject` | `jakarta.annotation.*` and `jakarta.inject.*` | Framework 7.0 |
| Security | `AccessDecisionManager`, `AccessDecisionVoter` | the Authorization API; the legacy classes remain in `spring-security-access` | Security 7.0 |
| Security | a separate Spring Authorization Server version property | `spring-security.version` | Boot 4.0 |
| Security | JWT authorities taken from one claim name only | `spring.security.oauth2.resourceserver.jwt.authorities-claim-expressions` | Boot 4.1 |
| Build | `-DskipTests` expected to skip AOT test processing | only `-Dmaven.test.skip=true` skips it | Boot 4.1 |
| Build | `jarmode=layertools` | `jarmode=tools` (unconfirmed on 2026-12-12); layertools is removed | Boot 4.1 |
| Build | `<loaderImplementation>CLASSIC</loaderImplementation>` | removed | Boot 4.0 |
| Build | fully executable jar launch scripts | removed; run `java -jar` | Boot 4.0 |
| Build | `spring-boot.run.useTestClasspath` | `spring-boot.run.testClasspath` with `off`, `dependencies`, or `all` | Boot 4.2 |
| Build | default builder `paketobuildpacks/builder-noble-java-tiny` | `paketobuildpacks/ubuntu-resolute-builder` on Ubuntu 26.04 | Boot 4.2 |
| Build | Paketo auto-configuring Spring Cloud Bindings | set `BP_SPRING_CLOUD_BINDINGS_DISABLED=true` when building | Boot 4.2 |
| Build | `build-info.properties` from the Gradle `BuildInfo` task | `META-INF/build-info.properties` | Boot 4.1 |
| Build | optional Maven dependencies in the uber jar | excluded; set `<includeOptional>true</includeOptional>` | Boot 4.0 |
| Build | `spring.devtools.livereload.enabled` on by default | disabled by default; the feature is deprecated | Boot 4.0, 4.1 |
| Build | `org.springframework.boot.env.EnvironmentPostProcessor` | `org.springframework.boot.EnvironmentPostProcessor` | Boot 4.0 |
| Build | `org.springframework.boot.BootstrapRegistry` | `org.springframework.boot.bootstrap` | Boot 4.0 |
| Build | a run image left to the builder default | set `runImage` to a fixed tag for a reproducible image; Boot 4.2 defaults to `paketobuildpacks/ubuntu-resolute-run-tiny:latest` | 4.2 |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run the practice-java checks first. Spring adds one check that can fail on its own:

```sh
timeout 15m ./gradlew processTestAot
```

Maven: `-DskipTests` no longer skips AOT test processing (4.1); use `-Dmaven.test.skip=true` only when no test may run.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task needs a version pin, a release date, or a source URL |
