# 辅助脚本输入 JSON 结构速查（Script Schema）

调用 `scripts/feature_planner.py` 时的最小 JSON 结构参考（仅在复杂依赖、极紧资源或双版本对比时按需使用）：

## 1. `validate-and-plan` 输入示例
```json
{
  "product_types": ["ai_app", "saas"],
  "risk_level": "medium",
  "covered_nfrs": ["privacy_auth", "ai_fallback"],
  "capacity": { "developers": 2, "work_days": 20, "effective_factor": 0.7 },
  "features": [
    {
      "id": "F01",
      "name": "任务输入与模板引导",
      "purpose": "降低首次使用门槛并规范输入结构",
      "priority": "Must",
      "target_release": "V1",
      "effort_days": 4,
      "effort_size": "M",
      "dependencies": [],
      "evidence_type": "user_evidence",
      "acceptance_criteria": "首次进入可一键加载示例或导入文件；格式错误时给出具体行号提示且不丢失已填内容"
    }
  ]
}
```
- `product_types` 支持数组（兼容单值 `product_type`）：`ai_app` / `saas` / `billing_membership` / `internal_tool` / `web_app` / `platform`。
- `evidence_type` 可选值：`user_evidence`、`business_judgment`、`unverified_assumption`、`existing_baseline`、`policy_or_standard`（缺省归入 `unspecified`）。
- 未明确资源或工时时可省略 `capacity` 与 `effort_days`（脚本自动进入 `conditional_scope`，不虚构工期）。

## 2. `check-mvp-closure` 输入示例
```json
{
  "mvp_artifact_type": "runnable_mvp",
  "features": [
    { "id": "F01", "name": "导入与模板", "target_release": "V1", "value_path_nodes": ["trigger", "setup_input"] },
    { "id": "F02", "name": "AI生成与编辑", "target_release": "V1", "value_path_nodes": ["core_action"] },
    { "id": "F03", "name": "导出与反馈", "target_release": "V1", "value_path_nodes": ["value_output", "feedback"] }
  ],
  "hypotheses": [
    {
      "id": "H01",
      "statement": "目标用户每周使用并采纳结构化输出",
      "validation_method": "小范围试点 / 可运行MVP",
      "metric": "核心任务完成率与2周留存",
      "observation_window": "4周 / 30人",
      "continue_threshold": "完成率>=60%且2周留存>=30%",
      "pivot_or_kill_threshold": "2周留存<15%"
    }
  ]
}
```

## 3. `compare-versions` 输入示例
`--baseline` 与 `--candidate` 均传入 `{"label": "方案名", "features": [...]}`；加 `--scope-only` 参数可仅比对范围/优先级/工时/依赖变化，忽略纯文案微调。
