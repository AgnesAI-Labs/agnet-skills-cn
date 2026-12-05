---
name: defi-amm-security
name_zh: "DeFi AMM 安全审计"
description: DeFi自動マーケットメーカー（AMM）スマートコントラクトセキュリティ監査パターン。フラッシュローン、スリッページ、サンドイッチング攻撃、価格操作、再入攻撃、不正確な整数演算をカバー。
description_zh: "DeFi 自动做市商（AMM）智能合约的安全审计模式：闪电贷、滑点、三明治攻击、价格操纵、重入攻击与整数运算精度问题。评审 Uniswap、Curve、Balancer 类合约时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
examples:
  - "Audit this AMM contract for sandwich attacks"
  - "Check the slippage protection logic"
examples_zh:
  - "审计这个 AMM 合约的三明治攻击风险"
  - "检查一下滑点保护逻辑"
author: Affaan Mustafa
version: 1.0.0
tags:
  - defi
  - amm
  - security
  - development
  - affaan-m
source_url: "https://github.com/affaan-m/everything-claude-code/tree/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/docs/ja-JP/skills/defi-amm-security"
license: MIT
---

# DeFi AMM セキュリティ

自動マーケットメーカー（AMM）スマートコントラクトのセキュリティパターンと監査チェックリスト。

## 使用時期

- Uniswap、Curve、BalancerなどのようなAMMコントラクトをレビュー
- スワップ関数、ミント、バーンロジックでセキュリティの問題を検出
- フラッシュローン、価格操作脆弱性を特定
- DeFiプロトコルの経済セキュリティをテスト

## 一般的な脆弱性

### 1. フラッシュローン攻撃

ローンが同一ブロック内で返却されたと仮定するコントラクトを攻撃。

### 2. スリッページ不足

ユーザーが予期しない不利な価格変更を受ける。

### 3. 再入攻撃

外部呼び出し後の状態チェック。

### 4. 価格操作

オンチェーン価格参照の信頼不足。

## セキュリティチェックリスト

- [ ] すべての価格参照はオラクルから取得
- [ ] フラッシュローンは考慮（価格を信頼しない）
- [ ] スリッページ保護が実装
- [ ] チェック・エフェクト・相互作用パターン使用
- [ ] 再入保護（ミューテックス/チェック付き）
- [ ] 整数オーバーフロー/アンダーフロー処理
- [ ] アクセス制御とロール分離

詳細については、ドキュメントを参照してください。
