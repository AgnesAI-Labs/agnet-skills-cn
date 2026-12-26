# Spring Boot performance

Grounded on 2026-12-12.

Read `/actuator/metrics/http.server.requests` and the Hikari pool metrics before changing code <https://docs.spring.io/spring-boot/reference/actuator/monitoring.html>. Optimize only a measured hot path; connection and query behavior dominates Boot service latency.

| Bottleneck | Change | How to measure |
|---|---|---|
| N+1 selects when rendering a list endpoint | Fetch the needed associations with a join fetch or an `@EntityGraph` <https://docs.spring.io/spring-boot/reference/data/sql.html> | Compare Hibernate query counts before and after on the same request |
| Pool waits under load | Size `spring.datasource.hikari.maximum-pool-size` from database capacity and watch the `hikaricp.connections.pending` gauge (threads awaiting a connection), tagged by pool name <https://docs.spring.io/spring-boot/reference/actuator/metrics.html> <https://github.com/brettwooldridge/HikariCP/blob/dev/src/main/java/com/zaxxer/hikari/metrics/micrometer/MicrometerMetricsTracker.java> | Load test and keep pending threads near zero <https://docs.spring.io/spring-boot/reference/actuator/monitoring.html> |
| Unbounded `findAll()` on a large table | Query with a `Pageable` and return one page at a time <https://docs.spring.io/spring-boot/reference/data/sql.html> | Measure response time and heap on a production sized dataset |
| Full table scan on a filtered column | Add the index through a Flyway migration and check the plan <https://docs.spring.io/spring-boot/reference/data/sql.html> | Run `EXPLAIN` on the same query before and after |

```java
interface OrderRepository {
  @EntityGraph(attributePaths = "lines")
  List<Order> findByStatus(OrderStatus status);
}
```

## Sources

- SQL access, pooling, and Spring Data: https://docs.spring.io/spring-boot/reference/data/sql.html
- Metrics over HTTP: https://docs.spring.io/spring-boot/reference/actuator/monitoring.html
