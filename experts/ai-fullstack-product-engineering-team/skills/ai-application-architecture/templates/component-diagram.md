```mermaid
flowchart TB
    subgraph Z_USER["用户与终端区"]
        C_WEB["Web / 桌面客户端"]
    end
    subgraph Z_APP["应用与鉴权区"]
        C_API["业务 API 与可信鉴权"]
    end
    subgraph Z_AI["AI 编排与执行区"]
        C_ORCH["AI 编排 / Workflow"]
        C_GW["统一模型适配 / 网关"]
    end
    subgraph Z_DATA["数据与知识存储区"]
        C_DB[("业务数据库")]
        C_STORE[("对象存储 / 检索索引")]
    end
    subgraph Z_EXT["外部服务区"]
        C_MODEL["模型 API / 本地推理服务"]
    end

    C_WEB -->|"同步/流式 (认证)"| C_API
    C_API -->|"透传可信上下文"| C_ORCH
    C_API --> C_DB
    C_ORCH -->|"权限过滤检索"| C_STORE
    C_ORCH --> C_GW
    C_GW -->|"超时/重试/降级"| C_MODEL
```
