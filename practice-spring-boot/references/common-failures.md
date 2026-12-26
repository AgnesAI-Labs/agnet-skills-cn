# Spring Boot common failures

Grounded on 2026-12-12.

| Symptom | Cause | Fix and confirm |
|---|---|---|
| `No qualifying bean of type 'com.example.OrderService' available` inside a `@WebMvcTest` | The slice loads controllers and MVC infrastructure only, not service beans <https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html> | Provide the missing collaborator as a test bean in the slice test, then re-run that test class to confirm green |
| `Failed to configure a DataSource: 'url' attribute is not specified and no embedded datasource could be configured.` | No database URL is set and no embedded database sits on the classpath <https://docs.spring.io/spring-boot/reference/data/sql.html> (message text as printed by Boot, see <https://www.baeldung.com/spring-boot-failed-to-configure-data-source>) | Set `spring.datasource.url` for the active profile or add a managed database, then restart and confirm the context loads |
| `org.hibernate.LazyInitializationException: could not initialize proxy - no Session` | Code touched a lazy association after the transaction closed <https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html> | Load what the response needs inside the transaction (the fetch options are in `references/performance.md`), then re-run the failing request test |
| `Web server failed to start. Port 8080 was already in use.` | Another process holds the configured port; Boot raises `PortInUseException` <https://docs.spring.io/spring-boot/api/java/org/springframework/boot/web/server/PortInUseException.html> | Stop the other process or set `server.port` for the local run, then restart and confirm the startup log shows the new port |
| `Validate failed: Detected applied migration not resolved locally: <version>` | The database recorded a migration version the project no longer ships; Flyway raises this at validation <https://github.com/flyway/flyway/blob/main/flyway-core/src/main/java/org/flywaydb/core/internal/info/MigrationInfoImpl.java> <https://docs.spring.io/spring-boot/reference/data/sql.html> | Restore the missing versioned script or re-baseline consistently across environments, then migrate a scratch database to confirm |
| `The dependencies of some of the beans in the application context form a cycle` | Two constructor-injected beans depend on each other; Boot reports the cycle at startup <https://github.com/spring-projects/spring-boot/issues/36286> | Extract the shared logic into a third bean so the graph is acyclic, then restart and confirm the context loads |

## Sources

- Test slices and application tests: https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html
- DataSource setup and SQL support: https://docs.spring.io/spring-boot/reference/data/sql.html
- DataSource message text: https://www.baeldung.com/spring-boot-failed-to-configure-data-source (checked 2026-12-12; quotes the message with "could be configured.")
- Transaction boundaries: https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html
- `PortInUseException`: https://docs.spring.io/spring-boot/api/java/org/springframework/boot/web/server/PortInUseException.html (thrown when a web server fails to start because the port is in use)
- Port message text: https://www.maazzindani.com/fix/spring-boot-web-server-failed-to-start-port-8080-in-use/ (checked 2026-12-12; quotes "Web server failed to start. Port 8080 was already in use.")
- Flyway message: https://github.com/flyway/flyway/blob/main/flyway-core/src/main/java/org/flywaydb/core/internal/info/MigrationInfoImpl.java (checked 2026-12-12; `"Detected applied migration not resolved locally: "` followed by the version)
- Circular dependency message: https://github.com/spring-projects/spring-boot/issues/36286 (checked 2026-12-12; the issue quotes the message for Boot 2.6 and later)
