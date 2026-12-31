# 官方接口与 SDK 版本核对（Provider Docs Check）

AI 模型供应商的接口字段、模型 ID、认证头与 SDK 签名变更频繁。**严禁凭记忆编造字段名、端点路径或能力支持。**

## 1. 接入前必核对 8 项

1. **真实协议类型**：属于厂商原生 REST（如 Gemini `generateContent`、Anthropic `messages`）、官方 SDK、OpenAI-compatible、云平台托管（区域/部署名/IAM）还是企业网关？
2. **Base URL 与 API 版本**：例如路径前缀、版本号查询参数（`api-version`）或请求头版本（如 `anthropic-version`）。
3. **鉴权方式**：`Authorization: Bearer`、自定义头（如 `x-api-key`、`x-goog-api-key`）、OAuth/IAM 签名或无密钥本地服务。
4. **精确模型 ID / 部署名**：区分公开模型名与云平台私有 Deployment Name；核对是否已弃用。
5. **请求体与参数兼容**：系统提示位置（独立字段 vs `system` role）、最大输出字段名（`max_tokens` vs `max_output_tokens` / `max_completion_tokens`）、推理模型特有参数限制（如部分推理模型不支持 `temperature`）。
6. **响应结构与流式终态**：文本路径、工具调用结构、用量字段（含缓存与推理 Token）、流式事件名与结束标志。
7. **SDK 与语言版本**：检查项目现有锁定版本（`requirements.txt` / `pyproject.toml` / `package.json` / `pom.xml`），避免把新版 SDK 写法塞进旧版依赖。
8. **限制与配额**：文件大小上限、支持的 MIME 类型、并发/RPM/TPM 限额与异步任务保留时长。

## 2. 无法核实时如何处理

- 若缺少联网或官方文档未明确某字段，显式标为**待核实**，不得静默猜测或写死兼容假设。
