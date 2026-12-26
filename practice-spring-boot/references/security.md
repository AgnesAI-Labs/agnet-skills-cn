# Spring Boot security

Grounded on 2026-12-12.

Boot adds web, actuator, and configuration surface on top of the JVM. Language level issues such as log injection stay with practice-java; what follows is the Boot specific surface.

| Hazard | Unsafe form | Safe form |
|---|---|---|
| CSRF against cookie authenticated browser endpoints | `csrf(csrf -> csrf.disable())` copied from a stateless API example into an app that serves HTML forms <https://docs.spring.io/spring-security/reference/servlet/exploits/csrf.html> | Keep the default CSRF protection for browser flows; for JavaScript clients use a `CookieCsrfTokenRepository` and send the token header |
| Actuator data exposure | `management.endpoints.web.exposure.include=*` on a public service <https://docs.spring.io/spring-boot/reference/actuator/endpoints.html> | Expose only `health` and `info` over HTTP and put the remaining endpoints behind Spring Security rules <https://docs.spring.io/spring-boot/reference/actuator/monitoring.html> |
| Wildcard origin combined with credentials | `@CrossOrigin(origins = "*")` combined with `allowCredentials = "true"` <https://docs.spring.io/spring-framework/reference/web/webmvc-cors.html> | List explicit origins, or use `allowedOriginPatterns` for credentialed patterns; the wildcard-plus-credentials combination is rejected with `IllegalArgumentException` by `CorsConfiguration.validateAllowCredentials` when the origin is checked, so it fails closed rather than leaking <https://github.com/spring-projects/spring-framework/blob/main/spring-web/src/main/java/org/springframework/web/cors/CorsConfiguration.java> |
| Secrets committed with configuration | `spring.datasource.password=secret` checked into `application.properties` <https://docs.spring.io/spring-boot/reference/features/external-config.html> | Read secrets from environment variables or a mounted secret store and keep only placeholders in the committed file |
| Default generated password in a deployed app | Shipping with the default security configuration, which the guide says generates a random password 'printed at WARN level when the application starts' <https://docs.spring.io/spring-boot/reference/web/spring-security.html> | Define a `SecurityFilterChain` and a real user store, with the credential read from the environment or a secret store; the guide says the generated password 'is for development use only' |
| Query string building in repositories | `@Query("... where name = '" + name + "'")` <https://docs.spring.io/spring-boot/reference/data/sql.html> | Bind values with `:name` placeholders or `JdbcClient` named parameters |

```java
// Illustrative fragment from a SecurityFilterChain method: http is the HttpSecurity being configured.
http.csrf(csrf -> csrf.csrfTokenRepository(CookieCsrfTokenRepository.withHttpOnlyFalse()));
```

## Sources

- CSRF protection and defaults: https://docs.spring.io/spring-security/reference/servlet/exploits/csrf.html
- Actuator endpoints and exposure: https://docs.spring.io/spring-boot/reference/actuator/endpoints.html
- Actuator monitoring over HTTP: https://docs.spring.io/spring-boot/reference/actuator/monitoring.html
- CORS handling: https://docs.spring.io/spring-framework/reference/web/webmvc-cors.html
- Externalized configuration and secrets: https://docs.spring.io/spring-boot/reference/features/external-config.html
- SQL access and parameter binding: https://docs.spring.io/spring-boot/reference/data/sql.html
- https://docs.spring.io/spring-boot/reference/web/spring-security.html (default generated password; checked 2026-12-12)
