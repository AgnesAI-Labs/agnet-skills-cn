---
name: dashboard-builder
name_zh: "监控仪表盘搭建"
description: Grafana、SigNoz、および同様のプラットフォーム用の実際のオペレータ質問に答える監視ダッシュボードを構築します。メトリクスを虚栄ボードではなく機能するダッシュボードに変える場合に使用します。
description_zh: "为 Grafana、SigNoz 等平台构建回答真实运维问题的监控仪表盘：目标不是展示所有指标，而是回答是否健康、哪里出问题、趋势如何。把指标变成能用的看板时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Build a dashboard for service health"
  - "Cut the vanity metrics from this board"
examples_zh:
  - "搭一个看服务健康度的仪表盘"
  - "把看板里的虚荣指标砍掉"
author: Affaan Mustafa
version: 1.0.0
tags:
  - dashboard
  - builder
  - development
  - affaan-m
source_url: "https://github.com/affaan-m/everything-claude-code/tree/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/docs/ja-JP/skills/dashboard-builder"
license: MIT
---

# ダッシュボード ビルダー

タスクが人々が操作できるダッシュボードを構築することの場合に使用。

目標は「すべてのメトリクスを表示」ではありません。目標は以下の質問に答えることです：

- 健康ですか？
- ボトルネックはどこですか？
- 何が変わったのですか？
- 誰かが取るべき措置は何ですか？

## 使用時期

- 「Kafkaモニタリングダッシュボードを構築」
- 「Elasticsearch用のGrafanaダッシュボードを作成」
- 「このサービス用のSigNozダッシュボードを作成」
- 「このメトリクスリストを実際の運用ダッシュボードに変える」

## ガードレール

- ビジュアルレイアウトから始めない；オペレータの質問から始める
- 利用可能なすべてのメトリクスを含めない
- 健康、スループット、リソースパネルを構造なしで混ぜない
- タイトル、ユニット、合理的なしきい値なしでパネルを出荷しない

## ワークフロー

### 1. 運用質問を定義

以下の周りに整理：

- 健康/可用性
- レイテンシ/パフォーマンス
- スループット/ボリューム
- 飽和/リソース
- サービス固有のリスク

### 2. ターゲットプラットフォームスキーマを研究

既存のダッシュボードを最初に検査：

- JSON構造
- クエリ言語

### 3. メトリクスを選択

オペレータが実際に見ているもの、アラートしているもと、対応するのに必要なメトリクスのみを含める。

### 4. レイアウトの構築

質問ごとにパネルをグループ化。
