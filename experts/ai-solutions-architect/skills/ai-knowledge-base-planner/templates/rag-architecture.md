# 精简 RAG 链路与组件契约（模板）

> 仅在选用 RAG 路线（`light_hybrid_rag` / `dedicated_hybrid_rerank` / `structured_graph_hybrid`）时按需使用。

## 1. 入库管线组件

| 组件 | 职责 | 输入 | 输出 | 失败处置 |
| :--- | :--- | :--- | :--- | :--- |
| 连接器/同步器 | 拉取新增/变更/删除/撤权事件 | 源系统事件 | 原始文件引用与版本事件 | 幂等重试，删除走高优队列 |
| 解析与清洗器 | 版面解析、OCR、表格结构化、去重 | 原始文件 | 清洗后正文 + 结构块 | 损坏/加密文件进死信通知 |
| 切分与元数据器 | 按文档类型切分并附加 ACL/版本 | 清洗正文 | 切片集合（`doc_id`/`chunk_id`） | 参数版本化可重跑 |
| 向量化与索引器 | 生成 Embedding 并写入索引 | 切片集合 | 活跃版本索引 | 全量成功后再原子切换 `active` |

## 2. 问答检索契约样例

- **请求参数**：`question`、`conversation_id`（认证上下文从服务端 JWT/SSO 提取 `tenant_id` 与 `acl_tags`，严禁信前端）
- **返回结构**：`answer`、`citations[]`（`doc_id`/`title`/`version`/`section_or_page`/`source_uri`）、`refusal_reason`（`none` / `no_authorized_evidence` / `retrieval_unavailable`）、`trace_id`
- **关键超时**：检索超时与生成超时分离，入口超时大于下游总预算。
