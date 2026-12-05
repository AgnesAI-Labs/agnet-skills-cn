---
name: ai-first-engineering
name_zh: "AI 优先工程"
description: AI エージェントが大量の実装出力を生成するチームのためのエンジニアリング運用モデル。
description_zh: "面向由 AI 代理产出大量实现代码的团队，提供工程运营模型：流程、评审与架构设计的调整方法。搭建 AI 辅助研发流程时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Set up an AI-first engineering process for our team"
  - "Adjust our review process for AI-generated code"
examples_zh:
  - "给我们团队搭一套 AI 优先的工程流程"
  - "调整一下针对 AI 生成代码的评审流程"
author: Affaan Mustafa
version: 1.0.0
tags:
  - ai
  - first
  - engineering
  - development
  - affaan-m
source_url: "https://github.com/affaan-m/everything-claude-code/tree/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/docs/ja-JP/skills/ai-first-engineering"
license: MIT
---

# AI ファーストエンジニアリング

AI 支援コード生成でリリースするチームのプロセス、レビュー、アーキテクチャを設計する際にこのスキルを使用します。

## プロセスの変化

1. 計画の品質はタイピングスピードより重要。
2. 評価のカバレッジは個人的な自信より重要。
3. レビューの焦点は構文からシステムの動作へ。

## アーキテクチャ要件

エージェントフレンドリーなアーキテクチャを優先する：
- 明示的な境界
- 安定したコントラクト
- 型付きインターフェース
- 決定論的なテスト

隠れた慣習に広がる暗黙の動作を避ける。

## AI ファーストチームでのコードレビュー

レビュー対象：
- 動作のリグレッション
- セキュリティの前提
- データの整合性
- 障害処理
- ロールアウトの安全性

自動化によって既にカバーされているスタイルの問題に費やす時間を最小化する。

## 採用と評価シグナル

AI ファーストの強いエンジニア：
- 曖昧な作業を明確に分解する
- 測定可能な受け入れ基準を定義する
- 高シグナルのプロンプトと評価を生成する
- 納期プレッシャー下でリスクコントロールを強制する

## テスト標準

生成されたコードのテストバーを引き上げる：
- 操作されたドメインに対する必須のリグレッションカバレッジ
- 明示的なエッジケースのアサーション
- インターフェース境界の統合チェック
