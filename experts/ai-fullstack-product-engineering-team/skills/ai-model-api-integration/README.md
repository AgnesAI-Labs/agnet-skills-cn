# AI 模型 API 接入（ai-model-api-integration）

面向真实研发项目的 AI 模型 API 接入、项目集成、接口调试、模型迁移与异常处理 Skill（编号 S015，分类：开发工具 / Developer Tools）。

## 核心特性

- **五种工作模式**：从零接入、存量项目集成、接口调试与故障排查（6 层诊断法）、模型迁移与替换、局部能力扩展。
- **摆脱单一协议假设**：支持 OpenAI-compatible、厂商原生 REST API、官方 SDK、云平台托管模型、本地部署模型与企业自定义网关。
- **11 类模型能力覆盖**：文本生成、推理模型、结构化输出、工具调用、多模态理解、图片生成、视频生成（异步轮询/回调）、ASR、TTS、Embedding 与 Rerank。
- **两类代码解耦**：Skill 内置辅助脚本（`scripts/`、`tests/`）保持纯 Python 标准库零依赖；用户项目代码完全遵循目标语言、框架与现有 SDK（优先覆盖 Python、JS/TS、Java）。
- **三栏验收透明**：严格区分真实调用验证、本地 HTTP Mock 测试与静态检查/未验证项。

## 许可

采用 MIT License，详见本包 `LICENSE`。
