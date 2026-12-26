# Spring Boot concurrency

Grounded on 2026-12-12.

Spring MVC handles each request on a servlet container thread that blocks during JDBC calls and outbound HTTP. Background work runs on the auto-configured `AsyncTaskExecutor`, which serves `@EnableAsync`, MVC async handling, WebSocket channels, and JPA bootstrap unless a custom `Executor` bean replaces it <https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html>. With `spring.threads.virtual.enabled=true` on Java 21 or later that executor uses virtual threads, otherwise a `ThreadPoolTaskExecutor` with sensible defaults <https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html>.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Async that never runs async | An `@Async` method called with no `@EnableAsync` on any configuration <https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html> | Add `@EnableAsync` and assert in a test that the method returns before the work finishes | A breakpoint or thread name check showing the caller thread |
| Lost async failures | An `@Async void` method that throws <https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html> | Return `CompletableFuture<Void>` and handle the failure at the call site | An error log line `Unexpected exception occurred invoking async method` from `SimpleAsyncUncaughtExceptionHandler` while the test suite stays green <https://raw.githubusercontent.com/spring-projects/spring-framework/main/spring-aop/src/main/java/org/springframework/aop/interceptor/SimpleAsyncUncaughtExceptionHandler.java> |
| Transaction leaking across threads | Passing a lazy loaded entity into an `@Async` method <https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html> | Pass the ID and reload it inside a new transaction in the async method | `LazyInitializationException` from the async thread |
| Shared executor starvation | Long blocking JDBC or sleep on the auto-configured executor while MVC async and WebSocket share it <https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html> | Move bulk or slow blocking work to a dedicated bounded pool | Thread dumps showing task threads stuck in JDBC or sleep |
| Custom executor with another name | A custom `ThreadPoolTaskExecutor` bean with any name, expecting Spring MVC, WebFlux, or GraphQL to use it | Name the bean `applicationTaskExecutor` with type `AsyncTaskExecutor`; the guide says these frameworks 'all require a bean named applicationTaskExecutor' <https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html> | Request-handling work runs on the auto-configured executor's thread names, not the custom pool's |
| Unbounded fan-out | Looping `performAsync(order)` over thousands of orders on the shared executor <https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html> | Bound the work with a `Semaphore` or chunk the input before submitting | Pool queue depth and request latency in `/actuator/metrics` <https://docs.spring.io/spring-boot/reference/actuator/monitoring.html> |

```java
// Illustrative: Billing and Invoice stand in for domain types.
class BillingService {
  private final Billing billing;

  BillingService(Billing billing) {
    this.billing = billing;
  }

  @Async
  public CompletableFuture<Invoice> invoiceAsync(long orderId) {
    return CompletableFuture.completedFuture(billing.invoice(orderId));
  }
}
```

## Sources

- Task execution, scheduling, and the auto-configured executor: https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html
- Transaction boundaries across threads: https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html
- Metrics over HTTP: https://docs.spring.io/spring-boot/reference/actuator/monitoring.html
- Async void exception logging: https://raw.githubusercontent.com/spring-projects/spring-framework/main/spring-aop/src/main/java/org/springframework/aop/interceptor/SimpleAsyncUncaughtExceptionHandler.java (checked 2026-12-12)
