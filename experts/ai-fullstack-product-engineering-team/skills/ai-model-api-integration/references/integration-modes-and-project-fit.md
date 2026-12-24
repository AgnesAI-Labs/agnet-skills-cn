# 工作模式、项目技术栈与接入协议适配（Modes & Project Fit）

## 1. 六类接入协议（先判协议，不默认 OpenAI-compatible）

| 接入协议 | 核心适配要点 |
| :--- | :--- |
| **OpenAI-compatible 接口** | 核实**实际兼容范围**（很多兼容网关不支持全部工具调用、严格 Schema 或多模态字段） |
| **厂商原生 REST API** | 严格按官方 URL、请求头、消息体与响应解析实现，不强套 Chat Completions 结构 |
| **厂商官方 SDK** | 优先复用项目已有官方 SDK，核对锁定版本与异步/流式方法签名 |
| **云平台托管模型** | 重点处理区域（Region）、部署名（Deployment/Endpoint ID）、IAM/托管身份与私有网络出口 |
| **本地部署模型** | 支持自定义本地地址（如 `http://127.0.0.1:11434` / vLLM），注意模型加载超时与显存并发上限 |
| **企业自定义模型网关** | 按内部接口文档处理自定义鉴权头、租户路由、追踪头（`X-Trace-Id`）与审计要求 |

## 2. 主流技术栈适配原则（不强制纯 Python 标准库）

- **Python（FastAPI / Django / Flask / 脚本）**：优先使用厂商官方 Python SDK 或项目既有 `httpx`/`aiohttp`；同步/异步风格与项目保持一致。
- **JavaScript / TypeScript（Next.js / Node / Express / Vue 后端代理）**：优先使用官方 JS/TS SDK 或标准 `fetch` + `ReadableStream` + `AbortController`；服务端 Route Handler / API 代理持有密钥，严禁前端直连暴露长期密钥。
- **Java（Spring Boot）**：优先使用官方 Java SDK 或 `WebClient`/`RestClient`（含连接池、超时与 Reactor/SSE 流式透传）；保持原有 DTO 与异常体系。
- **低代码 / 工作流平台**：只需交付精确的 HTTP 节点配置（URL、Method、Headers、Body JSON 模板、错误分支与字段提取路径）。

## 3. 存量项目与局部扩展纪律

- 接入前先读项目目录、依赖文件、环境变量加载方式与现有测试命令。
- 只改必要文件，保持代码风格、日志工具与错误格式一致，回归原功能后再交付。
