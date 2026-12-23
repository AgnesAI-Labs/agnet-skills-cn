---
name: microsoft-docs
name_ar: "وثائق Microsoft"
name_zh: "微软文档查询"
description_ar: "افهم تقنيات Microsoft عبر الاستعلام من الوثائق الرسمية. استخدمه كلما سأل المستخدم كيف يعمل شيء، أو أراد دروسًا، أو احتاج خيارات تهيئة أو حدودًا أو حصصًا أو أفضل الممارسات لأي تقنية Microsoft (Azure، .NET، M365، Windows، Power Platform، إلخ) — حتى لو لم يذكر «docs». إذا كان السؤال عن فهم مفهوم لا كتابة كود، فهذه هي المهارة المناسبة."
description: "Understand Microsoft technologies by querying official documentation. Use whenever the user asks how something works, wants tutorials, needs configuration options, limits, quotas, or best practices for any Microsoft technology (Azure, .NET, M365, Windows, Power Platform, etc.)—even if they don't mention \"docs.\" If the question is about understanding a concept rather than writing code, this is the right skill."
description_zh: "通过查询官方文档理解 Microsoft 技术：Azure、.NET、M365、Windows、Power Platform 等的工作原理、配置项、限制配额与最佳实践。问概念性问题而非写代码时使用。"
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
examples:
  - "How do Entra app roles actually work?"
  - "What are the quotas for this Azure service?"
examples_zh:
  - "Entra 的应用角色到底是怎么工作的？"
  - "这个 Azure 服务的配额限制是多少？"
examples_ar:
  - "كيف تعمل أدوار تطبيقات Entra فعلاً؟"
  - "ما حصص خدمة Azure هذه؟"
author: Microsoft
version: 1.0.0
tags:
  - microsoft
  - docs
  - content
license: MIT
---

# Microsoft Docs

## Tools

| Tool | Use For |
|------|---------|
| `microsoft_docs_search` | Find documentation—concepts, guides, tutorials, configuration |
| `microsoft_docs_fetch` | Get full page content (when search excerpts aren't enough) |

## When to Use

- **Understanding concepts** — "How does Cosmos DB partitioning work?"
- **Learning a service** — "Azure Functions overview", "Container Apps architecture"
- **Finding tutorials** — "quickstart", "getting started", "step-by-step"
- **Configuration options** — "App Service configuration settings"
- **Limits & quotas** — "Azure OpenAI rate limits", "Service Bus quotas"
- **Best practices** — "Azure security best practices"

## Query Effectiveness

Good queries are specific:

```
# ❌ Too broad
"Azure Functions"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"Container Apps scaling rules KEDA"
```

Include context:
- **Version** when relevant (`.NET 8`, `EF Core 8`)
- **Task intent** (`quickstart`, `tutorial`, `overview`, `limits`)
- **Platform** for multi-platform docs (`Linux`, `Windows`)

## When to Fetch Full Page

Fetch after search when:
- **Tutorials** — need complete step-by-step instructions
- **Configuration guides** — need all options listed
- **Deep dives** — user wants comprehensive coverage
- **Search excerpt is cut off** — full context needed

## Why Use This

- **Accuracy** — live docs, not training data that may be outdated
- **Completeness** — tutorials have all steps, not fragments
- **Authority** — official Microsoft documentation

## CLI Alternative

If the Learn MCP server is not available, use the `mslearn` CLI from the command line instead:

```sh
# Run directly (no install needed)
npx @microsoft/learn-cli search "azure functions timeout"

# Or install globally, then run
npm install -g @microsoft/learn-cli
mslearn search "azure functions timeout"
```

| MCP Tool | CLI Command |
|----------|-------------|
| `microsoft_docs_search(query: "...")` | `mslearn search "..."` |
| `microsoft_docs_fetch(url: "...")` | `mslearn fetch "..."` |

The `fetch` command also supports `--section <heading>` to extract a single section and `--max-chars <number>` to truncate output.
