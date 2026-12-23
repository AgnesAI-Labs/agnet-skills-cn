---
name: go-concurrency-patterns
name_ar: "أنماط التزامن في Go"
description: >-
  Master Go concurrency with goroutines, channels, sync primitives, and context.
  Use when building concurrent Go applications, implementing worker pools, or
  debugging race conditions.
author: wshobson
version: 1.0.0
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - go
  - concurrency
  - patterns
examples:
  - Use go concurrency patterns for this task
  - Help me apply go concurrency patterns to my current project
name_zh: "Go 并发模式"
description_ar: "أتقن التزامن في Go باستخدام goroutines والقنوات وأساسيات المزامنة وcontext. استخدمه عند بناء تطبيقات Go متزامنة، أو تنفيذ مجمعات العاملين، أو تصحيح حالات التعارض (race conditions)."
description_zh: >-
  讲解 Go 并发编程中的 goroutine、channel、同步原语和 context，覆盖 worker 池、流水线、生命周期管理、竞态调试和优雅关闭。
examples_zh:
  - "用 goroutine 和 channel 实现一个带 context 取消的 worker 池。"
  - "我的 Go 程序用 go test -race 检测到数据竞争，看看怎么修。"
examples_ar:
  - "استخدم أنماط التزامن في Go لهذه المهمة"
  - "ساعدني في تطبيق أنماط التزامن في Go على مشروعي الحالي"
---

# Go Concurrency Patterns

Production patterns for Go concurrency including goroutines, channels, synchronization primitives, and context management.

## When to Use This Skill

- Building concurrent Go applications
- Implementing worker pools and pipelines
- Managing goroutine lifecycles
- Using channels for communication
- Debugging race conditions
- Implementing graceful shutdown

## Core Concepts

### 1. Go Concurrency Primitives

| Primitive         | Purpose                          |
| ----------------- | -------------------------------- |
| `goroutine`       | Lightweight concurrent execution |
| `channel`         | Communication between goroutines |
| `select`          | Multiplex channel operations     |
| `sync.Mutex`      | Mutual exclusion                 |
| `sync.WaitGroup`  | Wait for goroutines to complete  |
| `context.Context` | Cancellation and deadlines       |

### 2. Go Concurrency Mantra

```
Don't communicate by sharing memory;
share memory by communicating.
```

## Quick Start

```go
package main

import (
    "context"
    "fmt"
    "sync"
    "time"
)

func main() {
    ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
    defer cancel()

    results := make(chan string, 10)
    var wg sync.WaitGroup

    // Spawn workers
    for i := 0; i < 3; i++ {
        wg.Add(1)
        go worker(ctx, i, results, &wg)
    }

    // Close results when done
    go func() {
        wg.Wait()
        close(results)
    }()

    // Collect results
    for result := range results {
        fmt.Println(result)
    }
}

func worker(ctx context.Context, id int, results chan<- string, wg *sync.WaitGroup) {
    defer wg.Done()

    select {
    case <-ctx.Done():
        return
    case results <- fmt.Sprintf("Worker %d done", id):
    }
}
```

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

### Do's

- **Use context** - For cancellation and deadlines
- **Close channels** - From sender side only
- **Use errgroup** - For concurrent operations with errors
- **Buffer channels** - When you know the count
- **Prefer channels** - Over mutexes when possible

### Don'ts

- **Don't leak goroutines** - Always have exit path
- **Don't close from receiver** - Causes panic
- **Don't use shared memory** - Unless necessary
- **Don't ignore context cancellation** - Check ctx.Done()
- **Don't use time.Sleep for sync** - Use proper primitives
