---
name: ai-model-api-integration
description: "Integrate, troubleshoot, or migrate AI model APIs using official documentation and the existing technology stack. Cover compatible and native APIs, SDKs, hosted and local models, streaming, tools, multimodal input, and embeddings."
name_zh: "AI模型API接入"
description_zh: "根据官方接口文档与项目实际技术栈完成 AI 模型 API 接入、存量项目集成、接口故障排查、模型迁移替换与局部能力扩展。支持 OpenAI-compatible、厂商原生 REST、官方 SDK、云平台托管、本地部署与企业自定义网关；覆盖文本、推理、结构化输出、工具调用、多模态、生图/视频异步任务、ASR/TTS、Embedding 与 Rerank。"
category: "development"
category_name: "Developer Tools"
category_name_zh: "开发工具"
examples_zh: ["帮我把现有 Web 应用接入 AI 模型 API，支持流式对话。"]
name_ar: "دمج واجهات نماذج الذكاء الاصطناعي"
description_ar: "ادمج واجهات نماذج الذكاء الاصطناعي أو شخّص أعطالها أو انقلها بالاستناد إلى الوثائق الرسمية، مع دعم البث والأدوات والوسائط المتعددة والتضمينات."
category_name_ar: "أدوات المطوّرين"
examples_ar: ["ادمج واجهة نموذج ذكاء اصطناعي في تطبيق ويب قائم لدعم المحادثة المتدفقة."]
license: MIT
metadata:
  author: "kiki 77 (debraday885-lab)"
  version: "0.1.1"
---

# AI 模型 API 接入

面向真实工程开发，根据目标模型官方文档与项目技术栈完成模型接口集成、调试排障与回归验证。核心原则：**先核对协议与官方文档、尊重项目现有语言与 SDK、显式声明能力边界、严格区分真实调用与 Mock 测试、绝不泄露密钥。**

## 一、五种工作模式与技术栈适配

先识别当前任务模式，再按需加载对应 `references/` 文档（不必全量读取）：

1. **`greenfield`（从零接入）**：按目标语言/框架创建含依赖、环境变量示例、调用代码、测试与运行说明的最小可运行项目。用 `templates/env.example.txt` 生成目标项目的 `.env.example`，仅保留占位值。
2. **`brownfield`（存量项目集成）**：先检查仓库语言、框架、依赖版本与现有调用方式，做**最小范围修改**并回归原功能。
3. **`troubleshoot`（接口调试与故障排查）**：按 `references/troubleshooting-and-migration.md` 的 6 层诊断法（环境网络 -> 身份认证 -> 模型接口 -> 请求内容 -> 响应处理 -> 业务集成）依据日志定位根因，禁止遇错就盲目让用户换 Key 或重装 SDK。
4. **`migrate`（模型迁移与替换）**：对照协议、能力矩阵、参数映射、流式终态与错误码差异，平稳替换并回归既有功能。
5. **`extend`（局部能力扩展）**：如仅增加停止生成/取消请求、流式透传、工具调用或异步查询，精准修改目标链路，不重构无关模块。

**两类代码职责分离**：
- **Skill 内置辅助脚本**（`scripts/`、`tests/`）：保持纯 Python 标准库零依赖；
- **用户项目集成代码**：完全遵循项目技术栈（优先覆盖 Python、JavaScript/TypeScript、Java，并支持按项目扩展），已有官方 SDK 时优先集成官方 SDK，不强迫重写为原生 HTTP。

## 二、协议、能力覆盖与兄弟 Skill 分工

- **6 类接入协议**：OpenAI-compatible、厂商原生 REST API、厂商官方 SDK、云平台托管模型、本地部署模型、企业自定义模型网关。**先判断目标模型的真实接口协议，严禁默认套用 OpenAI-compatible 客户端。**
- **11 类模型能力**：文本生成、推理模型（推理参数与消耗统计）、结构化输出、工具调用、多模态理解（图/音/视）、图片生成、视频生成（异步任务）、ASR、TTS、Embedding、Rerank。
- **与其他 Skill 分工（100% 独立可用）**：S011 选模型、S012 定整体架构、S013 设计知识库、S014 测算成本；通用接口设计/通用 API 配置不替代本 Skill 对流式、多模态、工具调用、模型能力差异、Token 统计与异步生成的专项实现。

## 三、核心执行流程

1. **检查项目与核对官方文档**：查阅 `references/integration-modes-and-project-fit.md` 与 `references/provider-docs-check.md`。确认语言框架、SDK 版本、真实 endpoint、认证方式、模型 ID 与能力支持，**不凭记忆臆造字段或参数**。
2. **核查密钥安全与调用边界**：查阅 `references/auth-and-secrets.md`。分环境配置凭据，不在对话/源码/日志/快照中暴露明文密钥；不将长期服务端密钥放入前端；核查自定义 API 地址来源与信任关系；控制真实测试请求量与费用，不在生产数据上压测。
3. **声明模型能力与外部化参数**：查阅 `references/model-capabilities-and-parameters.md` 与 `templates/model-capability-profile.json`。把模型名、地址与参数外部化；若用户需求超出模型能力支持范围，**明确告警而非静默忽略参数**。
4. **按实际能力实施代码集成**：按需查阅：
   - 客户端与多供应商适配：`references/client-and-adapter-patterns.md`
   - 流式与分级结构化校验：`references/streaming-and-structured-output.md`
   - 工具调用与分级确认：`references/tool-calling.md`
   - 多模态/ASR/TTS/Embedding/Rerank：`references/multimodal-and-embeddings.md`
   - 异步任务、回调与批量调用：`references/async-and-batch-jobs.md`
   - 前后端集成与取消生成：`references/frontend-backend-integration.md`
5. **实施柔性异常处理与可观测**：查阅 `references/reliability-and-errors.md`。结合请求阶段、错误类型、幂等支持与重复执行风险决定是否重试（**超时不等于供应商未执行**）；区分 429 临时限流与额度耗尽；按供应商协议判定流式正常终态。
6. **运行验证与三栏报告**：
   - 运行辅助校验（在其他目录调用时使用脚本绝对路径）：
     - `python3 scripts/validate_api_config.py --input <profile.json>`：检查配置缺失、能力冲突与自定义端点安全提示。
     - `python3 scripts/check_secret_leaks.py --path <project_or_log>`：扫描疑似明文密钥与 Authorization 头（仅代表未发现当前规则可识别的泄露）。
   - 按 `templates/verification-report.md` 严格分栏记录：**真实调用验证 / 本地 Mock 测试 / 静态检查与未验证项**。无授权凭据或无网络时绝不将 Mock 通过宣称为真实接入成功。

## 四、能力边界与红线

- 不要求用户在对话中粘贴明文密钥，不擅自将真实密钥发送到第三方兼容网关，不未经确认上传真实用户敏感资料。
- 不臆造厂商接口字段，不把某一种协议或流式结束标记当成所有模型的通用标准。
- 无真实授权与调用证据时，不伪称已完成真实联通；不替用户开通账号或擅自消耗大额付费额度。

## 来源与许可

本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。采用 MIT License，许可证全文见本包 LICENSE。
