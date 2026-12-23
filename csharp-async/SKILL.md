---
name: csharp-async
name_ar: "C# async"
name_zh: "C# 异步编程"
description_ar: "احصل على أفضل ممارسات البرمجة غير المتزامنة في C#"
description: "Get best practices for C# async programming"
description_zh: "C# 异步编程最佳实践：Async 后缀命名、正确的 await 模式、避免死锁与线程池饥饿。写异步 C# 代码时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Review my async method for pitfalls"
  - "Why is this await blocking the UI thread?"
examples_zh:
  - "检查一下我的异步方法有没有坑"
  - "为什么这个 await 把 UI 线程卡死了？"
examples_ar:
  - "راجع دالتي غير المتزامنة بحثاً عن المزالق"
  - "لماذا يحجب هذا await خيط واجهة المستخدم؟"
author: GitHub
version: 1.0.0
tags:
  - csharp
  - async
  - development
  - github
license: MIT
---

# C# Async Programming Best Practices

Your goal is to help me follow best practices for asynchronous programming in C#.

## Naming Conventions

- Use the 'Async' suffix for all async methods
- Match method names with their synchronous counterparts when applicable (e.g., `GetDataAsync()` for `GetData()`)

## Return Types

- Return `Task<T>` when the method returns a value
- Return `Task` when the method doesn't return a value
- Consider `ValueTask<T>` for high-performance scenarios to reduce allocations
- Avoid returning `void` for async methods except for event handlers

## Exception Handling

- Use try/catch blocks around await expressions
- Avoid swallowing exceptions in async methods
- Use `ConfigureAwait(false)` when appropriate to prevent deadlocks in library code
- Propagate exceptions with `Task.FromException()` instead of throwing in async Task returning methods

## Performance

- Use `Task.WhenAll()` for parallel execution of multiple tasks
- Use `Task.WhenAny()` for implementing timeouts or taking the first completed task
- Avoid unnecessary async/await when simply passing through task results
- Consider cancellation tokens for long-running operations

## Common Pitfalls

- Never use `.Wait()`, `.Result`, or `.GetAwaiter().GetResult()` in async code
- Avoid mixing blocking and async code
- Don't create async void methods (except for event handlers)
- Always await Task-returning methods

## Implementation Patterns

- Implement the async command pattern for long-running operations
- Use async streams (IAsyncEnumerable<T>) for processing sequences asynchronously
- Consider the task-based asynchronous pattern (TAP) for public APIs

When reviewing my C# code, identify these issues and suggest improvements that follow these best practices.
