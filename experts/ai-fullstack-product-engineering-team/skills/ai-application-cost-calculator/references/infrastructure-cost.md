# 非 LLM 基础设施成本（Infrastructure Cost）

很多 AI 项目立项时只算 LLM Token，上线后却被 **OCR、Embedding 重建、向量库保底、出网流量与 GPU 闲置** 拖超预算。

## 1. 必查非 LLM 费用清单

- **知识库 / RAG 管线**：
  - 首轮全量文档 OCR/版面解析（`one_time`）与每日增量解析（`variable`）；
  - 首轮全量 Embedding（`one_time`）与增量 Embedding（`variable`）；
  - **隐性风险**：更换 Embedding 模型或大幅调整切分参数，等于再付一次全量重建费用。
  - 重排（Rerank）API 按次/按文档对计费；
  - 向量数据库 / 搜索引擎保底实例（`fixed_monthly`）。
- **工具与外部 API**：联网搜索、代码沙箱、语音 ASR/TTS、短信/邮件网关。
- **存储、计算与网络**：对象存储（图片/音视频/PDF 原件）、公网出网流量、业务后端与异步 Worker 容器。
- **本地 / 私有化 GPU 算力**：固定月租/折旧 + 运维人力 + 冗余副本；低并发时单位成本往往高于按量 API。
- **可观测性与评测**：日志/Tracing 存储、离线回归评测周期性 Token 消耗。
