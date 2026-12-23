---
name: continuous-agent-loop
name_ar: "حلقة الوكيل المستمرة"
name_zh: "持续代理循环"
description_ar: "أنماط حلقة وكيل ذاتية مستمرة مزودة ببوابات جودة وتقييم وضوابط استعادة."
description: 品質ゲート、評価、リカバリーコントロールを備えた継続的な自律エージェントループのパターン。
description_zh: "带质量门禁、评估与恢复控制的持续自主代理循环模式（v1.8+ 的标准循环技能名，替代 autonomous-loops）。构建长期自主运行的代理循环时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Build an agent loop with quality gates"
  - "Add recovery controls to my loop"
examples_zh:
  - "搭一个带质量门禁的代理循环"
  - "给我的循环加恢复控制"
examples_ar:
  - "ابنِ حلقة وكيل ببوابات جودة"
  - "أضف ضوابط استعادة إلى حلقتي"
author: Affaan Mustafa
version: 1.0.0
tags:
  - continuous
  - agent
  - loop
  - development
  - affaan-m
license: MIT
---

# 継続的エージェントループ

これはv1.8+の標準ループスキル名です。1リリースの間、`autonomous-loops`との互換性を保ちながら置き換えます。

## ループ選択フロー

```text
Start
  |
  +-- Need strict CI/PR control? -- yes --> continuous-pr
  |
  +-- Need RFC decomposition? -- yes --> rfc-dag
  |
  +-- Need exploratory parallel generation? -- yes --> infinite
  |
  +-- default --> sequential
```

## 組み合わせパターン

推奨される本番スタック：
1. RFC分解（`ralphinho-rfc-pipeline`）
2. 品質ゲート（`plankton-code-quality` + `/quality-gate`）
3. 評価ループ（`eval-harness`）
4. セッション永続化（`nanoclaw-repl`）

## 失敗モード

- 測定可能な進捗なしのループチャーン
- 同じ根本原因での繰り返しリトライ
- マージキューの停止
- 無制限のエスカレーションによるコストドリフト

## リカバリー

- ループを凍結する
- `/harness-audit`を実行する
- スコープを失敗ユニットに縮小する
- 明示的な受け入れ基準でリプレイする
