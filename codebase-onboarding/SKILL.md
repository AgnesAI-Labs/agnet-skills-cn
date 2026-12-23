---
name: codebase-onboarding
name_ar: "التعريف بقاعدة الكود"
name_zh: "代码库入门导读"
description_ar: "يحلل قاعدة كود غير مألوفة ويولّد دليلاً منظماً للتعريف بها يشمل خريطة المعمارية ونقاط الدخول الرئيسية والاصطلاحات وملف CLAUDE.md مبدئياً. استخدمه عند الانضمام إلى مشروع جديد أو إعداد Claude Code لأول مرة في مستودع."
description: 不慣れなコードベースを分析し、アーキテクチャマップ、主要なエントリポイント、規約、スターターCLAUDE.mdを含む構造化オンボーディングガイドを生成します。新しいプロジェクトに参加するか、リポでClaude Codeを初めてセットアップする場合に使用します。
description_zh: "系统分析陌生代码库并生成结构化入门导读：架构地图、关键入口、代码约定与起步版 CLAUDE.md。加入新项目或首次在仓库配置 Claude Code 时使用。"
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
examples:
  - "Onboard me to this codebase"
  - "Generate a starter CLAUDE.md for this repo"
examples_zh:
  - "帮我快速熟悉这个代码库"
  - "给这个仓库生成一份起步 CLAUDE.md"
examples_ar:
  - "عرّفني على قاعدة الكود هذه"
  - "ولّد CLAUDE.md مبدئياً لهذا المستودع"
author: Affaan Mustafa
version: 1.0.0
tags:
  - codebase
  - onboarding
  - business
  - affaan-m
license: MIT
---

# コードベースオンボーディング

体系的に不慣れなコードベースを分析し、構造化オンボーディングガイドを作成。新しいプロジェクトに参加するか、既存リポでClaude Codeを初めてセットアップする開発者向けに設計。

## 使用時期

- Claude Codeでプロジェクトを初めて開く
- 新しいチームまたはリポに参加
- ユーザーが「このコードベースを理解する手助けをしてください」と求める
- ユーザーがプロジェクトのCLAUDE.mdを生成するよう要求
- ユーザーが「オンボード」または「このリポを説明」と言う

## 動作方法

### フェーズ1：偵察

すべてのファイルを読まずにプロジェクトについての生の信号を集めます。これらのチェックを並行して実行：

```
1. パッケージマニフェスト検出
   → package.json, go.mod, Cargo.toml, pyproject.toml, pom.xml

2. フレームワークフィンガープリント
   → next.config、nuxt.config、angular.json、vite.config

3. エントリポイント識別
   → main.*、index.*、app.*、server.*

4. ディレクトリ構造スナップショット
   → ディレクトリツリーの最上位2レベル

5. コンフィグとツール検出
   → .eslintrc、.prettierrc、tsconfig.json、Dockerfile

6. テスト構造検出
   → tests/、__tests__/、*.spec.ts、jest.config.*
```

### フェーズ2：アーキテクチャマップ

主要なモジュールとそれらの関係を特定します。

### フェーズ3：規約とスタイル

コード規約、命名パターン、プロジェクト固有のパターンを特定。

### 出力

- アーキテクチャマップ
- 主要なエントリポイントと流れ
- 規約とスタイルガイド
- スターターCLAUDE.md
