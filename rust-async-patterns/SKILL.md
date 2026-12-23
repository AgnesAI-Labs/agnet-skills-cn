---
name: rust-async-patterns
name_ar: "أنماط Rust غير المتزامنة"
description: >-
  Master Rust async programming with Tokio, async traits, error handling, and
  concurrent patterns. Use when building async Rust applications, implementing
  concurrent systems, or debugging async code.
author: wshobson
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - rust
  - async
  - patterns
examples:
  - Use rust async patterns for this task
  - Help me apply rust async patterns to my current project
name_zh: "Rust 异步编程"
description_ar: "أتقن برمجة Rust غير المتزامنة مع Tokio والسمات غير المتزامنة ومعالجة الأخطاء والأنماط المتزامنة. يُستخدم عند بناء تطبيقات Rust غير متزامنة، أو تنفيذ أنظمة متزامنة، أو تصحيح كود غير متزامن."
description_zh: >-
  讲解基于 Tokio 的 Rust 异步编程模式，涵盖任务、通道、流、async trait、错误处理和并发控制，适合构建异步网络服务或调试异步代码。
examples_zh:
  - "帮我用 Tokio 写一个并发抓取多个 URL 的异步程序"
  - "这段 async 代码用 tokio::select! 改写并处理取消"
examples_ar:
  - "استخدم أنماط Rust غير المتزامنة لهذه المهمة"
  - "ساعدني في تطبيق أنماط Rust غير المتزامنة على مشروعي الحالي"
---

# Rust Async Patterns

Production patterns for async Rust programming with Tokio runtime, including tasks, channels, streams, and error handling.

## When to Use This Skill

- Building async Rust applications
- Implementing concurrent network services
- Using Tokio for async I/O
- Handling async errors properly
- Debugging async code issues
- Optimizing async performance

## Core Concepts

### 1. Async Execution Model

```
Future (lazy) → poll() → Ready(value) | Pending
                ↑           ↓
              Waker ← Runtime schedules
```

### 2. Key Abstractions

| Concept    | Purpose                                  |
| ---------- | ---------------------------------------- |
| `Future`   | Lazy computation that may complete later |
| `async fn` | Function returning impl Future           |
| `await`    | Suspend until future completes           |
| `Task`     | Spawned future running concurrently      |
| `Runtime`  | Executor that polls futures              |

## Quick Start

```toml
# Cargo.toml
[dependencies]
tokio = { version = "1", features = ["full"] }
futures = "0.3"
async-trait = "0.1"
anyhow = "1.0"
tracing = "0.1"
tracing-subscriber = "0.3"
```

```rust
use tokio::time::{sleep, Duration};
use anyhow::Result;

#[tokio::main]
async fn main() -> Result<()> {
    // Initialize tracing
    tracing_subscriber::fmt::init();

    // Async operations
    let result = fetch_data("https://api.example.com").await?;
    println!("Got: {}", result);

    Ok(())
}

async fn fetch_data(url: &str) -> Result<String> {
    // Simulated async operation
    sleep(Duration::from_millis(100)).await;
    Ok(format!("Data from {}", url))
}
```

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

### Do's

- **Use `tokio::select!`** - For racing futures
- **Prefer channels** - Over shared state when possible
- **Use `JoinSet`** - For managing multiple tasks
- **Instrument with tracing** - For debugging async code
- **Handle cancellation** - Check `CancellationToken`

### Don'ts

- **Don't block** - Never use `std::thread::sleep` in async
- **Don't hold locks across awaits** - Causes deadlocks
- **Don't spawn unboundedly** - Use semaphores for limits
- **Don't ignore errors** - Propagate with `?` or log
- **Don't forget Send bounds** - For spawned futures
