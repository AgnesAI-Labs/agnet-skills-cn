# 客户端封装与多供应商适配（Client & Adapter Patterns）

不要为了“未来可能换模型”而过度抽象，也不要把供应商差异悄悄吞掉。

## 1. 何时直连 vs 何时建适配层

- **单供应商、稳定能力**：直接使用官方 SDK 或轻量封装模块（集中管理超时、脱敏日志、错误映射与配置读取），不额外发明复杂框架。
- **多供应商切换 / 主备降级 / 多模态组合**：引入窄接口 Adapter（例如 `generate_text`、`stream_text`、`embed`、`rerank`、`submit_async_job`），统一输出标准结构（`text`、`finish_reason`、`usage`、`raw_provider_meta`）。

## 2. 适配层防坑纪律

- **绝不掩盖能力差异**：如果业务请求 `tools`、`response_schema` 或 `audio_input`，而目标供应商/模型不支持，适配层必须**显式抛出不支持异常或返回明确告警**，严禁静默丢弃参数继续调用。
- **保留原始错误与请求 ID**：在统一错误类型中保留供应商 `request_id`、`provider_error_code` 与状态码，避免排障时丢失线索。
- **复用连接池**：在长运行后端中复用客户端实例/HTTP 连接池，避免每次请求新建 TLS 握手。
