---
name: dart-flutter-patterns
name_ar: "أنماط Dart وFlutter"
name_zh: "Dart/Flutter 模式"
description_ar: "أنماط Dart وFlutter جاهزة للإنتاج تغطي أمان null، والحالة الثابتة، وتكوين غير المتزامن، ومعمارية الودجات، وأطر إدارة الحالة الشائعة (BLoC، Riverpod، Provider)، وتنقل GoRouter، وشبكات Dio، وتوليد كود Freezed، والمعمارية النظيفة."
description: 本番環境対応のDartおよびFlutterパターンは、null安全性、不変状態、非同期構成、ウィジェットアーキテクチャ、人気のある状態管理フレームワーク（BLoC、Riverpod、Provider）、GoRouterナビゲーション、Dioネットワーキング、Freezedコード生成、クリーンアーキテクチャをカバー。
description_zh: "生产级 Dart 与 Flutter 模式：空安全、不可变状态、异步组织、Widget 架构、状态管理（BLoC、Riverpod、Provider）、GoRouter 导航、Dio 网络请求、Freezed 代码生成与整洁架构。开发 Flutter 功能时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Structure state management with Riverpod"
  - "Review this widget for null safety"
examples_zh:
  - "用 Riverpod 设计状态管理"
  - "检查一下这个 Widget 的空安全"
examples_ar:
  - "هيكل إدارة الحالة بـ Riverpod"
  - "راجع هذه الودجة لأمان null"
author: Affaan Mustafa
version: 1.0.0
tags:
  - dart
  - flutter
  - patterns
  - development
  - affaan-m
license: MIT
---

# Dart/Flutterパターン

## 使用時期

次の場合にこのスキルを使用：
- 新しいFlutter機能を開始し、状態管理、ナビゲーション、またはデータアクセスのイディオマティックパターンが必要
- Dartコードのレビューまたは作成とnull安全性、シール型、非同期構成のガイダンスが必要
- 新しいFlutterプロジェクトをセットアップしBLoC、Riverpod、またはProviderのうち選択
- 安全なHTTPクライアント、WebView統合、ローカルストレージを実装
- FlutterウィジェットEt、Cubit、またはRiverpodプロバイダーのテストを作成
- GoRouterを認証ガードでワイヤリング

## 動作方法

このスキルは、懸念事項で整理されたコピーペーストの準備ができたDart/Flutterコードパターンを提供：
1. **Null安全性** — `!`を避ける、`?.`/`??`/パターンマッチングを好む
2. **不変状態** — シール型、`freezed`、`copyWith`
3. **非同期構成** — 並行`Future.wait`、`await`後の安全な`BuildContext`
4. **ウィジェットアーキテクチャ** — クラスに抽出（メソッドではなく）、`const`伝播、スコープ付きリビルド
5. **状態管理** — BLoC/Cubityベント、Riverpodノーティファイアおよび派生プロバイダー
6. **ナビゲーション** — `refreshListenable`経由の反応型認証ガード付きGoRouter
7. **ネットワーキング** — インターセプタ付きDio、ワンタイム再試行ガード付きトークンリフレッシュ
8. **エラーハンドリング** — グローバルキャプチャ、`ErrorWidget.builder`、crashlyticsワイヤリング
9. **テスト** — ユニット（BLoC test）、ウィジェット（ProviderScopeオーバーライド）、モック上のフェイク

## 例

```dart
// シール状態 — 不可能な状態を防止
sealed class AsyncState<T> {}
final class Loading<T> extends AsyncState<T> {}
final class Success<T> extends AsyncState<T> { final T data; const Success(this.data); }
final class Failure<T> extends AsyncState<T> { final Object error; const Failure(this.error); }

// 反応型認証リダイレクト付きGoRouter
final router = GoRouter(
  refreshListenable: GoRouterRefreshStream(authCubit.stream),
  redirect: (context, state) {
    final authed = context.read<AuthCubit>().state is AuthAuthenticated;
    if (!authed && !state.matchedLocation.startsWith('/login')) return '/login';
    return null;
  },
  routes: [...],
);
```

詳細については、ドキュメントを参照してください。
