# 流式输出与分级结构化校验（Streaming & Structured Output）

## 1. 流式响应（多协议终态，不写死 `[DONE]`）

不同供应商的流式协议与正常结束标志不同，必须按官方文档判定：
- **OpenAI-compatible SSE**：关注 `finish_reason`（`stop` / `length` / `tool_calls`）及流尾 `[DONE]`；若需用量，核对是否要传 `stream_options: {"include_usage": true}`。
- **Anthropic SSE**：关注事件名 `message_start`、`content_block_delta`、`message_delta`（含 `stop_reason`）与 `message_stop`。
- **Gemini 原生流式（`streamGenerateContent`）**：关注分片 JSON 数组或 SSE 帧中的 `finishReason`（`STOP` / `MAX_TOKENS` / `SAFETY`）。
- **断流与取消处理**：连接异常关闭且未收到协议约定的正常终态时，必须标记为 `incomplete_stream`，禁止当成完整答案入库；支持用户主动取消（`AbortController` / 关闭上游流）以立即止损。

## 2. 结构化输出分级校验

明确区分**接口响应损坏**（HTTP/JSON 传输截断或供应商返回非 JSON 报错页）与**模型输出不符合业务结构要求**（接口 200 返回了带 markdown 包裹或漏字段的文本）：

1. **Level 1 语法校验**：确认内容可解析为合法 JSON（按需剥离代码围栏，仅在明确允许宽松模式时启用）。
2. **Level 2 基础字段校验**：核对必需字段存在性与基本类型（字符串/数字/数组/布尔）。
3. **Level 3 完整 Schema 校验**：校验枚举值、数值区间、嵌套结构与业务约束（如 `pydantic` / `zod` / JSON Schema 验证器）。
4. **失败处置**：接口损坏按网络异常处理；模型结构不符时按业务允许做**有限次（1 至 2 次）带错误反馈的修复重试**或降级人工处理，不可无限重试。
