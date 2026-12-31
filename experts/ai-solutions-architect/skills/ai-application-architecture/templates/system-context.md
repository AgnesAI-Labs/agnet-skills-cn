```mermaid
flowchart LR
    U["用户 / 终端"] -->|"HTTPS / WSS"| APP["AI 应用系统 (边界)"]
    APP -->|"API / 受控出口"| LLM["外部模型 / AI 服务"]
    APP -->|"只读/受控写 API"| EXT["存量业务系统 / 第三方服务"]
    APP --> DB[("业务数据与知识存储")]
```
