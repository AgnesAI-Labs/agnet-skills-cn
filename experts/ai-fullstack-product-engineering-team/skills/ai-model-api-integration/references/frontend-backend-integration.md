# 前后端集成与完整调用链路（Frontend-Backend Integration）

实际 AI 应用需要打通“用户操作 -> 服务端代理 -> 模型 API -> 结果/状态回传”。

## 1. 典型 Web/App 安全链路

```text
前端 (UI/状态机/AbortController)
  --> 业务后端 API / BFF (用户鉴权 + 密钥托管 + 限流 + 用量入库)
  --> 模型供应商 API (同步 / SSE 流式 / 异步任务)
```

> 长期服务端密钥**严禁**下发到前端；仅在用户显式采用本地自持密钥（BYOK）或受控短期签名令牌场景下例外，且仍须明确边界。

## 2. 必查集成要点

1. **流式透传（SSE / ReadableStream）**：后端禁用代理缓冲（如 Nginx `X-Accel-Buffering: no`），按统一前端事件格式（如 `delta`、`tool_status`、`done`、`error`）透传，隐藏供应商内部细节。
2. **用户主动停止生成**：前端通过 `AbortController.abort()` 断开请求；后端监听客户端断连信号（如 `request.is_disconnected()` / `req.on('close')`），**立即取消上游模型请求并释放连接**，防止后台继续烧 Token。
3. **前端状态机**：清晰处理 `idle`、`loading`、`streaming`、`completed`、`aborted`、`error` 六态，避免按钮连点造成重复提交。
4. **多轮对话历史**：由服务端持久化或校验上下文窗口，裁剪过长历史并保留关键系统指令。
5. **文件与多模态上传**：前端上传至受控后端或直传签名对象存储，后端校验 MIME 与体积后再按模型协议传递，不让前端直接拼接超大 Base64 拖垮页面。
6. **请求与消耗关联**：为每次用户请求生成 `request_id` / `trace_id`，在流式结束或异步完成时将 `input_tokens`、`output_tokens`、`reasoning_tokens`、耗时与用户/业务 ID 关联入库。
