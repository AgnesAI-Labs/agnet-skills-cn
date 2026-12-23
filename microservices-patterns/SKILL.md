---
name: microservices-patterns
name_ar: "أنماط الخدمات المصغّرة"
description: >-
  Design microservices architectures with service boundaries, event-driven
  communication, and resilience patterns. Use when building distributed systems,
  decomposing monoliths, or implementing microservices.
author: wshobson
version: 1.0.0
license: MIT
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
tags:
  - microservices
  - patterns
examples:
  - Use microservices patterns for this task
  - Help me apply microservices patterns to my current project
name_zh: "微服务架构模式"
description_ar: "صمّم معماريات الخدمات المصغّرة بحدود الخدمات والتواصل القائم على الأحداث وأنماط المرونة. استخدمه عند بناء أنظمة موزعة أو تفكيك الأنظمة الأحادية أو تنفيذ الخدمات المصغّرة."
description_zh: >-
  设计微服务架构，涵盖服务边界划分、事件驱动通信、分布式数据管理和熔断重试等弹性模式，适用于拆分单体或构建分布式系统。
examples_zh:
  - "帮我按业务能力把这套单体应用拆分成微服务边界"
  - "给订单服务设计事件驱动通信和熔断降级的容错方案"
examples_ar:
  - "استخدم أنماط الخدمات المصغّرة لهذه المهمة"
  - "ساعدني في تطبيق أنماط الخدمات المصغّرة على مشروعي الحالي"
---

# Microservices Patterns

Master microservices architecture patterns including service boundaries, inter-service communication, data management, and resilience patterns for building distributed systems.

## When to Use This Skill

- Decomposing monoliths into microservices
- Designing service boundaries and contracts
- Implementing inter-service communication
- Managing distributed data and transactions
- Building resilient distributed systems
- Implementing service discovery and load balancing
- Designing event-driven architectures

## Core Concepts

### 1. Service Decomposition Strategies

**By Business Capability**

- Organize services around business functions
- Each service owns its domain
- Example: OrderService, PaymentService, InventoryService

**By Subdomain (DDD)**

- Core domain, supporting subdomains
- Bounded contexts map to services
- Clear ownership and responsibility

**Strangler Fig Pattern**

- Gradually extract from monolith
- New functionality as microservices
- Proxy routes to old/new systems

### 2. Communication Patterns

**Synchronous (Request/Response)**

- REST APIs
- gRPC
- GraphQL

**Asynchronous (Events/Messages)**

- Event streaming (Kafka)
- Message queues (RabbitMQ, SQS)
- Pub/Sub patterns

### 3. Data Management

**Database Per Service**

- Each service owns its data
- No shared databases
- Loose coupling

**Saga Pattern**

- Distributed transactions
- Compensating actions
- Eventual consistency

### 4. Resilience Patterns

**Circuit Breaker**

- Fail fast on repeated errors
- Prevent cascade failures

**Retry with Backoff**

- Transient fault handling
- Exponential backoff

**Bulkhead**

- Isolate resources
- Limit impact of failures

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

