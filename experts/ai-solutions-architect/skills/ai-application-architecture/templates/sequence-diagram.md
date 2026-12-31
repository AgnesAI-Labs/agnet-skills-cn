```mermaid
sequenceDiagram
    actor User as 用户
    participant API as 业务 API 与鉴权
    participant Orch as AI 编排服务
    participant Store as 检索/数据层
    participant Model as 模型网关/推理

    User->>API: 发起请求 (Bearer Token)
    API->>API: 校验身份与资源权限
    API->>Orch: 透传可信用户/租户上下文
    Orch->>Store: 带权限过滤条件查询
    Store-->>Orch: 返回授权片段
    Orch->>Model: 发送受控上下文 (含超时上限)
    Model-->>Orch: 流式生成结果 / 异常触发降级
    Orch-->>API: 结构化校验 + 引用来源 + trace_id
    API-->>User: 返回结果与反馈入口
```
