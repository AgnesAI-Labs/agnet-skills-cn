---
name: api-connector-builder
name_zh: "API 连接器构建"
description: ターゲット リポジトリの既存統合パターンに正確に一致する新しい API コネクターまたはプロバイダーを構築します。2 番目のアーキテクチャを発明せずに、1 つ以上の統合を追加するときに使用します。
description_zh: "构建与目标仓库现有集成模式精确一致的新 API 连接器或 provider，避免发明第二套架构。在给仓库追加一个或多个集成时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Add a new provider connector matching our patterns"
  - "Build an integration following this repo's connector layout"
examples_zh:
  - "按现有模式加一个新的 provider 连接器"
  - "照着这个仓库的连接器结构做一个新集成"
author: Affaan Mustafa
version: 1.0.0
tags:
  - api
  - connector
  - builder
  - development
  - affaan-m
source_url: "https://github.com/affaan-m/everything-claude-code/tree/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/docs/ja-JP/skills/api-connector-builder"
license: MIT
---

# API コネクター ビルダー

リポジトリネイティブな統合サーフェスを追加する場合に使用します。汎用 HTTP クライアントではありません。

ポイントはホスト リポジトリのパターンと一致することです：

- コネクター レイアウト
- 構成スキーマ
- 認証モデル
- エラー処理
- テスト スタイル
- 登録/発見ワイヤリング

## 使用するとき

- 「このプロジェクトの Jira コネクターを構築する」
- 「既存のパターンに従う Slack プロバイダーを追加する」
- 「この API の新しい統合を作成する」
- 「リポジトリのコネクター スタイルに一致するプラグインを構築する」

## ガード レール

- リポジトリに既に統合アーキテクチャがある場合は、新しい統合アーキテクチャを発明しないでください。
- ベンダー ドキュメントだけから始めないでください。最初に既存の repo 内コネクターから始めてください。
- リポジトリがレジストリ ワイヤリング、テスト、およびドキュメントを期待する場合は、トランスポート コードで停止しないでください。
- リポジトリに新しい現在のパターンがある場合は、古いコネクターをカーゴカルト化しないでください。

## ワークフロー

### 1. ハウス スタイルを学ぶ

少なくとも 2 つの既存のコネクター/プロバイダーを検査して、マップしてください：

- ファイル レイアウト
- 抽象化の境界
- 構成モデル
- 再試行 / ページネーション コンベンション
- レジストリ フック
- テスト フィクスチャと命名

### 2. ターゲット統合を絞り込む

リポジトリが実際に必要とするサーフェスのみを定義します：

- 認証フロー
- キー エンティティ
- コア読み取り/書き込み操作
- ページネーションとレート制限
- Webhook またはポーリング モデル

### 3. リポジトリネイティブ レイヤーで構築

一般的なスライス：

- 構成/スキーマ
- クライアント/トランスポート
- マッピング レイヤー
- コネクター/プロバイダー エントリ ポイント
- 登録
- テスト

### 4. ソース パターンに対して検証

新しいコネクターは、別のエコシステムから インポートされたのではなく、コードベースで明白に見えるはずです。

## リファレンス シェイプ

### プロバイダー スタイル

```text
providers/
  existing_provider/
    __init__.py
    provider.py
    config.py
```

### コネクター スタイル

```text
integrations/
  existing/
    client.py
    models.py
    connector.py
```

### TypeScript プラグイン スタイル

```text
src/integrations/
  existing/
    index.ts
    client.ts
    types.ts
    test.ts
```

## 品質チェックリスト

- [ ] 既存の repo 内統合パターンに一致します
- [ ] 構成検証が存在します
- [ ] 認証とエラー処理が明示的です
- [ ] ページネーション/再試行動作がリポジトリ規範に従います
- [ ] レジストリ/発見ワイヤリングが完成しました
- [ ] テストはホスト リポジトリのスタイルを反映しています
- [ ] ドキュメント/例がリポジトリで期待されている場合は更新されます

## 関連スキル

- `backend-patterns`
- `mcp-server-patterns`
- `github-ops`
