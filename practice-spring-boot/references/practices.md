# Spring Boot practices

Grounded on 2026-12-12.

| Bad practice | Best practice | Failure caused |
|---|---|---|
| `@Autowired` field injection in a service | Declare dependencies as constructor parameters; a single constructor needs no annotation <https://docs.spring.io/spring-framework/reference/core/beans/annotation-config/autowired.html> | Required dependencies stay invisible and the class cannot be built in a plain unit test without reflection |
| One `@Value` placeholder per class scattered across services | Bind one `@ConfigurationProperties` record per integration and validate it at startup <https://docs.spring.io/spring-boot/reference/features/external-config.html> | A typo in a key fails far from the cause and defaults scatter across the codebase |
| `@Transactional` on a private method, or calling it from another method of the same bean | Put `@Transactional` on the public service method that external callers invoke <https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html> | The proxy intercepts only external calls, so the self-invoked path runs with no transaction and partial writes commit |
| Returning a JPA entity from a `@RestController` method | Map to a response record inside the service layer and return the record <https://docs.spring.io/spring-boot/reference/data/sql.html> | Serialization touches lazy associations outside a session and either throws or leaks internal fields into the API |
| Hand written `if` checks on request fields in the controller body | Annotate the request body with `@Valid` and put Jakarta constraints on the DTO <https://docs.spring.io/spring-boot/reference/io/validation.html> | Hand checks drift from the documented contract and invalid payloads reach the service layer |
| Endpoint URLs and timeouts hardcoded in `@Bean` methods | Externalize them to `@ConfigurationProperties` with defaults and override per environment <https://docs.spring.io/spring-boot/reference/features/external-config.html> | A staging URL ships to production because the value lives in code instead of configuration |

```java
@Validated
@ConfigurationProperties(prefix = "billing")
public record BillingProperties(URI baseUrl, Duration timeout) {
}
```

## Sources

- Constructor injection: https://docs.spring.io/spring-framework/reference/core/beans/annotation-config/autowired.html
- Configuration binding and externalized values: https://docs.spring.io/spring-boot/reference/features/external-config.html
- Transaction proxy and self-invocation: https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html
- JPA and SQL access: https://docs.spring.io/spring-boot/reference/data/sql.html
- Request validation: https://docs.spring.io/spring-boot/reference/io/validation.html
