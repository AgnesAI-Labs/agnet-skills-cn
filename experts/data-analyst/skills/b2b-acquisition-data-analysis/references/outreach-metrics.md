# 外联获客指标规范（Outreach Metrics）

外联指标仅适用于主动外联渠道（邮件、电话、LinkedIn/社媒、即时通讯），不得套用于官网入站或展会扫描线索。

## 1. 标准分子、分母与粒度公式

| 指标名称 | 推荐粒度 | 分子 | 分母 | 缺失处理与口径说明 |
| :--- | :--- | :--- | :--- | :--- |
| **送达率（Delivery Rate）** | Touch（发送次） | `delivered_touches` | `sent_touches` | 缺少 `delivered` 字段时标 `not_computable`，不得默认等于 100% |
| **退信率（Bounce Rate）** | Touch（发送次） | `bounced_touches` | `sent_touches` | 硬退信率 > 2%-3% 通常提示名单清洗或域名配置风险 |
| **独立联系人回复率（Unique Reply Rate）** | Unique Contact | 有实质回复的独立联系人数 | 成功送达的独立联系人数 | 优先以「送达独立联系人」为分母；若缺送达仅用发送独立联系人，必须显式标注 `sent_denominator_fallback` |
| **正向回复率（Positive Reply Rate）** | Unique Contact | 有明确正向意向回复的独立联系人数 | 成功送达的独立联系人数 | **严禁与总回复率混淆**；可另报「正向回复占比 = 正向回复 / 全部回复」，但必须注明两种口径 |
| **会议预约率（Meeting Booked Rate）** | Contact 或 Account | 预约会议的独立联系人（或账户）数 | 对应层级成功触达对象数 | 必须写清是联系人级还是账户级 |
| **会议举行率（Meeting Held / Show Rate）** | Meeting | 实际举行会议数 | 已预约会议数 | 衡量爽约率与邀约门槛质量 |
| **合格商机转化率（SQL Rate）** | Account / Meeting | 形成合格商机（SQL）的账户数 | 被触达账户数（或实际举行会议数） | 双口径均可报告，但必须显式写出分母 |
| **赢单率（Win Rate）** | Opportunity | 赢单商机数（Closed-Won） | 已关闭商机数（Closed-Won + Closed-Lost） | 严禁把未关闭的在途商机算进分母，否则会低估成熟期真实赢单率 |

## 2. 关于邮件打开率（Open Rate）的硬性限制

- 苹果 Mail Privacy Protection（MPP）及企业安全扫描网关会自动预加载追踪像素，导致打开率严重失真（常见虚高至 50%-80%）。
- **硬性原则**：打开率**不得**作为判断外联成效或比较活动优劣的核心指标；仅可在出现异常低送达/高退信时作为辅助技术诊断信号。

## 3. 退信与自动回复过滤

- `Out of Office`、自动回复、退订与明确拒信不得计入「正向回复」。
- 分析总回复率时，建议在数据清洗阶段剔除系统自动回复（Auto-Reply），仅保留人工回复并注明过滤规则。
