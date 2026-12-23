---
name: data-scraper-agent
name_ar: "وكيل كشط البيانات"
name_zh: "数据采集代理"
description_ar: "ابنِ وكيل جمع بيانات آلياً بالكامل مدعوماً بالذكاء الاصطناعي لأي مصدر عام (لوحات وظائف، أسعار، أخبار، GitHub، رياضة، وغيرها). يكشط وفق جدول، ويثري البيانات بـ LLM مجاني (Gemini Flash)، ويحفظ النتائج في Notion/Sheets/Supabase، ويتعلم من تغذية المستخدم الراجعة. يعمل مجاناً 100% على GitHub Actions. استخدمه عندما يريد المستخدم مراقبة أو جمع أو تتبع بيانات عامة تلقائياً."
description: 任意のパブリックソース（ジョブボード、価格、ニュース、GitHub、スポーツなど）用の完全自動化されたAI搭載データ収集エージェントを構築します。スケジュールでスクレイプし、無料LLM（Gemini Flash）でデータを豊かにし、Notion/Sheets/Supabaseに結果を保存し、ユーザーフィードバックから学習します。GitHub Actions上で100％無料で実行。ユーザーがパブリックデータを自動的に監視、収集、または追跡したい場合に使用します。
description_zh: "为任意公开数据源（招聘、价格、新闻、GitHub 等）构建全自动 AI 数据采集代理：定时抓取、免费 LLM（Gemini Flash）富化、存入 Notion/Sheets/Supabase，并从用户反馈中学习，全部跑在 GitHub Actions 上零成本。需要自动监控公开数据时使用。"
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
examples:
  - "Build a job-board scraping agent"
  - "Track price changes automatically every day"
examples_zh:
  - "做一个抓招聘信息的数据代理"
  - "每天自动盯一下价格变化"
examples_ar:
  - "ابنِ وكيل كشط لوحة وظائف"
  - "تتبع تغيرات الأسعار تلقائياً كل يوم"
author: Affaan Mustafa
version: 1.0.0
tags:
  - data
  - scraper
  - agent
  - affaan-m
license: MIT
---

# データスクレイパーエージェント

任意のパブリックデータソース用の本番環境対応、AI搭載データ収集エージェントを構築。
スケジュールで実行され、無料LLMで結果を豊かにし、データベースに保存し、時間とともに改善されます。

**スタック：Python · Gemini Flash（無料） · GitHub Actions（無料） · Notion / Sheets / Supabase**

## アクティベーション時期

- ユーザーが任意のパブリックWebサイトまたはAPIをスクレイプまたは監視したい場合
- ユーザーが「チェックするボットを構築」「Xを監視」「データを収集」と言う
- ユーザーがジョブ、価格、ニュース、リポ、スポーツスコア、イベント、リストを追跡したい場合
- ユーザーがホスティング用に支払わずにデータ収集を自動化する方法を尋ねる
- ユーザーが決定に基づいて時間とともにより スマートになるエージェントを望む

## コアコンセプト

### 3つのレイヤー

すべてのデータスクレイパーエージェントには3つのレイヤーがあります：

```
COLLECT → ENRICH → STORE
  │           │        │
Scraper    AI (LLM)  Database
runs on    scores/   Notion /
schedule   summarises Sheets /
           & classifies Supabase
```

### 無料スタック

| Layer | Tool | Why |
|---|---|---|
| COLLECT | Playwright/BeautifulSoup | 無料のオープンソーススクレイピング |
| ENRICH | Gemini Flash | 無料で高速LLM |
| STORE | Supabase / Sheets | 無料データベースとスプレッドシート |
| SCHEDULE | GitHub Actions | 無料クロンジョブ |

## ワークフロー

1. **ソースを定義** - どこからスクレイプするか、何を抽出するか
2. **スクレイパーを構築** - BeautifulSoup または Playwright ベースのコレクタ
3. **LLMを構成** - Gemini Flash でテキストをスコア付け/要約/分類
4. **ストレージを設定** - Notion、Sheets、Supabase のいずれか
5. **GitHub Actions を設定** - 毎日/毎週実行するスケジュール
6. **フィードバックループを追加** - ユーザーの判断から学習

## 例

- ジョブボード監視：新しい公開
