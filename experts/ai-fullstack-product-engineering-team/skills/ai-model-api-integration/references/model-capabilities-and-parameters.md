# 模型能力矩阵与参数外部化（Capabilities & Parameters）

不同模型的输入输出模态、调用方式与功能参数差异很大。接入前按 `templates/model-capability-profile.json` 明确能力画像，并将配置外部化（环境变量或配置文件），**严禁把模型 ID、接口地址和参数硬编码在业务逻辑里**。

## 1. 能力画像核心维度

| 维度 | 需记录的关键项 | 常见兼容坑 |
| :--- | :--- | :--- |
| **输入/输出模态** | `text`、`image`、`audio`、`video`、`embedding`、`rerank` | 把图片/音频发给纯文本模型，或忽略最大分辨率/时长限制 |
| **调用方式** | `sync`、`stream`、`async_poll`、`webhook`、`batch` | 用同步 HTTP 死等耗时数分钟的视频生成接口 |
| **上下文限制** | `max_input_tokens`、`max_output_tokens` | 超过输出上限被截断，导致结构化 JSON 半截损坏 |
| **工具调用** | 是否支持、并行调用、强制工具选择协议 | OpenAI、Anthropic、Gemini 工具调用与结果回传格式不同 |
| **结构化输出** | JSON Mode vs 严格 JSON Schema vs 仅提示约束 | 并非所有模型都支持复杂递归 Schema 或 `$ref` |
| **推理能力** | `reasoning_effort` / `thinking_budget` / 推理内容输出字段 | 部分推理模型禁止传 `temperature` 或要求专用输出上限字段 |
| **用量统计** | `input_tokens`、`output_tokens`、`cached_tokens`、`reasoning_tokens` | 漏统推理 Token 或流式最后一个 chunk 才返回用量 |
| **文件处理** | 支持 MIME、单文件体积、Base64 vs File API 上传 | 大文件直接 Base64 撑爆请求体或触发 413 |

## 2. 能力不匹配处置原则

- 用户请求的功能（如工具调用、严格 Schema、视频输入）与目标模型画像冲突时，在配置校验与运行时**立刻明确提示**，给出替换模型或改用应用层兜底方案的建议，绝不静默忽略。

## 四、国内模型与推理模型常见差异提示（示例）

- **DeepSeek 系列（如 `deepseek-chat` / `deepseek-reasoner`）**：虽提供 OpenAI-compatible 入口，但推理模型（`deepseek-reasoner`）在返回结构中会区分思维链字段（如 `reasoning_content`）与最终回答 `content`，且对 `temperature`、`top_p`、`logprobs`、工具调用或系统消息顺序可能存在与普通对话模型不同的约束；接入或切换前必须核对最新官方文档，并在 `model-capability-profile.json` 中显式声明 `reasoning: true`。
- **OpenAI / Anthropic / Gemini 推理档位**：不同厂商分别使用 `reasoning_effort`、`thinking.budget_tokens`、`thinkingConfig` 等差异化字段，严禁跨厂商直接透传未核对的推理参数。
